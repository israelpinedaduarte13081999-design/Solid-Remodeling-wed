"""Solid Remodeling & Reconstruction LLC — programmatic SEO site.

Run locally with:
    uvicorn app:app --reload
"""

from __future__ import annotations

import ipaddress
import json
import logging
import os
import re
import time
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import quote, unquote

from fastapi import FastAPI, Form, HTTPException, Request
from fastapi.responses import HTMLResponse, JSONResponse, RedirectResponse, Response
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from starlette.exceptions import HTTPException as StarletteHTTPException

from data.company import COMPANY, HOMEPAGE_FAQS
from data.locations import LOCATION_LIST, LOCATIONS, REGIONS
from data.services import SERVICE_LIST, SERVICES

BASE_DIR = Path(__file__).resolve().parent
LEADS_PATH = BASE_DIR / "data" / "leads.jsonl"
REVIEWS_PATH = BASE_DIR / "data" / "reviews.jsonl"
_REVIEW_CACHE: tuple[float, list[dict]] | None = None
CONTENT_UPDATED = "2026-11-29"
EMAIL_RE = re.compile(r"^[^@\s<>]+@[^@\s<>]+\.[^@\s<>]+$")
MARKUP_RE = re.compile(r"[<>]")
ZIP_RE = re.compile(r"^\d{5}$")
BOT_RE = re.compile(
    r"bot|crawl|spider|slurp|facebookexternalhit|embedly|quora link preview|"
    r"pinterest|whatsapp|telegram|preview|gptbot|claudebot|amazonbot|petalbot|"
    r"semrush|ahrefs|mj12|dotbot|yandex|baidu|duckduck|bytespider",
    re.IGNORECASE,
)
GEO_FALLBACK = {"city": "Metro Atlanta", "label": "Metro Atlanta", "slug": None, "state": "GA"}
_GEO_CACHE: dict[str, tuple[float, str | None]] = {}
_GEO_TTL = 60 * 60

logger = logging.getLogger("solid.remodeling")
logging.basicConfig(level=logging.INFO)

REQUIRED_SERVICE_KEYS = {
    "slug",
    "title",
    "short_name",
    "meta_description",
    "hero_headline",
    "subservices",
    "materials",
    "process_steps",
    "warranty",
    "faqs",
    "overview",
    "hero_subheadline",
    "icon",
    "permit_note",
    "typical_duration",
    "project_types",
    "image",
    "image_alt",
}
REQUIRED_LOCATION_KEYS = {
    "slug",
    "name",
    "state",
    "county",
    "region",
    "zip_codes",
    "neighborhoods",
    "local_intro",
}

LOGO_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" role="img" aria-label="Solid Remodeling">
  <rect width="64" height="64" rx="6" fill="#0F172A"/>
  <rect x="10" y="14" width="44" height="6" fill="#F59E0B"/>
  <rect x="10" y="26" width="28" height="5" fill="#E2E8F0"/>
  <rect x="10" y="36" width="44" height="5" fill="#E2E8F0"/>
  <rect x="10" y="46" width="20" height="5" fill="#F59E0B"/>
