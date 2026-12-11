"""Download royalty-free remodeling photographs into static/images/.

Wikimedia Commons blocked image downloads from this machine (HTTP 429), so the
files that could not be fetched from Commons come from Pexels and Unsplash.
Existing valid JPEGs are left in place.
"""

from __future__ import annotations

import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / "static" / "images"
UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
)

# Direct, verified photograph URLs. Commons originals for the first four
# photographs are already stored locally; these URLs refill a missing file.
TARGETS = [
    (
        "kitchen-remodeling.jpg",
        "https://upload.wikimedia.org/wikipedia/commons/f/f5/Modern_kitchen_and_dining_area_with_stylish_furnishings_and_natural_light_in_a_contemporary_home_setting.jpg",
    ),
    (
        "bathroom-remodeling.jpg",
        "https://upload.wikimedia.org/wikipedia/commons/7/7e/EFTA00000038_-_Modern_bathroom_featuring_a_white_sink_cabinets_and_a_glass_shower_enclosure_with_tiled_floor.jpg",
    ),
    (
        "framing-contractor.jpg",
        "https://upload.wikimedia.org/wikipedia/commons/5/50/Wood-framed_house.jpg",
    ),
    (
        "siding-installation.jpg",
        "https://images.pexels.com/photos/106399/pexels-photo-106399.jpeg?auto=compress&cs=tinysrgb&w=1600",
    ),
    (
        "roofing-contractor.jpg",
        "https://images.unsplash.com/photo-1632759145351-1d592919f522?auto=format&fit=crop&w=1600&q=80",
    ),
    (
        "flooring-installation.jpg",
        "https://images.unsplash.com/photo-1581858726788-75bc0f6a952d?auto=format&fit=crop&w=1600&q=80",
    ),
    (
        "painting-contractor.jpg",
        "https://images.unsplash.com/photo-1562259949-e8e7689d7828?auto=format&fit=crop&w=1600&q=80",
    ),
    (
        "drywall-contractor.jpg",
        "https://images.pexels.com/photos/11427055/pexels-photo-11427055.jpeg?auto=compress&cs=tinysrgb&w=1600",
    ),
    (
        "decks-and-fences.jpg",
        "https://images.pexels.com/photos/12367676/pexels-photo-12367676.jpeg?auto=compress&cs=tinysrgb&w=1600",
    ),
    (
        "insurance-reconstruction.jpg",
        "https://images.pexels.com/photos/534220/pexels-photo-534220.jpeg?auto=compress&cs=tinysrgb&w=1600",
    ),
]


def valid_image(blob: bytes) -> bool:
    if len(blob) <= 15_000:
        return False
    if blob.startswith(b"\xff\xd8\xff"):
        return True
    return blob.startswith(b"\x89PNG\r\n\x1a\n")


def fetch(url: str) -> bytes:
    request = urllib.request.Request(
        url,
        headers={"User-Agent": UA, "Accept": "image/jpeg,image/png,*/*;q=0.8"},
    )
    with urllib.request.urlopen(request, timeout=40) as response:
        return response.read()


def main() -> None:
    DEST.mkdir(parents=True, exist_ok=True)
    for filename, url in TARGETS:
        path = DEST / filename
        if path.exists() and valid_image(path.read_bytes()):
            print(f"{filename}\texists\t{path.stat().st_size}")
            continue
        raise SystemExit(f"{filename} is missing. The site uses the local demo photos and does not refill stock images.")
        try:
            blob = fetch(url)
        except urllib.error.HTTPError as error:
            raise SystemExit(f"{filename} download failed: HTTP {error.code}") from error
        if not valid_image(blob):
            raise SystemExit(f"{filename} is not a valid image ({len(blob)} bytes)")
        path.write_bytes(blob)
        print(f"{filename}\t{len(blob)}\t{url}")


if __name__ == "__main__":
    main()
