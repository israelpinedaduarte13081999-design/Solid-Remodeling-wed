"""Trade data for the ten programmatic remodeling lines.

Each record carries the slug, on-page copy, materials, process, warranty,
and four trade-specific FAQs used by the pillar pages and the city pages.
Solid Remodeling & Reconstruction LLC is a full-service remodeling and
reconstruction contractor. These pages are dedicated trades, not a punch list
of unrelated tasks.
"""

SERVICES = {
    "kitchen-remodeling": {
        "slug": "kitchen-remodeling",
        "image": "/static/images/kitchen-remodeling.jpg",
        "image_alt": "White shaker kitchen remodel with quartz counters and a walnut island.",
        "title": "Kitchen Remodeling Contractor",
        "short_name": "Kitchens",
        "icon": "kitchen",
        "nav_summary": "Full kitchen renovations, layout changes, cabinetry, countertops, flooring, and lighting.",
        "meta_description": (
            "Kitchen remodeling contractor for full renovations, layout changes, cabinetry, countertops, "
            "flooring, and lighting. Serving Metro Atlanta & North/Central Georgia (100+ Mile Radius). Call 470-684-7415."
        ),
        "hero_headline": "Full Kitchen Renovations, Layout Changes, Cabinetry, and Countertops",
        "hero_subheadline": (
            "A kitchen remodel is a construction project, not a cabinet swap with the walls left untouched. "
            "Solid Remodeling & Reconstruction LLC renovates the room: layout, structure, cabinetry, "
            "countertops, flooring, and lighting, sequenced so the house can still function while the work is open."
        ),
        "project_types": "Residential kitchen renovations and light commercial break rooms and service kitchens",
        "typical_duration": (
            "A kitchen that keeps the layout is often several weeks once cabinets and tops are on site. "
            "A layout change that moves plumbing, a bearing wall, or both is longer and is scheduled "
            "around inspections. Lead time on cabinets and stone sits in front of demolition."
        ),
        "permit_note": (
            "A cosmetic update inside the original layout is often non-permitted. Moved plumbing, a "
            "new circuit, a bearing wall, or a changed exterior opening is permit work. Plumbing and "
            "electrical subcontractors pull their own trade permits when the jurisdiction requires it."
        ),
        "overview": [
            (
                "Full kitchen renovations fail when the trades land in the wrong order: cabinets before "
                "the wall is flat, a countertop template before the boxes are set and scribed, flooring "
                "before the dishwasher and the range have a finished height. We run that sequence. "
                "Demolition saves what you are keeping. Framing, drywall, flooring, and paint are our "
                "crews. Plumbing and electrical are trade subcontractors on our schedule."
            ),
            (
                "Layout changes are structural decisions as often as they are design decisions. Opening "
                "a kitchen into a living room means reading joist direction, shoring the load, and setting "
                "an LVL or the member the engineer sizes. Moving a sink or a range moves the supply, the "
                "drain, and the vent. We do not demolish a wall to find out whether it was bearing."
            ),
            (
                "Cabinetry, countertops, flooring, and lighting are specified before the room comes apart "
                "when those products drive the rough openings. Stock, semi-custom, or custom boxes are "
                "the line you purchase. We set them, coordinate the stone or solid-surface template, "
                "and install the floor and the lighting layout the estimate named. The room is one scope."
            ),
        ],
        "subservices": [
            {
                "name": "Full Kitchen Renovations",
                "description": (
                    "Demolition, structural changes we can frame, drywall, paint, flooring, cabinet "
                    "setting, and countertop coordination with the fabricator named on the estimate. "
                    "The existing kitchen is protected at the paths you still need. Hidden rot, an "
                    "undersized header, or a subfloor that will not hold tile is priced before we build over it."
                ),
            },
            {
                "name": "Layout Changes",
                "description": (
                    "Walls opened or relocated, islands that need structure in the floor, and appliance "
                    "locations that move the mechanicals. Bearing walls are shored and beamed. Non-bearing "
                    "walls are confirmed as non-bearing before they come out. The plumber and the electrician "
                    "rough the new layout and pull their permits."
                ),
            },
            {
                "name": "Cabinetry and Countertops",
                "description": (
                    "Boxes are set level, scribed to walls that were never flat, and fastened into "
                    "blocking, not into hollow drywall. Fillers, panels, and crown are part of the "
                    "install when the line includes them. Countertops are templated after the cabinets "
                    "are set. We do not template from a drawing and hope the wall is where the drawing said."
                ),
            },
            {
                "name": "Flooring and Lighting",
                "description": (
                    "The floor is chosen for the water, the traffic, and the transitions into the rooms "
                    "that stay. Hardwood, LVP, and tile each need a different flatness and a different "
                    "height at the dishwasher and the exterior door. Lighting is laid out for tasks at "
                    "the counters and the island, with cans, pendants, and undercabinet light on the plan "
                    "before the ceiling is closed."
                ),
            },
        ],
        "materials": [
            {
                "name": "Cabinets",
                "spec": "Stock, semi-custom, or custom boxes in the line you purchase. We set the boxes, fillers, panels, and finished ends. Hardware is aligned after the doors are adjusted.",
            },
            {
                "name": "Countertops",
                "spec": "Quartz, granite, or solid surface fabricated by the shop named on the estimate, templated after the cabinets are set, with the edge, the sink cutout, and the overhang specified.",
            },
            {
                "name": "Flooring",
                "spec": "Solid hardwood, engineered hardwood, LVP/LVT, or ceramic tile, with the underlayment, the transitions, and the subfloor prep the product requires.",
            },
            {
                "name": "Lighting",
                "spec": "Recessed lights, pendants, and undercabinet lighting on a layout. The electrician pulls the circuit work. We coordinate box locations with the cabinet and ceiling plan.",
            },
            {
                "name": "Blocking and backers",
                "spec": "Solid blocking for uppers, hoods, and floating shelves before drywall. Cement board or the listed backer only where a backsplash needs it. Drywall is not a wet-area substrate.",
            },
        ],
        "process_steps": [
            {
                "title": "Measure the room and lock the products",
                "detail": (
                    "We measure, photograph, and list what stays. Cabinets, tops, appliances, and the "
                    "floor are selected before demolition when they drive openings and clearances. You "
                    "see the sequence: demo, structure, mechanical rough, inspections, close-in, finishes."
                ),
            },
            {
                "title": "Demolish and protect the rest of the house",
                "detail": (
                    "Dust walls go up if you are living in the house. Utilities are safe before demo. "
                    "We stop when we find a condition the scope did not price — a rotten subfloor, a "
                    "bearing wall, aluminum branch wiring — and we price it before proceeding."
                ),
            },
            {
                "title": "Frame, rough, and inspect",
                "detail": (
                    "Layout changes, beams, and blocking go in. The plumber and the electrician rough "
                    "their work and pull their permits. Inspections happen before insulation and drywall. "
                    "We do not close a wall the inspector has not seen."
                ),
            },
            {
                "title": "Close in, set cabinets, and template",
                "detail": (
                    "Drywall, primer, and the field paint that has to happen before cabinets are set. "
                    "Boxes are installed and scribed. The fabricator templates the tops. The floor goes "
                    "in on the schedule the product and the appliance heights require."
                ),
            },
            {
                "title": "Set the tops, the fixtures, and the punch list",
                "detail": (
                    "Countertops, sinks, and the finished electrical trim land after the template. "
                    "You walk doors, drawers, transitions, and caulk joints with us. Paint codes, "
                    "cabinet line, and the workmanship warranty stay with the house."
                ),
            },
        ],
        "warranty": (
            "Kitchen remodeling labor is covered by a written 2-year workmanship warranty from "
            "Solid Remodeling & Reconstruction LLC. Cabinets, countertops, fixtures, and flooring "
            "keep their manufacturer warranties. The labor warranty covers how those products were "
            "set: a box pulled off a wall with no blocking, a top templated before the cabinets were "
            "finished, a floor that fails at a transition we built. It does not cover a product you "
            "change later or damage from a different trade after we leave."
        ),
        "faqs": [
            {
                "question": "Do you remodel the whole kitchen, or only set cabinets?",
                "answer": (
                    "We remodel the kitchen. Demolition, framing, drywall, flooring, cabinet setting, "
                    "and countertop coordination are our scope. Plumbing and electrical are performed "
                    "by trade subcontractors we schedule, and they pull the trade permits the city or "
                    "the county requires. You are not hiring five companies and hoping they show up in order."
                ),
            },
            {
                "question": "Can you change the kitchen layout and remove a wall?",
                "answer": (
                    "Yes, when the structure allows it. We open enough of the ceiling to read the joists "
                    "before any stud comes out. Bearing walls are shored, permitted, and beamed with an "
                    "LVL or the member the engineer sizes. A wall that only holds cabinets can still hide "
                    "an older beam, so the attic or the floor below is checked first."
                ),
            },
            {
                "question": "Who templates the countertops and pulls the plumbing permit?",
                "answer": (
                    "The fabricator named on the estimate templates after the cabinets are set, level, "
                    "and scribed. The plumber pulls the plumbing permit and moves the supply, the drain, "
                    "and the vent when the sink or the dishwasher relocates. We coordinate both with the "
                    "cabinet plan so the cutout and the rough match the boxes."
                ),
            },
            {
                "question": "What flooring works in a Georgia kitchen?",
                "answer": (
                    "The floor has to survive spills, a dishwasher that leaks once in its life, and the "
                    "height of the exterior door and the rooms next door. Solid hardwood, LVP, and tile "
                    "are all in our scope. Tile needs a flat, stiff subfloor. Wood needs acclimation and "
                    "a moisture reading. We name the product and the prep on the estimate instead of "
                    "discovering the subfloor after the old floor is gone and calling it a surprise."
                ),
            },
        ],
    },
    "bathroom-remodeling": {
        "slug": "bathroom-remodeling",
        "image": "/static/images/bathroom-remodeling.jpg",
        "image_alt": "Frameless glass walk-in shower and double wood vanity bathroom remodel.",
        "title": "Bathroom Remodeling Contractor",
        "short_name": "Bathrooms",
        "icon": "bathroom",
        "nav_summary": "Full bathroom renovations, custom tiled showers, tubs, vanities, and waterproofing.",
        "meta_description": (
            "Bathroom remodeling contractor for full renovations, custom tiled showers, tubs, vanities, "
            "and waterproofing. Serving Metro Atlanta & North/Central Georgia (100+ Mile Radius). Call 470-684-7415."
        ),
        "hero_headline": "Full Bathroom Renovations, Tiled Showers, Tubs, and Vanities",
        "hero_subheadline": (
            "A bathroom remodel is waterproofing, structure, and finish in that order. Solid Remodeling "
            "& Reconstruction LLC renovates the room: custom tiled showers, tubs, vanities, and the "
            "floor and walls around them. Tile does not go on a wall that was never waterproofed."
        ),
        "project_types": "Residential bathroom renovations, including primary baths, hall baths, and accessible layouts",
        "typical_duration": (
            "A full bathroom is often two to four weeks once the tile, the vanity, and the fixtures "
            "are on site. A layout that moves the shower, the toilet, or a bearing wall is longer and "
            "is scheduled around plumbing inspections. Waterproofing is not skipped to save a day."
        ),
        "permit_note": (
            "A same-layout finish update is often non-permitted. Moved plumbing, a new fan circuit, "
            "a bearing wall, or a changed window is permit work. The plumber and the electrician pull "
            "their trade permits. An insurance payment does not waive an inspection when the scope is permit work."
        ),
        "overview": [
            (
                "Full bathroom renovations in this climate fail at the shower, not at the paint color. "
                "Humidity, a fan dumped into the attic, and tile set on bare drywall are how ceilings "
                "stain and subfloors swell. We waterproof the wet area, duct the fan outdoors, and then "
                "tile. Cement board is a substrate. It is not a membrane."
            ),
            (
                "Custom tiled showers are detailed at the pan, the corners, the niche, and the valve. "
                "A tub that stays is reset on a sound subfloor with the flange integrated into the "
                "waterproofing, not caulked against rotten board and called finished. Vanities are "
                "blocked before the wall is closed so the box is not hanging on drywall screws."
            ),
            (
                "The rest of the room is the same company. Flooring, drywall outside the wet area, "
                "paint, and the vanity top are sequenced with the plumber’s trim-out. We do not leave "
                "you to hire a separate tile setter after the rough is already closed the wrong way."
            ),
        ],
        "subservices": [
            {
                "name": "Full Bathroom Renovations",
                "description": (
                    "Demolition, backing, drywall outside the shower, waterproofing, tile, flooring, "
                    "paint, and the vanity set as one scope. Occupied houses get a dust plan and a "
                    "working bath identified before the room comes apart. Hidden rot under the old pan "
                    "is opened and priced before new tile goes down."
                ),
            },
            {
                "name": "Custom Tiled Showers",
                "description": (
                    "A preslope or a manufactured pan, a sheet membrane or a liquid-applied system, "
                    "and tile over a listed backer. Niches, benches, and curbs are waterproofed as "
                    "part of the same system, not as afterthoughts. The drain, the valve, and the "
                    "head height are set before the first tile course."
                ),
            },
            {
                "name": "Tubs and Vanities",
                "description": (
                    "Drop-in, alcove, and freestanding tubs set to the subfloor and the waterproofing "
                    "the unit requires. Vanities are leveled, scribed, and fastened to blocking. Tops "
                    "are coordinated with the sink and the faucet spread. We replace a rotten tub "
                    "surround substrate instead of tiling over it."
                ),
            },
            {
                "name": "Waterproofing",
                "description": (
                    "The wet walls and the pan are a system. Corners, fasteners, the valve, and the "
                    "niche are detailed. A flood test is part of the sequence when the membrane "
                    "manufacturer calls for one. Drywall stops outside the wet area. The fan is ducted "
                    "to the exterior so the new tile is not sitting under a wet attic."
                ),
            },
        ],
        "materials": [
            {
                "name": "Shower waterproofing",
                "spec": "A sheet membrane or a liquid-applied waterproofing system over cement board or a listed backer, with a preslope or a manufactured pan. Drywall is not a shower substrate.",
            },
            {
                "name": "Tile",
                "spec": "Ceramic or porcelain tile in the size and layout on the estimate, with the mortar, the grout, and the movement joints the tile and the substrate require.",
            },
            {
                "name": "Tubs",
                "spec": "Alcove, drop-in, or freestanding tubs in the model you purchase, set level, with the flange or the deck detail integrated into the waterproofing.",
            },
            {
                "name": "Vanities",
                "spec": "The vanity and top you purchase, set on blocking, with the sink and faucet spread confirmed before the top is cut. Plumbing trim-out is the plumber’s work on our schedule.",
            },
            {
                "name": "Ventilation",
                "spec": "A bath fan rated for the room and ducted to the exterior, not into the attic. Blocking for grabs and accessories goes in before the board is closed.",
            },
        ],
        "process_steps": [
            {
                "title": "Scope the wet area and the lead times",
                "detail": (
                    "We measure the room, the existing pan, and the path for the fan duct. Tile, the "
                    "tub or shower base, and the vanity are selected before demolition when they drive "
                    "the rough openings. You see what is an allowance for hidden rot."
                ),
            },
            {
                "title": "Demolish to a sound substrate",
                "detail": (
                    "The old surround comes off until the framing and the subfloor can be seen. Soft "
                    "wood is replaced. Dust control is up if the house is occupied. The water is off "
                    "before the valve is cut out."
                ),
            },
            {
                "title": "Rough plumbing, backing, and inspection",
                "detail": (
                    "The plumber moves what the new layout requires and pulls the permit. Blocking for "
                    "the vanity, the grabs, and the accessories goes in. The inspector sees the rough "
                    "before the walls close."
                ),
            },
            {
                "title": "Waterproof, then tile",
                "detail": (
                    "The membrane is detailed at the pan, the corners, the niche, and the valve. Tile "
                    "starts after that system is complete. The fan duct is connected to the exterior "
                    "before the ceiling is finished."
                ),
            },
            {
                "title": "Set the vanity and walk the room",
                "detail": (
                    "The vanity, top, toilet, and trim-out land after the wet area is finished. You "
                    "walk grout, caulk, door swing, and the floor transition with us. The membrane "
                    "product and the workmanship warranty are written down."
                ),
            },
        ],
        "warranty": (
            "Bathroom remodeling labor is covered by a written 2-year workmanship warranty. Tile, "
            "fixtures, vanities, and waterproofing products keep their manufacturer warranties. The "
            "labor warranty covers the way the wet area was built: a membrane skipped at a corner, "
            "a vanity hung on hollow drywall, a fan left blowing into the attic. It does not cover "
            "a fixture you replace later or a caulk joint cut out by someone else."
        ),
        "faqs": [
            {
                "question": "How do you waterproof a shower before the tile goes on?",
                "answer": (
                    "The shower gets a waterproofing membrane — a sheet system or a liquid membrane "
                    "over a proper backer — with a pan that slopes to the drain. Cement board is a "
                    "substrate. It is not waterproof. Corners, the niche, and the valve are detailed. "
                    "Tile goes on after that work, not instead of it."
                ),
            },
            {
                "question": "Can you remodel a bathroom without moving the plumbing?",
                "answer": (
                    "Yes. A full renovation can keep the shower, the toilet, and the vanity on their "
                    "existing drains and still replace the substrate, the waterproofing, the tile, and "
                    "the finishes. If the valve, the pan, or the subfloor is done, that portion is "
                    "rebuilt even when the fixture stays in the same place."
                ),
            },
            {
                "question": "Where does the bath fan have to vent?",
                "answer": (
                    "Outdoors. A fan dumped into the attic leaves Georgia humidity above the ceiling "
                    "you just paid to close. We duct to a wall cap or a roof cap, with the run the "
                    "fan manufacturer allows. The electrician pulls the circuit if the existing fan "
                    "circuit will not support the new unit."
                ),
            },
            {
                "question": "Do you replace the tub and the vanity as part of the same remodel?",
                "answer": (
                    "Yes. Tubs, tiled showers, and vanities are one bathroom scope. The tub is set to "
                    "a sound floor and tied into the waterproofing. The vanity is blocked and set level. "
                    "The plumber trims out the supply and the drain. You do not have a separate company "
                    "for the box and another company for the wet wall."
                ),
            },
        ],
    },

    "framing-contractor": {
        "slug": "framing-contractor",
        "image": "/static/images/framing-contractor.jpg",
        "image_alt": "Wood structural framing of a residential addition with an LVL beam.",
        "title": "Structural Framing Contractor",
        "short_name": "Framing",
        "icon": "framing",
        "nav_summary": "Structural wood framing, load-bearing wall removal, LVL beams, additions, and basement framing.",
        "meta_description": (
            "Structural framing contractor for wood framing, load-bearing wall removal, LVL beams, "
            "additions, and basement framing. Serving Metro Atlanta & North/Central Georgia (100+ Mile Radius). Call 470-684-7415."
        ),
        "hero_headline": "Structural Framing, Load-Bearing Wall Removal, and Addition Framing",
        "hero_subheadline": (
            "Solid Remodeling & Reconstruction LLC frames houses and light commercial spaces "
            "from a Smyrna and Marietta base. We open bearing walls only after the load path "
            "is known, set engineered beams where the span requires them, and tie additions "
            "and basement walls into the structure that is already standing."
        ),
        "project_types": "Residential and light commercial structural carpentry",
        "typical_duration": (
            "A single bearing-wall opening is often one to three working days after the beam "
            "is sized and the permit is in hand. A room addition or a full basement frame is "
            "measured in weeks and is scheduled around inspections."
        ),
        "permit_note": (
            "Wall removal, new beams, additions, and basement finish framing are permit items "
            "in the Georgia jurisdictions we work. We submit the drawings the reviewer "
            "asks for and schedule the inspections listed on the card."
        ),
        "overview": [
            (
                "Framing is the skeleton the rest of the remodel hangs on. When a kitchen opens "
                "into a living room, when a second story needs a new stair, or when an addition "
                "has to meet an older Georgia roof, the joist direction and the point loads decide "
                "the work. We open enough finish to see the framing, mark bearing walls, and write "
                "a scope that names the beam, the posts, the hardware, and the temporary shoring."
            ),
            (
                "Metro Atlanta houses run from 1940s bungalows to 2000s colonials. Many of the "
                "older ones have undersized headers, notched studs, and additions that were tied "
                "in with nails and hope. We sister what can stay, replace what cannot, and use "
                "pressure-treated lumber where wood meets concrete. Engineered lumber — LVL, PSL, "
                "or a glulam when the engineer specifies it — goes in where dimensional lumber "
                "will not carry the span at a reasonable depth."
            ),
            (
                "Light commercial framing on this crew means office and retail build-outs and "
                "small multi-family commons, not high-rise concrete. You get one company for the "
                "structural carpentry and a straight handoff to drywall, siding, roofing, and "
                "interior finish when those trades are on the same job."
            ),
        ],
        "subservices": [
            {
                "name": "Structural Framing",
                "description": (
                    "New walls, floor systems, roof framing, shear walls, and repair of cut or "
                    "failed members. Layout is squared and chalked, plates are fastened on the "
                    "schedule the connection requires, and joists are crowned the same direction. "
                    "We frame to the plans and to what the existing house is actually doing, "
                    "which is not always what a sketch assumed."
                ),
            },
            {
                "name": "Load-Bearing Wall Removal",
                "description": (
                    "The ceiling is opened enough to read joist direction and to find point loads "
                    "from above. Temporary shoring goes in before studs come out. A structural "
                    "engineer sizes the beam and the posts when the span or the load is "
                    "beyond a simple prescriptive header. The permit is pulled for the city or the "
                    "county that owns the parcel, and the inspection happens before the beam is covered."
                ),
            },
            {
                "name": "LVL Beams",
                "description": (
                    "Laminated veneer lumber is the usual beam when a wall comes out of a kitchen "
                    "or a great room. Plies are fastened into a built-up member at the width the "
                    "engineer calls for, seated in hangers or on posts with the hardware specified, "
                    "and packed so the finish ceiling can close over them. Where an LVL is too deep "
                    "for the floor system, we talk about a flush beam, a dropped soffit, or steel."
                ),
            },
            {
                "name": "Additions and Basement Framing",
                "description": (
                    "Room additions are framed so the new floor, walls, and roof tie into the "
                    "existing structure with a continuous load path, not a ledger nailed through "
                    "siding. Basement walls use pressure-treated bottom plates on a capillary break. "
                    "Untreated studs are not set tight against a concrete wall that is taking moisture. "
                    "Egress, stairs, and mechanical chases are framed in while the walls are open."
                ),
            },
        ],
        "materials": [
            {
                "name": "Dimensional lumber",
                "spec": "Kiln-dried #2 SPF or Southern Yellow Pine in the sizes the span and the plans require, from 2x4 plates and studs through 2x12 joists and rafters.",
            },
            {
                "name": "Engineered beams",
                "spec": "LVL built up in 1-3/4 inch plies, PSL where a heavier member is specified, and glulam when the engineer wants it exposed or deeper.",
            },
            {
                "name": "Sheathing",
                "spec": "OSB or CDX plywood rated for the span, with blocking and nail patterns that match the shear or diaphragm note on the plans.",
            },
            {
                "name": "Connectors and anchors",
                "spec": "Simpson Strong-Tie or equivalent hangers, post bases, straps, and anchor bolts. Pressure-treated lumber gets fasteners rated for the treatment chemicals.",
            },
            {
                "name": "Sill protection",
                "spec": "Pressure-treated sill plates, foam sill gasket or an equivalent capillary break, and flashing where new framing meets an existing exterior wall.",
            },
        ],
        "process_steps": [
            {
                "title": "Read the existing structure",
                "detail": (
                    "We walk the house, open enough ceiling or soffit to see joist direction, and "
                    "note bearing walls, previous alterations, and any sag. Attic and crawl space "
                    "access are part of this visit when the load path runs through them. Photos go "
                    "into the scope so the beam size is based on the house, not on a guess from the driveway."
                ),
            },
            {
                "title": "Size the member and pull the permit",
                "detail": (
                    "Prescriptive headers stay inside the code tables that apply. Everything else "
                    "is sized by a structural engineer. We prepare the permit package "
                    "for the city building department inside city limits or the county for an "
                    "unincorporated parcel, and we do not remove a bearing wall while the permit is still in review."
                ),
            },
            {
                "title": "Shore, then demolish",
                "detail": (
                    "Temporary walls or posts are set on a path that can carry the load, with "
                    "protection under them so the finished floor is not punched through. Dust "
                    "barriers go up if the house is occupied. Studs come out only after the shoring "
                    "is carrying the floor or roof above."
                ),
            },
            {
                "title": "Set the beam, posts, and hardware",
                "detail": (
                    "The beam is lifted, seated full-width on the posts or columns, and connected "
                    "with the hangers, bolts, or nails the specification names. New joists are "
                    "hung, cripples and king studs are placed, and the load path is continuous "
                    "from the member above to the foundation or beam below."
                ),
            },
            {
                "title": "Inspect, then close the finish path",
                "detail": (
                    "The inspector sees the framing and the hardware before drywall or soffit covers "
                    "them. We correct any note on the card, then hand the opening to drywall, paint, "
                    "flooring, and trim. On an addition, roofing, siding, and window flashing follow "
                    "the same inspection sequence."
                ),
            },
        ],
        "warranty": (
            "Structural framing labor is covered by a written 2-year workmanship warranty from "
            "Solid Remodeling & Reconstruction LLC. Engineered lumber and connector hardware keep "
            "the manufacturer warranties that apply to those products, and those warranties pass "
            "to the property owner. The workmanship warranty covers the labor we performed. It does "
            "not cover movement from an unrepaired foundation, later alterations by others, or "
            "moisture left against untreated lumber after we leave."
        ),
        "faqs": [
            {
                "question": "How do you tell if a wall is load-bearing before you remove it?",
                "answer": (
                    "Joist direction is the first clue, not the thickness of the drywall. If joists "
                    "or trusses break over the wall, if the wall stacks on a beam or a wall below, "
                    "or if a point load from a roof lands on it, we treat it as bearing until the "
                    "structure says otherwise. We open the ceiling and look. A wall that only holds "
                    "cabinets can still be hiding a beam from an older remodel, so the attic or the "
                    "floor below is checked before any stud is cut."
                ),
            },
            {
                "question": "When do you use an LVL beam instead of conventional lumber?",
                "answer": (
                    "Dimensional lumber is still right for short prescriptive headers. An LVL is the "
                    "usual choice when the span is long, when several plies have to fit in a wall "
                    "thickness, or when a flush beam has to live inside a joist depth. If the required "
                    "depth will not fit without a soffit the owner will not accept, the engineer looks "
                    "at a deeper member, a steel beam, or a post that breaks the span. We do not rip "
                    "an LVL to make it fit, and we do not drill it outside the zones the manufacturer allows."
                ),
            },
            {
                "question": "Can you frame an addition so it ties into an older Georgia roof?",
                "answer": (
                    "Yes. The new roof has to meet the existing rafters or trusses with a valley, "
                    "a step, or a full reroof of the connection, depending on pitch and age. We "
                    "replace soft decking at the tie-in, flash the intersection so wind-driven rain "
                    "has a path out, and match or deliberately contrast the shingles. Older roofs "
                    "with two or three layers are not a surface we tie a new valley into. Those layers "
                    "come off in the work area first."
                ),
            },
            {
                "question": "What is different about basement framing in this climate?",
                "answer": (
                    "Georgia basements and garden levels deal with humidity and bulk water more than "
                    "with deep frost. Bottom plates on concrete are pressure-treated and sit on a "
                    "sill gasket. Studs are held off wet concrete. We do not bury a finished wall "
                    "against a foundation that is already staining or efflorescing. If the basement "
                    "takes water, the water is addressed before insulation and drywall. Egress windows "
                    "and stairs are framed as part of the layout when the space is being finished for occupancy."
                ),
            },
        ],
    },
    "siding-installation": {
        "slug": "siding-installation",
        "image": "/static/images/siding-installation.jpg",
        "image_alt": "Slate-blue fiber cement lap siding on a two-story house.",
        "title": "Siding Installation Contractor",
        "short_name": "Siding",
        "icon": "siding",
        "nav_summary": "James Hardie fiber cement siding, vinyl siding, wood rot replacement, soffit, and fascia.",
        "meta_description": (
            "Siding installation contractor for James Hardie fiber cement, vinyl siding, wood rot "
            "replacement, soffit, and fascia. Serving Metro Atlanta & North/Central Georgia (100+ Mile Radius). Call 470-684-7415."
        ),
        "hero_headline": "James Hardie Fiber Cement, Vinyl Siding, Rot Repair, and Soffit and Fascia",
        "hero_subheadline": (
            "Georgia humidity, wind-driven rain, and decades of sun end siding at the corners, "
            "the kickout flashing, and the first courses above grade. We replace failed cladding, "
            "repair the wood behind it, and install fiber cement or vinyl on a wall that is dry "
            "and flashed."
        ),
        "project_types": "Residential re-siding, partial elevations, and light commercial cladding",
        "typical_duration": (
            "A single-story elevation is often a few days. A full two-story house with rot repair, "
            "window flashing, and new soffit is commonly one to two weeks, longer when sheathing "
            "has to be replaced on more than one wall."
        ),
        "permit_note": (
            "Like-for-like siding is not always exempt once sheathing, windows, or structural "
            "repairs are involved. We confirm the rule with the city or county before a wall is stripped."
        ),
        "overview": [
            (
                "Siding is a weather system, not a cosmetic skin. Housewrap, flashing tape, window "
                "pans, and kickout flashing do more for a wall than the color of the plank. On a "
                "re-side we expect to find rot at hose bibs, deck ledgers, chimney returns, and "
                "the band above a brick water table. The scope prices the repair we can see and "
                "names a unit price for sheathing and studs that only show up after the old siding is off."
            ),
            (
                "James Hardie fiber cement is the specification we recommend on most north Georgia "
                "houses that are being resided for the long term. Vinyl remains a sound choice when "
                "the budget, the HOA, or the existing details point that way, provided the wall "
                "behind it is solid. We do not install either product over soft sheathing or over "
                "wet insulation and call the job finished."
            ),
            (
                "Soffit and fascia are part of the same water path. A new wall with a failed fascia "
                "and an unvented, stained soffit will look unfinished and will keep feeding water "
                "into the roof edge. We price them with the siding unless the owner has a reason to separate the work."
            ),
        ],
        "subservices": [
            {
                "name": "James Hardie Fiber Cement Siding",
                "description": (
                    "HardiePlank lap, HardiePanel, and HardieTrim, including ColorPlus factory finish "
                    "when the color is chosen from that line. Courses are started level, joints land "
                    "on studs, and clearances above grade, roofs, and hard surfaces follow Hardie's "
                    "published gaps. Cut ends are sealed. Windows and doors are flashed before the "
                    "trim boards go on. We fasten to the wind schedule the product and the site require."
                ),
            },
            {
                "name": "Vinyl Siding",
                "description": (
                    "Panels, starter strip, J-channel, and corners are installed so the vinyl can "
                    "move with temperature. Panels are not face-nailed tight. Insulation boards go "
                    "on only when the wall is flat enough and the openings are extended correctly. "
                    "Vinyl is a finish. Rotted studs and soft sheathing are replaced before the first course is hung."
                ),
            },
            {
                "name": "Wood Rot Repair",
                "description": (
                    "We cut back to solid wood. Small, dry, localized damage may be a dutchman or "
                    "an epoxy repair. Soft sheathing, punky studs, and a rim that a screwdriver "
                    "passes through are replaced, not coated. Trim, sill pans, and flashing are "
                    "rebuilt so the same corner does not rot again. The cause — a missing kickout, "
                    "a deck ledger, a gutter overflow — is part of the repair."
                ),
            },
            {
                "name": "Soffit and Fascia",
                "description": (
                    "Vented soffit where the attic needs intake, solid soffit where a vent would "
                    "pull from a conditioned space, and fascia in fiber cement, primed wood, or "
                    "aluminum wrap over sound wood. We replace fascia that is split or hollow before "
                    "anyone wraps it. Gutters are reset so they discharge away from the new wall."
                ),
            },
        ],
        "materials": [
            {
                "name": "Fiber cement",
                "spec": "James Hardie lap siding, panels, and trim in the thickness and texture specified, with ColorPlus or a field-painted finish called out on the estimate.",
            },
            {
                "name": "Vinyl systems",
                "spec": "Interlocking vinyl panels with matching starter, J-channel, utility trim, and corners. Insulated vinyl only when the openings and the wall plane support it.",
            },
            {
                "name": "Weather barrier",
                "spec": "Drained housewrap, flashing tape, and pan flashing at windows and doors. Caulk is a joint seal, not the primary water barrier.",
            },
            {
                "name": "Rot repair stock",
                "spec": "Pressure-treated or primed solid stock for trim and sills that see water, CDX or structural sheathing to match the existing wall, and exterior-rated fasteners.",
            },
            {
                "name": "Soffit and fascia",
                "spec": "Vented and solid soffit panels, fiber-cement or aluminum fascia, and drip edge coordination with the roofing edge when both trades are on the job.",
            },
        ],
        "process_steps": [
            {
                "title": "Survey elevations and moisture",
                "detail": (
                    "Every elevation is photographed. We probe trim, the first courses, and the "
                    "areas under decks and kickouts. Interior stains and soft drywall tell us where "
                    "to open the wall first. The estimate separates known rot from an allowance for hidden rot."
                ),
            },
            {
                "title": "Strip, dry, and repair the wall",
                "detail": (
                    "Old siding comes off the elevations in the scope. Wet sheathing is replaced. "
                    "Studs and rim joists are sistered or swapped where they have lost section. "
                    "Housewrap and flashing go on a wall that is ready to be covered, not on a wall that is still soft."
                ),
            },
            {
                "title": "Flash openings and penetrations",
                "detail": (
                    "Windows and doors get sill pans and flashing tape integrated with the housewrap. "
                    "Hose bibs, lights, and vents are blocked and flashed. Kickout flashing goes in "
                    "where a roof dumps against a wall. These details are finished before trim covers them."
                ),
            },
            {
                "title": "Install the cladding",
                "detail": (
                    "Courses are laid out so the bottoms of windows and the tops of doors look "
                    "intentional. Fiber cement is gapped and fastened on the published schedule. "
                    "Vinyl is hung so it can expand. Corners, transitions to brick or stone, and "
                    "the last courses under the soffit are the details we check before the lift leaves."
                ),
            },
            {
                "title": "Soffit, fascia, gutters, and cleanup",
                "detail": (
                    "Soffit vents are continuous enough to feed the attic, fascia is straight, and "
                    "gutters are rehung with downspouts that discharge away from the foundation. "
                    "Nails, offcuts, and wrap are hauled off. You get a walkthrough of clearances and paint or ColorPlus touch-up."
                ),
            },
        ],
        "warranty": (
            "Siding labor is covered by a written 2-year workmanship warranty. James Hardie substrate "
            "and finish warranties, and the vinyl manufacturer's warranties, transfer to the property "
            "owner when the products are installed to the written instructions. Those manufacturer "
            "terms are theirs, not a substitute for the labor warranty. Damage from sprinklers left "
            "on the wall, later penetrations, or gutters that are not maintained is outside the labor warranty."
        ),
        "faqs": [
            {
                "question": "Why do you specify James Hardie on so many north Georgia houses?",
                "answer": (
                    "Fiber cement does not absorb water the way wood lap does, it holds paint or a "
                    "factory finish through Georgia sun, and it is stable enough for the long runs "
                    "on ranch and colonial elevations. It only performs if the clearances, flashing, "
                    "and fastening are right. We specify Hardie when the owner wants a multi-decade "
                    "cladding. We specify vinyl when the wall, the budget, or the community rules make vinyl the better fit."
                ),
            },
            {
                "question": "Can you replace only the rotten sections of wood siding?",
                "answer": (
                    "Yes, when the rest of the elevation is sound and the owner wants a repair rather "
                    "than a re-side. We weave in matching or intentionally contrasted boards, prime "
                    "all faces of new wood, and rebuild the flashing that caused the rot. A partial "
                    "repair on a wall that is soft from corner to corner is not a repair. In that case "
                    "the estimate is for the elevation, and we say so before any boards come off."
                ),
            },
            {
                "question": "What has to happen at windows and doors so new siding does not leak?",
                "answer": (
                    "The opening needs a sill pan, side flashing that laps over the pan, and head "
                    "flashing that laps over the side flashing. Housewrap has to be integrated, not "
                    "just cut around the window and caulked. If the existing windows are already "
                    "leaking into the rough opening, residing over them hides the leak. We will tell "
                    "you when a window should be reflashed or replaced as part of the same scope."
                ),
            },
            {
                "question": "Do you install soffit and fascia with the siding, or is that separate?",
                "answer": (
                    "We prefer one scope. The top course of siding, the fascia, and the roof drip edge "
                    "meet in the same few inches, and splitting the trades is how gaps get left. If "
                    "the roof is being replaced at the same time, we sequence fascia and drip edge "
                    "with the roofing crew. If the soffit is only stained and the attic intake is "
                    "adequate, we will leave it and say why."
                ),
            },
        ],
    },
    "roofing-contractor": {
        "slug": "roofing-contractor",
        "image": "/static/images/roofing-contractor.jpg",
        "image_alt": "Dark charcoal architectural shingle roof on a brick and siding home.",
        "title": "Roofing Contractor",
        "short_name": "Roofing",
        "icon": "roofing",
        "nav_summary": "Architectural shingle roof replacement, storm and hail damage repair, flashing, and roof decking.",
        "meta_description": (
            "Roofing contractor for architectural shingle replacement, storm and hail damage repair, "
            "flashing, and roof decking. Serving Metro Atlanta & North/Central Georgia (100+ Mile Radius). Call 470-684-7415."
        ),
        "hero_headline": "Architectural Shingle Roofs, Storm Repair, Flashing, and Decking",
        "hero_subheadline": (
            "North Georgia roofs fail at pipe boots, sidewall flashing, and lifted shingles long "
            "before the field of the roof looks worn out. We replace architectural shingle roofs, "
            "repair storm damage, and rebuild the deck and the metal that keep wind-driven rain out."
        ),
        "project_types": "Residential roof replacement and repair, and low-slope tie-ins on light commercial roofs we can warrant",
        "typical_duration": (
            "Most architectural replacements on a single house are one to three days if the deck "
            "is sound and the weather holds. Decking replacement, two-story access, and steep pitches "
            "add time. Storm tarping is scheduled the day you call when crews are not already on a roof."
        ),
        "permit_note": (
            "Cities and counties in this service area generally require a permit for a full roof "
            "replacement. We pull it and meet the inspector for the deck and the final."
        ),
        "overview": [
            (
                "An architectural asphalt shingle roof is a system: deck, underlayment, ice-and-water "
                "or self-adhered membrane at the details that see standing water, drip edge, shingles, "
                "ventilation, and flashing. Replacing the shingles and leaving a cracked pipe boot "
                "or a short sidewall step-flashing is how a new roof leaks in the first thunderstorm."
            ),
            (
                "Spring hail and summer wind are the usual insurance events in north and central Georgia. "
                "We document bruised mats, creased shingles, and damaged metal, and we repair or replace "
                "to the manufacturer’s fastening pattern. We do not install a second layer over a tired "
                "roof when the deck has not been seen. Two layers come off."
            ),
            (
                "Decking is part of the conversation before the job starts. Spongy OSB, delaminated "
                "plywood, and boards with pulled nails are replaced by the sheet, not covered. The "
                "estimate names a per-sheet price so a soft attic does not become a surprise argument "
                "on tear-off morning."
            ),
        ],
        "subservices": [
            {
                "name": "Architectural Shingle Roof Replacement",
                "description": (
                    "Full tear-off to the deck, replacement of damaged sheathing, new underlayment, "
                    "drip edge, starter, architectural shingles, hip and ridge, and a ventilation "
                    "path that matches the attic. Brands we install regularly include GAF, Owens Corning, "
                    "and CertainTeed architectural lines. The specific product is named on the estimate, "
                    "including the manufacturer’s wind and algae terms that apply to that shingle."
                ),
            },
            {
                "name": "Storm and Hail Damage Roof Repair",
                "description": (
                    "Tarping to stop active leaks, photo documentation of hail hits and wind creases, "
                    "and repair or replacement based on how widespread the damage is. A handful of "
                    "lifted tabs is a repair. A slope with broken mats across the field is a replacement. "
                    "We will say which one we are looking at. We do not bruise a roof to manufacture a claim, "
                    "and we do not argue the claim for you as a public adjuster."
                ),
            },
            {
                "name": "Flashing and Decking",
                "description": (
                    "Step flashing, counterflashing, apron flashing, chimney saddles, and pipe boots "
                    "are replaced with the roof, not reused when the metal is cracked or bedded in "
                    "old mastic. Sidewalls against brick get a reglet or a surface-mounted counterflashing "
                    "that is actually cut into a joint. Deck panels that fail a walk test or the "
                    "span rating are replaced before shingles go down."
                ),
            },
        ],
        "materials": [
            {
                "name": "Architectural shingles",
                "spec": "Dimensional asphalt shingles from a named GAF, Owens Corning, or CertainTeed line, fastened to the wind pattern on the wrapper and the local code.",
            },
            {
                "name": "Underlayment",
                "spec": "Synthetic underlayment in the field, with self-adhered membrane in valleys, at penetrations, along eaves, and at low-slope tie-ins.",
            },
            {
                "name": "Edge metal and flashing",
                "spec": "Drip edge, step flashing, counterflashing, valley metal where the detail calls for an open valley, and lead or synthetic pipe boots sized to the stack.",
            },
            {
                "name": "Decking",
                "spec": "OSB or CDX plywood matched to the rafter spacing. H-clips are used where the panel span rating requires them. Nail patterns follow the roof diaphragm note when one is specified.",
            },
            {
                "name": "Ventilation",
                "spec": "Ridge vent with baffled intake at the soffit, or a powered or static vent only when the attic geometry will not support a ridge. Intake and exhaust are balanced, not blocked by new insulation.",
            },
        ],
        "process_steps": [
            {
                "title": "Inspect the slopes, the attic, and the flashing",
                "detail": (
                    "We walk the roof when it is safe, photograph every penetration, and look in "
                    "the attic for daylight, stained decking, and wet insulation. The estimate states "
                    "replacement or repair, the shingle line, and the per-sheet deck price."
                ),
            },
            {
                "title": "Permit, protect, and tear off",
                "detail": (
                    "The permit is posted. Landscaping, AC condensers, and the driveway are protected. "
                    "Shingles and old underlayment come off to the deck. A dry-in is completed the "
                    "same day if weather threatens an open roof. Occupied houses are not left open overnight."
                ),
            },
            {
                "title": "Replace the deck and dry in",
                "detail": (
                    "Soft panels are cut out and replaced. Self-adhered membrane goes in the valleys, "
                    "at the eaves, and around penetrations. Synthetic underlayment covers the field. "
                    "Drip edge is set so water leaves the roof, not the fascia."
                ),
            },
            {
                "title": "Flash, then shingle",
                "detail": (
                    "Step flashing is woven with the shingle courses. Counterflashing is cut in. "
                    "Pipe boots are replaced. Chimney and wall details are rebuilt. Architectural "
                    "shingles are laid to the exposure on the wrapper, with starter at the eaves and rakes and a capped hip and ridge."
                ),
            },
            {
                "title": "Ventilate, clean up, and inspect",
                "detail": (
                    "Ridge vent is cut only where it vents attic air, not over a conditioned vault "
                    "that should stay closed. The site is magnet-swept. The city or county inspector "
                    "closes the permit. You get the product data and the workmanship warranty in writing."
                ),
            },
        ],
        "warranty": (
            "Roofing labor is covered by a written 2-year workmanship warranty against leaks caused "
            "by our installation. The shingle manufacturer’s limited warranty — often measured in "
            "decades on an architectural shingle, and sometimes longer on the algae or wind rider "
            "that was purchased — is the manufacturer’s document and transfers to the owner. We do "
            "not rewrite those terms. Workmanship coverage does not extend to attic condensation from "
            "blocked ventilation, later antenna holes, or gutters that back water up the eave."
        ),
        "faqs": [
            {
                "question": "Do you replace roof decking as part of a shingle replacement?",
                "answer": (
                    "We replace decking that is soft, delaminated, undersized for the span, or "
                    "too damaged to hold a nail. Sound deck stays. The estimate includes a per-sheet "
                    "price so tear-off day has a rule instead of a negotiation. We do not shingle "
                    "over a second layer when the deck has not been inspected, and we do not lay "
                    "shingles on panels that move underfoot."
                ),
            },
            {
                "question": "How should a homeowner handle a hail or wind claim before repairs start?",
                "answer": (
                    "Call 470-684-7415 if water is coming in. We tarp and photograph. You notify "
                    "your carrier and decide whether to file. We can meet the adjuster, show bruised "
                    "or creased shingles, and later build to an approved scope. If the scope misses "
                    "a flashed wall or a rotten deck, we document it and pause for you and the carrier. "
                    "We do not invent hail hits, and we are not your public adjuster."
                ),
            },
            {
                "question": "What flashing details fail most often on Georgia roofs?",
                "answer": (
                    "Pipe boots crack in the sun. Sidewall step flashing is cut short or face-nailed. "
                    "Chimney counterflashing is smeared with roof cement instead of cut into a mortar "
                    "joint. Kickouts are missing where a gutter ends against a wall. Wind-driven rain, "
                    "not ice dams, is the usual leak. Those details are rebuilt during a replacement, "
                    "not coated and left."
                ),
            },
            {
                "question": "How long does an architectural shingle replacement usually take?",
                "answer": (
                    "A straightforward house is often one to three days of tear-off and install once "
                    "materials are on site and the permit is issued. Steep pitches, multiple dormers, "
                    "a heavy deck replacement, or a week of thunderstorms change the calendar. We do "
                    "not start a tear-off we cannot dry in the same day. You get the target dates on the estimate."
                ),
            },
        ],
    },
    "flooring-installation": {
        "slug": "flooring-installation",
        "image": "/static/images/flooring-installation.jpg",
        "image_alt": "Wide-plank honey white oak hardwood floor with white baseboards.",
        "title": "Flooring Installation Contractor",
        "short_name": "Flooring",
        "icon": "flooring",
        "nav_summary": "Solid hardwood, dustless sanding and polyurethane, LVP/LVT, ceramic tile, baseboards, and crown molding.",
        "meta_description": (
            "Flooring installation contractor for solid hardwood, dustless sanding and polyurethane, "
            "LVP/LVT, ceramic tile, baseboards, and crown. Serving Metro Atlanta & North/Central Georgia (100+ Mile Radius). Call 470-684-7415."
        ),
        "hero_headline": "LVP, Hardwood, Dustless Refinishing, Tile, and Finish Carpentry",
        "hero_subheadline": (
            "Floors in Georgia houses move with humidity, settle at the joints of additions, and "
            "show every skip in the subfloor once the furniture is back. We install LVP and hardwood, "
            "refinish existing wood with dust control, set tile on a flat waterproofed substrate, "
            "and run base and crown that actually meet the walls."
        ),
        "project_types": "Residential flooring and finish carpentry, and light commercial LVP and tile",
        "typical_duration": (
            "A level of LVP is often a few days after the subfloor is flat. Hardwood installation "
            "plus a site finish needs acclimation and cure time. A whole-house refinish is several "
            "days of sanding and coats, and the house is out of use while the finish cures. Tile "
            "baths are scheduled with the waterproofer and the plumber."
        ),
        "permit_note": (
            "Finish flooring usually does not need a building permit. A shower rebuild, a structural "
            "subfloor repair, or a layout that moves a wall does, and that permit is pulled before the finish hides the work."
        ),
        "overview": [
            (
                "The product is the last decision, not the first. LVP telegraphs ridges. Hardwood "
                "cupped because it was fastened at the wrong moisture content will not sand flat "
                "forever. Tile cracks over a joint that was never uncoupled. We start with the "
                "subfloor: squeaks, high seams, deflection, and moisture. The estimate says what "
                "has to be flattened, sistered, or sealed before the floor you picked can be installed."
            ),
            (
                "Dustless refinishing means the sanders are shrouded and connected to HEPA extraction, "
                "and returns and doorways are sealed. It is not a promise of zero dust in a lived-in "
                "house. Waterborne polyurethane stays lighter and cures faster. Oil-modified polyurethane "
                "ambers and needs a longer wait. The finish system is named on the estimate so the "
                "sheen and the recoat window are not a surprise."
            ),
            (
                "Baseboards and crown are part of the flooring scope when we are asked to complete "
                "the room. We cope inside corners, scribe to wavy plaster, and leave paint-grade "
                "joints that a painter can finish. Stain-grade trim is a different specification, "
                "and we do not stain over paint-grade finger-joint and pretend it matches."
            ),
        ],
        "subservices": [
            {
                "name": "LVP and LVT",
                "description": (
                    "Luxury vinyl plank and tile, waterproof cores included, installed on a subfloor "
                    "flattened to the tolerance on the carton — commonly an eighth of an inch in six "
                    "feet. Expansion gaps are left at the perimeter and covered by base. We do not "
                    "pin LVP under tight jambs or caulk it to the tub in a way that traps the floor. "
                    "Wet slabs get a moisture test before glue-down products are spread."
                ),
            },
            {
                "name": "Hardwood Installation",
                "description": (
                    "Solid and engineered hardwood, nailed, stapled, or glued as the product requires. "
                    "Material is delivered and allowed to reach equilibrium with the house. Georgia "
                    "summers are humid and heated winters are dry, so moisture readings of the wood "
                    "and the subfloor are part of the job, not a slogan. Transitions, vents, and "
                    "stair nosings are included when they are on the estimate."
                ),
            },
            {
                "name": "Dustless Sanding and Polyurethane Refinishing",
                "description": (
                    "Floors are screened or sanded to bare, consistent wood, stained if specified, "
                    "and finished with the polyurethane system on the estimate. HEPA-connected sanders "
                    "control the dust. Waterborne or oil-modified finish is a choice we make with you "
                    "before the first cut. Floors with pet stains, water damage, or too little thickness "
                    "left are identified before we sand through the wear layer."
                ),
            },
            {
                "name": "Tile",
                "description": (
                    "Porcelain and ceramic on floors and walls, with cement board or an uncoupling "
                    "membrane where the assembly needs it. Shower walls and pans get a real waterproofing "
                    "membrane. Cement board alone is not waterproofing. Layout is centered so slivers "
                    "are not left at the focal wall. Schluter-style trims or mudded edges are specified, not improvised."
                ),
            },
            {
                "name": "Baseboards and Crown Molding",
                "description": (
                    "Paint-grade and stain-grade base, shoe, casing, and crown. Inside corners are "
                    "coped. Long runs are scarfed over studs. Crown is backed so it does not wave "
                    "down a hall. We pull the old base when a new floor height requires it, and we "
                    "label sensitive pieces the owner wants reused."
                ),
            },
        ],
        "materials": [
            {
                "name": "LVP and LVT",
                "spec": "Rigid-core waterproof plank or glue-down LVT in the wear layer and thickness named on the estimate, with underlayment only if the product calls for it.",
            },
            {
                "name": "Hardwood",
                "spec": "Site-finished solid, prefinished solid, or engineered hardwood. Fasteners and adhesive match the manufacturer. Moisture meter readings are recorded before install.",
            },
            {
                "name": "Finish systems",
                "spec": "Waterborne or oil-modified polyurethane in the sheen specified. Stain, when used, is tested on an offcut or in a closet so the color is approved before the field is coated.",
            },
            {
                "name": "Tile assembly",
                "spec": "Porcelain or ceramic tile, polymer-modified thinset, cement backer or uncoupling membrane, and a sheet or liquid waterproofing membrane at wet areas.",
            },
            {
                "name": "Trim",
                "spec": "Primed pine, MDF, or solid stain-grade stock in the profile you approve. Nails are set and filled on paint-grade work. Exterior-rated adhesives stay inside their listing.",
            },
        ],
        "process_steps": [
            {
                "title": "Measure moisture, flatness, and transitions",
                "detail": (
                    "We record subfloor flatness and moisture, check for deflection at joists, and "
                    "list the reducers needed at tile, carpet, and exterior doors. Furniture moving "
                    "and toilet resets are called out so they are not assumed."
                ),
            },
            {
                "title": "Prepare the substrate",
                "detail": (
                    "Squeaks are screwed. High seams are sanded or filled to the product tolerance. "
                    "Damaged plywood is replaced. A slab that fails a moisture test does not get a "
                    "glue-down floor until the condition is solved or the product is changed."
                ),
            },
            {
                "title": "Acclimate wood and stage materials",
                "detail": (
                    "Hardwood sits in the conditioned space until the readings match the house. LVP "
                    "is staged by lot so shade breaks do not land in the middle of a room. Tile is "
                    "dry-laid at the focal point before thinset is mixed."
                ),
            },
            {
                "title": "Install and finish",
                "detail": (
                    "Planks are laid with the expansion the product needs. Hardwood is fastened on "
                    "the nailing schedule. Refinish coats follow the recoat window. Tile is set, "
                    "waterproofed where water runs, and grouted after the thinset has cured. Wet areas are flood-tested when the assembly calls for it."
                ),
            },
            {
                "title": "Trim, punch, and cure",
                "detail": (
                    "Base and crown go on after the floor height is final. You walk the punch list "
                    "with us. Finished floors stay free of rugs and heavy furniture for the cure "
                    "time printed on the finish. We leave the maintenance sheet for the product you bought."
                ),
            },
        ],
        "warranty": (
            "Flooring and finish-carpentry labor is covered by a written 2-year workmanship warranty. "
            "Manufacturers warrant their wear layers, finishes, and tiles on their own terms, which "
            "pass to the owner. Seasonal gapping of solid hardwood in a Georgia heating season is "
            "movement, not a failed install, unless the gaps come from skipping acclimation or from "
            "a subfloor we should have flattened. Toilet resets are warranted against the flange and "
            "seal we set, not against a supply line we did not touch."
        ),
        "faqs": [
            {
                "question": "How flat does a subfloor need to be before LVP goes down?",
                "answer": (
                    "Follow the carton. A common rigid-core requirement is about 1/8 inch in 6 feet "
                    "or 3/16 inch in 10 feet. Ridges at plywood seams, old vinyl that has curled, "
                    "and self-leveler that was feathered to nothing will telegraph or unlock the "
                    "joints. We flatten to the number on the product you purchased. If the floor "
                    "cannot get there without a larger subfloor repair, the estimate says so before install day."
                ),
            },
            {
                "question": "Do you acclimate hardwood, and why does Georgia humidity matter?",
                "answer": (
                    "Yes. Solid hardwood is delivered into the house and given time to match the "
                    "moisture content of the space it will live in. A floor brought from a warehouse "
                    "and nailed down the same afternoon will cup when August humidity hits it, or "
                    "gap hard when the heat runs in January. We meter the wood and the subfloor. "
                    "Engineered floors are more stable and still follow the maker’s acclimation note."
                ),
            },
            {
                "question": "What does dustless sanding actually control?",
                "answer": (
                    "The machines are skirted and hooked to HEPA vacuums, and we seal returns and "
                    "doorways. That captures the great majority of sanding dust. It is not a laboratory "
                    "cleanroom, and a house with the HVAC running and people walking through will not "
                    "stay showroom-white during a refinish. We say that before we start. Edgers and "
                    "corners still need hand work, which is where the remaining dust comes from."
                ),
            },
            {
                "question": "Can you run tile, baseboards, and crown on the same project?",
                "answer": (
                    "Yes. That is the point of keeping finish carpentry with the flooring crew. Tile "
                    "height drives the base and the transitions. Crown and casing are set after the "
                    "walls are painted or, when the painter prefers, before the final coat, and we "
                    "sequence that with the paint schedule. One estimate names the floor, the wet-area "
                    "waterproofing, and the trim profiles so the room is finished by the same company."
                ),
            },
        ],
    },
    "painting-contractor": {
        "slug": "painting-contractor",
        "image": "/static/images/painting-contractor.jpg",
        "image_alt": "Freshly painted off-white living room with crown molding and doors.",
        "title": "Painting Contractor",
        "short_name": "Painting",
        "icon": "painting",
        "nav_summary": "Full interior and exterior residential and commercial painting, cabinet refinishing, and surface prep.",
        "meta_description": (
            "Painting contractor for full interior and exterior residential and commercial painting, "
            "cabinet refinishing, and surface prep. Serving Metro Atlanta & North/Central Georgia (100+ Mile Radius). Call 470-684-7415."
        ),
        "hero_headline": "Interior and Exterior Painting, Cabinet Refinishing, and Surface Prep",
        "hero_subheadline": (
            "Paint is the last visible surface of a remodel, and it fails when the prep was skipped. "
            "Solid Remodeling & Reconstruction LLC paints full interiors and exteriors, residential "
            "and light commercial, and refinishes cabinets on surfaces that were actually prepared."
        ),
        "project_types": "Full interior and exterior painting for houses and light commercial spaces, plus cabinet refinishing",
        "typical_duration": (
            "A full interior is sequenced room by room so an occupied house still has a place to live. "
            "Exterior paint depends on scraping, wood replacement, and dry weather. Cabinet refinishing "
            "is scheduled around cure times, not around a single afternoon."
        ),
        "permit_note": (
            "Painting itself usually does not need a building permit. Homes built before 1978 are "
            "planned around EPA lead-safe work practices when painted surfaces will be disturbed. "
            "Rot replacement that opens the wall can become permit work, and that scope is written separately."
        ),
        "overview": [
            (
                "Full interior painting covers walls, ceilings, trim, and doors in the sheen the room "
                "needs. New drywall is primed. Existing paint is cleaned, sanded where it must be, "
                "caulked at the trim, and coated at the spread rate the can calls for. A color that "
                "needs two real coats does not get four thin ones and a promise."
            ),
            (
                "Exterior paint in this climate is a prep job. Sun and humidity open caulk joints and "
                "lift paint on the south and west elevations first. We scrape what is loose, replace "
                "wood that has lost its section or hand that scope to the siding crew, prime bare wood, "
                "and then apply the finish. Paint over peeling paint is not a system we sell."
            ),
            (
                "Cabinet refinishing is a shop-level sequence inside the kitchen: doors and drawers "
                "labeled and removed, boxes cleaned and sanded, primer and enamel built in coats that "
                "cure, then hardware reset. It is a refinishing of the cabinet package, not a brush "
                "passed over a greasy door in place."
            ),
        ],
        "subservices": [
            {
                "name": "Interior Painting",
                "description": (
                    "Walls, ceilings, trim, and doors across the rooms on the scope. Sherwin-Williams "
                    "or Benjamin Moore products are the usual specification. Occupied houses are "
                    "sequenced. We cut in cleanly, sand enamel between coats, and walk the rooms in "
                    "daylight and with the cans on before the drop cloths leave."
                ),
            },
            {
                "name": "Exterior Painting",
                "description": (
                    "Siding and trim washed, scraped, and primed before finish coats. Joints that move "
                    "get a paintable sealant. Soft wood is replaced or handed to the siding scope before "
                    "anyone coats it. Work waits on a dry surface and a legal temperature for the product."
                ),
            },
            {
                "name": "Cabinet Refinishing",
                "description": (
                    "Doors and drawer fronts are removed, labeled, cleaned, sanded, primed, and "
                    "finished in a coating meant for cabinets. Boxes are done in place with the "
                    "hardware off. We do not roll wall paint onto a cabinet and call it refinished."
                ),
            },
            {
                "name": "Surface Prep",
                "description": (
                    "The prep is the job. Washing, scraping, sanding, caulking, stain blocking, and "
                    "priming are written on the estimate. Pre-1978 painted surfaces follow lead-safe "
                    "work practices. Water stains are sealed after the leak is fixed, not painted over while they are still wet."
                ),
            },
        ],
        "materials": [
            {
                "name": "Interior coatings",
                "spec": "Sherwin-Williams or Benjamin Moore primers and finish coats in the sheen specified. New drywall gets a drywall primer. Trim enamel is sanded between coats.",
            },
            {
                "name": "Exterior coatings",
                "spec": "Exterior acrylic primer and finish rated for the siding, with paintable sealant at moving joints. Bare wood is primed the same day it is exposed when the weather allows.",
            },
            {
                "name": "Cabinet finishes",
                "spec": "A bonding primer and a cabinet enamel or a comparable coating, sprayed or applied in the method the product allows, with cure time between coats.",
            },
            {
                "name": "Prep materials",
                "spec": "Stain-blocking primer on tannin and water marks, paintable caulk at trim, and lead-safe containment when pre-1978 paint will be disturbed.",
            },
            {
                "name": "Protection",
                "spec": "Floors, cabinets that are staying, and returns covered. Hardware is removed and labeled rather than cut in around.",
            },
        ],
        "process_steps": [
            {
                "title": "Walk the surfaces and name the prep",
                "detail": (
                    "We look at what is peeling, what is stained, and what is rotten. The estimate "
                    "names the sheen, the product line, and whether wood replacement is in this scope "
                    "or in the siding scope. Lead-safe planning is settled before scraping starts on a pre-1978 house."
                ),
            },
            {
                "title": "Protect the house and prepare the surface",
                "detail": (
                    "Coverings go down. Loose paint is scraped. Gloss is sanded. Caulk goes at trim "
                    "that has opened. Mildew on an exterior is washed before primer. Cabinet doors "
                    "come off and are labeled."
                ),
            },
            {
                "title": "Prime what the surface requires",
                "detail": (
                    "New drywall, bare wood, stains, and slick cabinet boxes each get the primer that "
                    "surface needs. We do not use one leftover can for all of them."
                ),
            },
            {
                "title": "Apply the finish coats",
                "detail": (
                    "Finish coats go on at the spread rate the can calls for, in weather the product "
                    "allows when the work is outside. Enamel is sanded between coats. Cabinet doors "
                    "cure before they go back on the boxes."
                ),
            },
            {
                "title": "Punch under the real light",
                "detail": (
                    "We walk interiors in daylight and with the lights on. Exteriors are walked in "
                    "sun. Missed cuts, flashing joints, and hardware that was reset crooked are "
                    "corrected. You get the product names and the sheen for the next touch-up."
                ),
            },
        ],
        "warranty": (
            "Painting labor is covered by a written 2-year workmanship warranty. Paint products carry "
            "the manufacturer’s warranty. The labor warranty covers peeling that comes from skipped "
            "prep and finishes that fail because a coat was left out. Normal fading of exterior color "
            "on a south or west wall is weathering. Cracks from structural movement or a new leak are not a paint failure."
        ),
        "faqs": [
            {
                "question": "Do you paint full interiors and exteriors, including light commercial space?",
                "answer": (
                    "Yes. The scope is full interior and exterior painting on houses and on light "
                    "commercial rooms — offices, retail, and small multi-family commons. We name the "
                    "rooms, the elevations, the product, and the sheen. A single switched outlet plate "
                    "is not the work this crew is built around."
                ),
            },
            {
                "question": "How do you refinish kitchen cabinets?",
                "answer": (
                    "Doors and drawers come off, get labeled, and are cleaned and sanded. Boxes are "
                    "cleaned in place. A bonding primer and a cabinet coating go on in coats that are "
                    "allowed to cure. Hardware goes back after the finish is ready. Wall paint rolled "
                    "over grease is not a cabinet refinish."
                ),
            },
            {
                "question": "What prep happens before exterior paint in this climate?",
                "answer": (
                    "We wash dirt and mildew, scrape and sand what is loose, replace boards that have "
                    "lost their section, and prime bare wood. Joints that move are caulked. Then the "
                    "finish coats go on. Homes built before 1978 are planned around lead-safe work "
                    "practices when paint will be disturbed. Paint is not a cover for rot."
                ),
            },
            {
                "question": "Which products do you specify?",
                "answer": (
                    "Sherwin-Williams or Benjamin Moore are the usual interior and exterior lines, in "
                    "the sheen the room or the elevation needs. Cabinets get a coating made for cabinets. "
                    "The product name is written on the estimate so the next coat, years from now, is not a guess."
                ),
            },
        ],
    },
    "drywall-contractor": {
        "slug": "drywall-contractor",
        "image": "/static/images/drywall-contractor.jpg",
        "image_alt": "Freshly hung, taped, and skim-coated drywall walls and ceiling.",
        "title": "Drywall Contractor",
        "short_name": "Drywall",
        "icon": "drywall",
        "nav_summary": "Drywall hanging, taping, Level 5 skim coating, and popcorn ceiling removal.",
        "meta_description": (
            "Drywall contractor for hanging, taping, Level 5 skim coating, and popcorn ceiling removal. "
            "Serving Metro Atlanta & North/Central Georgia (100+ Mile Radius). Call 470-684-7415."
        ),
        "hero_headline": "Drywall Hanging, Taping, Level 5 Skim Coating, and Popcorn Removal",
        "hero_subheadline": (
            "New drywall in a remodel is only as good as the finish level under the paint. Solid "
            "Remodeling & Reconstruction LLC hangs, tapes, and skim-coats to the level the light in "
            "the room requires, and removes popcorn ceilings that have been cleared for it."
        ),
        "project_types": "Residential and light commercial drywall hanging, finishing, and ceiling texture removal",
        "typical_duration": (
            "A single room hangs and finishes across several days because compound has to dry between "
            "coats. Level 5 and a popcorn removal add coats and sanding. We do not stack wet compound "
            "to hit a date."
        ),
        "permit_note": (
            "Patching a hole usually does not need a permit. A fire-rated assembly, a garage ceiling "
            "under habitable space, or drywall inside a permitted remodel does, and we hang the board "
            "that assembly calls for. Finish paint, when it is part of the larger remodel, is the painting scope."
        ),
        "overview": [
            (
                "Most remodel drywall is a Level 4 finish: taped joints, three coats, and a surface "
                "flat paint can hide. Level 5 is a skim coat over that field, and it is the right call "
                "under skylights, long window walls, and dark or eggshell paint that will flash every "
                "joint. We name the level on the estimate. We do not promise a Level 5 and leave a Level 4 under a can light."
            ),
            (
                "Hanging is layout, not just sheets on a wall. Joints stay off door corners. Screws "
                "are set just below the paper. Wet or moldy board is removed rather than laminated "
                "over. A garage ceiling under a bedroom gets the rated assembly, not a thinner shortcut."
            ),
            (
                "Popcorn and other sprayed textures on older ceilings can contain asbestos. If the "
                "ceiling was sprayed in the era when that was plausible — broadly, before the early "
                "1980s — we want a lab test before a scraper or a sander touches it. After a clear "
                "test, we wet-scrape or skim to a paint-ready surface. We do not sand an untested sprayed ceiling."
            ),
        ],
        "subservices": [
            {
                "name": "Drywall Hanging",
                "description": (
                    "Half-inch board on walls, 5/8-inch where the span, the fire rating, or the ceiling "
                    "requires it. Openings are cut so corner cracks have less to follow. Moisture-resistant "
                    "board is used only where the manufacturer allows it. It is not a shower wall."
                ),
            },
            {
                "name": "Taping and Finishing",
                "description": (
                    "Taping runs from the embedding coat through the finish coats. Corner bead is metal "
                    "or paper-faced, set straight, and checked with a light. Coats dry before the next "
                    "one goes on. The level on the estimate is the level you can see before primer."
                ),
            },
            {
                "name": "Level 5 Skim Coating",
                "description": (
                    "Level 5 adds a skim across the field so joints and screw spots do not flash when "
                    "light rakes the wall. It belongs in halls with skylights, on darker accent walls, "
                    "and anywhere the owner will notice a joint. It is the wrong spend in a closet. "
                    "We specify it room by room."
                ),
            },
            {
                "name": "Popcorn Ceiling Removal",
                "description": (
                    "Testing first when the age of the texture calls for it. Cleared ceilings are "
                    "protected at floors and walls, wetted, and scraped, or skimmed when scraping "
                    "would destroy a fragile substrate. Stains are sealed. We do not encapsulate an "
                    "active water stain and call the texture removed."
                ),
            },
        ],
        "materials": [
            {
                "name": "Gypsum board",
                "spec": "1/2-inch regular or lightweight board on standard walls, 5/8-inch Type X where a fire-rated or ceiling assembly requires it, and moisture-resistant board only where it belongs.",
            },
            {
                "name": "Compounds and tape",
                "spec": "Setting compound for the first coats and deep fills, all-purpose compound for the finish coats, and paper or fiberglass tape matched to the joint.",
            },
            {
                "name": "Bead and accessories",
                "spec": "Paper-faced or metal corner bead, tear-away bead at windows, and control joints where a long run needs a planned crack location.",
            },
            {
                "name": "Skim coat",
                "spec": "A full-field skim for Level 5, sanded under a raking light, left ready for the drywall primer the painting scope or the next trade will use.",
            },
            {
                "name": "Ceiling protection",
                "spec": "Floor and wall protection for texture removal, and a stain-blocking sealer on a cleared ceiling before it is called paint-ready.",
            },
        ],
        "process_steps": [
            {
                "title": "Confirm the level and protect the house",
                "detail": (
                    "Floors and finished rooms are covered. We confirm Level 4 or Level 5 and whether "
                    "a sprayed ceiling has been tested. Occupied rooms are sequenced."
                ),
            },
            {
                "title": "Hang and fasten",
                "detail": (
                    "Board is hung with joints backed and screws set correctly. Wet board comes out. "
                    "Rated ceilings are hung and fastened the way the listing is drawn."
                ),
            },
            {
                "title": "Tape, coat, and skim",
                "detail": (
                    "Coats dry between passes. Level 5 is skimmed across the field and sanded under "
                    "a raking light. Dust is cleaned before the surface is called ready for primer."
                ),
            },
            {
                "title": "Remove cleared ceiling texture",
                "detail": (
                    "A tested, cleared popcorn ceiling is wetted and scraped or skimmed. Stains are "
                    "sealed. An untested sprayed finish is left alone."
                ),
            },
            {
                "title": "Walk the finish before it is painted",
                "detail": (
                    "We walk the rooms with a light on the walls. Flashed joints, missed beads, and "
                    "nail pops are corrected while the surface is still ours. Finish paint is the "
                    "painting scope when both trades are on the remodel."
                ),
            },
        ],
        "warranty": (
            "Drywall labor is covered by a written 2-year workmanship warranty. A joint that flashes "
            "because a coat was skipped is a labor item. Cracks from structural movement, a new roof "
            "leak, or humidity in a room with no conditioning are not. The warranty covers the board, "
            "the tape, and the skim we installed."
        ),
        "faqs": [
            {
                "question": "What is a Level 5 finish, and when is it worth it?",
                "answer": (
                    "Level 4 is taped, coated, and smooth enough for most flat paint. Level 5 adds a "
                    "skim coat over the whole face of the board so joints and screw spots do not flash "
                    "under raking light. It is worth it in halls with skylights and on darker walls. "
                    "It is wasted money in a closet. We specify the level room by room."
                ),
            },
            {
                "question": "Will you remove a popcorn ceiling?",
                "answer": (
                    "Yes, after the ceiling is cleared. Sprayed texture installed before the early "
                    "1980s may contain asbestos, and some later ceilings do too. We do not scrape or "
                    "sand an untested sprayed finish. If the lab says it is clear, we protect the room, "
                    "remove or skim the texture, and leave a ceiling ready for primer."
                ),
            },
            {
                "question": "Which board do you use on ceilings and garage walls?",
                "answer": (
                    "Ceilings often need 5/8-inch board so they do not sag between joists, and a garage "
                    "ceiling under a bedroom needs the fire-rated assembly the code calls for. "
                    "Moisture-resistant board is for damp locations the manufacturer allows. It is not "
                    "a shower wall. Shower walls are a bathroom waterproofing scope."
                ),
            },
            {
                "question": "Do you hang drywall as its own trade on a larger remodel?",
                "answer": (
                    "Yes. Hanging, taping, Level 5 skim coating, and popcorn removal are this trade. "
                    "On a kitchen, a bathroom, or an insurance rebuild, the drywall is scheduled after "
                    "inspections and before primer and paint. Finish painting is its own scope so the "
                    "prep and the coats are not buried inside a board price."
                ),
            },
        ],
    },

    "decks-and-fences": {
        "slug": "decks-and-fences",
        "image": "/static/images/decks-and-fences.jpg",
        "image_alt": "Elevated wood deck with black balusters and a wood privacy fence.",
        "title": "Deck & Fence Builder",
        "short_name": "Decks & Fences",
        "icon": "deck",
        "nav_summary": "Custom wood and composite decks, structural deck framing, and privacy fences.",
        "meta_description": (
            "Deck and fence builder for custom wood and composite decks, structural deck framing, and "
            "privacy fences. Serving Metro Atlanta & North/Central Georgia (100+ Mile Radius). Call 470-684-7415."
        ),
        "hero_headline": "Custom Wood and Composite Decks, Deck Framing, and Privacy Fences",
        "hero_subheadline": (
            "A deck in this climate is a structural frame that happens to be a place to sit. "
            "We frame it, flash the ledger, and then lay wood or composite. Privacy fences are "
            "built so the posts and the gates are still square after the first wet summer."
        ),
        "project_types": "Residential decks and fences, and light commercial pedestrian decks we can permit",
        "typical_duration": (
            "A straightforward deck is often one to three weeks after the permit is issued, longer "
            "with composite railing systems or a difficult slope. A privacy fence on a clear lot is "
            "often a few days. HOA review, when it applies, sits in front of the construction date."
        ),
        "permit_note": (
            "Decks attached to a house are permit work in the jurisdictions we serve. Many fences "
            "over a set height, and fences on a corner lot or an easement, need a permit or an HOA "
            "letter. We size footings and ledger flashing to the local amendment."
        ),
        "overview": [
            (
                "Ledger failures and rotten rim joists are how decks come off houses. The ledger is "
                "flashed with a self-adhered membrane and a metal flashing that kicks water out over "
                "the siding, and it is lagged or bolted into the house rim, not nailed through the "
                "siding. Where the house framing will not take a ledger, the deck is freestanding. "
                "We do not attach a new deck to a rim that is already soft."
            ),
            (
                "Pressure-treated Southern Yellow Pine is the structural default. Cedar is a wearing "
                "surface and a fascia choice. Composite and PVC decking — Trex, TimberTech, and "
                "comparable lines — go on a frame that is stiffer than the minimum, because those "
                "boards show a bounce the owner will feel. Joist tape, post bases, and exterior structural "
                "screws are part of the frame, not upgrades we spring at the end."
            ),
            (
                "Privacy fences are laid out on the property evidence the owner provides. We do not "
                "guess a line from a hedge. Posts are set in concrete to the depth the soil and the "
                "local rule require. Gate posts are larger than line posts, and the hardware is "
                "adjustable so a gate can be squared after the wood moves."
            ),
        ],
        "subservices": [
            {
                "name": "Custom Wood and Composite Decks",
                "description": (
                    "Decks designed to the house: single level, multi-level on a slope, and stair "
                    "runs that land where people actually walk. Wood decking is gapped for drainage "
                    "and fastened with coated screws. Composite is gapped to the manufacturer’s "
                    "temperature chart and fastened with the hidden system or face screws that product allows. "
                    "Rails meet the height and opening rules on the permit."
                ),
            },
            {
                "name": "Structural Deck Framing",
                "description": (
                    "Footings, posts, beams, joists, blocking, and the ledger or a freestanding "
                    "connection. Beams sit on posts with the hardware specified, not on a toenail. "
                    "Joists are sized for the span and the decking type. Stairs and guards are framed "
                    "as structure, with stringers that still have section left after the cuts. We "
                    "replace a rotten ledger and the rim behind it before new joist hangers go on."
                ),
            },
            {
                "name": "Privacy Fences",
                "description": (
                    "Wood privacy fences, typically six feet unless the jurisdiction or the HOA says "
                    "otherwise, with cap-and-trim or a simpler board style. Posts are set in concrete, "
                    "rails are arranged to shed water, and pickets are fastened so the finish face "
                    "is the face you asked for. Gates get a brace, heavier posts, and hardware that "
                    "can be adjusted. We can also rebuild a failed run when the rest of the fence is sound."
                ),
            },
        ],
        "materials": [
            {
                "name": "Structural lumber",
                "spec": "Pressure-treated Southern Yellow Pine for posts, beams, joists, and ledgers, in the grade and size the span requires. Cuts are treated in the field.",
            },
            {
                "name": "Decking and rails",
                "spec": "Treated pine, cedar, or a named composite or PVC line such as Trex or TimberTech, with the railing system rated for the guard load.",
            },
            {
                "name": "Hardware",
                "spec": "Hot-dipped galvanized or stainless fasteners for treated lumber, post bases, joist hangers, and structural screws. Joist tape on the tops of joists under composite.",
            },
            {
                "name": "Ledger flashing",
                "spec": "Self-adhered membrane plus metal flashing integrated with the housewrap and the siding, with a kickout where a roof or a gutter meets the deck.",
            },
            {
                "name": "Fence package",
                "spec": "Treated posts, rails, and pickets, or cedar where specified. Concrete for post footings. Adjustable hinges and latches on gates.",
            },
        ],
        "process_steps": [
            {
                "title": "Measure, locate, and confirm the rules",
                "detail": (
                    "We measure the house wall, the grade, and the stair landing. You provide the "
                    "survey or the lot pins if a fence is near a line. We check setbacks, HOA rules, "
                    "and the permit path before materials are ordered."
                ),
            },
            {
                "title": "Permit and layout",
                "detail": (
                    "The drawings show footings, spans, ledger attachment, and guards. Once the permit "
                    "is issued, footings are laid out and dug to the size and depth on the plans. "
                    "A fence is string-lined so the run is straight before the first hole is praised."
                ),
            },
            {
                "title": "Frame and flash",
                "detail": (
                    "Posts are set, beams are crowned and connected, and joists are hung. The ledger "
                    "is opened, the rim is inspected, and flashing is integrated with the wall. A "
                    "soft rim is replaced before the deck depends on it. Framing is inspected before decking hides it."
                ),
            },
            {
                "title": "Deck, rail, or hang the fence",
                "detail": (
                    "Decking is gapped and fastened. Rails and stairs are completed to the guard "
                    "dimensions. Fence rails and pickets go on after the posts have set up. Gates "
                    "are built square and hung on the heavier posts."
                ),
            },
            {
                "title": "Final inspection and walkthrough",
                "detail": (
                    "The inspector closes the permit. We walk fasteners, stair rise and run, gate "
                    "swing, and the water path at the ledger. Offcuts and concrete bags leave with "
                    "the crew. You get the product care sheet for composite or the sealing note for wood."
                ),
            },
        ],
        "warranty": (
            "Deck and fence labor is covered by a written 2-year workmanship warranty. Composite "
            "boards and railing systems keep the manufacturer warranties, which are often longer "
            "and which pass to the owner. The labor warranty covers the frame, the flashing we "
            "installed, and the way the decking was fastened. It does not cover boards that cup "
            "because a sprinkler was aimed at the ledger, a gate that was hit by a vehicle, or "
            "wood left unsealed when the care sheet called for a sealer."
        ),
        "faqs": [
            {
                "question": "How do you attach a deck ledger to the house?",
                "answer": (
                    "The siding comes off behind the ledger. We inspect the rim and the band. The "
                    "ledger is bolted or lagged into solid framing on the schedule the plans show, "
                    "with washers and the listed fasteners, not nails through the cladding. Self-adhered "
                    "membrane and metal flashing go on so water exits in front of the siding. If the "
                    "rim is rotten, it is replaced first. If the house cannot take a ledger, we freestand the deck."
                ),
            },
            {
                "question": "When is a composite deck a better specification than pressure-treated pine?",
                "answer": (
                    "Composite costs more at install and less in sanding and sealing later. It is the "
                    "better specification when you do not want an annual finish, when the deck is in "
                    "heavy sun, or when a low-maintenance railing is part of the design. Treated pine "
                    "is the better specification when the budget is the constraint and someone will "
                    "actually clean and seal it. The frame underneath should be stiffer under composite "
                    "so the boards do not feel springy. We price both."
                ),
            },
            {
                "question": "Do decks and privacy fences in these cities need permits?",
                "answer": (
                    "Attached decks do. Footing size, ledger bolts, and guard height are inspection "
                    "items. Fence rules change with the city: height caps, corner-lot sight lines, "
                    "and which face of the fence points out are common. HOAs add a separate approval "
                    "that the city permit does not replace. We build to the stricter of the two when both apply, and we do not set posts until that is settled."
                ),
            },
            {
                "question": "How do you set fence posts so gates still close next summer?",
                "answer": (
                    "Line posts and gate posts are not the same post. Gates get a larger post, a "
                    "deeper or larger footing, and hardware that can be adjusted. Concrete encases "
                    "the post to the depth the soil and the local rule require, crowned at the top "
                    "so water does not pool on the wood. Rails are oriented to shed water. A gate "
                    "leaf is braced. That is what keeps a six-foot privacy gate from sagging after July."
                ),
            },
        ],
    },

    "insurance-reconstruction": {
        "slug": "insurance-reconstruction",
        "image": "/static/images/insurance-reconstruction.jpg",
        "image_alt": "Residential structural reconstruction with roof trusses and wood framing.",
        "title": "Insurance Reconstruction Contractor",
        "short_name": "Insurance Reconstruction",
        "icon": "insurance",
        "nav_summary": "Full structural reconstruction after water, fire, and storm damage.",
        "meta_description": (
            "Insurance reconstruction contractor for full structural rebuilds after water, fire, and "
            "storm damage. Serving Metro Atlanta & North/Central Georgia (100+ Mile Radius). Not a public adjuster. Call 470-684-7415."
        ),
        "hero_headline": "Water, Fire, and Storm Damage Structural Reconstruction",
        "hero_subheadline": (
            "After the water stops, the fire is out, or the storm has passed, the house still has "
            "to be rebuilt. Solid Remodeling & Reconstruction LLC does the structural reconstruction "
            "and the finish rebuild. We document what we find, build to an approved scope, and "
            "do not represent you as a public adjuster."
        ),
        "project_types": "Residential structural reconstruction after water, fire, and storm losses, and small light-commercial rebuilds",
        "typical_duration": (
            "Tarping and board-up are scheduled as soon as a crew is free, often the day you call "
            "if the damage is active. A single-room water rebuild may be a few weeks after dry-out. "
            "A fire that reached the framing is a permitted reconstruction measured in months. The "
            "calendar depends on the carrier’s approvals as much as on the crew."
        ),
        "permit_note": (
            "Reconstruction permits follow the same city and county rules as a remodel. An insurance "
            "payment does not waive inspection. We permit the structural and finish scope that is actually being rebuilt."
        ),
        "overview": [
            (
                "Insurance reconstruction is ordinary construction done in a house that was damaged "
                "and is now a claim file. The work is still framing, roofing, siding, drywall, "
                "flooring, and paint. The difference is the documentation, the order of drying and "
                "demolition, and the discipline to build what the approved scope covers while flagging "
                "what it missed. We photograph existing conditions before we cover them."
            ),
            (
                "We do not invent damage to grow a claim, and we do not minimize real damage to make "
                "a schedule easier. Wet insulation, a swollen subfloor, a charred stud that has lost "
                "section, and a valley that took the hail are written down. You and your carrier decide "
                "how a supplement is handled. We pause that portion rather than bury it."
            ),
            (
                "Mitigation is not the same trade as reconstruction. If the loss needs commercial "
                "drying equipment or a mold protocol, that work is done by the appropriate contractor "
                "before our finishes go back. We coordinate with that scope. We do not hang drywall "
                "on wet studs to hit a date on a claim."
            ),
        ],
        "subservices": [
            {
                "name": "Water Damage Reconstruction",
                "description": (
                    "After the leak is stopped and the mitigation dry-out is complete, we remove "
                    "what cannot be saved, treat the scope of demolition honestly, and rebuild "
                    "subfloors, walls, insulation, drywall, paint, and flooring. Moisture conditions "
                    "are confirmed before closed assemblies. A supply-line failure in a bath and a "
                    "slow roof leak over a hallway are different rebuilds, and the scope should say which one you have."
                ),
            },
            {
                "name": "Fire Damage Reconstruction",
                "description": (
                    "Charred framing is cleaned to sound wood, sistered, or replaced when the section "
                    "is gone. Soot on surfaces that will remain is handled with the cleaning scope "
                    "before new finishes touch them. We rebuild structural members, roofing, exterior "
                    "envelope, and interiors that the fire or the suppression water destroyed. Electrical "
                    "that was heat-damaged is the electrician’s repair, coordinated with the close-in."
                ),
            },
            {
                "name": "Storm Damage Reconstruction",
                "description": (
                    "Tarps, board-up, and then the permanent roof, siding, windows, and the interior "
                    "water path the storm opened. Hail and wind claims start with an honest count of "
                    "what is bruised or broken. We repair when the damage is local and replace when "
                    "the slope or the elevation is done. Interior ceilings and insulation come back after the outside is closed."
                ),
            },
            {
                "name": "Full Structural Rebuild",
                "description": (
                    "When the loss takes the load path — a fallen tree through the roof, a fire in "
                    "the attic, a collapsed floor — the rebuild is a framing project with a permit, "
                    "an engineer when the remaining structure needs one, and a finish sequence after "
                    "inspections. Contents are the owner’s and the mitigation company’s concern. "
                    "We rebuild the building."
                ),
            },
        ],
        "materials": [
            {
                "name": "Temporary protection",
                "spec": "Tarps fastened to sound framing, board-up of broken openings, and drying access so a later rebuild is not fighting ongoing water.",
            },
            {
                "name": "Structural replacements",
                "spec": "The same lumber, engineered beams, connectors, and decking we use on a remodel, sized to the remaining structure and the plans.",
            },
            {
                "name": "Envelope materials",
                "spec": "Architectural shingles, underlayment, flashing, housewrap, and siding matched to the surviving elevations or replaced as a whole elevation when a match is not honest.",
            },
            {
                "name": "Interior finishes",
                "spec": "Insulation, drywall, paint, and flooring in the level the house had, or in the upgraded level you choose to pay for outside the claim.",
            },
            {
                "name": "Documentation",
                "spec": "Photos before cover-up, a written list of quantities, and product data for what was installed. These go to you for your file and your carrier.",
            },
        ],
        "process_steps": [
            {
                "title": "Make the building safe and stop the water",
                "detail": (
                    "Call 470-684-7415 for tarping, board-up, and a first look at the structure. "
                    "We secure openings and collapsed areas enough to keep new weather out and to "
                    "keep people out of what is not safe. If the building department or the fire "
                    "department has red-tagged a portion, we follow that instruction."
                ),
            },
            {
                "title": "Document and compare to the scope",
                "detail": (
                    "We photograph and list what is wet, charred, or broken. If you have an approved "
                    "scope, we walk it in the house. Items the scope missed are written separately "
                    "so you can take them to your carrier. We do not fold them into the job silently, "
                    "and we do not fabricate quantities."
                ),
            },
            {
                "title": "Dry and abate before close-in",
                "detail": (
                    "Mitigation drying and any required environmental protocol are completed by the "
                    "contractors who do that work. We start reconstruction when the assemblies are "
                    "ready to be closed. Covering wet insulation is not a way to save a week."
                ),
            },
            {
                "title": "Permit and rebuild the structure and envelope",
                "detail": (
                    "Framing, roofing, and exterior repairs are permitted and inspected. The house "
                    "is dried in before interior finishes. Matching siding and shingles are attempted "
                    "honestly. When a match is not possible, we tell you before we mix old and new on the same face."
                ),
            },
            {
                "title": "Finish, punch, and hand you the file",
                "detail": (
                    "Drywall, paint, flooring, trim, and fixtures are installed to the scope. You "
                    "walk the punch list. You receive photos, product names, and the workmanship "
                    "warranty. Your claim file stays yours."
                ),
            },
        ],
        "warranty": (
            "Reconstruction labor is covered by the same written 2-year workmanship warranty as our "
            "other trades. Manufacturer warranties on roofing, siding, flooring, and paint pass to "
            "the owner. The labor warranty does not cover a later leak from a part of the roof that "
            "was outside the scope, smoke odor from contents we were not hired to clean, or damage "
            "left in place because the approved scope did not include it and you chose not to add it."
        ),
        "faqs": [
            {
                "question": "Do you work from an insurance scope of loss?",
                "answer": (
                    "Yes. Bring the approved estimate and we will walk it against the house. We can "
                    "build to that scope. Where the scope misses real damage — wet insulation, a "
                    "swollen subfloor, charred framing, a failed flashing — we document the item and "
                    "pause that part while you and your carrier address it. We do not invent damage, "
                    "we do not inflate quantities, and we do not act as your public adjuster or your attorney."
                ),
            },
            {
                "question": "What do you do on a water-damage rebuild before new drywall goes up?",
                "answer": (
                    "The source of the water is fixed. Mitigation drying is finished by the contractor "
                    "who owns that scope. Wet insulation and drywall that have lost their integrity "
                    "come out. The subfloor and plates are checked. We close the wall when the "
                    "assembly is ready, not when a calendar says the claim should be over. Painting "
                    "over a damp stain is not a repair we will put our name on."
                ),
            },
            {
                "question": "Can you rebuild after a fire when part of the framing is charred?",
                "answer": (
                    "Yes, when the remaining structure can be cleaned to sound wood or replaced. "
                    "Studs and joists that have lost section are sistered or swapped. An engineer is "
                    "brought in when the load path is unclear. Soot on surfaces that stay is cleaned "
                    "before new drywall and paint go against them. Electrical damage is repaired by "
                    "an electrician. We rebuild the structure and the finishes. Contents cleaning is a separate scope."
                ),
            },
            {
                "question": "Will you emergency-tarp a roof or board up a damaged opening?",
                "answer": (
                    "Yes. Call 470-684-7415. Tarping and board-up are the first step, not a substitute "
                    "for the permanent roof or door. We fasten tarps to sound framing, close broken "
                    "windows and doors so the house is secure, and then write the reconstruction scope. "
                    "If every crew is already on a roof after a widespread storm, we will tell you "
                    "the real timing instead of promising a truck that is not available."
                ),
            },
        ],
    },
}

SERVICE_LIST = list(SERVICES.values())