</svg>
"""

app = FastAPI(
    title="Solid Remodeling & Reconstruction LLC",
    docs_url=None,
    redoc_url=None,
    openapi_url=None,
)
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))
app.mount("/static", StaticFiles(directory=str(BASE_DIR / "static")), name="static")
_RATE_HITS: dict[str, list[float]] = {}


def validate_content() -> None:
    if len(SERVICE_LIST) != 10:
        raise RuntimeError(f"Expected 10 services, found {len(SERVICE_LIST)}.")
    if len(LOCATION_LIST) < 85:
        raise RuntimeError(f"Expected at least 85 cities, found {len(LOCATION_LIST)}.")
    service_slugs: set[str] = set()
    for service in SERVICE_LIST:
        missing = REQUIRED_SERVICE_KEYS - set(service)
        if missing:
            raise RuntimeError(f"{service.get('slug')} is missing {sorted(missing)}.")
        if service["slug"] in service_slugs:
            raise RuntimeError(f"Duplicate service slug {service['slug']}.")
        service_slugs.add(service["slug"])
        if len(service["faqs"]) != 4:
            raise RuntimeError(f"{service['slug']} needs 4 FAQs.")
        if not service["subservices"] or not service["materials"] or not service["process_steps"]:
            raise RuntimeError(f"{service['slug']} is missing scope, materials, or process.")
        if len(service["overview"]) < 2:
            raise RuntimeError(f"{service['slug']} overview is too short.")
    city_slugs: set[str] = set()
    intros: set[str] = set()
    for city in LOCATION_LIST:
        missing = REQUIRED_LOCATION_KEYS - set(city)
        if missing:
            raise RuntimeError(f"{city.get('slug')} is missing {sorted(missing)}.")
        if city["state"] != "GA" or not str(city["slug"]).endswith("-ga"):
            raise RuntimeError(f"{city.get('slug')} must be a Georgia city slug.")
        if city["slug"] in city_slugs:
            raise RuntimeError(f"Duplicate city slug {city['slug']}.")
        city_slugs.add(city["slug"])
        if city["local_intro"] in intros or len(city["local_intro"]) < 280:
            raise RuntimeError(f"{city['slug']} needs a unique local introduction.")
        intros.add(city["local_intro"])
        if len(city["neighborhoods"]) < 4:
            raise RuntimeError(f"{city['slug']} needs neighborhoods.")
        if not city["zip_codes"] or any(ZIP_RE.fullmatch(code) is None for code in city["zip_codes"]):
            raise RuntimeError(f"{city['slug']} has an invalid ZIP code.")
    if len(REGIONS) < 12:
        raise RuntimeError("City regions did not cover the published service area.")


validate_content()


def site_base(request: Request) -> str:
    configured = os.getenv("BASE_URL", "").strip().rstrip("/")
    if configured:
        return configured
    forwarded_proto = request.headers.get("x-forwarded-proto", "")
    forwarded_host = request.headers.get("x-forwarded-host", "")
    proto = forwarded_proto.split(",")[0].strip() if forwarded_proto else request.url.scheme
    host = forwarded_host.split(",")[0].strip() if forwarded_host else request.headers.get("host", request.url.netloc)
    return f"{proto}://{host}".rstrip("/")


def render(request: Request, name: str, context: dict, status_code: int = 200):
    payload = dict(context)
    payload["request"] = request
    return templates.TemplateResponse(
        request=request,
        name=name,
        context=payload,
        status_code=status_code,
    )


def ctx(request: Request, **extra) -> dict:
    base = {
        "request": request,
        "company": COMPANY,
        "services": SERVICE_LIST,
        "locations": LOCATION_LIST,
        "regions": REGIONS,
        "site_base": site_base(request),
        "year": datetime.now().year,
        "page_title": "Solid Remodeling & Reconstruction LLC | Metro Atlanta & North Georgia",
        "meta_description": (
            "Full-service remodeling and reconstruction contractor in Smyrna and Marietta. "
            "Kitchens, bathrooms, structural framing, exterior envelope, and full interior renovations. "
            "Serving Metro Atlanta & North/Central Georgia (100+ Mile Radius). Call 470-684-7415."
        ),
        "canonical_path": request.url.path or "/",
        "og_type": "website",
        "schema_json": None,
        "noindex": False,
        "homepage_faqs": HOMEPAGE_FAQS,
        "approved_reviews": approved_reviews(),
        "google_review_url": google_review_url(),
        "review_message": None,
        "review_ok": False,
    }
    base.update(extra)
    return base


def nearby_cities(city: dict, limit: int = 8) -> list[dict]:
    same_county = [
        item for item in LOCATION_LIST if item["county"] == city["county"] and item["slug"] != city["slug"]
    ]
    same_region = [
        item
        for item in LOCATION_LIST
        if item["region"] == city["region"] and item["county"] != city["county"] and item["slug"] != city["slug"]
    ]
    chosen = {item["slug"] for item in same_county + same_region}
    others = [item for item in LOCATION_LIST if item["slug"] != city["slug"] and item["slug"] not in chosen]
    return (same_county + same_region + others)[:limit]


def localize_trade_faqs(service: dict, city: dict) -> list[dict]:
    neighborhoods = ", ".join(city["neighborhoods"])
    zips = ", ".join(city["zip_codes"])
    tails = [
        (
            f" On a {city['name']} project in {city['county']}, the permit goes to the city "
            f"building department inside the city limits and to the county when the parcel is "
            f"unincorporated. ZIP codes we cover here include {zips}."
        ),
        (
            f" Crews working around {neighborhoods} plan dumpster placement, driveway protection, "
            "and access before demolition starts."
        ),
        (
            f" {city['name']} jobs are scheduled from our Smyrna and Marietta base, inside the "
            "100+ mile service area. Serving Metro Atlanta & North/Central Georgia (100+ Mile Radius)."
        ),
        (
            f" If the property is near {neighborhoods}, say so on the estimate form so the visit "
            "covers the right access and product notes."
        ),
    ]
    localized = []
    for index, faq in enumerate(service["faqs"]):
        localized.append(
            {
                "question": faq["question"].rstrip("?") + f" in {city['name']}, GA?",
                "answer": faq["answer"].rstrip() + tails[index],
            }
        )
    return localized


def city_faqs(city: dict) -> list[dict]:
    zips = ", ".join(city["zip_codes"])
    neighborhoods = ", ".join(city["neighborhoods"])
    trade_names = ", ".join(service["title"].lower() for service in SERVICE_LIST)
    return [
        {
            "question": f"Which county and ZIP codes do you cover in {city['name']}, GA?",
            "answer": (
                f"{city['name']} work on this site is in {city['county']}. The ZIP codes we publish "
                f"for this city are {zips}. Neighborhoods we plan around include {neighborhoods}. "
                "A shared ZIP code with a neighboring city is common in Metro Atlanta, so the parcel "
                "and the city limit decide the building department, not the mailing address alone."
            ),
        },
        {
            "question": f"What remodeling trades do you offer in {city['name']}?",
            "answer": (
                f"In {city['name']} we take {trade_names}. Each trade has its own page for this city "
                "with the materials, the process, and an estimate form already set to the trade and "
                f"to {city['name']}. Light commercial means offices, retail build-outs, and small "
                "multi-family commons. We are not a high-rise concrete contractor."
            ),
        },
        {
            "question": f"Who permits a project in {city['name']}?",
            "answer": (
                f"Inside the {city['name']} city limits, the city building department reviews permitted "
                f"work. Unincorporated parcels that still use a {city['name']} mailing address are "
                f"reviewed by {city['county']}. We confirm which desk applies at the estimate. An "
                "insurance payment does not waive an inspection when the scope is permit work."
            ),
        },
        {
            "question": f"How do I request an estimate in {city['name']}?",
            "answer": (
                f"Call 470-684-7415 or send the form on this page. The city is already set to "
                f"{city['name']}, GA. Tell us the trade, the age of the house, and whether there is "
                "an active leak, rot, storm damage, or an insurance scope. A project manager calls "
                f"during {COMPANY['weekday_hours']} or {COMPANY['saturday_hours']}. The visit is on "
                "site, and there is no fee."
            ),
        },
    ]


def dumps_ld(payload: dict) -> str:
    raw = json.dumps(payload, ensure_ascii=False)
    return raw.replace("<", "\\u003c").replace(">", "\\u003e").replace("&", "\\u0026")


def opening_hours() -> list[dict]:
    return [
        {
            "@type": "OpeningHoursSpecification",
            "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
            "opens": "07:00",
            "closes": "18:00",
        },
        {
            "@type": "OpeningHoursSpecification",
            "dayOfWeek": "Saturday",
            "opens": "08:00",
            "closes": "14:00",
        },
    ]


def served_place(city: dict) -> dict:
    return {
        "@type": "City",
        "name": city["name"],
        "containedInPlace": {
            "@type": "AdministrativeArea",
            "name": city["county"],
            "containedInPlace": {"@type": "State", "name": "Georgia"},
        },
        "address": {
            "@type": "PostalAddress",
            "addressLocality": city["name"],
            "addressRegion": "GA",
            "postalCode": ", ".join(city["zip_codes"]),
            "addressCountry": "US",
        },
    }


def business_node(site: str, city: dict | None = None) -> dict:
    if city:
        area_served: dict | list = served_place(city)
    else:
        area_served = [
            {
                "@type": "City",
                "name": item["name"],
                "containedInPlace": {"@type": "State", "name": "Georgia"},
            }
            for item in LOCATION_LIST
        ]
    node = {
        "@type": "HomeAndConstructionBusiness",
        "@id": f"{site}/#business",
        "name": COMPANY["name"],
        "telephone": COMPANY["phone_schema"],
        "url": f"{site}/",
        "image": f"{site}/logo.svg",
        "priceRange": COMPANY["price_range"],
        "address": {
            "@type": "PostalAddress",
            "addressLocality": "Smyrna",
            "addressRegion": "GA",
            "postalCode": "30080",
            "addressCountry": "US",
        },
        "areaServed": area_served,
        "openingHoursSpecification": opening_hours(),
        "knowsAbout": [service["title"] for service in SERVICE_LIST],
        "description": (
            "Full-service residential and commercial remodeling and reconstruction contractor "
            "based in Smyrna and Marietta, Georgia. Structural framing, exterior envelope, and "
            "full interior renovations. Serving Metro Atlanta & North/Central Georgia (100+ Mile Radius)."
        ),
    }
    published = approved_reviews()
    if published:
        average = sum(item["rating"] for item in published) / len(published)
        node["aggregateRating"] = {
            "@type": "AggregateRating",
            "ratingValue": round(average, 1),
            "reviewCount": len(published),
            "bestRating": 5,
            "worstRating": 1,
        }
        node["review"] = [review_schema(site, item) for item in published]
    return node


def service_node(site: str, service: dict, city: dict | None, page_url: str, description: str) -> dict:
    if city:
        area = served_place(city)
        name = f"{service['title']} in {city['name']}, GA"
    else:
        area = {"@type": "AdministrativeArea", "name": "Metro Atlanta and North and Central Georgia"}
        name = service["title"]
    return {
        "@type": "Service",
        "@id": f"{page_url}#service",
        "name": name,
        "serviceType": service["title"],
        "description": description,
        "url": page_url,
        "provider": {"@id": f"{site}/#business"},
        "areaServed": area,
    }


def faq_node(faqs: list[dict]) -> dict:
    return {
        "@type": "FAQPage",
        "mainEntity": [
            {
                "@type": "Question",
                "name": faq["question"],
                "acceptedAnswer": {"@type": "Answer", "text": faq["answer"]},
            }
            for faq in faqs
        ],
    }


def breadcrumb_node(site: str, items: list[tuple[str, str]]) -> dict:
    return {
        "@type": "BreadcrumbList",
        "itemListElement": [
            {
                "@type": "ListItem",
                "position": index,
                "name": name,
                "item": url,
            }
            for index, (name, url) in enumerate(items, start=1)
        ],
    }


def graph(*nodes: dict) -> str:
    return dumps_ld({"@context": "https://schema.org", "@graph": list(nodes)})


def client_ip(request: Request) -> str:
    forwarded = request.headers.get("x-forwarded-for", "")
    if forwarded:
        return forwarded.split(",")[0].strip()
    if request.client:
        return request.client.host
    return "unknown"


def match_location(raw: str | None) -> dict | None:
    text = unquote(raw or "").replace("+", " ").strip().lower()
    text = re.sub(r"\s+", " ", text)
    text = re.sub(r",?\s*(georgia|ga)$", "", text).strip(" ,")
    if not text:
        return None
    slug = text.replace(" ", "-")
    if not slug.endswith("-ga"):
        slug = f"{slug}-ga"
    found = LOCATIONS.get(slug)
    if found:
        return found
    for city in LOCATION_LIST:
        if city["name"].lower() == text:
            return city
    return None


def city_match_payload(city: dict | None) -> dict:
    if city is None:
        return dict(GEO_FALLBACK)
    return {
        "city": city["name"],
        "label": f"{city['name']}, GA",
        "slug": city["slug"],
        "state": "GA",
        "county": city["county"],
    }


def public_ip(value: str) -> str | None:
    try:
        parsed = ipaddress.ip_address(value.strip())
    except ValueError:
        return None
    if (
        parsed.is_private
        or parsed.is_loopback
        or parsed.is_reserved
        or parsed.is_multicast
        or parsed.is_unspecified
        or parsed.is_link_local
    ):
        return None
    return str(parsed)


def fetch_json(url: str, timeout: float) -> dict | None:
    request = urllib.request.Request(
        url,
        headers={"User-Agent": "SolidRemodeling/1.0", "Accept": "application/json"},
    )
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            payload = json.loads(response.read().decode("utf-8", errors="replace"))
    except (OSError, ValueError, json.JSONDecodeError):
        return None
    return payload if isinstance(payload, dict) else None


def lookup_ip_city(ip: str) -> str | None:
    now = time.monotonic()
    cached = _GEO_CACHE.get(ip)
    if cached and now - cached[0] < _GEO_TTL:
        return cached[1]
    started = time.monotonic()
    city_name = None
    primary = fetch_json(f"https://ipapi.co/{quote(ip)}/json/", 1.5)
    if primary and not primary.get("error"):
        city_name = primary.get("city") or None
    remaining = 1.5 - (time.monotonic() - started)
    if not city_name and remaining > 0.2:
        backup = fetch_json(f"http://ip-api.com/json/{quote(ip)}?fields=status,city", remaining)
        if backup and backup.get("status") == "success":
            city_name = backup.get("city") or None
    if isinstance(city_name, str):
        city_name = city_name.strip() or None
    else:
        city_name = None
    _GEO_CACHE[ip] = (now, city_name)
    return city_name


def detected_city(request: Request, city: str | None = None) -> dict:
    if city and city.strip():
        return city_match_payload(match_location(city))
    user_agent = request.headers.get("user-agent", "")
    if BOT_RE.search(user_agent):
        return dict(GEO_FALLBACK)
    header_city = request.headers.get("cf-ipcity", "")
    if header_city.strip():
        return city_match_payload(match_location(header_city))
    ip = public_ip(client_ip(request))
    if ip is None:
        return dict(GEO_FALLBACK)
    return city_match_payload(match_location(lookup_ip_city(ip)))


def allow_request(ip: str, limit: int = 5, window: int = 600, bucket: str = "estimate") -> bool:
    now = time.time()
    key = f"{bucket}:{ip}"
    hits = [stamp for stamp in _RATE_HITS.get(key, []) if now - stamp < window]
    if len(hits) >= limit:
        _RATE_HITS[key] = hits
        return False
    hits.append(now)
    _RATE_HITS[key] = hits
    return True


def strip_markup(value: str) -> str:
    return MARKUP_RE.sub("", value)


def clean_text(value: str, limit: int) -> str:
    value = value.replace("\r\n", "\n").replace("\r", "\n")
    value = "".join(ch for ch in value if ch == "\n" or ord(ch) >= 32)
    lines = [" ".join(line.split()) for line in value.split("\n")]
    compact: list[str] = []
    blank = False
    for line in lines:
        if not line:
            if not blank and compact:
                compact.append("")
            blank = True
            continue
        compact.append(line)
        blank = False
    return "\n".join(compact).strip()[:limit]


def phone_digits(value: str) -> str:
    digits = re.sub(r"\D", "", value)
    if len(digits) == 11 and digits.startswith("1"):
        digits = digits[1:]
    return digits


def format_phone(digits: str) -> str:
    return f"{digits[0:3]}-{digits[3:6]}-{digits[6:10]}"


def google_review_url() -> str:
    url = os.getenv("GOOGLE_REVIEW_URL", "").strip()
    if url.startswith("https://") or url.startswith("http://"):
        return url
    return ""


def public_review(row: dict) -> dict | None:
    if row.get("status") != "approved":
        return None
    try:
        rating = int(row.get("rating"))
    except (TypeError, ValueError):
        return None
    if rating not in {1, 2, 3, 4, 5}:
        return None
    name = strip_markup(str(row.get("name") or "")).strip()
    city = strip_markup(str(row.get("city") or "")).strip()
    trade = strip_markup(str(row.get("service_title") or "")).strip()
    comment = strip_markup(str(row.get("comment") or "")).strip()
    received_at = str(row.get("received_at") or "")
    if not name or not city or not trade:
        return None
    return {
        "name": name,
        "city": city,
        "service_title": trade,
        "rating": rating,
        "comment": comment,
        "received_at": received_at,
    }


def approved_reviews() -> list[dict]:
    global _REVIEW_CACHE
    if not REVIEWS_PATH.exists():
        return []
    mtime = REVIEWS_PATH.stat().st_mtime
    if _REVIEW_CACHE is not None and _REVIEW_CACHE[0] == mtime:
        return _REVIEW_CACHE[1]
    published: list[dict] = []
    try:
        lines = REVIEWS_PATH.read_text(encoding="utf-8").splitlines()
    except OSError:
        logger.exception("Could not read customer reviews.")
        return []
    for line in lines:
        if not line.strip():
            continue
        try:
            row = json.loads(line)
        except json.JSONDecodeError:
            logger.warning("Skipped an unreadable review row.")
            continue
        if not isinstance(row, dict):
            continue
        review = public_review(row)
        if review is not None:
            published.append(review)
    published.sort(key=lambda item: item["received_at"], reverse=True)
    _REVIEW_CACHE = (mtime, published)
    return published


def review_schema(site: str, item: dict) -> dict:
    review = {
        "@type": "Review",
        "author": {"@type": "Person", "name": item["name"]},
        "reviewRating": {
            "@type": "Rating",
            "ratingValue": item["rating"],
            "bestRating": 5,
            "worstRating": 1,
        },
        "reviewBody": item["comment"],
        "itemReviewed": {"@id": f"{site}/#business"},
    }
    published_on = item["received_at"][:10]
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", published_on):
        review["datePublished"] = published_on
    return review


def save_review(review: dict) -> None:
    global _REVIEW_CACHE
    logger.info("Customer review %s", json.dumps(review, ensure_ascii=False))
    try:
        REVIEWS_PATH.parent.mkdir(parents=True, exist_ok=True)
        with REVIEWS_PATH.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(review, ensure_ascii=False) + "\n")
        _REVIEW_CACHE = None
    except OSError:
        logger.exception("Could not append the customer review to disk. The review is in the log.")


def reviews_page_schema(request: Request) -> str:
    site = site_base(request)
    page_url = f"{site}/reviews"
    return graph(
        business_node(site),
        breadcrumb_node(site, [("Home", f"{site}/"), ("Reviews", page_url)]),
    )


def review_page_context(request: Request, message: str | None = None, ok: bool = False) -> dict:
    return ctx(
        request,
        page_title="Customer Reviews | Solid Remodeling & Reconstruction LLC",
        meta_description=(
            "Customer reviews for Solid Remodeling & Reconstruction LLC in Smyrna and Marietta. "
            "Share a kitchen, bath, roof, or reconstruction project. Call 470-684-7415."
        ),
        canonical_path="/reviews",
        review_message=message,
        review_ok=ok,
        schema_json=reviews_page_schema(request),
    )


def respond_review(request: Request, ok: bool, message: str, status_code: int):
    if request.headers.get("x-requested-with") == "fetch":
        return JSONResponse({"ok": ok, "message": message}, status_code=status_code)
    return render(
        request,
        "reviews.html",
        review_page_context(request, message, ok),
        status_code=status_code,
    )


def save_lead(lead: dict) -> None:
    logger.info("Estimate request %s", json.dumps(lead, ensure_ascii=False))
    try:
        LEADS_PATH.parent.mkdir(parents=True, exist_ok=True)
        with LEADS_PATH.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(lead, ensure_ascii=False) + "\n")
    except OSError:
        logger.exception("Could not append the estimate request to disk. The request is in the log.")


def respond_estimate(request: Request, ok: bool, message: str, status_code: int):
    if request.headers.get("x-requested-with") == "fetch":
        return JSONResponse({"ok": ok, "message": message}, status_code=status_code)
    title = (
        "Estimate Request Received | Solid Remodeling & Reconstruction LLC"
        if ok
        else "Estimate Request | Solid Remodeling & Reconstruction LLC"
    )
    return render(
        request,
        "estimate_thanks.html",
        ctx(
            request,
            page_title=title,
            meta_description=message[:160],
            noindex=True,
            ok=ok,
            message=message,
            estimate_href="/#estimate",
            canonical_path="/api/estimate-request",
        ),
        status_code=status_code,
    )


@app.middleware("http")
async def security_headers(request: Request, call_next):
    response = await call_next(request)
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
    response.headers["X-Frame-Options"] = "SAMEORIGIN"
    return response


@app.get("/logo.svg", include_in_schema=False)
@app.get("/favicon.ico", include_in_schema=False)
def logo() -> Response:
    return Response(content=LOGO_SVG, media_type="image/svg+xml")


@app.get("/robots.txt", include_in_schema=False)
def robots(request: Request) -> Response:
    body = f"User-agent: *\nAllow: /\nSitemap: {site_base(request)}/sitemap.xml\n"
    return Response(content=body, media_type="text/plain")


@app.get("/sitemap.xml", include_in_schema=False)
def sitemap(request: Request) -> Response:
    base = site_base(request)
    entries: list[tuple[str, str, str]] = [
        ("/", "1.0", "weekly"),
        ("/reviews", "0.6", "weekly"),
        ("/service-areas", "0.8", "monthly"),
    ]
    for service in SERVICE_LIST:
        entries.append((f"/services/{service['slug']}", "0.9", "monthly"))
    for city in LOCATION_LIST:
        entries.append((f"/areas/{city['slug']}", "0.8", "monthly"))
    for service in SERVICE_LIST:
        for city in LOCATION_LIST:
            entries.append((f"/{service['slug']}/{city['slug']}", "0.7", "monthly"))
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ]
    for path, priority, freq in entries:
        lines.append(
            "<url>"
            f"<loc>{base}{path}</loc>"
            f"<lastmod>{CONTENT_UPDATED}</lastmod>"
            f"<changefreq>{freq}</changefreq>"
            f"<priority>{priority}</priority>"
            "</url>"
        )
    lines.append("</urlset>")
    return Response(content="\n".join(lines) + "\n", media_type="application/xml")


@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    site = site_base(request)
    schema = graph(
        business_node(site),
        faq_node(HOMEPAGE_FAQS),
        {
            "@type": "WebSite",
            "@id": f"{site}/#website",
            "name": COMPANY["name"],
            "url": f"{site}/",
            "publisher": {"@id": f"{site}/#business"},
        },
    )
    return render(request, "index.html", ctx(request, schema_json=schema))


@app.get("/services", include_in_schema=False)
def services_index() -> RedirectResponse:
    return RedirectResponse(url="/#trades", status_code=307)


@app.get("/areas", include_in_schema=False)
def areas_index() -> RedirectResponse:
    return RedirectResponse(url="/service-areas", status_code=301)


@app.get("/service-areas", response_class=HTMLResponse)
def service_areas(request: Request):
    site = site_base(request)
    page_url = f"{site}/service-areas"
    description = (
        "Service areas for Solid Remodeling & Reconstruction LLC. "
        "Metro Atlanta and North and Central Georgia, organized by county and region. Call 470-684-7415."
    )
    schema = graph(
        business_node(site),
        breadcrumb_node(site, [("Home", f"{site}/"), ("Service Areas", page_url)]),
    )
    return render(
        request,
        "service_areas.html",
        ctx(
            request,
            page_title="Service Areas | Solid Remodeling & Reconstruction LLC",
            meta_description=description,
            schema_json=schema,
        ),
    )


@app.get("/api/detect-city")
def detect_city(request: Request, city: str | None = None):
    return JSONResponse(detected_city(request, city))


@app.get("/services/{service_slug}", response_class=HTMLResponse)
def service_pillar(request: Request, service_slug: str):
    service = SERVICES.get(service_slug)
    if service is None:
        raise HTTPException(status_code=404)
    site = site_base(request)
    page_url = f"{site}/services/{service['slug']}"
    description = service["meta_description"]
    schema = graph(
        business_node(site),
        service_node(site, service, None, page_url, description),
        faq_node(service["faqs"]),
        breadcrumb_node(
            site,
            [
                ("Home", f"{site}/"),
                ("Services", f"{site}/#trades"),
                (service["title"], page_url),
            ],
        ),
    )
    return render(
        request,
        "service_pillar.html",
        ctx(
            request,
            service=service,
            form_service=service["slug"],
            lock_service=True,
            page_title=f"{service['title']} | Serving Metro Atlanta & North/Central Georgia",
            meta_description=description,
            schema_json=schema,
        ),
    )


@app.get("/areas/{city_slug}", response_class=HTMLResponse)
def city_hub(request: Request, city_slug: str):
    city = LOCATIONS.get(city_slug)
    if city is None:
        raise HTTPException(status_code=404)
    site = site_base(request)
    page_url = f"{site}/areas/{city['slug']}"
    faqs = city_faqs(city)
    zips = ", ".join(city["zip_codes"])
    description = (
        f"Full-service remodeling contractor in {city['name']}, {city['county']}, GA. "
        f"Kitchens, baths, framing, exteriors, and reconstruction. ZIP {zips}. Call 470-684-7415."
    )
    schema = graph(
        business_node(site, city),
        faq_node(faqs),
        breadcrumb_node(
            site,
            [
                ("Home", f"{site}/"),
                ("Service Areas", f"{site}/#service-areas"),
                (f"{city['name']}, GA", page_url),
            ],
        ),
    )
    return render(
        request,
        "city_hub.html",
        ctx(
            request,
            city=city,
            faqs=faqs,
            nearby_cities=nearby_cities(city),
            form_city=city["slug"],
            lock_city=True,
            page_title=f"Remodeling Contractor in {city['name']}, GA | Solid Remodeling & Reconstruction LLC",
            meta_description=description,
            schema_json=schema,
        ),
    )


@app.post("/api/estimate-request")
async def estimate_request(
    request: Request,
    name: str = Form(""),
    phone: str = Form(""),
    email: str = Form(""),
    service: str = Form(""),
    city: str = Form(""),
    details: str = Form(""),
    company_website: str = Form(""),
):
    if company_website.strip():
        return respond_estimate(
            request,
            True,
            (
                "Thank you. Your free estimate request has been received. "
                "A project manager at Solid Remodeling & Reconstruction LLC will be in touch. "
                "If you need us sooner, call 470-684-7415."
            ),
            200,
        )
    if not allow_request(client_ip(request)):
        return respond_estimate(
            request,
            False,
            "We already have several requests from this network. Call 470-684-7415 and we will help you directly.",
            429,
        )

    clean_name = strip_markup(clean_text(name, 80))
    email_text = clean_text(email, 120).replace(" ", "")
    clean_email = strip_markup(email_text)
    clean_details = strip_markup(clean_text(details, 2000))
    digits = phone_digits(phone)
    problems: list[str] = []
    if not 2 <= len(clean_name) <= 80:
        problems.append("Enter your name.")
    if len(digits) != 10:
        problems.append("Enter a 10-digit phone number.")
    if clean_email != email_text or not EMAIL_RE.fullmatch(clean_email):
        problems.append("Enter a valid email address.")
    service_record = SERVICES.get(service)
    city_record = LOCATIONS.get(city)
    if service_record is None:
        problems.append("Choose a trade we publish.")
    if city_record is None:
        problems.append("Choose a city we serve.")
    if problems:
        return respond_estimate(request, False, " ".join(problems), 400)

    display_phone = format_phone(digits)
    lead = {
        "received_at": datetime.now(timezone.utc).isoformat(),
        "name": clean_name,
        "phone": display_phone,
        "email": clean_email,
        "service": service_record["slug"],
        "service_title": service_record["title"],
        "city": city_record["slug"],
        "city_name": city_record["name"],
        "county": city_record["county"],
        "details": clean_details,
        "ip": client_ip(request),
        "referer": request.headers.get("referer", "")[:300],
    }
    save_lead(lead)
    message = (
        f"Thank you, {clean_name}. Your free estimate request for {service_record['title']} "
        f"in {city_record['name']}, GA has been received. A project manager at "
        f"Solid Remodeling & Reconstruction LLC will call you at {display_phone} during business hours "
        f"({COMPANY['weekday_hours']} and {COMPANY['saturday_hours']}). "
        "If you need us sooner, call 470-684-7415."
    )
    return respond_estimate(request, True, message, 200)


@app.get("/reviews", response_class=HTMLResponse)
def reviews_page(request: Request):
    return render(request, "reviews.html", review_page_context(request))


@app.post("/api/reviews")
async def submit_review(
    request: Request,
    name: str = Form(""),
    city: str = Form(""),
    service: str = Form(""),
    rating: str = Form(""),
    comment: str = Form(""),
    company_website: str = Form(""),
):
    if company_website.strip():
        return respond_review(
            request,
            True,
            (
                "Thank you. Your review has been received and will be checked before it is published. "
                "If you need follow-up on the project, call 470-684-7415."
            ),
            200,
        )
    if not allow_request(client_ip(request), bucket="review"):
        return respond_review(
            request,
            False,
            "We already have several reviews from this network. Call 470-684-7415 and we will take it by phone.",
            429,
        )

    clean_name = strip_markup(clean_text(name, 80))
    clean_city = strip_markup(clean_text(city, 80))
    clean_comment = strip_markup(clean_text(comment, 2000))
    try:
        clean_rating = int(str(rating).strip())
    except ValueError:
        clean_rating = 0
    problems: list[str] = []
    if not 2 <= len(clean_name) <= 80:
        problems.append("Enter your name.")
    if not 2 <= len(clean_city) <= 80:
        problems.append("Enter the city.")
    service_record = SERVICES.get(service)
    if service_record is None:
        problems.append("Choose a trade we publish.")
    if clean_rating not in {1, 2, 3, 4, 5}:
        problems.append("Choose a rating from 1 to 5.")
    if len(clean_comment) < 10:
        problems.append("Enter your review.")
    if problems:
        return respond_review(request, False, " ".join(problems), 400)

    review = {
        "received_at": datetime.now(timezone.utc).isoformat(),
        "name": clean_name,
        "city": clean_city,
        "service": service_record["slug"],
        "service_title": service_record["title"],
        "rating": clean_rating,
        "comment": clean_comment,
        "status": "pending_verification",
        "ip": client_ip(request),
        "referer": request.headers.get("referer", "")[:300],
    }
    save_review(review)
    message = (
        f"Thank you, {clean_name}. Your review has been received and will be checked before it is published. "
        "If you need follow-up on the project, call 470-684-7415."
    )
    return respond_review(request, True, message, 200)


@app.get("/{service_slug}/{city_slug}", response_class=HTMLResponse)
def service_city(request: Request, service_slug: str, city_slug: str):
    service = SERVICES.get(service_slug)
    city = LOCATIONS.get(city_slug)
    if service is None or city is None:
        raise HTTPException(status_code=404)
    site = site_base(request)
    page_url = f"{site}/{service['slug']}/{city['slug']}"
    faqs = localize_trade_faqs(service, city)
    zips = ", ".join(city["zip_codes"])
    description = (
        f"{service['title']} in {city['name']}, GA, {city['county']}. "
        f"ZIP {zips}. Full-service remodeling by Solid Remodeling & Reconstruction LLC. Call 470-684-7415."
    )
    schema = graph(
        business_node(site, city),
        service_node(site, service, city, page_url, description),
        faq_node(faqs),
        breadcrumb_node(
            site,
            [
                ("Home", f"{site}/"),
                (service["title"], f"{site}/services/{service['slug']}"),
                (f"{city['name']}, GA", page_url),
            ],
        ),
    )
    return render(
        request,
        "service_city.html",
        ctx(
            request,
            service=service,
            city=city,
            faqs=faqs,
            nearby_cities=nearby_cities(city),
            form_service=service["slug"],
            form_city=city["slug"],
            lock_service=True,
            lock_city=True,
            page_title=f"{service['title']} in {city['name']}, GA | Solid Remodeling & Reconstruction LLC",
            meta_description=description,
            schema_json=schema,
        ),
    )


@app.exception_handler(StarletteHTTPException)
async def http_exception_handler(request: Request, exc: StarletteHTTPException):
    if exc.status_code == 404:
        return render(
            request,
            "404.html",
            ctx(
                request,
                page_title="Page Not Found | Solid Remodeling & Reconstruction LLC",
                meta_description=(
                    "That page is not on the Solid Remodeling & Reconstruction site. "
                    "Call 470-684-7415 or use the service and city directories."
                ),
                noindex=True,
                estimate_href="/#estimate",
            ),
            status_code=404,
        )
    return HTMLResponse(content=str(exc.detail), status_code=exc.status_code)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "app:app",
        host="0.0.0.0",
        port=int(os.getenv("PORT", "8000")),
        reload=True,
    )
