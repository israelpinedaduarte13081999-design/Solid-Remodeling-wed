"""Metro Atlanta and North, Central, West, and East Georgia service areas.

Each record has a unique local introduction, real ZIP codes, and neighborhoods
used on the city hub and the programmatic trade pages.
"""

REGION_ORDER = [
    "Cobb County",
    "Cherokee & Forsyth",
    "Fulton County",
    "DeKalb County",
    "Gwinnett County",
    "West Metro",
    "South Metro",
    "Hall & Jackson",
    "Barrow, Walton & Newton",
    "North Georgia Mountains",
    "Northwest Georgia",
    "West Georgia",
    "Athens & Lake Country",
    "Central Georgia",
    "Augusta Area",
]

LOCATIONS = {
    "smyrna-ga": {
        "slug": "smyrna-ga",
        "name": "Smyrna",
        "state": "GA",
        "county": "Cobb County",
        "region": "Cobb County",
        "zip_codes": ["30080", "30082"],
        "neighborhoods": [
            "Vinings",
            "Market Village",
            "Jonquil",
            "Windy Hill",
            "Concord Covered Bridge",
        ],
        "local_intro": (
            "Smyrna is home base. The streets off Atlanta Road and Spring Road still have "
            "mid-century ranches and split-levels with original bearing walls, shallow roofs, "
            "and siding that has taken decades of Georgia humidity. Vinings and the blocks "
            "closer to the Chattahoochee mix those houses with townhomes and infill that need "
            "finish carpentry rather than a full structural rebuild. Market Village and the "
            "Concord Covered Bridge side of town add older cottages next to renovated ranches. "
            "Crews know which parcels sit inside the City of Smyrna and which edges fall to "
            "Cobb County, and they treat the permit path accordingly. ZIP codes 30080 and 30082 "
            "cover the jobs we schedule here every week."
        ),
    },
    "marietta-ga": {
        "slug": "marietta-ga",
        "name": "Marietta",
        "state": "GA",
        "county": "Cobb County",
        "region": "Cobb County",
        "zip_codes": ["30060", "30062", "30064", "30066", "30067", "30068"],
        "neighborhoods": [
            "Marietta Square",
            "East Cobb",
            "Whitlock Avenue",
            "Sope Creek",
            "Indian Hills",
        ],
        "local_intro": (
            "Marietta is the Cobb County seat and one of the widest housing ranges we work in. "
            "Bungalows off Whitlock Avenue and the streets around the Square need careful "
            "structural carpentry when kitchens open up or a bath is added under a low roof. "
            "East Cobb colonials from the 1980s and 1990s, out toward Sope Creek and Indian Hills, "
            "show up for Hardie siding, architectural roof replacements, and hardwood refinishing. "
            "West Cobb lots on a slope take deck framing more often than intown houses do. Inside "
            "the city limits the building department is the City of Marietta. Unincorporated "
            "streets in 30062, 30064, 30066, 30067, and 30068 are Cobb County. We ask which one "
            "the parcel is in before we promise an inspection date."
        ),
    },
    "kennesaw-ga": {
        "slug": "kennesaw-ga",
        "name": "Kennesaw",
        "state": "GA",
        "county": "Cobb County",
        "region": "Cobb County",
        "zip_codes": ["30144", "30152"],
        "neighborhoods": [
            "Downtown Kennesaw",
            "Swift-Cantrell",
            "Legacy Park",
            "Kennesaw Mountain",
            "Barrett",
        ],
        "local_intro": (
            "Kennesaw runs from the cottages and storefronts along Main Street up toward "
            "Kennesaw Mountain and out to the 1990s and 2000s subdivisions around Swift-Cantrell "
            "and Legacy Park. The older houses near downtown still have wood siding, small "
            "bathrooms, and ceiling joists that were never meant to carry a removed bearing wall. "
            "The newer streets are more often a roof, a deck, or an interior update than a full "
            "rebuild. Barrett adds a light commercial edge — offices and retail build-outs rather "
            "than high-rise work. ZIP codes 30144 and 30152 cover the city jobs. We confirm city "
            "versus Cobb County jurisdiction at the estimate, because the line is not the same as the mailing address."
        ),
    },
    "acworth-ga": {
        "slug": "acworth-ga",
        "name": "Acworth",
        "state": "GA",
        "county": "Cobb County",
        "region": "Cobb County",
        "zip_codes": ["30101", "30102"],
        "neighborhoods": [
            "Downtown Acworth",
            "Lake Acworth",
            "Historic Acworth",
            "Brookstone",
            "Nance Road",
        ],
        "local_intro": (
            "Acworth sits on Lake Acworth and Lake Allatoona, with a historic downtown of smaller "
            "houses and a ring of subdivisions that grew later along Nance Road and toward "
            "Brookstone. Lake-adjacent homes take humidity in the crawl space and the siding, and "
            "decks here are real structural frames, not a platform nailed to brick. Older cottages "
            "in the historic streets need rot repair at the corners before any new cladding goes "
            "on. Newer houses more often need a roof, LVP over a telegraphed subfloor, or a "
            "privacy fence on a sloped lot. Mail to 30101 and 30102. The City of Acworth reviews "
            "work inside the limits. We do not assume a Cobb County card covers a lake lot that was annexed."
        ),
    },
    "woodstock-ga": {
        "slug": "woodstock-ga",
        "name": "Woodstock",
        "state": "GA",
        "county": "Cherokee County",
        "region": "Cherokee & Forsyth",
        "zip_codes": ["30188", "30189"],
        "neighborhoods": [
            "Downtown Woodstock",
            "Towne Lake",
            "Historic Main Street",
            "Rope Mill",
            "Highway 92 corridor",
        ],
        "local_intro": (
            "Woodstock grew from a small downtown on Main Street into one of Cherokee County’s "
            "busiest remodel markets. Towne Lake and the subdivisions off Highway 92 are full of "
            "two-story houses from the 1990s and 2000s that are ready for kitchens, hardwood, and "
            "roofs. The older mill-era and ranch houses closer to downtown still hide bearing "
            "walls and wood siding that has opened at the joints. Large lots toward Rope Mill "
            "take additions and decks more often than the in-town streets do. Permits for 30188 "
            "and 30189 go through the City of Woodstock when the parcel is inside the limits, and "
            "through Cherokee County when it is not. We check that before a beam is ordered."
        ),
    },
    "canton-ga": {
        "slug": "canton-ga",
        "name": "Canton",
        "state": "GA",
        "county": "Cherokee County",
        "region": "Cherokee & Forsyth",
        "zip_codes": ["30114", "30115"],
        "neighborhoods": [
            "Downtown Canton",
            "Riverstone",
            "Hickory Flat",
            "Waleska Road",
            "Historic mill district",
        ],
        "local_intro": (
            "Canton is the Cherokee County seat. Downtown and the old mill streets have smaller "
            "houses with plaster, tired roofs, and additions that were tied in at a different "
            "pitch. Riverstone and the corridors out Waleska Road and toward Hickory Flat are "
            "newer, on larger lots, and more likely to need a deck, a fence, or an interior "
            "update than a full structural rescue. The mix is the work: one week a charred attic "
            "after a storm, the next a Level 5 finish in a ten-year-old kitchen. ZIP codes 30114 "
            "and 30115 cover the city. County parcels nearby are still Cherokee County, with a "
            "different inspection desk than the city building department."
        ),
    },
    "cumming-ga": {
        "slug": "cumming-ga",
        "name": "Cumming",
        "state": "GA",
        "county": "Forsyth County",
        "region": "Cherokee & Forsyth",
        "zip_codes": ["30028", "30040", "30041"],
        "neighborhoods": [
            "Downtown Cumming",
            "Sawnee Mountain",
            "Sharon Springs",
            "Coal Mountain",
            "Matt",
        ],
        "local_intro": (
            "Cumming and the rest of Forsyth County are large-lot country that filled in with "
            "custom houses. Around the square, some of the older homes still need real framing "
            "and siding repair. Out toward Sawnee Mountain, Sharon Springs, Matt, and Coal Mountain, "
            "the typical call is an addition, a composite deck, a roof, or a kitchen that has to "
            "open a bearing wall in a two-story. Basements and garden levels are more common here "
            "than in south Cobb, and the framing has to respect the moisture those walls take. "
            "We cover 30028, 30040, and 30041. Forsyth County reviews most of the unincorporated "
            "work. The City of Cumming reviews what sits inside its limits."
        ),
    },
    "roswell-ga": {
        "slug": "roswell-ga",
        "name": "Roswell",
        "state": "GA",
        "county": "Fulton County",
        "region": "Fulton County",
        "zip_codes": ["30075", "30076"],
        "neighborhoods": [
            "Historic Roswell",
            "Canton Street",
            "Crabapple",
            "Horseshoe Bend",
            "Martin's Landing",
        ],
        "local_intro": (
            "Roswell mixes a historic core along Canton Street with established subdivisions and "
            "the Crabapple end of north Fulton. Houses near the Historic District and Vickery Creek "
            "are older, often with plaster, original trim profiles we are asked to match, and "
            "roofs that have been patched at the valleys. Horseshoe Bend and Martin's Landing are "
            "later colonials and ranches where siding, hardwood refinishing, and kitchen remodeling "
            "are the usual scope. Lots back up to creeks and trees, so deck ledgers and fallen-limb "
            "roof damage both show up after storms. ZIP codes 30075 and 30076 are the core. The "
            "City of Roswell is the permit authority inside the limits."
        ),
    },
    "alpharetta-ga": {
        "slug": "alpharetta-ga",
        "name": "Alpharetta",
        "state": "GA",
        "county": "Fulton County",
        "region": "Fulton County",
        "zip_codes": ["30004", "30005", "30009", "30022"],
        "neighborhoods": [
            "Downtown Alpharetta",
            "Avalon",
            "Windward",
            "Haynes Bridge",
            "Crabapple",
        ],
        "local_intro": (
            "Alpharetta is executive housing and a downtown that has been rebuilding around Main "
            "Street and Avalon. Windward, Haynes Bridge, and the Crabapple side are full of "
            "1990s and 2000s houses with tall foyers, long roof runs, and kitchens that owners "
            "now want opened. Those bearing-wall removals need a real beam, not a header copied "
            "from a shorter span. ZIP code 30022 is shared with Johns Creek, so we go by the "
            "parcel, not the mailing city, when we name the building department. 30004, 30005, "
            "and 30009 cover the rest of the Alpharetta work we take. Light commercial around "
            "the downtown and Windward is offices and retail, not industrial."
        ),
    },
    "johns-creek-ga": {
        "slug": "johns-creek-ga",
        "name": "Johns Creek",
        "state": "GA",
        "county": "Fulton County",
        "region": "Fulton County",
        "zip_codes": ["30022", "30097"],
        "neighborhoods": [
            "Medlock Bridge",
            "Ocee",
            "Technology Park",
            "Abbotts Bridge",
            "Newtown",
        ],
        "local_intro": (
            "Johns Creek is master-planned housing, mostly from the 1990s forward, on streets off "
            "Medlock Bridge, State Bridge, and Abbotts Bridge. The houses are large, the foyers are "
            "tall, and the remodel is usually a kitchen, a primary bath, flooring, or a roof — not "
            "a rescue of 1950s framing. Ocee and Newtown still have some earlier houses that do "
            "need siding and rot repair. Technology Park is the light commercial side. Postal "
            "codes 30022 and 30097 overlap Alpharetta and Duluth, which confuses more than the "
            "crews do. We confirm the City of Johns Creek before we file a permit, because a "
            "Duluth or Alpharetta ZIP is not the same thing as city limits."
        ),
    },
    "sandy-springs-ga": {
        "slug": "sandy-springs-ga",
        "name": "Sandy Springs",
        "state": "GA",
        "county": "Fulton County",
        "region": "Fulton County",
        "zip_codes": ["30328", "30342", "30350"],
        "neighborhoods": [
            "City Springs",
            "Perimeter Center",
            "Riverside",
            "Hammond Hills",
            "North Springs",
        ],
        "local_intro": (
            "Sandy Springs stretches from the Chattahoochee and Riverside up to Perimeter Center "
            "and City Springs. The residential streets in 30328, 30342, and 30350 include 1960s "
            "and 1970s ranches that are being opened up, and later colonials that need roofs, "
            "Hardie, and baths. Riverside lots bring slope, trees, and decks that have to be "
            "flashed into older walls. Perimeter Center is where the light commercial interiors "
            "sit. The City of Sandy Springs has its own building department, and it is particular "
            "about exterior work and tree-adjacent construction. We price the access — steep "
            "driveways, limited dumpster space — into the estimate instead of treating every lot like a flat subdivision."
        ),
    },
    "atlanta-ga": {
        "slug": "atlanta-ga",
        "name": "Atlanta",
        "state": "GA",
        "county": "Fulton County",
        "region": "Fulton County",
        "zip_codes": ["30305", "30306", "30309", "30318", "30324", "30327"],
        "neighborhoods": [
            "Buckhead",
            "Virginia-Highland",
            "Morningside",
            "Ansley Park",
            "West Midtown",
            "Collier Hills",
        ],
        "local_intro": (
            "Our Atlanta work is the north and intown neighborhoods we can staff from Smyrna and "
            "Marietta: Buckhead, Collier Hills, Ansley Park, Midtown’s residential edges, "
            "Virginia-Highland, Morningside, and West Midtown. These are 30305, 30306, 30309, "
            "30318, 30324, and 30327. The houses are older. Plaster, balloon-frame details, "
            "brick veneer, and additions from three different decades show up in the same kitchen "
            "opening. Trim profiles are worth matching. Parking and dumpsters are part of the "
            "plan, not an afterthought. The City of Atlanta permit process is its own timeline, "
            "and we build the schedule around it. High-rise concrete is outside our scope. Houses, "
            "townhomes, and small commercial interiors are the work."
        ),
    },
    "dunwoody-ga": {
        "slug": "dunwoody-ga",
        "name": "Dunwoody",
        "state": "GA",
        "county": "DeKalb County",
        "region": "DeKalb County",
        "zip_codes": ["30338", "30346", "30360"],
        "neighborhoods": [
            "Dunwoody Village",
            "Georgetown",
            "Perimeter Center",
            "Winters Chapel",
            "Williamsburg",
        ],
        "local_intro": (
            "Dunwoody is established DeKalb housing with its own city government. Dunwoody Village, "
            "Georgetown, and Williamsburg are full of 1970s and 1980s colonials and split-levels. "
            "The remodel pattern is consistent: roofs at the end of an architectural-shingle life, "
            "original baths, kitchens with a wall that owners want gone, and hardwood that can be "
            "refinished if the boards are thick enough. Winters Chapel and the Perimeter side add "
            "townhomes and light commercial interiors. ZIP codes 30338, 30346, and 30360 cover "
            "the calls. The City of Dunwoody reviews permits inside the limits. We do not file "
            "them as unincorporated DeKalb out of habit."
        ),
    },
    "brookhaven-ga": {
        "slug": "brookhaven-ga",
        "name": "Brookhaven",
        "state": "GA",
        "county": "DeKalb County",
        "region": "DeKalb County",
        "zip_codes": ["30319", "30329"],
        "neighborhoods": [
            "Historic Brookhaven",
            "Brookhaven Village",
            "Ashford Park",
            "Lenox Park",
            "Drew Valley",
        ],
        "local_intro": (
            "Brookhaven’s residential streets reward a crew that has worked on older houses. "
            "Historic Brookhaven, Ashford Park, and Drew Valley have bungalows and ranches with "
            "plaster, small joists, and trim that should be matched rather than replaced with a "
            "generic colonial casing. Brookhaven Village and Dresden Drive are busier and tighter "
            "for dumpsters and material staging. Lenox Park is later construction. ZIP codes 30319 "
            "and 30329 cover this work. The City of Brookhaven is the building department. Additions "
            "and exterior changes here also sit next to neighbors close enough that protection and "
            "daily cleanup are part of the scope, not a courtesy."
        ),
    },
    "decatur-ga": {
        "slug": "decatur-ga",
        "name": "Decatur",
        "state": "GA",
        "county": "DeKalb County",
        "region": "DeKalb County",
        "zip_codes": ["30030", "30033"],
        "neighborhoods": [
            "Downtown Decatur",
            "Oakhurst",
            "Winnona Park",
            "MAK Historic District",
            "Chelsea Heights",
        ],
        "local_intro": (
            "Decatur, the city, is not unincorporated DeKalb and it is not Atlanta. Oakhurst, "
            "Winnona Park, Chelsea Heights, and the MAK district are early- and mid-century "
            "houses with plaster, original floors, and porches that have taken weather. Downtown "
            "streets add tighter lots. Owners here often want a kitchen opened and the original "
            "trim kept. That is a framing and finish-carpentry problem, and we treat it that way. "
            "Popcorn and other sprayed ceilings in these houses get a lab test before anyone "
            "scrapes. ZIP codes 30030 and 30033 are the center of the work. The City of Decatur "
            "building department handles the permits."
        ),
    },
    "stone-mountain-ga": {
        "slug": "stone-mountain-ga",
        "name": "Stone Mountain",
        "state": "GA",
        "county": "DeKalb County",
        "region": "DeKalb County",
        "zip_codes": ["30083", "30087", "30088"],
        "neighborhoods": [
            "Stone Mountain Village",
            "Main Street",
            "Indian Creek",
            "Redan",
            "Memorial Drive",
        ],
        "local_intro": (
            "Stone Mountain Village and the Main Street streets have older houses and small "
            "commercial fronts. Farther out, 30083, 30087, and 30088 open into ranch subdivisions "
            "from the 1960s through the 1980s — Memorial Drive, Indian Creek, and the Redan side. "
            "Those houses need roofs, vinyl or fiber cement after wood rot, and interior updates "
            "more often than custom additions. Storm calls are common because the tree cover is "
            "heavy and the roofs are at an age where hail shows. The City of Stone Mountain and "
            "DeKalb County are different counters. We look at the parcel. A village bungalow and "
            "a Redan ranch are not the same scope, and the estimate will not pretend they are."
        ),
    },
    "tucker-ga": {
        "slug": "tucker-ga",
        "name": "Tucker",
        "state": "GA",
        "county": "DeKalb County",
        "region": "DeKalb County",
        "zip_codes": ["30084"],
        "neighborhoods": [
            "Downtown Tucker",
            "Main Street",
            "Smoke Rise",
            "Henderson Mill",
            "Idlewood",
        ],
        "local_intro": (
            "Tucker became its own city, and the housing stock still reads as mid-century DeKalb. "
            "Main Street and the downtown blocks mix small commercial with cottages. Smoke Rise "
            "is wooded, sloped, and hard on decks, roofs, and driveways. Henderson Mill and "
            "Idlewood are ranch and split-level streets where a kitchen, a bath, and a roof are "
            "the repeating projects. ZIP code 30084 is the heart of it. Some nearby mailing "
            "addresses spill into 30087. We go by the city limit when we pull the permit, because "
            "Tucker’s department and unincorporated DeKalb do not review the same set of drawings."
        ),
    },
    "lawrenceville-ga": {
        "slug": "lawrenceville-ga",
        "name": "Lawrenceville",
        "state": "GA",
        "county": "Gwinnett County",
        "region": "Gwinnett County",
        "zip_codes": ["30043", "30044", "30045", "30046"],
        "neighborhoods": [
            "Courthouse Square",
            "Sugarloaf",
            "Club Drive",
            "Scenic Highway",
            "Lawrenceville-Suwanee Road",
        ],
        "local_intro": (
            "Lawrenceville is the Gwinnett County seat, with a historic square and a wide ring of "
            "subdivisions off Scenic Highway, Club Drive, and Lawrenceville-Suwanee Road. Houses "
            "near the square are older and tighter. The subdivision stock from the 1980s through "
            "the 2000s is where most of the roofs, siding, flooring, and kitchen remodels are. "
            "Sugarloaf-adjacent properties lean larger. ZIP codes 30043, 30044, 30045, and 30046 "
            "cover a lot of ground, and not all of it is inside the city. Gwinnett County reviews "
            "the unincorporated parcels. The City of Lawrenceville reviews its own. We ask before "
            "we schedule an inspection."
        ),
    },
    "suwanee-ga": {
        "slug": "suwanee-ga",
        "name": "Suwanee",
        "state": "GA",
        "county": "Gwinnett County",
        "region": "Gwinnett County",
        "zip_codes": ["30024"],
        "neighborhoods": [
            "Town Center",
            "Historic Suwanee",
            "Moore Road",
            "McGinnis Ferry",
            "Satellite Boulevard",
        ],
        "local_intro": (
            "Suwanee splits between a small historic crossroads and the newer housing around Town "
            "Center, Moore Road, and McGinnis Ferry. The newer houses are the bulk of the calls: "
            "kitchens, primary baths, LVP or hardwood, and roofs on twenty- to thirty-year-old "
            "shingles. Historic Suwanee still has smaller houses that need genuine rot repair and "
            "trim that is worth keeping. Satellite Boulevard is the light commercial side. ZIP "
            "code 30024 also shows up on some Johns Creek and unincorporated mail, so the estimate "
            "uses the jurisdiction, not the post office. The City of Suwanee handles permits inside the limits."
        ),
    },
    "duluth-ga": {
        "slug": "duluth-ga",
        "name": "Duluth",
        "state": "GA",
        "county": "Gwinnett County",
        "region": "Gwinnett County",
        "zip_codes": ["30096", "30097"],
        "neighborhoods": [
            "Downtown Duluth",
            "Parsons Alley",
            "Sugarloaf",
            "Pleasant Hill",
            "Rogers Bridge",
        ],
        "local_intro": (
            "Downtown Duluth and Parsons Alley are the walkable core. The houses we remodel are "
            "mostly off Pleasant Hill, Rogers Bridge, and the Sugarloaf side: two-story homes from "
            "the late 1980s through the 2000s with aging roofs, original baths, and floors that "
            "need to come up before new LVP goes down. A few older streets near downtown still "
            "have wood siding and additions. ZIP code 30097 is shared with Johns Creek and "
            "30096 with the Peachtree Corners edge. That overlap is why we confirm the City of "
            "Duluth on the parcel. Light commercial around the downtown is interiors, not industrial roofing."
        ),
    },
    "norcross-ga": {
        "slug": "norcross-ga",
        "name": "Norcross",
        "state": "GA",
        "county": "Gwinnett County",
        "region": "Gwinnett County",
        "zip_codes": ["30071", "30093"],
        "neighborhoods": [
            "Historic Downtown Norcross",
            "Thrasher Park",
            "Beaver Ruin",
            "Holcomb Bridge",
            "Peachtree Industrial",
        ],
        "local_intro": (
            "Historic downtown Norcross is a small grid of older houses and storefronts around "
            "Thrasher Park. Those buildings need careful siding, trim, and structural carpentry. "
            "The larger share of residential work is the ranch and split-level streets off "
            "Beaver Ruin, Holcomb Bridge, and the Peachtree Industrial corridor, in 30071 and "
            "30093. Many of those houses have original baths, layered roofs, and fences that "
            "have racked. Light commercial interiors sit along the industrial boulevard and are "
            "scoped as offices and retail, not warehouses. The City of Norcross and Gwinnett "
            "County divide the permits. We sort that at the site visit."
        ),
    },
    "peachtree-corners-ga": {
        "slug": "peachtree-corners-ga",
        "name": "Peachtree Corners",
        "state": "GA",
        "county": "Gwinnett County",
        "region": "Gwinnett County",
        "zip_codes": ["30092"],
        "neighborhoods": [
            "Technology Park",
            "The Forum",
            "Jones Bridge",
            "Peachtree Corners Circle",
            "Winters Chapel",
        ],
        "local_intro": (
            "Peachtree Corners incorporated out of unincorporated Gwinnett, and a lot of the "
            "housing is 1970s through 1990s subdivision stock off Jones Bridge, Winters Chapel, "
            "and Peachtree Corners Circle. Those houses are in the window for roofs, fiber-cement "
            "siding, kitchen remodeling, and bath waterproofing that was never really detailed "
            "the first time. Technology Park and the Forum are the commercial side — office and "
            "retail interiors. ZIP code 30092 is the center. The City of Peachtree Corners now "
            "reviews work that used to go straight to the county, and we file it there when the parcel is inside the city."
        ),
    },
    "douglasville-ga": {
        "slug": "douglasville-ga",
        "name": "Douglasville",
        "state": "GA",
        "county": "Douglas County",
        "region": "West Metro",
        "zip_codes": ["30134", "30135"],
        "neighborhoods": [
            "Downtown Douglasville",
            "Chapel Hill",
            "Bright Star",
            "Arbor Place",
            "Bankhead Highway",
        ],
        "local_intro": (
            "Douglasville is the seat of Douglas County, west of our Smyrna base by a short drive. "
            "Downtown and the Bankhead Highway streets include older houses with wood siding and "
            "roofs that have been repaired in pieces. Chapel Hill, Bright Star, and the subdivisions "
            "around Arbor Place are later construction, and the calls there are roofs, decks, "
            "fences, and interiors. Storm damage is a regular part of the west-metro schedule "
            "because of the tree cover. ZIP codes 30134 and 30135 cover the city work. The City "
            "of Douglasville and Douglas County are separate permit counters, and the estimate names the one that applies."
        ),
    },
    "villa-rica-ga": {
        "slug": "villa-rica-ga",
        "name": "Villa Rica",
        "state": "GA",
        "county": "Carroll County",
        "region": "West Metro",
        "zip_codes": ["30180"],
        "neighborhoods": [
            "Downtown Villa Rica",
            "Mirror Lake",
            "Fullerville",
            "Punkintown",
            "Highway 78",
        ],
        "local_intro": (
            "Villa Rica sits in Carroll County on the western edge of the metro, still inside the "
            "distance we will drive from Smyrna and Marietta. Downtown and Fullerville have older "
            "houses. Mirror Lake and the Highway 78 subdivisions are the growth. New neighborhoods "
            "sometimes need a punch of finish work, a fence, or a deck the builder left plain. "
            "Older houses need roofs, rot repair, and kitchens that were never opened. A sliver of "
            "the area touches Douglas County, so we confirm Carroll County and the City of Villa "
            "Rica before permitting. ZIP code 30180 is the mailing address we see most."
        ),
    },
    "dallas-ga": {
        "slug": "dallas-ga",
        "name": "Dallas",
        "state": "GA",
        "county": "Paulding County",
        "region": "West Metro",
        "zip_codes": ["30132", "30157"],
        "neighborhoods": [
            "Downtown Dallas",
            "Silver Comet",
            "Macland",
            "Mount Tabor",
            "Dallas Highway",
        ],
        "local_intro": (
            "Dallas is the Paulding County seat. The square and the older streets still have "
            "houses that need structural carpentry and siding repair. Most of the volume is newer: "
            "subdivisions off Dallas Highway and Macland, and lots along the Silver Comet corridor, "
            "in 30132 and 30157. Those houses are getting their first real roofs, their first "
            "serious decks, and kitchen updates as they leave the builder-grade years. Larger lots "
            "mean longer fences and footings that have to suit the soil, not a detail copied from "
            "a flat intown yard. The City of Dallas and Paulding County split jurisdiction. We "
            "check the parcel on the estimate."
        ),
    },
    "hiram-ga": {
        "slug": "hiram-ga",
        "name": "Hiram",
        "state": "GA",
        "county": "Paulding County",
        "region": "West Metro",
        "zip_codes": ["30141"],
        "neighborhoods": [
            "Downtown Hiram",
            "Silver Comet",
            "Bill Carruth Parkway",
            "Lost Mountain",
            "Mulberry Rock",
        ],
        "local_intro": (
            "Hiram is Paulding County growth along Bill Carruth Parkway, with downtown streets, "
            "Silver Comet access, and subdivisions pushing toward Lost Mountain and Mulberry Rock. "
            "The housing is mostly newer, so the work is roofs as the first shingles age, composite "
            "or wood decks, privacy fences, and interior remodeling of builder finishes. Older "
            "houses closer to the original crossroads still show wood rot and small framing. ZIP "
            "code 30141 covers the city. Paulding County reviews a share of the surrounding "
            "parcels. We are based far enough east that the drive is routine, and the estimate "
            "includes it instead of adding a travel charge at the end."
        ),
    },
    "powder-springs-ga": {
        "slug": "powder-springs-ga",
        "name": "Powder Springs",
        "state": "GA",
        "county": "Cobb County",
        "region": "Cobb County",
        "zip_codes": ["30127"],
        "neighborhoods": [
            "Downtown Powder Springs",
            "Lost Mountain",
            "Macland",
            "Brownsville Road",
            "Florence Road",
        ],
        "local_intro": (
            "Powder Springs is southwest Cobb, with a small downtown and subdivisions spread toward "
            "Lost Mountain, Macland, Brownsville Road, and Florence Road. The older center still "
            "has houses with original siding and roofs that drain toward additions. The later "
            "streets are deck, fence, flooring, and kitchen work. Lots are larger than in Smyrna, "
            "and several of them slope, which changes footing depth and stair runs. ZIP code 30127 "
            "is the local mail. The City of Powder Springs handles parcels inside the limits. Cobb "
            "County handles the unincorporated edges. Both are familiar counters for this crew."
        ),
    },
    "austell-ga": {
        "slug": "austell-ga",
        "name": "Austell",
        "state": "GA",
        "county": "Cobb County",
        "region": "Cobb County",
        "zip_codes": ["30106", "30168"],
        "neighborhoods": [
            "Downtown Austell",
            "Sweetwater",
            "Mulberry",
            "Clay Road",
            "East West Connector",
        ],
        "local_intro": (
            "Austell is older south Cobb housing along the East West Connector, Sweetwater, Clay "
            "Road, and Mulberry. Ranches and split-levels from the 1960s through the 1980s are the "
            "core. They need roofs, bath rebuilds, LVP over uneven subfloors, and siding or rot "
            "repair more often than they need a custom addition. Downtown Austell still has smaller "
            "houses and a light commercial street. ZIP codes 30106 and 30168 cover the area. The "
            "City of Austell is the permit authority inside the limits. These are practical scopes, "
            "and we write them that way: repair what failed, replace what is at the end of its life, "
            "and do not invent a remodel the house does not need."
        ),
    },
    "mableton-ga": {
        "slug": "mableton-ga",
        "name": "Mableton",
        "state": "GA",
        "county": "Cobb County",
        "region": "Cobb County",
        "zip_codes": ["30126"],
        "neighborhoods": [
            "Mableton Parkway",
            "Lions Club Park",
            "Nickajack",
            "Oakdale",
            "Floyd Road",
        ],
        "local_intro": (
            "Mableton is a city now, after years as a Cobb census area, and the housing along "
            "Mableton Parkway, Floyd Road, Nickajack, Oakdale, and Lions Club Park is still mostly "
            "mid-century ranches and 1970s subdivisions. Those houses are in a remodeling window: "
            "kitchens that were never opened, baths without a real waterproofing layer, roofs on "
            "a second or third life, and wood trim that has softened on the south side. ZIP code "
            "30126 is the one we see. Because cityhood is recent, we confirm whether the parcel "
            "is reviewed by the City of Mableton or still by Cobb County before we pull paper. "
            "The drive from Smyrna is short, which matters on multi-day interior jobs."
        ),
    },
    "fayetteville-ga": {
        "slug": "fayetteville-ga",
        "name": "Fayetteville",
        "state": "GA",
        "county": "Fayette County",
        "region": "South Metro",
        "zip_codes": ["30214", "30215"],
        "neighborhoods": [
            "Downtown Fayetteville",
            "Whitewater",
            "Kenwood",
            "Fayette Pavilion",
            "Banks Road",
        ],
        "local_intro": (
            "Fayetteville is the Fayette County seat, south of Atlanta and inside our service "
            "radius. The courthouse square and Kenwood have older houses. Whitewater, Banks Road, "
            "and the subdivisions around the Pavilion are established family housing from the "
            "1980s through the 2000s. The work is kitchens, baths, hardwood and tile, roofs, and "
            "the occasional addition. Owners here tend to stay, so the remodel is a long-term "
            "specification rather than a cosmetic flip. ZIP codes 30214 and 30215 cover the city. "
            "The City of Fayetteville and Fayette County are different reviewers, and we name the "
            "correct one on the permit."
        ),
    },
    "peachtree-city-ga": {
        "slug": "peachtree-city-ga",
        "name": "Peachtree City",
        "state": "GA",
        "county": "Fayette County",
        "region": "South Metro",
        "zip_codes": ["30269"],
        "neighborhoods": [
            "Aberdeen",
            "Braelinn",
            "Glenloch",
            "Kedron",
            "Wilksmoor",
        ],
        "local_intro": (
            "Peachtree City is planned villages — Aberdeen, Braelinn, Glenloch, Kedron, Wilksmoor — "
            "connected by cart paths and built mostly from the 1970s into the 2000s. The houses "
            "are ready for the second generation of roofs, kitchens, and baths. Many still have "
            "original master baths that need a waterproofed rebuild, and original hardwood that "
            "is a refinish rather than a tear-out if the boards have thickness left. Decks and "
            "privacy fences show up on the golf and lake edges. ZIP code 30269 covers the city. "
            "The City of Peachtree City reviews the permits. We protect paths and landscaping "
            "during tear-offs because the villages are maintained to a standard the estimate should respect."
        ),
    },
    "newnan-ga": {
        "slug": "newnan-ga",
        "name": "Newnan",
        "state": "GA",
        "county": "Coweta County",
        "region": "South Metro",
        "zip_codes": ["30263", "30265"],
        "neighborhoods": [
            "Downtown Newnan",
            "Greenville Street",
            "Summergrove",
            "Lower Fayetteville Road",
            "Sharpsburg",
        ],
        "local_intro": (
            "Newnan is the Coweta County seat. Downtown and Greenville Street include historic "
            "houses where trim profiles, plaster, and porch carpentry matter. Summergrove and the "
            "subdivisions off Lower Fayetteville Road are newer and are more often a roof, a "
            "kitchen, or a deck. The Sharpsburg side of the mailing area adds larger lots. We "
            "treat historic and subdivision work as different specifications and we do not put "
            "the same casing in both. ZIP codes 30263 and 30265 are the core. The City of Newnan "
            "and Coweta County split the review. The drive from Marietta is a real one, and it "
            "is already considered when we accept the job."
        ),
    },
    "stockbridge-ga": {
        "slug": "stockbridge-ga",
        "name": "Stockbridge",
        "state": "GA",
        "county": "Henry County",
        "region": "South Metro",
        "zip_codes": ["30281"],
        "neighborhoods": [
            "Downtown Stockbridge",
            "Eagles Landing",
            "Flippen",
            "Walt Stephens",
            "Highway 138",
        ],
        "local_intro": (
            "Stockbridge sits on the I-75 south corridor in Henry County. Eagles Landing, Flippen, "
            "Walt Stephens, and the Highway 138 subdivisions are the residential bulk: houses from "
            "the 1990s and 2000s that are due for roofs, baths, flooring, and paint. Downtown "
            "Stockbridge is smaller and older. Hail and wind calls come through here after spring "
            "storms, and we would rather tarp and document than talk an owner into a replacement "
            "the slopes do not need. ZIP code 30281 is the city mail. The City of Stockbridge "
            "handles permits inside the limits. Henry County handles the unincorporated edges."
        ),
    },
    "mcdonough-ga": {
        "slug": "mcdonough-ga",
        "name": "McDonough",
        "state": "GA",
        "county": "Henry County",
        "region": "South Metro",
        "zip_codes": ["30252", "30253"],
        "neighborhoods": [
            "Historic Square",
            "Heritage",
            "Lake Dow",
            "Highway 155",
            "Hampton",
        ],
        "local_intro": (
            "McDonough is the Henry County seat. The historic square has older commercial fronts "
            "and houses. Most residential calls are in the subdivisions off Highway 155, Heritage, "
            "and out toward Lake Dow: two-story houses that need roofs, siding repairs, decks, and "
            "kitchens. Lake lots bring more deck and exterior scope than an interior lot does. "
            "ZIP codes 30252 and 30253 cover the area, and some mail says Hampton on the southern "
            "edge. We confirm the City of McDonough versus Henry County before permitting. The "
            "job is inside the 100+ mile radius from Smyrna and Marietta, and we say so plainly "
            "if a particular lot is farther than we should drive for the remodel."
        ),
    },
    "conyers-ga": {
        "slug": "conyers-ga",
        "name": "Conyers",
        "state": "GA",
        "county": "Rockdale County",
        "region": "South Metro",
        "zip_codes": ["30012", "30013", "30094"],
        "neighborhoods": [
            "Olde Town Conyers",
            "Salem Road",
            "Honey Creek",
            "Milstead",
            "Old Salem",
        ],
        "local_intro": (
            "Conyers is the Rockdale County seat. Olde Town and Milstead have the older houses and "
            "the smaller lots, with wood trim, original roofs, and interiors that need more than "
            "paint. Salem Road, Old Salem, and Honey Creek are the subdivision ring, where roofs, "
            "baths, LVP, and fences are the standing work. ZIP codes 30012, 30013, and 30094 cover "
            "the city and the close-in county. The City of Conyers and Rockdale County do not share "
            "a single permit desk. We are east of our usual Cobb work here, still within range, "
            "and the estimate states the drive and the jurisdiction before you are asked to sign anything."
        ),
    },
}


from data.extra_cities import EXTRA_LOCATIONS

LOCATIONS.update(EXTRA_LOCATIONS)


def grouped_regions():
    buckets = {name: [] for name in REGION_ORDER}
    unknown = []
    for location in LOCATIONS.values():
        region = location["region"]
        if region not in buckets:
            unknown.append(location["slug"])
            continue
        buckets[region].append(location)
    if unknown:
        raise RuntimeError("Locations with an unknown region: " + ", ".join(unknown))
    return [{"name": name, "cities": buckets[name]} for name in REGION_ORDER if buckets[name]]


LOCATION_LIST = list(LOCATIONS.values())
REGIONS = grouped_regions()
