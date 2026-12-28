# Content data for the Wichita foundation repair lead-gen site.
# All content is original and based on public 2026 data cited in leadgen-plan.md.
# Placeholders in templates: [BUSINESS_NAME], [PHONE], [DOMAIN], [CITY], [FORM_ENDPOINT].

COST_TABLES = {
    "general": [
        ("Foundation repair, typical job (6-8 piers installed)", "$4,400 - $19,000", "$9,100"),
        ("Steel push pier, installed (per pier)", "$975 - $2,900", "$1,450"),
        ("Helical pier, installed (per pier)", "$1,150 - $3,050", "$1,750"),
        ("Pressed concrete pier, installed (per pier)", "$340 - $1,150", "$570"),
        ("Crack injection, one crack", "$240 - $760", "$475"),
        ("Bowing basement wall, one wall stabilized", "$3,900 - $14,550", "$7,700"),
        ("Carbon fiber strap (per strap)", "$340 - $960", "$580"),
        ("Wall anchor or helical tieback (per anchor)", "$585 - $1,900", "$960"),
        ("Polyjacking, per 100 sq ft", "$790 - $2,400", "$1,450"),
        ("Mudjacking, per 100 sq ft", "$295 - $670", "$475"),
        ("Lift one sunken slab section", "$485 - $1,800", "$960"),
        ("Structural engineer inspection and report", "$290 - $1,400", "$615"),
        ("Full perimeter underpinning (15-20 piers)", "$11,050 - $47,600", "$22,050"),
    ],
    "wall": [
        ("Carbon fiber straps (4-8 straps, one wall)", "$3,500 - $7,500", "per wall"),
        ("Helical wall anchors (4-8 anchors, one wall)", "$6,500 - $14,000", "per wall"),
        ("Wall anchor or helical tieback (per anchor)", "$585 - $1,900", "$960"),
        ("Steel I-beam bracing (per beam)", "$400 - $800", "per beam"),
        ("Bowing basement wall, fully stabilized", "$3,900 - $14,550", "$7,700"),
        ("Interior drainage / sump system", "$3,400 - $9,800", "per project"),
        ("Exterior waterproofing and grading", "$3,200 - $11,500", "per project"),
    ],
    "pier": [
        ("Steel push pier, installed (per pier)", "$975 - $2,900", "$1,450"),
        ("Helical pier, installed (per pier)", "$1,150 - $3,050", "$1,750"),
        ("Pressed concrete pile, installed (per pier)", "$340 - $1,150", "$570"),
        ("Pier and beam crawl space pier replaced", "$290 - $1,150", "$570"),
        ("Typical settled perimeter (6-8 piers)", "$4,400 - $19,000", "$9,100"),
        ("Full perimeter underpinning (15-20 piers)", "$11,050 - $47,600", "$22,050"),
        ("Structural engineer report", "$290 - $1,400", "$615"),
    ],
    "crack": [
        ("Epoxy or polyurethane crack injection, one crack", "$240 - $760", "$475"),
        ("Multiple crack injections (2-5 cracks)", "$1,000 - $3,500", "per visit"),
        ("Minor slab crack repair", "$300 - $2,000", "per project"),
        ("Crack repair plus slab stabilization", "$3,000 - $10,000", "per project"),
        ("Structural engineer evaluation", "$290 - $1,400", "$615"),
    ],
    "waterproofing": [
        ("Basement leak repair", "$1,100 - $3,800", "$2,255"),
        ("Basement waterproofing (interior)", "$3,000 - $10,000", "per project"),
        ("Interior drainage and sump system", "$3,400 - $9,800", "per project"),
        ("Exterior waterproofing and grading", "$3,200 - $11,500", "per project"),
        ("New sump pump installed", "$1,000 - $2,300", "$1,500"),
        ("Crawl space encapsulation", "$3,500 - $12,000", "per project"),
        ("Drain tile installation", "$2,500 - $9,000", "per project"),
    ],
    "inspection": [
        ("Foundation inspection with floor elevations", "$0 - $705", "free to $385 typical"),
        ("Independent home inspection (foundation scope)", "$385 - $705", "per inspection"),
        ("Structural engineer's letter and report", "$290 - $1,400", "$615"),
        ("Pre-sale foundation evaluation", "$300 - $900", "per report"),
    ],
}

SERVICES = [
    {
        "slug": "foundation-repair-wichita",
        "h1": "Foundation Repair in Wichita, Kansas",
        "title": "Foundation Repair Wichita KS | Costs, Methods & Local Guide",
        "desc": "Wichita foundation repair guide: typical costs ($4,400-$19,000), how clay soil moves foundations, pier and wall repair methods, MABCD permits, and how to compare quotes.",
        "quick": "Foundation repair in Wichita typically costs $4,400 to $19,000 for a 6-8 pier job, with $9,100 the usual bill and a single crack injection around $240-$760. Most Wichita homes sit on expansive loess clay over Wellington Formation shale, so repairs usually target differential settlement, bowing basement walls, or water-related movement rather than a single cosmetic crack.",
        "intro": [
            "Wichita's median home was built in 1974, about 85% of homes have basements, and the ground under most of Sedgwick County is wind-blown clay and silt that swells when wet and shrinks in a Kansas summer drought. That cycle is why a house that looked fine in spring can show stair-step brick cracks, sticking doors and a sloping floor by September.",
            "This guide covers what local repairs cost, which method fits which symptom, how permits and licensing work through MABCD, and the questions to ask before signing a quote. If you want a local company to inspect your home, request a free inspection through the form on this page.",
        ],
        "sections": [
            ("What foundation repair actually fixes in Wichita", [
                "A foundation repair is not one product. It is a decision about what moved and why. Settlement is one corner or one wall dropping as clay dries or as soil compresses; heave is the opposite, where clay swells and pushes a slab or basement wall inward. Lateral pressure from wet clay is the usual cause of a bowing or leaning basement wall. Water is the common thread in all three.",
                "Wichita repair crews therefore start with floor elevations and a visual read of the wall, footing and drainage. Piers are used where a footing has settled and needs to be driven back to firm bearing. Wall anchors, carbon fiber straps or steel beams are used where a basement wall is bowing. Crack injection is used for stable leaks, not for moving walls. Grading, gutters and downspouts are used to stop the water that drives the cycle.",
            ]),
            ("Typical process and timeline", [
                "1. Inspection: a local contractor measures floor elevations with a laser level, checks cracks and wall deflection, and looks at downspouts, grading and plumbing leaks. Free inspections are common in Wichita; an independent structural engineer's report runs about $290-$1,400.",
                "2. Written quote: a good quote lists the number and type of piers, expected depth, wall anchor or strap count, drainage work, permit responsibility, and warranty terms separately.",
                "3. Work: a typical residential pier job takes 1-3 days on site. Wall anchor and carbon fiber jobs often take one day. Full underpinning or combined drainage work can run 3-7 days.",
                "4. Re-measure and close-out: ask for a post-repair elevation reading and a written warranty certificate.",
            ]),
        ],
        "signs": [
            "Stair-step cracks in brick or block veneer, wider at one end",
            "Diagonal cracks at door and window corners that keep reopening",
            "Doors or windows that stick only in late summer or after heavy rain",
            "A floor that slopes toward one corner or a basement wall that is bowing inward",
        ],
        "cost_key": "general",
        "faqs": [
            ("How much does foundation repair cost in Wichita?", "Most Wichita foundation repairs cost $4,400-$19,000 for a typical 6-8 pier job, with $9,100 the usual bill. A single crack injection runs $240-$760, and a bowing basement wall runs $3,900-$14,550 depending on the method and wall length."),
            ("Why do Wichita foundations move so much?", "The soil is mostly loess clay and silt over Wellington Formation shale. Clay shrinks in summer drought and swells when rain returns, and Wichita also gets about 103 freezing nights a year. That wet-dry and freeze-thaw cycle moves footings unevenly, especially where trees or downspouts dry or soak one side of the house."),
            ("Do I need a permit for foundation repair in Wichita?", "Permits and contractor licensing for Wichita and Sedgwick County come from MABCD, the Metropolitan Area Building and Construction Department. MABCD says changes to a house need a permit, and it licenses contractors in classes A-D with at least $300,000 in general liability insurance. Ask your contractor to confirm the permit in writing before work starts."),
            ("Should I get a structural engineer before repairing my foundation?", "Get an engineer's report when the movement is large, the house has multiple problem areas, you are buying or selling, or a contractor recommends a full pier system. An independent report typically costs $290-$1,400 and gives you a before-and-after benchmark that protects you at resale."),
        ],
        "related": ["basement-wall-repair-wichita", "foundation-crack-repair-wichita", "steel-pier-foundation-repair-wichita", "foundation-repair-cost-wichita", "foundation-inspection-wichita"],
    },
    {
        "slug": "basement-wall-repair-wichita",
        "h1": "Basement Wall Repair in Wichita, KS",
        "title": "Basement Wall Repair Wichita | Bowing Walls, Anchors & Carbon Fiber",
        "desc": "Bowing or cracking basement wall repair in Wichita: costs ($3,900-$14,550), wall anchors vs carbon fiber vs steel bracing, why clay pushes walls inward, and what to ask a contractor.",
        "quick": "Repairing one bowing basement wall in Wichita typically costs $3,900 to $14,550, with carbon fiber straps around $340-$960 per strap, wall anchors around $585-$1,900 per anchor, and a full wall job usually $7,700. Most Wichita homes have basements, and wet clay pressing against block walls is the most common cause of inward movement.",
        "intro": [
            "Wichita's older neighborhoods — College Hill, Riverside, Delano and the areas around downtown — are full of block and poured-concrete basements built before 1960. When the clay outside gets saturated, it pushes inward; when it dries, the wall can relax or crack. A horizontal crack a few courses up the wall, a wall that is visibly bellied, or stair-step cracks running to the corners are the classic signs.",
            "The right repair depends on how far the wall has moved. A wall with minimal movement may only need carbon fiber straps and better drainage. A wall that has moved an inch or more usually needs wall anchors or helical tiebacks, which pull the wall back toward the soil. Steel I-beam bracing is an option where there is no exterior access for anchors.",
        ],
        "sections": [
            ("Wall anchors vs carbon fiber vs steel bracing", [
                "Carbon fiber straps are strips bonded to the interior wall face. They are fast, leave the yard undisturbed, and suit walls with minor to moderate bowing that is no longer moving. They do not pull a wall back; they hold it where it is.",
                "Wall anchors use an exterior anchor plate in the yard connected by a rod through the wall to an interior plate. They can be tightened over time to recover some of the wall's position. Helical tiebacks work similarly but screw into the soil and suit tighter lots. Steel I-beams inside the basement are a structural brace for walls where anchors are impractical or the wall is badly compromised.",
                "Ask the contractor to measure wall deflection, not just look at it. A wall that has moved less than about 1 inch is usually a stabilization candidate; more than 2 inches, or any wall with horizontal displacement and bulging, needs an engineer's review.",
            ]),
            ("Fix the water or the repair will not last", [
                "A wall repair without water control is a temporary fix. In Wichita the usual culprits are downspouts discharging at the foundation, backfill settling and tipping the yard toward the wall, sprinkler zones soaking one side, and window wells that hold water. Fixing grading and extensions is cheap and can slow movement enough that a smaller structural repair is appropriate.",
                "Interior drainage and a sump pump address water that is already in the block or under the floor; exterior waterproofing addresses it from the soil side. Many Wichita wall jobs combine anchors or straps with interior drainage, which is why quotes vary so widely.",
            ]),
        ],
        "signs": [
            "Horizontal crack across the middle of a block or poured basement wall",
            "Wall visibly bowing or leaning inward, especially after wet spring weather",
            "Damp patches, white efflorescence or weeping tie-rod holes",
            "Stair-step cracks in block running toward the corners",
        ],
        "cost_key": "wall",
        "faqs": [
            ("How much does basement wall repair cost in Wichita?", "One bowing basement wall typically costs $3,900-$14,550 to stabilize in Wichita. Carbon fiber straps run $340-$960 per strap, wall anchors or helical tiebacks run $585-$1,900 per anchor, and a full wall with 4-8 anchors commonly lands around $7,700."),
            ("When is a basement wall an emergency?", "A wall that is moving fast, a wall with a horizontal crack wider than about a quarter inch, or any wall that is visibly bulging more than 2 inches should be inspected promptly. If a wall is leaning or a beam is cracking, keep people out of the basement until a contractor or engineer evaluates it."),
            ("Will carbon fiber straps pull my wall back into place?", "No. Carbon fiber straps stabilize the wall where it is. If the wall needs to be pulled back toward its original position, wall anchors or helical tiebacks are the usual choice. Ask your contractor to measure the deflection before and after and put the method and warranty in writing."),
            ("Does homeowners insurance cover basement wall repair in Wichita?", "Standard Kansas homeowners policies usually exclude earth movement, settlement and gradual water seepage, so most basement wall repairs are paid out of pocket. Sudden water damage from a burst pipe or a failed appliance may be covered. Read your policy and ask your agent before assuming coverage."),
        ],
        "related": ["wall-anchors-vs-carbon-fiber-straps", "basement-waterproofing-wichita", "basement-wall-repair-cost-wichita", "foundation-repair-wichita"],
    },
    {
        "slug": "foundation-crack-repair-wichita",
        "h1": "Foundation Crack Repair in Wichita, KS",
        "title": "Foundation Crack Repair Wichita | Injection Costs & When Cracks Matter",
        "desc": "Foundation crack repair in Wichita: costs ($240-$760 per crack), epoxy vs polyurethane injection, which cracks are structural, and when to call an engineer.",
        "quick": "A single foundation crack in Wichita usually costs $240 to $760 to inject with epoxy or polyurethane, with a typical price around $475. Narrow, stable vertical cracks are often cosmetic or moisture-only; diagonal cracks that keep widening, stair-step brick cracks, or horizontal basement-wall cracks point to movement and need a foundation inspection first.",
        "intro": [
            "Not every crack is a foundation problem. Poured concrete walls shrink as they cure, so thin vertical cracks of even width are common and usually harmless unless water is coming through. The cracks that matter in Wichita are the ones that change: diagonal cracks from door and window corners, stair-step cracks in brick veneer, horizontal cracks in a basement wall, and cracks that widen after a dry summer or a wet spring.",
            "The repair method follows the cause. If the crack is stable and leaking, polyurethane or epoxy injection seals it. If the wall or footing is still moving, injecting the crack without addressing the movement is wasted money — the crack will reopen next to the patch.",
        ],
        "sections": [
            ("Epoxy vs polyurethane injection", [
                "Epoxy is rigid and strong; it bonds the concrete back together and suits dry, stable cracks in poured walls. Polyurethane expands with moisture, is flexible, and suits cracks that leak or may move slightly. Most Wichita basement crack injections use one or the other and take a few hours.",
                "Before injecting, the contractor should determine whether the crack is active. A crack monitor or a pencil mark dated and photographed over a few weeks tells you whether it is still moving. If it is, the estimate should include piers, anchors or drainage, not just injection.",
            ]),
            ("Which cracks need more than injection", [
                "Diagonal cracks radiating from door or window corners, cracks with a vertical offset on one side, and cracks that come with a sloping floor usually mean differential settlement. Those are foundation movement problems that may need steel or helical piers. Horizontal cracks in a basement wall usually mean lateral soil pressure and call for wall anchors, straps or bracing.",
                "In Wichita's clay, the most common driver is water: a downspout dumping at the foundation, a yard that slopes toward the house, or a plumbing leak under the slab. A good repair plan fixes the water source and then addresses the structural movement.",
            ]),
        ],
        "signs": [
            "Crack wider than about 1/8 inch or one that has grown since you first noticed it",
            "Vertical offset — one side of the crack is higher than the other",
            "Water staining, efflorescence or dampness along the crack after rain",
            "Crack accompanied by a sticking door, sloping floor or stair-step brick crack",
        ],
        "cost_key": "crack",
        "faqs": [
            ("How much does foundation crack repair cost in Wichita?", "One crack injection typically costs $240-$760 in Wichita, with $475 a common price. Two to five cracks sealed in one visit usually run $1,000-$3,500. If the crack is caused by active settlement, pier or wall repair costs more."),
            ("Which foundation cracks are dangerous?", "Horizontal cracks in a basement wall, diagonal cracks that keep widening, and cracks with a vertical offset are the ones to take seriously. Thin, straight vertical cracks of even width are usually shrinkage cracks. When in doubt, get an inspection with floor elevations."),
            ("Can I just seal a foundation crack myself?", "You can seal a cosmetic, non-leaking crack with a store-bought sealer, but it will not fix movement or stop active water. If the crack is leaking, widening, or paired with a sloping floor or sticking doors, have a local contractor evaluate it first."),
            ("How long does crack injection take?", "Most single-crack injections take one to three hours and are usable the same day. Multiple cracks or combined crack and drainage work can take a full day."),
        ],
        "related": ["foundation-crack-repair-cost-wichita", "foundation-repair-wichita", "signs-of-foundation-problems-wichita", "steel-pier-foundation-repair-wichita"],
    },
    {
        "slug": "steel-pier-foundation-repair-wichita",
        "h1": "Steel Push Pier Foundation Repair in Wichita",
        "title": "Steel Push Pier Foundation Repair Wichita | Costs & Process",
        "desc": "Steel push pier installation in Wichita: cost per pier ($975-$2,900), how piers reach Wellington Formation shale, when push piers beat helical piers, and what a quote should include.",
        "quick": "Steel push piers in Wichita typically cost $975 to $2,900 per pier installed, with $1,450 a typical price, and a 6-8 pier job usually runs $4,400-$19,000. Push piers are used to lift and stabilize a settled footing and are driven down through the clay until they reach firm bearing soil or shale.",
        "intro": [
            "Steel push piers are the workhorse of Wichita foundation repair. A steel tube is driven hydraulically through a bracket attached to the existing footing until it reaches a load-bearing layer — often the Wellington Formation shale that sits under much of Sedgwick County, though the depth to shale varies widely across the county. The weight of the house is then transferred to the piers, and the structure can be lifted back toward level.",
            "Push piers make sense when a footing has settled and the soil under it is too weak or too wet to hold a repair. They are less useful for lateral wall movement (anchors or straps are better) and for very light structures such as porches or steps, where helical piers may be cheaper and easier to install.",
        ],
        "sections": [
            ("How the installation works", [
                "The crew excavates a small notch at the footing, attaches a steel bracket, and drives a series of steel pier sections into the ground with a hydraulic ram. Driving stops when the pier reaches a predetermined load or refusal on firm soil. The bracket is shimmed and the house is lifted to the target elevation, then the excavation is backfilled.",
                "A typical residential job uses 6-8 piers and takes 1-3 days. The number of piers depends on the length of the settled wall and the load it carries. Ask for the pier layout, expected depth and lift target in writing, and ask whether the company re-measures floor elevations after the lift.",
            ]),
            ("What a push pier quote should include", [
                "The quote should list the pier type, number of piers, bracket type, expected depth, design load, lift amount, permit responsibility, restoration of grading and concrete, and the warranty. It should also say what happens if a pier hits a refusal or an obstruction earlier or deeper than expected.",
                "Wichita's MABCD licenses contractors in classes A-D and requires at least $300,000 in general liability insurance. Ask for the license number and a certificate of insurance, and confirm whether a permit is required for your address before work starts.",
            ]),
        ],
        "signs": [
            "One corner or one side of the house has dropped",
            "Doors and windows stick on one side of the house",
            "Stair-step cracks in brick or block toward the low corner",
            "Floor slopes toward an exterior wall",
        ],
        "cost_key": "pier",
        "faqs": [
            ("How much do steel push piers cost in Wichita?", "Steel push piers typically cost $975-$2,900 per pier installed in Wichita, with $1,450 a common price. A typical 6-8 pier job runs $4,400-$19,000, with $9,100 the usual bill. Helical piers run slightly higher at $1,150-$3,050 per pier."),
            ("How deep do push piers go in Wichita?", "Depth varies across Sedgwick County because the depth to Wellington Formation shale can range from a few feet to more than 50 feet. A contractor cannot promise a depth from the surface; the pier is driven until it reaches a load-bearing layer or refusal. Ask how the depth is determined and priced."),
            ("Are push piers better than helical piers?", "Push piers are generally better for heavy, settled structures that need lifting because they can reach deep bearing strata and carry high loads. Helical piers are often better for lighter structures, additions, porches and situations where there is limited access or the soil is more consistent."),
            ("Is a lifetime warranty on piers normal?", "Many Wichita contractors offer 25-year to lifetime warranties on pier systems, but the terms vary. Ask what the warranty covers — re-adjustment only, or also cosmetic damage — whether it is transferable, and what voids it. A warranty is only as good as the company backing it."),
        ],
        "related": ["push-piers-vs-helical-piers-wichita", "pier-cost-wichita", "helical-pier-installation-wichita", "foundation-repair-wichita"],
    },
    {
        "slug": "helical-pier-installation-wichita",
        "h1": "Helical Pier Installation in Wichita, KS",
        "title": "Helical Piers Wichita | Costs, Uses & Installation Process",
        "desc": "Helical pier installation in Wichita: costs ($1,150-$3,050 per pier), when helical piers are the right choice for additions, porches and lighter structures, and how installation works.",
        "quick": "Helical piers in Wichita typically cost $1,150 to $3,050 per pier installed, with $1,750 a typical price. They are a good fit for lighter loads — porches, steps, additions, garages, decks and crawl-space supports — and for sites where access is tight or the bearing layer is shallow.",
        "intro": [
            "A helical pier is a steel shaft with screw-like blades that is turned into the ground until it reaches firm soil or reaches a target torque. Unlike a push pier, which is driven with a hydraulic ram against the weight of the house, a helical pier is screwed in and then attached to the footing with a bracket.",
            "In Wichita, helical piers are commonly used for additions, porches, garage slabs, decks and lighter structures where the load is lower and the soil conditions are suitable. They are also used for wall stabilization as helical tiebacks and for crawl-space support. The right choice depends on the structure, the load and what the soil is doing.",
        ],
        "sections": [
            ("When helical piers make sense", [
                "Helical piers are a good option when the structure is relatively light, when there is limited access for a large rig, or when the contractor wants a predictable torque-based installation. They can be installed quickly and often with less excavation than push piers.",
                "They are less suited to very heavy structures that need to be lifted significantly, where steel push piers driven to deep bearing are usually preferred. A reputable contractor will explain why they recommend one over the other for your specific house rather than defaulting to the same system for every job.",
            ]),
            ("Installation and what to ask", [
                "The crew turns the pier sections into the ground, records torque, attaches a bracket to the footing, and may lift the structure slightly to transfer load. Most residential jobs take one to two days. Ask for the pier design, blade configuration, target torque or depth, bracket type and warranty.",
                "As with any foundation work in Wichita, confirm the contractor's MABCD license and insurance, ask whether a permit is required, and get the scope and warranty in writing before work begins.",
            ]),
        ],
        "signs": [
            "Settling porch, stoop or garage slab",
            "Cracked or dropped addition foundation",
            "Light structure settling where access is tight",
            "Crawl space supports that have sunk or shifted",
        ],
        "cost_key": "pier",
        "faqs": [
            ("How much do helical piers cost in Wichita?", "Helical piers typically cost $1,150-$3,050 per pier installed in Wichita, with $1,750 a common price. A small porch or addition job with 2-4 piers often runs $2,300-$7,000."),
            ("Helical piers or push piers for a Wichita home?", "Push piers are usually better for heavy settled homes that need lifting to deep bearing. Helical piers are often better for lighter structures, additions, porches and tight-access sites. Ask your contractor to justify the choice based on load and soil."),
            ("How long do helical piers last?", "The steel piers themselves are designed to last the life of the structure, and many Wichita contractors offer 25-year to lifetime warranties. The warranty terms, transferability and what voids coverage matter as much as the headline length."),
            ("Do helical piers need a permit in Wichita?", "MABCD handles permits for Wichita and Sedgwick County. Whether a specific repair needs a permit depends on the scope, so ask your contractor to confirm with MABCD in writing before work starts."),
        ],
        "related": ["push-piers-vs-helical-piers-wichita", "steel-pier-foundation-repair-wichita", "pier-cost-wichita", "foundation-repair-wichita"],
    },
    {
        "slug": "foundation-inspection-wichita",
        "h1": "Foundation Inspection in Wichita, KS",
        "title": "Foundation Inspection Wichita | Free Inspections & Engineer Reports",
        "desc": "How foundation inspections work in Wichita, what floor elevations and wall measurements tell you, free inspection vs structural engineer ($290-$1,400), and questions to ask.",
        "quick": "Most Wichita foundation contractors offer a free inspection that includes a visual assessment and floor elevation readings. An independent structural engineer's report typically costs $290 to $1,400 and is worth it when movement is significant, multiple areas are affected, or you are buying or selling a home.",
        "intro": [
            "A foundation inspection answers two questions: has the house moved, and is it still moving? A contractor typically walks the interior and exterior, checks cracks, doors, floors and basement walls, and measures floor elevations with a laser level. That reading is compared with the rest of the floor and, if available, with a previous reading.",
            "In Wichita's clay soil, a single dry summer or wet spring can move a house temporarily. The inspection should separate normal seasonal movement from active differential settlement, and should look at water sources — downspouts, grading, sprinklers and plumbing leaks — before recommending piers or anchors.",
        ],
        "sections": [
            ("What happens during a free inspection", [
                "Expect the inspector to check the exterior for stair-step brick cracks, foundation cracks, grading and downspout discharge; the interior for door and window operation, floor slope and drywall cracks; and the basement or crawl space for wall bowing, water staining, efflorescence and sump pump condition.",
                "A good inspection includes a written summary with floor elevations, photos, and a recommended repair with a written quote that separates piers, wall repair, drainage and permit costs. Be wary of a quote that recommends a full pier system without elevation data or without explaining why the movement is structural.",
            ]),
            ("When to hire an independent engineer", [
                "An independent structural engineer is useful when a contractor's recommendation is expensive or unclear, when the house has moved significantly, when there are multiple problem areas, or when you are buying or selling and need an unbiased report. Engineer reports in Wichita typically run $290-$1,400.",
                "An engineer's letter is also valuable after a repair: it documents the condition and the work for future buyers. Ask the engineer to state whether the movement is active, what is causing it, and what repair scope is appropriate.",
            ]),
        ],
        "signs": [
            "You are buying or selling a Wichita home with visible cracks",
            "A contractor recommended a large pier or anchor job",
            "Cracks are widening or doors are sticking more than last year",
            "Water is entering the basement or crawl space",
        ],
        "cost_key": "inspection",
        "faqs": [
            ("Is a foundation inspection free in Wichita?", "Many Wichita foundation contractors offer free inspections with floor elevations and a written quote. Independent home inspections run about $385-$705, and a structural engineer's report typically costs $290-$1,400."),
            ("What does a foundation inspection include?", "A typical inspection includes exterior and interior visual checks, floor elevation measurements, basement or crawl space evaluation, photo documentation and a written repair recommendation with a quote. Ask whether floor elevations and a written report are included."),
            ("Do I need an engineer or a contractor?", "Start with a contractor's free inspection. Hire an independent engineer if the recommended repair is expensive, the movement is significant, you want an unbiased opinion, or you need documentation for a sale or dispute."),
            ("How long does a foundation inspection take?", "Most residential inspections take about 45-90 minutes. Engineer evaluations may take longer and include a written report delivered later."),
        ],
        "related": ["foundation-inspection-cost-wichita", "signs-of-foundation-problems-wichita", "foundation-repair-wichita", "foundation-repair-warranty-guide"],
    },
    {
        "slug": "crawl-space-encapsulation-wichita",
        "h1": "Crawl Space Encapsulation in Wichita, KS",
        "title": "Crawl Space Encapsulation Wichita | Costs, Vapor Barrier & Benefits",
        "desc": "Crawl space encapsulation in Wichita: costs ($3,500-$12,000), vapor barrier and dehumidifier options, why clay soil and humidity cause moisture, and what to ask a contractor.",
        "quick": "Crawl space encapsulation in Wichita typically costs $3,500 to $12,000 depending on square footage, whether a dehumidifier and drainage are included, and how much structural support is needed. A sealed vapor barrier and controlled humidity protect joists, insulation and air quality in homes with vented crawl spaces.",
        "intro": [
            "Wichita homes with crawl spaces sit over damp clay and silt. In summer, humid air enters through foundation vents and condenses on cool joists and insulation; in winter, the space is cold. That combination can cause mold, rot, sagging floors and higher energy bills. Encapsulation seals the floor and walls with a heavy plastic barrier, closes the vents and often adds a dehumidifier.",
            "Not every crawl space needs a full encapsulation. A crawl space that is dry and structurally sound may only need a vapor barrier and better drainage. One with standing water, mold, or sagging floor joists may need drainage and support first. A local contractor should inspect the space and explain what is actually required.",
        ],
        "sections": [
            ("What encapsulation includes", [
                "A typical job installs a reinforced vapor barrier over the soil and up the foundation walls, seals seams and penetrations, closes foundation vents, and may add a sump pump or drain if water is present. A dehumidifier is often recommended to keep relative humidity under control.",
                "If floor joists or beams are sagging, the project may also include crawl space supports or piers. That structural work is separate from the moisture work and should be priced separately in the quote.",
            ]),
            ("Moisture signs to look for", [
                "Musty smells in the living space, condensation on ducts, rust on water pipes, white efflorescence on the foundation, mold on joists or insulation, and springy or sloping floors all point to a crawl space moisture problem. Standing water after heavy rain suggests a drainage or grading issue that should be fixed before encapsulation.",
                "Wichita's clay holds water, so downspouts and grading around the house matter. Extending downspouts and sloping the yard away from the foundation can solve a surprising amount of crawl space moisture before spending thousands on encapsulation.",
            ]),
        ],
        "signs": [
            "Musty smell or high humidity inside the house",
            "Mold or water stains on crawl space joists or insulation",
            "Springy or sloping floors over a crawl space",
            "Standing water or damp soil under the house",
        ],
        "cost_key": "waterproofing",
        "faqs": [
            ("How much does crawl space encapsulation cost in Wichita?", "Most Wichita crawl space encapsulation jobs run $3,500-$12,000 depending on square footage, drainage, dehumidifier and any structural support. Get a written quote that separates the vapor barrier, drainage, dehumidifier and structural work."),
            ("Does encapsulation really help?", "Sealing a vented crawl space and controlling humidity can reduce moisture, mold and energy loss, and it protects joists and insulation. The biggest gains come when the job also fixes the water source, so make sure grading and downspouts are addressed."),
            ("How long does crawl space encapsulation take?", "Most residential jobs take one to three days. Larger spaces or jobs that include drainage and structural supports can take longer."),
            ("Can I encapsulate a crawl space with water problems?", "Fix active water first. A sump pump, drain or grading correction may be needed before or as part of the encapsulation. Sealing over wet soil traps moisture and can make problems worse."),
        ],
        "related": ["basement-waterproofing-wichita", "waterproofing-cost-wichita", "foundation-repair-wichita", "foundation-inspection-wichita"],
    },
    {
        "slug": "basement-waterproofing-wichita",
        "h1": "Basement Waterproofing in Wichita, KS",
        "title": "Basement Waterproofing Wichita | Costs, Interior vs Exterior Drainage",
        "desc": "Basement waterproofing in Wichita: costs ($3,000-$10,000), interior drain tile and sump pumps vs exterior waterproofing, why clay soil causes leaks, and what to ask.",
        "quick": "Basement waterproofing in Wichita typically costs $3,000 to $10,000, with interior drain tile and a sump pump usually cheaper than exterior excavation. A basement leak repair averages around $2,255 locally. The right fix depends on where the water is coming from: the wall, the floor joint, the footer, or the surface.",
        "intro": [
            "Wichita's clay soil does not drain quickly. When it rains hard, water runs across the surface, collects against the foundation, and finds its way through block walls, tie-rod holes, the cove joint where the wall meets the floor, or cracks. About 85% of Wichita homes have basements, so these leaks are a common local problem.",
            "Waterproofing is not one product. Interior drainage and a sump pump collect water that comes under or through the wall and pump it away. Exterior waterproofing digs down and treats the outside of the wall, which is more expensive but addresses the soil side. Crack injection seals a specific leak. Grading and downspouts are the cheapest first step.",
        ],
        "sections": [
            ("Interior vs exterior waterproofing", [
                "Interior drain tile is installed along the inside perimeter of the footing, under the basement floor, and connected to a sump pump. It is usually less expensive than exterior excavation, can be done in almost any weather, and handles water that enters at the cove joint or under the floor.",
                "Exterior waterproofing involves excavating around the foundation, applying a membrane or coating, installing drain board and drain tile, and backfilling with gravel. It is the more thorough fix for wet walls and saturated soil, but it costs more and disturbs landscaping. Many Wichita homes get by with interior drainage plus grading and downspout fixes.",
            ]),
            ("Find the source first", [
                "Before quoting a full system, a contractor should identify where the water is entering. A leak at a window well, a downspout that dumps next to the wall, or a yard that slopes toward the house can often be fixed for hundreds of dollars rather than thousands.",
                "Ask for a written scope that lists the drainage method, sump pump size and backup, discharge location, any wall repair, and warranty. Confirm the contractor's MABCD license and insurance and whether a permit is required.",
            ]),
        ],
        "signs": [
            "Water on the basement floor after heavy rain",
            "Damp or weeping block walls and white efflorescence",
            "Water at the cove joint where wall meets floor",
            "Sump pump running constantly or failing",
        ],
        "cost_key": "waterproofing",
        "faqs": [
            ("How much does basement waterproofing cost in Wichita?", "Interior basement waterproofing in Wichita typically costs $3,000-$10,000. A basement leak repair averages around $2,255, a new sump pump runs $1,000-$2,300, and exterior waterproofing runs $3,200-$11,500 depending on access and length."),
            ("Is interior or exterior waterproofing better?", "Interior drain tile and a sump pump are usually less expensive and handle most under-floor and cove-joint water. Exterior waterproofing is more thorough for saturated walls and wet clay but costs more and disturbs landscaping. Get a quote that explains why the recommended method fits your leak."),
            ("Will waterproofing stop a bowing basement wall?", "No. Waterproofing addresses water, not structural movement. If the wall is bowing, it may need anchors, carbon fiber straps or bracing in addition to drainage. A contractor should evaluate both the water and the wall."),
            ("How long does basement waterproofing last?", "A properly installed interior drain tile and sump system can last decades with maintenance, and sump pumps typically last 7-10 years. Ask about the warranty on the system and the pump, and keep the discharge line clear."),
        ],
        "related": ["waterproofing-cost-wichita", "basement-wall-repair-wichita", "crawl-space-encapsulation-wichita", "foundation-repair-wichita"],
    },
    {
        "slug": "concrete-leveling-wichita",
        "h1": "Concrete Leveling in Wichita, KS",
        "title": "Concrete Leveling Wichita | Polyjacking vs Mudjacking Costs",
        "desc": "Concrete leveling in Wichita: polyjacking ($790-$2,400 per 100 sq ft) vs mudjacking ($295-$670), when to level vs replace driveways, sidewalks, patios and slabs, and what to ask.",
        "quick": "Concrete leveling in Wichita typically costs $790 to $2,400 per 100 square feet for polyurethane foam lifting, or $295 to $670 per 100 square feet for mudjacking. Lifting one sunken slab section usually runs $485-$1,800. Leveling works best when the concrete is sound and the problem is a void or settled soil underneath.",
        "intro": [
            "Wichita's expansive clay and Group D soils create voids under driveways, sidewalks, patios, garage floors and pool decks. As the soil shrinks or washes out, the slab settles and becomes uneven. Concrete leveling injects material underneath to fill the void and lift the slab back toward grade.",
            "Polyjacking uses expanding polyurethane foam; mudjacking uses a sand-cement slurry. Polyjacking is lighter, cures fast, and can be used in smaller voids; mudjacking is cheaper per square foot but heavier and needs more material. The right choice depends on the slab, the void and the budget.",
        ],
        "sections": [
            ("When to level and when to replace", [
                "Leveling makes sense when the concrete is structurally sound, the slabs are not badly cracked or crumbled, and the problem is settlement from a void. It is usually much cheaper than replacement and avoids destroying landscaping.",
                "Replacement makes more sense when the concrete is badly cracked, heaving, or too thin, or when the subgrade needs to be corrected. A contractor should inspect the slab and explain whether lifting will last or whether the soil problem will just recur.",
            ]),
            ("What affects the price", [
                "Square footage, how far the slab has dropped, access for equipment, the number of injection points, and whether the slab is a driveway, patio, sidewalk or garage floor all affect cost. Wichita's freeze-thaw cycles and clay mean that drainage away from the slab matters as much as the lift itself.",
                "Ask for a written quote that lists the method, number of injection holes, estimated amount of material, and warranty. Also ask whether the contractor will address grading or downspouts that caused the void.",
            ]),
        ],
        "signs": [
            "Trip hazards on sidewalks or a sunken section of driveway",
            "Pooling water on a patio or garage floor",
            "Cracked or uneven concrete that is still structurally sound",
            "A hollow sound when tapping the slab",
        ],
        "cost_key": "general",
        "faqs": [
            ("How much does concrete leveling cost in Wichita?", "Polyjacking typically costs $790-$2,400 per 100 square feet, and mudjacking runs $295-$670 per 100 square feet. Lifting one sunken slab section usually costs $485-$1,800."),
            ("Polyjacking or mudjacking?", "Polyjacking uses lighter expanding foam, cures quickly and works well for smaller voids and tighter access. Mudjacking uses a heavier slurry and is usually cheaper per square foot. A local contractor can recommend based on the slab and void."),
            ("Is concrete leveling permanent?", "It can last many years if the underlying cause — usually drainage or soil movement — is addressed. If water continues to wash out or swell the soil under the slab, the concrete can settle again."),
            ("Can every sunken slab be leveled?", "No. Badly cracked, crumbled or heaved concrete may need replacement. Leveling works best on sound slabs that have settled over a void."),
        ],
        "related": ["mudjacking-vs-polyjacking-wichita", "slab-foundation-repair-wichita", "why-wichita-foundations-crack-clay-soil", "foundation-repair-wichita"],
    },
    {
        "slug": "slab-foundation-repair-wichita",
        "h1": "Slab Foundation Repair in Wichita, KS",
        "title": "Slab Foundation Repair Wichita | Costs, Slab Piers & Settling Fixes",
        "desc": "Slab foundation repair in Wichita: costs, slab piers vs foam lifting, signs of slab settling, why clay soil causes uneven slabs, and how to compare repair quotes.",
        "quick": "Slab foundation repair in Wichita typically costs $3,000 to $10,000 for slab stabilization or lifting, with larger or multi-area jobs running higher. Slab piers, polyurethane foam injection and mudjacking are the main options; the right one depends on whether the slab has settled over a void or the soil under the footing is too weak.",
        "intro": [
            "Many Wichita homes — especially in East Wichita, Derby, Andover and newer subdivisions — are built on slab-on-grade foundations over clay. When the clay shrinks in a dry summer or softens after heavy rain, the slab can settle unevenly. Interior cracks, sloping floors, doors that stick and cabinets that pull away from the wall are common signs.",
            "Slab repair options range from foam or slurry injection to fill voids and lift the slab, to steel or helical slab piers that transfer load to deeper bearing soil. A contractor should determine whether the slab is moving because of a void, weak soil, or water before recommending a method.",
        ],
        "sections": [
            ("Slab piers vs foam lifting", [
                "Slab piers are brackets or piers installed under or through the slab to reach firm soil. They are used when the soil under the slab is too weak to support the load and the slab needs permanent support. Foam or mudjacking fills voids and lifts the slab but does not create a deep foundation.",
                "Foam lifting is faster, cheaper and less invasive for void-related settlement. Piers cost more but address deeper soil problems. If the slab has moved significantly or the soil is very soft, piers are usually the more durable fix.",
            ]),
            ("What to expect from a slab repair quote", [
                "The quote should explain the cause, the method, the number of injection points or piers, the lift target, and the warranty. Ask whether the contractor will check plumbing leaks under the slab, since a leaking drain or supply line can keep the soil wet and cause ongoing movement.",
                "Confirm MABCD licensing and insurance, and ask whether a permit is required. Get the scope in writing and ask how the contractor will verify the result after the work.",
            ]),
        ],
        "signs": [
            "Cracks running across a slab floor or along walls",
            "Sloping or uneven floors in a slab-on-grade home",
            "Doors that stick or cabinets pulling away from walls",
            "A hollow sound or visible gap under a slab edge",
        ],
        "cost_key": "general",
        "faqs": [
            ("How much does slab foundation repair cost in Wichita?", "Most Wichita slab stabilization or lifting jobs run $3,000-$10,000, depending on the area and method. Foam or mudjacking is usually cheaper than slab piers, which are priced per pier."),
            ("How do I know if my slab has settled?", "Look for cracks across the floor, sloping floors, sticking doors, gaps at the baseboards or cabinets pulling from walls. A contractor can measure floor elevations to confirm movement."),
            ("Can foam lifting fix a slab foundation?", "Foam lifting can fill voids and lift a slab that has settled over a void. It does not create a deep foundation, so it is less suitable when the soil under the slab is weak or the movement is significant."),
            ("Do slab repairs need a permit in Wichita?", "MABCD handles permits for Wichita and Sedgwick County. Ask your contractor to confirm whether the scope requires a permit before work starts."),
        ],
        "related": ["concrete-leveling-wichita", "mudjacking-vs-polyjacking-wichita", "foundation-repair-wichita", "foundation-crack-repair-wichita"],
    },
    {
        "slug": "emergency-foundation-repair-wichita",
        "h1": "Emergency Foundation Repair in Wichita, KS",
        "title": "Emergency Foundation Repair Wichita | Urgent Signs & What to Do",
        "desc": "Emergency foundation repair in Wichita: which signs are urgent, temporary steps to take, how to find a 24/7 contractor, and what urgent repairs cost.",
        "quick": "Call a foundation contractor immediately if a basement wall is visibly bowing or moving, a horizontal wall crack is widening, a beam or support post is cracking, or a section of floor has dropped suddenly. Urgent Wichita repairs typically cost $1,500 to $15,000 depending on the method, and temporary shoring or bracing may be needed before a permanent fix.",
        "intro": [
            "Foundation problems usually develop over months or years, but some become urgent after a heavy rain, a drought, or a plumbing leak. A basement wall that is leaning inward, a wall with a horizontal crack that is opening, or a support post that is cracking can become a safety issue quickly.",
            "If you see one of these signs, keep people and heavy furniture out of the affected area, call a local foundation contractor, and do not wait for a routine appointment. If the wall is moving fast or there is structural cracking, call an engineer or the city building department if you are unsure whether the home is safe.",
        ],
        "sections": [
            ("Urgent vs non-urgent signs", [
                "Urgent: a basement wall bowing more than 2 inches, a horizontal crack wider than a quarter inch, a wall that is leaning or bulging, a cracked or shifted support beam or post, a floor that has dropped suddenly, or a door frame that has racked to the point the door will not close.",
                "Non-urgent: thin vertical shrinkage cracks, minor diagonal cracks that are not changing, a single sticking door in summer, or a small damp spot after heavy rain. These still deserve an inspection, but they are not typically same-day emergencies.",
            ]),
            ("What to do before the contractor arrives", [
                "Do not attempt to jack or brace a foundation yourself. Keep the area clear, move valuables away from a wet or moving wall, and take photos with a ruler or a dated reference so you can show whether the crack is changing. If water is entering, turn off sprinklers and direct downspouts away from the house if it is safe to do so.",
                "Ask the contractor whether they offer 24/7 emergency service, how quickly they can inspect, and what temporary measures they can take. Get the scope and price in writing even for emergency work.",
            ]),
        ],
        "signs": [
            "Basement wall leaning or bowing inward",
            "Horizontal crack in a basement wall that is widening",
            "Cracked or shifted beam, post or floor joist",
            "Floor or wall that has moved suddenly after rain or a leak",
        ],
        "cost_key": "general",
        "faqs": [
            ("What counts as a foundation emergency?", "A wall that is bowing or moving, a widening horizontal basement-wall crack, a cracked or shifted support beam, or a sudden floor drop. These can be safety issues and should be inspected promptly."),
            ("How much does emergency foundation repair cost in Wichita?", "Emergency repairs usually fall within the normal local range: wall stabilization $3,900-$14,550, pier jobs $4,400-$19,000, and smaller temporary measures $1,000-$3,000. Expect to pay for after-hours or rush service if offered."),
            ("Can I stay in my house during emergency foundation repair?", "In most cases yes, unless a wall or support is actively failing. Follow the contractor's or engineer's advice about which areas to avoid until the structure is stabilized."),
            ("Does Wichita have 24/7 foundation contractors?", "Some Wichita foundation and waterproofing companies advertise 24/7 emergency service. Check hours, reviews and whether they can provide temporary shoring before you need them."),
        ],
        "related": ["basement-wall-repair-wichita", "signs-of-foundation-problems-wichita", "foundation-repair-wichita", "foundation-inspection-wichita"],
    },
]

COST_PAGES = [
    {
        "slug": "foundation-repair-cost-wichita",
        "h1": "Foundation Repair Cost in Wichita, KS (2026 Guide)",
        "title": "Foundation Repair Cost Wichita 2026 | Real Local Price Ranges",
        "desc": "What foundation repair costs in Wichita in 2026: typical 6-8 pier job $4,400-$19,000 ($9,100 typical), per-pier prices, wall repair, crack injection, and what moves a quote.",
        "quick": "A typical foundation repair in Wichita costs $4,400 to $19,000 for 6-8 piers, with $9,100 the usual bill. One steel push pier runs $975-$2,900, a single crack injection $240-$760, a bowing basement wall $3,900-$14,550, and full perimeter underpinning $11,050-$47,600.",
        "intro": [
            "Wichita foundation repair prices are driven by the number of piers, the depth to firm soil, how much of the wall has moved, and whether drainage or waterproofing is included. Because the depth to Wellington Formation shale varies across Sedgwick County, two houses on the same street can need different pier depths and different prices.",
            "Use the table below to sanity-check a quote, then get two or three written estimates. A quote should break out piers, wall repair, drainage, permits and engineering so you can compare line by line rather than comparing a single total.",
        ],
        "table": "general",
        "sections": [
            ("What moves the price most", [
                "Pier count and depth: a single settled corner may need 2-4 piers, while a full perimeter can need 15-20. Steel push piers cost more per pier than pressed concrete piles, and deeper drives cost more.",
                "Wall condition: minor bowing may be stabilized with carbon fiber straps; significant movement may need wall anchors or helical tiebacks. Water: interior drainage and sump pumps add $3,400-$9,800; exterior waterproofing adds $3,200-$11,500.",
                "Access and restoration: tight lots, landscaping, basement finishing, and concrete or sidewalk removal can add cost. Engineer reports run $290-$1,400 if you want an independent opinion.",
            ]),
            ("How to compare Wichita quotes", [
                "Ask each contractor to list pier type, number, expected depth, bracket type, lift target, permit responsibility, restoration, and warranty separately. Ask whether floor elevations were measured before the quote and whether they will be re-measured after the work.",
                "Be cautious of a large pier recommendation without elevation data, and be cautious of the cheapest bid if it excludes permits, drainage or restoration. The lowest total is not always the lowest cost per solved problem.",
            ]),
        ],
        "faqs": [
            ("What is the average cost of foundation repair in Wichita?", "LocalGoingRate puts the typical 6-8 pier job at $9,100, with a normal range of $4,400-$19,000. This Old House lists a lower Wichita average of about $2,368 for smaller repairs, and larger underpinning jobs can exceed $22,000."),
            ("How much does foundation repair cost per pier in Wichita?", "Steel push piers run $975-$2,900 per pier installed, helical piers $1,150-$3,050, and pressed concrete piles $340-$1,150. The number of piers usually matters more than the per-pier price."),
            ("Does foundation repair cost more in older Wichita homes?", "Older homes near downtown, College Hill, Riverside and Delano often have block or stone foundations, mature trees and tighter access, which can push costs toward the upper end. Newer slab-on-grade homes in East Wichita, Derby and Andover more often need crack repair or targeted piers."),
            ("Is foundation repair covered by homeowners insurance in Kansas?", "Usually not. Standard policies typically exclude earth movement, settlement and gradual seepage. Sudden water damage from a burst pipe may be covered. Check your policy and talk to your agent."),
        ],
        "related": ["pier-cost-wichita", "basement-wall-repair-cost-wichita", "foundation-repair-wichita", "foundation-inspection-cost-wichita"],
    },
    {
        "slug": "pier-cost-wichita",
        "h1": "Foundation Pier Cost in Wichita, KS",
        "title": "Foundation Pier Cost Wichita | Steel, Helical & Concrete Pier Prices",
        "desc": "Foundation pier costs in Wichita: steel push piers $975-$2,900 each, helical piers $1,150-$3,050, pressed concrete $340-$1,150, and how pier count and depth change the total.",
        "quick": "In Wichita, steel push piers cost $975 to $2,900 per pier installed (typical $1,450), helical piers cost $1,150 to $3,050 (typical $1,750), and pressed concrete piles cost $340 to $1,150. A typical 6-8 pier job runs $4,400-$19,000, with $9,100 the usual bill.",
        "intro": [
            "Pier pricing depends on the type of pier, how deep it must be driven to reach firm soil, how many piers the wall needs, and how much access and restoration the site requires. Wichita's clay and the variable depth to Wellington Formation shale mean depth is often not known until the crew starts driving.",
            "Ask your contractor how the quote handles unexpected depth or refusal, and whether the pier count is based on floor elevation measurements or a rule of thumb. A written pier layout with expected depth and load is the best way to compare bids.",
        ],
        "table": "pier",
        "sections": [
            ("Steel push vs helical vs pressed concrete", [
                "Steel push piers are driven hydraulically to deep bearing and are used for heavy settled structures that need lifting. Helical piers are screwed in and suit lighter structures, additions, porches and tight access. Pressed concrete piles are a lower-cost option for lighter loads and shallower bearing.",
                "The cheapest per-pier price is not always the lowest total cost. A system that is undersized or too shallow for the load may need re-work. Ask what design load the piers are rated for and what warranty backs them.",
            ]),
            ("Pier count: why 6-8 is typical", [
                "A single settled wall or corner often needs 4-8 piers, while a full perimeter can need 15-20. The count depends on the length of the settled section, the weight of the structure, and the spacing the engineer or contractor specifies.",
                "If a quote recommends significantly more piers than another, ask both contractors to explain the layout and the loads. An independent engineer's report can help resolve a large discrepancy.",
            ]),
        ],
        "faqs": [
            ("How much does one pier cost in Wichita?", "Steel push piers run $975-$2,900 per pier installed, helical piers $1,150-$3,050, and pressed concrete piles $340-$1,150. Typical prices are about $1,450 for steel push and $1,750 for helical."),
            ("How many piers does a house need?", "A typical Wichita pier job uses 6-8 piers, but a small corner repair may need 2-4 and a full perimeter 15-20. The count should be based on measured movement and the load the piers will carry."),
            ("Why do pier prices vary so much?", "Depth to firm soil, pier type, access, restoration, permits and the contractor's warranty all change the price. Wichita's depth to shale varies across the county, so two nearby homes can need different pier depths."),
            ("Are pier warranties transferable?", "Many Wichita contractors offer 25-year to lifetime warranties, and some are transferable to a new owner. Ask for the warranty terms in writing and confirm what is covered and what voids it."),
        ],
        "related": ["steel-pier-foundation-repair-wichita", "helical-pier-installation-wichita", "push-piers-vs-helical-piers-wichita", "foundation-repair-cost-wichita"],
    },
    {
        "slug": "basement-wall-repair-cost-wichita",
        "h1": "Basement Wall Repair Cost in Wichita, KS",
        "title": "Basement Wall Repair Cost Wichita | Anchors, Carbon Fiber, Bracing",
        "desc": "Basement wall repair costs in Wichita: carbon fiber $340-$960 per strap, wall anchors $585-$1,900 per anchor, full bowing wall $3,900-$14,550, plus drainage costs.",
        "quick": "Stabilizing one bowing basement wall in Wichita costs $3,900 to $14,550, with $7,700 a typical price. Carbon fiber straps run $340-$960 per strap, wall anchors or helical tiebacks $585-$1,900 per anchor, and steel I-beam bracing $400-$800 per beam. Drainage work is often extra.",
        "intro": [
            "Basement wall repair pricing depends on how far the wall has moved, the length of the wall, the method chosen, and whether water control is included. A wall with minor movement may be stabilized with carbon fiber straps; a wall that has moved more than an inch usually needs anchors or tiebacks.",
            "Wichita's older block basements in College Hill, Riverside and Delano are the most common candidates. Wet clay against the wall is the usual cause, so a good quote will also address downspouts, grading and drainage.",
        ],
        "table": "wall",
        "sections": [
            ("Method-by-method cost", [
                "Carbon fiber straps: $340-$960 per strap, usually 4-8 straps per wall, total $3,500-$7,500. Fast, no yard excavation, stabilizes the wall where it is.",
                "Wall anchors: $585-$1,900 per anchor, usually 4-8 anchors, total $6,500-$14,000. Anchors can pull the wall back over time and require exterior access.",
                "Steel I-beam bracing: $400-$800 per beam, used inside where exterior access is limited. Often combined with drainage work.",
            ]),
            ("Don't forget the water", [
                "Interior drainage and a sump system add $3,400-$9,800; exterior waterproofing and grading add $3,200-$11,500. If water is the cause, skipping drainage can shorten the life of the structural repair.",
                "Ask your contractor whether the wall should be re-measured after the repair and whether the warranty covers re-tightening anchors or re-inspection.",
            ]),
        ],
        "faqs": [
            ("How much does it cost to fix a bowing basement wall in Wichita?", "A full bowing wall typically costs $3,900-$14,550 to stabilize, with $7,700 a common price. The total depends on wall length, how far it has moved, the method and whether drainage is included."),
            ("How much are carbon fiber straps?", "Carbon fiber straps run $340-$960 per strap installed, and most walls need 4-8 straps, so a typical wall job runs $3,500-$7,500."),
            ("How much do wall anchors cost?", "Wall anchors or helical tiebacks run $585-$1,900 per anchor, with most walls needing 4-8 anchors. A full wall anchor job commonly runs $6,500-$14,000."),
            ("Is basement wall repair covered by insurance?", "Earth movement, settlement and gradual water seepage are usually excluded from standard Kansas homeowners policies. Check your policy and ask your agent about specific damage."),
        ],
        "related": ["basement-wall-repair-wichita", "wall-anchors-vs-carbon-fiber-straps", "waterproofing-cost-wichita", "foundation-repair-cost-wichita"],
    },
    {
        "slug": "crack-repair-cost-wichita",
        "h1": "Foundation Crack Repair Cost in Wichita, KS",
        "title": "Foundation Crack Repair Cost Wichita | Injection & Repair Prices",
        "desc": "Foundation crack repair costs in Wichita: $240-$760 per injected crack, multiple cracks $1,000-$3,500, when a crack needs piers or wall repair instead, and engineer costs.",
        "quick": "Injecting one foundation crack in Wichita costs $240 to $760, with $475 a typical price. Sealing 2-5 cracks in one visit usually runs $1,000-$3,500. If the crack is caused by active settlement or wall movement, pier or wall repair costs $3,900-$19,000.",
        "intro": [
            "Crack repair is one of the least expensive foundation services, but only when the crack is stable. Injection seals the crack; it does not stop a moving wall or footing. The first question is whether the crack is active.",
            "Epoxy is used for dry, stable cracks; polyurethane is used for cracks that leak or may move slightly. Both are quick and usually take a few hours per crack.",
        ],
        "table": "crack",
        "sections": [
            ("When injection is enough", [
                "Thin vertical cracks of even width, cracks with no offset, and cracks that leak but are not widening are good candidates for injection. A contractor should confirm the crack is not active before sealing.",
                "If a crack is diagonal, widening, has a vertical offset, or comes with a sloping floor or sticking doors, get a foundation inspection. The repair may need piers or wall stabilization, not just injection.",
            ]),
            ("What else can add cost", [
                "Multiple cracks, high access, finished basements, and combined drainage work add cost. A structural engineer's evaluation runs $290-$1,400 if you want an independent opinion on whether the cracks are structural.",
                "Ask for a written scope that states the injection material, number of cracks, and whether the contractor will re-check the crack after the repair.",
            ]),
        ],
        "faqs": [
            ("How much does it cost to fix a crack in a foundation in Wichita?", "One crack injection typically costs $240-$760, with $475 a common price. Two to five cracks usually run $1,000-$3,500."),
            ("Is crack injection permanent?", "Injection seals a stable crack, but if the foundation is still moving the crack can reopen. The underlying movement needs to be addressed for a long-term fix."),
            ("Can I repair a foundation crack myself?", "You can seal a cosmetic, non-leaking crack yourself, but it will not fix movement or active water. Have a contractor inspect widening, leaking or offset cracks."),
            ("How much does a structural engineer cost in Wichita?", "An engineer's inspection and report typically costs $290-$1,400. It is worth it when a contractor recommends expensive work or the movement is significant."),
        ],
        "related": ["foundation-crack-repair-wichita", "foundation-repair-cost-wichita", "signs-of-foundation-problems-wichita", "foundation-inspection-cost-wichita"],
    },
    {
        "slug": "waterproofing-cost-wichita",
        "h1": "Basement Waterproofing Cost in Wichita, KS",
        "title": "Basement Waterproofing Cost Wichita | Drain Tile, Sump & Sealing",
        "desc": "Basement waterproofing costs in Wichita: interior systems $3,000-$10,000, drain tile and sump $3,400-$9,800, exterior waterproofing $3,200-$11,500, sump pump $1,000-$2,300.",
        "quick": "Basement waterproofing in Wichita typically costs $3,000 to $10,000. Interior drain tile and a sump system run $3,400-$9,800, exterior waterproofing and grading $3,200-$11,500, a new sump pump $1,000-$2,300, and a typical basement leak repair about $2,255.",
        "intro": [
            "Waterproofing prices depend on where the water is coming from and how the fix is installed. A single leaking crack may cost a few hundred dollars to inject; a wet basement wall or a wet floor joint may need interior drainage and a sump pump; saturated soil against the wall may need exterior excavation.",
            "In Wichita's clay, the cheapest effective step is often fixing grading, downspouts and window wells. Get a quote that explains the water source and separates drainage, pump, wall repair and exterior work.",
        ],
        "table": "waterproofing",
        "sections": [
            ("Interior vs exterior cost", [
                "Interior drain tile and sump: $3,400-$9,800. Less expensive, works in any weather, handles water at the cove joint and under the floor. Does not address water pressure on the outside of the wall.",
                "Exterior waterproofing: $3,200-$11,500. Excavates, coats or membranes the wall, installs drain board and tile, and backfills. More thorough for wet walls and saturated clay, but more disruptive and expensive.",
            ]),
            ("Ways to reduce the cost", [
                "Fix downspouts and grading first, extend discharge lines, and correct sprinkler overspray. These steps cost little and can reduce the water load before you pay for a full system.",
                "Get two or three written quotes and compare the scope, pump size, battery backup, discharge location and warranty. A cheaper system with a small pump or no backup may cost more over time.",
            ]),
        ],
        "faqs": [
            ("How much does it cost to waterproof a basement in Wichita?", "Interior waterproofing typically costs $3,000-$10,000. Interior drain tile and a sump system run $3,400-$9,800, and exterior waterproofing runs $3,200-$11,500."),
            ("How much does a sump pump cost installed?", "A new sump pump installed in Wichita typically costs $1,000-$2,300, depending on whether a pit exists, the discharge line length and whether a battery backup is included."),
            ("Is exterior waterproofing worth it?", "Exterior waterproofing is the more thorough fix for wet walls and saturated soil, but it costs more and disturbs landscaping. Many homes do well with interior drainage plus grading and downspout fixes."),
            ("How much does a basement leak repair cost?", "A typical basement leak repair in Wichita averages about $2,255, ranging from a few hundred dollars for a crack injection to several thousand for drainage work."),
        ],
        "related": ["basement-waterproofing-wichita", "crawl-space-encapsulation-wichita", "basement-wall-repair-cost-wichita", "foundation-repair-cost-wichita"],
    },
    {
        "slug": "foundation-inspection-cost-wichita",
        "h1": "Foundation Inspection Cost in Wichita, KS",
        "title": "Foundation Inspection Cost Wichita | Free vs Engineer Report Prices",
        "desc": "Foundation inspection costs in Wichita: free contractor inspections, home inspection $385-$705, structural engineer report $290-$1,400, and what each includes.",
        "quick": "Many Wichita foundation contractors inspect for free with floor elevations and a written quote. An independent home inspection with a foundation scope costs about $385-$705, and a structural engineer's report typically costs $290-$1,400. Paying for an independent opinion is worth it when a repair quote is large or the movement is significant.",
        "intro": [
            "There are three kinds of foundation inspection in Wichita: a free contractor inspection, a general home inspection, and an independent structural engineer evaluation. Each answers a different question and costs a different amount.",
            "A contractor's free inspection is a sales visit that includes measurements and a quote. A home inspector gives a broader view of the house. An engineer gives an independent opinion on whether movement is structural and what repair is appropriate.",
        ],
        "table": "inspection",
        "sections": [
            ("What each inspection includes", [
                "Contractor inspection: visual check, floor elevation readings, photos, repair recommendation and written quote. Usually free. Ask whether floor elevations are included and whether the inspector is an employee or a subcontractor.",
                "Home inspection: general property inspection that includes visible foundation conditions; $385-$705. Good for a buyer, but not a structural engineering opinion.",
                "Structural engineer: independent evaluation, measurements, cause analysis and a written report or letter; $290-$1,400. Best when the repair is expensive, the movement is significant, or you need documentation.",
            ]),
            ("When to pay for an engineer", [
                "Pay for an engineer if a contractor recommends a full pier system, if two contractors disagree, if the house has moved significantly, or if you are buying or selling and need an unbiased report. The cost is small compared with a $9,000-$19,000 pier job.",
                "Ask the engineer to state whether the movement is active, what is causing it, and what scope of repair is appropriate. A good report will also note drainage and maintenance issues.",
            ]),
        ],
        "faqs": [
            ("Are foundation inspections free in Wichita?", "Most foundation contractors offer free inspections with a written quote. Independent home inspections cost about $385-$705, and structural engineer reports cost $290-$1,400."),
            ("Do I need a structural engineer for foundation repair?", "Not always, but it is wise when the repair is expensive, the movement is significant, contractors disagree, or you need an independent report for a sale or dispute."),
            ("What should a foundation inspection report include?", "Floor elevations, photos, a description of cracks and wall movement, water and drainage observations, and a recommended repair with a cost range. Ask for the report in writing."),
            ("How long is a foundation inspection good for?", "A visual inspection is a snapshot in time. If movement is active, re-measuring after a season or after repair is the best way to confirm whether the house is still moving."),
        ],
        "related": ["foundation-inspection-wichita", "foundation-repair-cost-wichita", "signs-of-foundation-problems-wichita", "foundation-repair-warranty-guide"],
    },
]

GEO_PAGES = [
    {
        "slug": "foundation-repair-derby-ks",
        "h1": "Foundation Repair in Derby, KS",
        "title": "Foundation Repair Derby KS | Local Costs, Soil & Contractors",
        "desc": "Foundation repair in Derby, Kansas: local costs, slab-on-grade clay issues, common neighborhoods, MABCD permits and how to get a free inspection.",
        "quick": "Foundation repair in Derby typically costs $3,000 to $15,000 depending on the method, with slab crack injection around $240-$760 and pier jobs $4,400-$19,000. Derby's newer slab-on-grade subdivisions sit on expansive clay, so crack repair, slab lifting and targeted piers are more common than full basement-wall work.",
        "paras": [
            "Derby sits just south of Wichita in Sedgwick County, with a mix of 1970s-2000s subdivisions and newer construction. Most homes are slab-on-grade, which changes the repair profile: instead of bowing block basement walls, Derby homeowners more often see cracks across the garage or patio slab, uneven driveways, cracks at room corners, and doors that stick after a dry summer.",
            "The soil is the same expansive clay that covers much of the county. The Spring Creek area and newer subdivisions have pockets of Group B and Group D soils, so drainage and grading around the slab matter. A contractor should check downspouts, grading and sprinkler placement as part of the inspection.",
        ],
        "facts": [
            "Typical repair range: $3,000-$15,000 depending on scope",
            "Common issues: slab cracks, settled driveways and patios, sticking doors, garage floor cracks",
            "Local permitting: MABCD (Wichita-Sedgwick County)",
            "Best first step: free inspection with floor elevations and photos",
        ],
        "faqs": [
            ("How much does foundation repair cost in Derby, KS?", "Most Derby repairs run $3,000-$15,000. Crack injection is $240-$760 per crack, slab lifting $485-$1,800 per section, and pier jobs $4,400-$19,000 depending on the number of piers."),
            ("Why do Derby slabs crack?", "Derby's expansive clay shrinks in summer and swells after rain, and slab-on-grade homes move with it. Poor drainage, downspouts at the foundation and tree roots can make one side dry or wet faster than the other."),
            ("Do I need a permit for foundation repair in Derby?", "Permits and contractor licensing for Derby come from MABCD, the joint Wichita-Sedgwick County building department. Ask your contractor to confirm whether your scope needs a permit."),
            ("Who should I call for foundation repair in Derby?", "Request a free inspection from a licensed local foundation contractor, and get two written quotes if the repair is over a few thousand dollars. Ask for floor elevations and a written scope."),
        ],
        "related": ["foundation-repair-wichita", "slab-foundation-repair-wichita", "concrete-leveling-wichita", "foundation-repair-andover-ks"],
    },
    {
        "slug": "foundation-repair-andover-ks",
        "h1": "Foundation Repair in Andover, KS",
        "title": "Foundation Repair Andover KS | Costs, Slab & Basement Issues",
        "desc": "Foundation repair in Andover, Kansas: local costs, expansive clay, slab and basement issues, permits, and how to book a free inspection.",
        "quick": "Foundation repair in Andover typically costs $3,000 to $15,000, with crack injection $240-$760 and pier jobs $4,400-$19,000. Andover's mix of slab-on-grade and basement homes on clay means both crack/slab work and basement wall repair are common.",
        "paras": [
            "Andover is a fast-growing suburb east of Wichita in Butler and Sedgwick counties. Housing ranges from older small-town homes near downtown to newer subdivisions with slab foundations and some basements. The clay soil and seasonal wet-dry cycle are the same forces that move foundations across the metro.",
            "On the east side of the metro, homes are often on slab-on-grade over clay, so cracks in garage floors, driveways and interior slabs are common. Older homes closer to the center may have basements or crawl spaces with block walls and drainage issues. Ask a contractor which repair profile fits your house.",
        ],
        "facts": [
            "Typical repair range: $3,000-$15,000",
            "Common issues: slab cracks, driveway settling, basement wall cracks, drainage",
            "Local permitting: check with the City of Andover / Butler County and MABCD where applicable",
            "Best first step: free inspection with photos and floor elevations",
        ],
        "faqs": [
            ("How much does foundation repair cost in Andover, KS?", "Most Andover jobs run $3,000-$15,000. Crack injection is $240-$760, slab lifting $485-$1,800 per section, and pier jobs $4,400-$19,000."),
            ("Does Andover have expansive soil?", "Yes. Much of the Wichita-Andover area is clay and silt that shrinks and swells with moisture. The same seasonal cycle that cracks Wichita foundations affects Andover homes."),
            ("Do I need a permit for foundation repair in Andover?", "Permit requirements depend on the scope and jurisdiction. Ask your contractor to confirm with the City of Andover or the county before work starts."),
            ("Should I get a free inspection in Andover?", "Yes. A free inspection with floor elevations and photos is the cheapest way to find out whether a crack is cosmetic or structural, and to compare written quotes."),
        ],
        "related": ["foundation-repair-wichita", "slab-foundation-repair-wichita", "foundation-crack-repair-wichita", "foundation-repair-derby-ks"],
    },
    {
        "slug": "foundation-repair-maize-ks",
        "h1": "Foundation Repair in Maize, KS",
        "title": "Foundation Repair Maize KS | Local Costs, Slab & Soil Guide",
        "desc": "Foundation repair in Maize, Kansas: costs, slab-on-grade clay movement, common signs, permits and free inspection options.",
        "quick": "Foundation repair in Maize typically costs $3,000 to $15,000, with crack injection $240-$760 and pier jobs $4,400-$19,000. Maize's newer slab-on-grade subdivisions on expansive clay most often need crack repair, slab lifting and targeted piers.",
        "paras": [
            "Maize sits northwest of Wichita and has grown quickly with new subdivisions and slab-on-grade homes. Newer homes are not immune to foundation movement: the clay still shrinks and swells, and builder backfill around the slab can settle for years.",
            "Common Maize issues include cracks in garage and driveway slabs, uneven patios, cracks at door and window corners, and doors that stick in late summer. Because many homes are relatively new, drainage and grading corrections often solve the problem before structural repair is needed.",
        ],
        "facts": [
            "Typical repair range: $3,000-$15,000",
            "Common issues: slab cracks, settling driveways, sticking doors, backfill settlement",
            "Local permitting: City of Maize / Sedgwick County",
            "Best first step: free inspection with floor elevations",
        ],
        "faqs": [
            ("How much does foundation repair cost in Maize, KS?", "Most Maize jobs run $3,000-$15,000. Crack injection is $240-$760, slab lifting $485-$1,800 per section, and pier jobs $4,400-$19,000."),
            ("Why would a newer Maize home have foundation cracks?", "Newer homes still sit on expansive clay, and backfill around the foundation settles for years. Drainage, downspouts and grading often cause one side of the slab to move more than another."),
            ("Do I need a permit in Maize?", "Ask your contractor to confirm permit requirements with the City of Maize or Sedgwick County. MABCD handles licensing for Wichita and Sedgwick County contractors."),
            ("Who should I call for a foundation inspection in Maize?", "Request a free inspection from a licensed local foundation contractor and ask for floor elevations and a written scope before deciding on repair."),
        ],
        "related": ["foundation-repair-wichita", "slab-foundation-repair-wichita", "concrete-leveling-wichita", "foundation-repair-goddard-ks"],
    },
    {
        "slug": "foundation-repair-bel-aire-ks",
        "h1": "Foundation Repair in Bel Aire, KS",
        "title": "Foundation Repair Bel Aire KS | Costs, Slab & Basement Guide",
        "desc": "Foundation repair in Bel Aire, Kansas: local costs, slab and basement issues, clay soil, permits and how to get a free inspection.",
        "quick": "Foundation repair in Bel Aire typically costs $3,000 to $15,000, with crack injection $240-$760 and pier jobs $4,400-$19,000. Bel Aire's mix of newer slab homes and older properties means slab cracks and settling are common, with some basement and crawl space issues in older areas.",
        "paras": [
            "Bel Aire is a northeast Wichita suburb in Sedgwick County, with a mix of established neighborhoods, newer subdivisions and some older homes. The housing stock is generally newer than central Wichita, but the clay soil and wet-dry cycle are the same.",
            "Look for cracks in driveways, garage floors and patios, cracks at interior corners, and doors that stick in dry weather. In homes with basements or crawl spaces, check for damp walls, efflorescence and sump pump performance. A local contractor can tell you whether the issue is cosmetic or structural.",
        ],
        "facts": [
            "Typical repair range: $3,000-$15,000",
            "Common issues: slab cracks, driveway settling, basement dampness, sticking doors",
            "Local permitting: MABCD / City of Bel Aire",
            "Best first step: free inspection with floor elevations and photos",
        ],
        "faqs": [
            ("How much does foundation repair cost in Bel Aire, KS?", "Most Bel Aire jobs run $3,000-$15,000. Crack injection is $240-$760, slab lifting $485-$1,800 per section, and pier jobs $4,400-$19,000."),
            ("Does Bel Aire have foundation problems like Wichita?", "Yes. Bel Aire sits on the same expansive clay and freeze-thaw cycle. Newer homes can still settle as backfill compacts and soil moisture changes."),
            ("Do I need a permit for foundation repair in Bel Aire?", "Permits and licensing for Bel Aire are handled through MABCD. Ask your contractor to confirm whether your scope needs a permit before work starts."),
            ("How do I know if a crack is structural?", "Diagonal cracks that widen, cracks with a vertical offset, and cracks paired with sloping floors or sticking doors are more likely to be structural. Get a free inspection with floor elevations."),
        ],
        "related": ["foundation-repair-wichita", "basement-wall-repair-wichita", "slab-foundation-repair-wichita", "foundation-repair-park-city-ks"],
    },
    {
        "slug": "foundation-repair-park-city-ks",
        "h1": "Foundation Repair in Park City, KS",
        "title": "Foundation Repair Park City KS | Costs, Soil & Local Contractors",
        "desc": "Foundation repair in Park City, Kansas: costs, older and newer housing, clay soil issues, permits and free inspection options.",
        "quick": "Foundation repair in Park City typically costs $3,000 to $15,000, with crack injection $240-$760 and pier jobs $4,400-$19,000. Park City's mix of older and newer homes means both basement wall issues and slab settling show up.",
        "paras": [
            "Park City is a small city just north of Wichita in Sedgwick County, with older homes near the core and newer development toward the edges. Older homes may have block basements, crawl spaces and mature trees; newer homes are often slab-on-grade.",
            "In older Park City homes, look for bowing block walls, damp basements and stair-step cracks. In newer homes, look for slab cracks, uneven driveways and doors that stick. In both cases, the cause is usually water moving the clay.",
        ],
        "facts": [
            "Typical repair range: $3,000-$15,000",
            "Common issues: basement wall cracks, damp basements, slab cracks, tree-related settlement",
            "Local permitting: MABCD / City of Park City",
            "Best first step: free inspection with floor elevations",
        ],
        "faqs": [
            ("How much does foundation repair cost in Park City, KS?", "Most Park City jobs run $3,000-$15,000. Crack injection is $240-$760, wall stabilization $3,900-$14,550, and pier jobs $4,400-$19,000."),
            ("Why do older Park City homes have basement problems?", "Older block basements are more susceptible to lateral clay pressure and water intrusion. Mature trees can also dry one side of the foundation, causing differential settlement."),
            ("Do I need a permit for foundation repair in Park City?", "Park City permits and contractor licensing go through MABCD. Ask your contractor to confirm permit requirements for your scope."),
            ("What should I do if my basement wall is bowing?", "Keep the area clear and get an inspection promptly. A wall that is bowing more than about 2 inches or has a widening horizontal crack should be evaluated by a foundation contractor or engineer."),
        ],
        "related": ["foundation-repair-wichita", "basement-wall-repair-wichita", "basement-waterproofing-wichita", "foundation-repair-bel-aire-ks"],
    },
    {
        "slug": "foundation-repair-haysville-ks",
        "h1": "Foundation Repair in Haysville, KS",
        "title": "Foundation Repair Haysville KS | Costs, Slab & Soil Guide",
        "desc": "Foundation repair in Haysville, Kansas: local costs, slab settling, clay soil, permits and how to get a free inspection.",
        "quick": "Foundation repair in Haysville typically costs $3,000 to $15,000, with crack injection $240-$760 and pier jobs $4,400-$19,000. Haysville's older and mid-century homes often have slab or crawl space foundations affected by clay movement and drainage.",
        "paras": [
            "Haysville is a small city south of Wichita in Sedgwick County, with a mix of older homes, mid-century neighborhoods and some newer development. Many homes are slab-on-grade or crawl space, with fewer full basements than central Wichita.",
            "Common issues include cracks across slabs, settling driveways and patios, sticking doors, and damp crawl spaces. Because the Arkansas River valley is nearby, drainage and high water tables can matter in low-lying areas.",
        ],
        "facts": [
            "Typical repair range: $3,000-$15,000",
            "Common issues: slab cracks, crawl space moisture, driveway settling, drainage",
            "Local permitting: MABCD / City of Haysville",
            "Best first step: free inspection with floor elevations",
        ],
        "faqs": [
            ("How much does foundation repair cost in Haysville, KS?", "Most Haysville jobs run $3,000-$15,000. Crack injection is $240-$760, slab lifting $485-$1,800 per section, and pier jobs $4,400-$19,000."),
            ("Why does my Haysville home have cracks?", "Expansive clay, seasonal wet-dry cycles and poor drainage are the usual causes. Crawl spaces can also hold moisture that softens supports and causes floors to sag."),
            ("Do I need a permit for foundation repair in Haysville?", "Permits and contractor licensing for Haysville go through MABCD. Ask your contractor to confirm whether a permit is required for your repair."),
            ("How do I know if my crawl space is causing problems?", "Musty smells, springy floors, damp soil and mold on joists are signs. A contractor can inspect the crawl space and recommend drainage, encapsulation or supports."),
        ],
        "related": ["foundation-repair-wichita", "crawl-space-encapsulation-wichita", "slab-foundation-repair-wichita", "foundation-repair-derby-ks"],
    },
    {
        "slug": "foundation-repair-valley-center-ks",
        "h1": "Foundation Repair in Valley Center, KS",
        "title": "Foundation Repair Valley Center KS | Costs, Soil & Local Guide",
        "desc": "Foundation repair in Valley Center, Kansas: costs, slab and basement issues, clay soil, permits and free inspection options.",
        "quick": "Foundation repair in Valley Center typically costs $3,000 to $15,000, with crack injection $240-$760 and pier jobs $4,400-$19,000. The city's mix of older homes and newer subdivisions means both basement and slab issues are common.",
        "paras": [
            "Valley Center is a small city north of Wichita in Sedgwick County. The housing stock includes older homes near the center and newer subdivisions on the edges, so repair needs vary from block basement walls to slab-on-grade cracks.",
            "Clay soil, freeze-thaw and drainage are the main drivers. In older homes, check basement walls and crawl spaces; in newer homes, check slabs, driveways and grading. A local contractor should inspect the whole house, not just the crack you noticed.",
        ],
        "facts": [
            "Typical repair range: $3,000-$15,000",
            "Common issues: basement wall cracks, slab cracks, drainage, settling porches",
            "Local permitting: MABCD / City of Valley Center",
            "Best first step: free inspection with photos and floor elevations",
        ],
        "faqs": [
            ("How much does foundation repair cost in Valley Center, KS?", "Most Valley Center jobs run $3,000-$15,000. Crack injection is $240-$760, wall stabilization $3,900-$14,550, and pier jobs $4,400-$19,000."),
            ("Does Valley Center have expansive clay soil?", "Yes. The Wichita metro, including Valley Center, sits on clay and silt that shrinks and swells with moisture. That movement is the main cause of foundation cracks."),
            ("Do I need a permit for foundation repair in Valley Center?", "Permits and licensing for Valley Center go through MABCD. Ask your contractor to confirm the permit requirements for your scope."),
            ("Should I fix drainage before foundation repair?", "Often yes. Extending downspouts and grading away from the house can reduce clay movement and make a smaller structural repair last longer."),
        ],
        "related": ["foundation-repair-wichita", "basement-wall-repair-wichita", "slab-foundation-repair-wichita", "foundation-repair-maize-ks"],
    },
    {
        "slug": "foundation-repair-goddard-ks",
        "h1": "Foundation Repair in Goddard, KS",
        "title": "Foundation Repair Goddard KS | Costs, Slab & Soil Guide",
        "desc": "Foundation repair in Goddard, Kansas: costs, slab-on-grade clay movement, common signs, permits and free inspection options.",
        "quick": "Foundation repair in Goddard typically costs $3,000 to $15,000, with crack injection $240-$760 and pier jobs $4,400-$19,000. Goddard's growing subdivisions are mostly slab-on-grade on expansive clay, so crack repair, slab lifting and targeted piers are the most common fixes.",
        "paras": [
            "Goddard is a growing city west of Wichita in Sedgwick County. Much of its housing is newer slab-on-grade construction, with some older homes near the center. Newer homes can still settle as backfill compacts and clay moisture changes.",
            "Watch for cracks in driveways, garage floors and patios, cracks at interior corners, and doors that stick in dry months. In low-lying areas, drainage and standing water can accelerate movement. A contractor should check grading and downspouts along with the slab.",
        ],
        "facts": [
            "Typical repair range: $3,000-$15,000",
            "Common issues: slab cracks, driveway settling, sticking doors, backfill settlement",
            "Local permitting: City of Goddard / Sedgwick County",
            "Best first step: free inspection with floor elevations",
        ],
        "faqs": [
            ("How much does foundation repair cost in Goddard, KS?", "Most Goddard jobs run $3,000-$15,000. Crack injection is $240-$760, slab lifting $485-$1,800 per section, and pier jobs $4,400-$19,000."),
            ("Why do newer Goddard homes get foundation cracks?", "Expansive clay and settling backfill. Newer subdivisions still experience seasonal soil movement, and drainage around the slab can make it worse."),
            ("Do I need a permit for foundation repair in Goddard?", "Ask your contractor to confirm permit requirements with the City of Goddard or Sedgwick County. MABCD handles licensing for Wichita and Sedgwick County."),
            ("Can I just fill the cracks and wait?", "You can monitor cosmetic cracks, but widening cracks, offset cracks or sloping floors should be inspected. Sealing without fixing movement usually means the crack returns."),
        ],
        "related": ["foundation-repair-wichita", "slab-foundation-repair-wichita", "concrete-leveling-wichita", "foundation-repair-maize-ks"],
    },
    {
        "slug": "foundation-repair-college-hill-wichita",
        "h1": "Foundation Repair in College Hill, Wichita",
        "title": "Foundation Repair College Hill Wichita | Historic Homes & Basements",
        "desc": "Foundation repair in College Hill, Wichita: older block basements, mature trees, clay soil, typical costs and what to ask a contractor.",
        "quick": "Foundation repair in College Hill typically costs $3,900 to $19,000 because many homes have older block basements, mature trees and tight lots. Bowing basement walls, tree-related settlement and drainage are the most common issues in this historic neighborhood.",
        "paras": [
            "College Hill is one of Wichita's oldest neighborhoods, with homes built from the late 1800s through the 1920s. Many have block or stone basements, mature trees and original drainage that was never designed for today's rainfall. That combination makes foundation movement and basement water common.",
            "Large maples, oaks and elms draw moisture from the clay on one side of the house, causing differential settlement. Downspouts that discharge at the foundation and yards that slope toward the house add water. Repairs often combine wall stabilization with drainage, and older homes may need an engineer's review before major work.",
        ],
        "facts": [
            "Typical repair range: $3,900-$19,000 (older basements and tight access push toward the upper end)",
            "Common issues: bowing block walls, tree-related settlement, wet basements, stair-step brick cracks",
            "Local permitting: MABCD",
            "Best first step: inspection with floor elevations and wall deflection measurements",
        ],
        "faqs": [
            ("How much does foundation repair cost in College Hill?", "Most College Hill projects run $3,900-$19,000. Bowing basement walls cost $3,900-$14,550, pier jobs $4,400-$19,000, and drainage work is often added."),
            ("Why do College Hill homes have foundation problems?", "Age, block basements, mature trees and clay soil. Trees dry one side of the foundation, while downspouts and grading soak the other, causing differential movement."),
            ("Should I remove a mature tree to fix my foundation?", "Not necessarily. Removing a large tree can change soil moisture dramatically and cause new movement. Ask a foundation contractor and a certified arborist before removing a tree; a root barrier or watering plan may be better."),
            ("Do older Wichita homes need an engineer before repair?", "It is wise for significant movement, multiple problem areas, or major pier or wall work. An engineer's report typically costs $290-$1,400 and gives you an independent scope."),
        ],
        "related": ["basement-wall-repair-wichita", "foundation-repair-wichita", "basement-waterproofing-wichita", "foundation-repair-riverside-wichita"],
    },
    {
        "slug": "foundation-repair-riverside-wichita",
        "h1": "Foundation Repair in Riverside, Wichita",
        "title": "Foundation Repair Riverside Wichita | Basements, Water & Clay",
        "desc": "Foundation repair in Riverside, Wichita: older homes near the Arkansas River, block basements, shallow groundwater, clay soil, costs and contractor questions.",
        "quick": "Foundation repair in Riverside typically costs $3,900 to $19,000, with bowing basement walls $3,900-$14,550 and pier jobs $4,400-$19,000. Homes near the Arkansas River often deal with shallow groundwater, older block foundations and drainage issues on top of clay movement.",
        "paras": [
            "Riverside sits along the Arkansas River just northwest of downtown Wichita. Many homes were built in the early 1900s and have block basements, mature trees and older drainage. The river valley also means sand, gravel and clay layers that hold water differently than the upland clay.",
            "The combination of wet soil against a block wall and seasonal clay movement makes bowing walls, damp basements and settlement common. Repairs often need both structural stabilization and water control, and contractors should check window wells, downspouts and grading carefully.",
        ],
        "facts": [
            "Typical repair range: $3,900-$19,000",
            "Common issues: bowing block walls, wet basements, shallow groundwater, tree-related settlement",
            "Local permitting: MABCD",
            "Best first step: inspection with wall measurements and drainage review",
        ],
        "faqs": [
            ("How much does foundation repair cost in Riverside?", "Most Riverside projects run $3,900-$19,000. Wall stabilization is $3,900-$14,550, pier jobs are $4,400-$19,000, and basement waterproofing is $3,000-$10,000."),
            ("Why are Riverside basements often wet?", "Older block foundations, shallow groundwater near the river and surface water from downspouts and grading. Block walls are porous and the cove joint is a common leak point."),
            ("Can I waterproof a basement without fixing a bowing wall?", "You can, but the wall still needs structural evaluation. Water pressure is often part of what is pushing the wall in, so drainage and structural repair are usually combined."),
            ("Who should inspect a Riverside basement?", "A local foundation and waterproofing contractor with experience in older block basements. Get a written scope that separates wall repair, drainage and any pier work."),
        ],
        "related": ["basement-wall-repair-wichita", "basement-waterproofing-wichita", "foundation-repair-wichita", "foundation-repair-college-hill-wichita"],
    },
    {
        "slug": "foundation-repair-delano-wichita",
        "h1": "Foundation Repair in Delano, Wichita",
        "title": "Foundation Repair Delano Wichita | Old Homes, Water & Clay Soil",
        "desc": "Foundation repair in Delano, Wichita: older homes near the river, block foundations, drainage, clay soil, typical costs and what to ask a contractor.",
        "quick": "Foundation repair in Delano typically costs $3,900 to $19,000, with basement wall repair $3,900-$14,550 and pier jobs $4,400-$19,000. Delano's older homes near the Arkansas River often have block basements, shallow groundwater and drainage issues.",
        "paras": [
            "Delano is a historic neighborhood west of downtown Wichita near the Arkansas River. Many homes and buildings date to the early 1900s or earlier, with block or stone foundations, mature trees and tight lots. The river valley's sand and gravel layers can hold water near foundations.",
            "Common problems include damp basements, bowing block walls, cracks in plaster and brick, and settlement from trees or drainage. Because lots are tight and homes are old, repairs may need careful access planning and an engineer's review for major work.",
        ],
        "facts": [
            "Typical repair range: $3,900-$19,000",
            "Common issues: wet basements, bowing block walls, plaster cracks, tree-related settlement",
            "Local permitting: MABCD",
            "Best first step: inspection with wall measurements and drainage review",
        ],
        "faqs": [
            ("How much does foundation repair cost in Delano?", "Most Delano projects run $3,900-$19,000. Wall stabilization is $3,900-$14,550, pier jobs $4,400-$19,000, and waterproofing is $3,000-$10,000."),
            ("Why do Delano homes have foundation issues?", "Age, block foundations, river-valley groundwater, mature trees and clay soil. Water is the most common driver of both wall movement and basement leaks."),
            ("Can a foundation contractor work on a tight Delano lot?", "Yes, but access affects cost and method. Interior wall anchors, carbon fiber straps or steel bracing may be used where exterior excavation is impractical."),
            ("Do I need a permit for foundation repair in Delano?", "Permits and contractor licensing in Wichita and Sedgwick County go through MABCD. Ask your contractor to confirm the permit requirement for your scope."),
        ],
        "related": ["basement-wall-repair-wichita", "basement-waterproofing-wichita", "foundation-repair-wichita", "foundation-repair-riverside-wichita"],
    },
    {
        "slug": "foundation-repair-east-wichita",
        "h1": "Foundation Repair in East Wichita",
        "title": "Foundation Repair East Wichita | Slab Homes, Clay & Costs",
        "desc": "Foundation repair in East Wichita: slab-on-grade homes, clay soil movement, typical costs, common signs and how to get a free inspection.",
        "quick": "Foundation repair in East Wichita typically costs $3,000 to $15,000, with crack injection $240-$760 and pier jobs $4,400-$19,000. East Wichita's 1950s-1990s slab-on-grade subdivisions on clay most often need crack repair, slab lifting and targeted piers.",
        "paras": [
            "East Wichita includes neighborhoods like College Hill's eastern edge, Eastborough, and the subdivisions that spread east after World War II. Many homes are slab-on-grade or have shallow crawl spaces, and the clay soil moves with the seasons.",
            "Common signs are cracks across garage and patio slabs, cracks at door and window corners, sticking doors in dry weather, and uneven driveways. Because many lots have mature trees and irrigation systems, one side of the slab can dry or soak faster than the other.",
        ],
        "facts": [
            "Typical repair range: $3,000-$15,000",
            "Common issues: slab cracks, settled driveways and patios, sticking doors, tree-related movement",
            "Local permitting: MABCD",
            "Best first step: free inspection with floor elevations and photos",
        ],
        "faqs": [
            ("How much does foundation repair cost in East Wichita?", "Most East Wichita jobs run $3,000-$15,000. Crack injection is $240-$760, slab lifting $485-$1,800 per section, and pier jobs $4,400-$19,000."),
            ("Why do East Wichita slabs crack?", "Expansive clay, tree roots and irrigation that wets one side of the slab more than the other. The wet-dry cycle causes differential movement."),
            ("Should I water my foundation in a drought?", "Even watering can help keep the clay from shrinking away from the slab. Use a soaker hose a couple of feet from the foundation and avoid flooding one spot. Ask a local contractor for a schedule that fits your soil and drainage."),
            ("How do I choose a foundation contractor in East Wichita?", "Get two or three written quotes, ask for floor elevations and a pier layout, confirm MABCD licensing and insurance, and compare warranty terms."),
        ],
        "related": ["foundation-repair-wichita", "slab-foundation-repair-wichita", "concrete-leveling-wichita", "foundation-repair-college-hill-wichita"],
    },
]

ANSWER_PAGES = [
    {
        "slug": "signs-of-foundation-problems-wichita",
        "h1": "Signs of Foundation Problems in Wichita Homes",
        "title": "Signs of Foundation Problems Wichita | 12 Warning Signs & What to Do",
        "desc": "The signs of foundation problems in Wichita homes: stair-step brick cracks, sticking doors, sloping floors, bowing basement walls, and which signs are urgent.",
        "quick": "The most reliable signs of a foundation problem in Wichita are stair-step cracks in brick veneer, diagonal cracks at door and window corners, doors that stick only in dry or wet weather, sloping floors, and horizontal cracks or bowing in a basement wall. One isolated hairline crack is often cosmetic; several signs together, or any sign that is changing, deserve an inspection.",
        "paras": [
            "Wichita's clay soil moves with the seasons, so some movement is normal. The question is whether the movement is differential and active. A house that settles evenly rarely cracks; a house where one corner drops while another holds will show cracks, sticking doors and sloping floors.",
            "Walk the house once a season and take dated photos. That record is the most useful thing you can bring to an inspection because it shows whether a crack is stable or growing.",
        ],
        "sections": [
            ("Exterior signs", [
                "Stair-step cracks in brick or block veneer, especially ones wider at one end or that follow the mortar joints toward a corner. Vertical cracks in the foundation wall, spalling or crushed brick, and a visible gap between the foundation and the siding or trim.",
                "Also look at grading and downspouts: soil that slopes toward the house, downspouts that discharge at the foundation, and low spots that hold water are both causes and clues.",
            ]),
            ("Interior and basement signs", [
                "Diagonal cracks from door and window corners, doors and windows that stick or rack, floors that slope, and gaps at baseboards or crown molding. In the basement, horizontal cracks, a wall that is bowing inward, damp patches, white efflorescence and weeping tie-rod holes.",
                "Cracks in drywall that appear in the same place every year may be seasonal movement; cracks that grow, or are accompanied by a sloping floor, are more concerning.",
            ]),
        ],
        "faqs": [
            ("What is the first sign of foundation problems?", "Often it is a door or window that starts sticking, or a stair-step crack in brick veneer. Cracks at door and window corners and sloping floors are also common early signs."),
            ("When should I worry about foundation cracks?", "Worry when a crack is wider than about 1/8 inch, has a vertical offset, is horizontal in a basement wall, or is growing. Get an inspection if several signs appear together."),
            ("Can foundation problems fix themselves?", "No. Seasonal movement may pause, but differential settlement and bowing walls generally get worse over time if the cause is not addressed. Early repair is usually cheaper."),
            ("Who should I call for a foundation inspection in Wichita?", "Call a licensed local foundation contractor for a free inspection with floor elevations. For significant movement or a large proposed repair, hire an independent structural engineer."),
        ],
        "related": ["foundation-inspection-wichita", "foundation-repair-wichita", "why-wichita-foundations-crack-clay-soil", "basement-wall-repair-wichita"],
    },
    {
        "slug": "why-wichita-foundations-crack-clay-soil",
        "h1": "Why Wichita Foundations Crack: Clay Soil Explained",
        "title": "Why Wichita Foundations Crack | Expansive Clay Soil Guide",
        "desc": "Why Wichita foundations crack: loess clay over Wellington Formation shale, shrink-swell movement, freeze-thaw, trees, downspouts and what homeowners can control.",
        "quick": "Wichita foundations crack mainly because the city sits on expansive clay and silt that shrinks in summer drought and swells when it rains. Add about 103 freezing nights a year, mature trees that dry one side of the house, and downspouts that soak the other, and the footing moves unevenly. That differential movement is what cracks walls and floors.",
        "paras": [
            "The Kansas Geological Survey describes a blanket of Pleistocene loess — wind-blown clay and silt — commonly 10 to 30 feet thick over the Wellington Formation shale under much of Wichita. USDA soil surveys classify local soils like Goessel and Rosehill silty clay as Vertisols with high shrink-swell potential and slow water movement.",
            "Clay shrinks as it dries and swells as it wets. A long hot summer pulls moisture out of the top several feet, the clay shrinks, and the footing drops. Then rain returns, the clay swells, and the ground beside a basement wall pushes harder. Wichita's freeze-thaw cycle in the top foot or two adds another direction of movement.",
        ],
        "sections": [
            ("What makes it worse around one house", [
                "Trees: a mature maple, oak or elm draws a lot of water from the clay on one side of the house every summer, so that side dries and settles more than the far side.",
                "Downspouts and grading: a roof sheds thousands of gallons a year. A downspout that ends at the foundation soaks one wall; backfill that settles tips the yard toward the house.",
                "Sprinklers and plumbing leaks: a zone that soaks one side keeps that clay swollen while the other side shrinks. A leaking under-slab plumbing line keeps the clay permanently wet and can cause heave.",
            ]),
            ("What homeowners can control", [
                "Extend downspouts 6-10 feet from the house, grade soil away from the walls, keep sprinklers off the foundation, and water evenly in a drought rather than flooding one spot. Keep new trees away from the house and consider a root barrier for a big tree close to the foundation.",
                "These steps do not fix a wall that has already moved, but they slow the cycle and help a repair last. MABCD also requires a Plasticity Index soil test before new habitable foundations in Sedgwick County because of how expansive the local clay is.",
            ]),
        ],
        "faqs": [
            ("Is Wichita soil really that bad for foundations?", "Yes. Much of the metro sits on expansive clay and silt with high shrink-swell potential. The wet-dry and freeze-thaw cycles move footings, especially where water is concentrated on one side of a house."),
            ("Why does my neighbor's house not have cracks?", "The clay depth, depth to shale, tree cover, drainage and construction details differ from lot to lot. Two houses on the same street can sit on different soil profiles."),
            ("Does watering my foundation help?", "Even watering during drought can reduce shrink-swell movement. Use a soaker hose a couple of feet from the foundation, avoid flooding one spot, and keep sprinklers off the walls."),
            ("Is foundation repair permanent in Wichita?", "A properly designed pier or wall repair can last decades, but it works best when drainage and water sources are corrected. If the soil keeps moving unevenly, even a good repair can be stressed."),
        ],
        "related": ["foundation-repair-wichita", "signs-of-foundation-problems-wichita", "concrete-leveling-wichita", "foundation-inspection-wichita"],
    },
    {
        "slug": "does-homeowners-insurance-cover-foundation-repair-kansas",
        "h1": "Does Homeowners Insurance Cover Foundation Repair in Kansas?",
        "title": "Does Insurance Cover Foundation Repair in Kansas? | What to Know",
        "desc": "Kansas homeowners insurance and foundation repair: why earth movement and settlement are usually excluded, what may be covered, and how to file a claim.",
        "quick": "Standard Kansas homeowners insurance usually does not cover foundation repair caused by earth movement, settlement, shrinkage or gradual water seepage. It may cover sudden damage from a burst pipe, a sewer backup (if endorsed), or a fire. Read your policy and ask your agent before assuming coverage.",
        "paras": [
            "Most Kansas homeowners policies exclude damage from earth movement, including settlement, shrinking, bulging or expansion of soil. That exclusion covers the majority of Wichita foundation problems because they are driven by clay movement and drainage.",
            "Insurance may respond to sudden, accidental water damage from a burst pipe, appliance failure or sewer backup if you have the endorsement. It generally does not pay to fix the foundation itself, though it may cover resulting interior damage in some cases.",
        ],
        "sections": [
            ("What may be covered", [
                "Sudden water damage from a burst pipe or water heater, if the policy covers the resulting damage. Sewer or drain backup only if you added the endorsement. Fire or impact damage from a vehicle or fallen tree.",
                "Some policies may cover foundation repair if it is necessary to access a covered plumbing leak, but the foundation movement itself is usually excluded. Ask your adjuster specifically what is covered.",
            ]),
            ("What to do if you think you have a claim", [
                "Take dated photos and video before moving anything, stop the water if you can, and call your agent promptly. Keep receipts for emergency mitigation. Ask the adjuster for the policy language they are relying on.",
                "If the cause is a plumbing leak, a foundation contractor and a plumber should document whether the leak is under the slab and whether it caused heave or settlement. That documentation can help the claim.",
            ]),
        ],
        "faqs": [
            ("Does homeowners insurance cover foundation cracks in Kansas?", "Usually not when the cause is earth movement, settlement or gradual seepage. Sudden water damage from a burst pipe may be covered, but the foundation repair itself is often excluded."),
            ("What if a plumbing leak caused the foundation problem?", "Coverage depends on your policy. A sudden burst pipe may be covered; a slow leak that has moved soil over time is often excluded. Document the leak and ask your adjuster in writing."),
            ("Is basement water seepage covered?", "Flood and surface seepage are generally excluded from standard homeowners policies. Sewer backup may be covered only if you purchased the endorsement."),
            ("Should I still get an inspection before filing a claim?", "Yes. An inspection documents the cause and scope. If a plumber finds a sudden leak, that evidence can support a claim. If the cause is clay movement, you will know the repair is likely out of pocket."),
        ],
        "related": ["foundation-repair-cost-wichita", "foundation-inspection-wichita", "foundation-repair-wichita", "basement-waterproofing-wichita"],
    },
    {
        "slug": "do-i-need-permit-foundation-repair-wichita",
        "h1": "Do I Need a Permit for Foundation Repair in Wichita?",
        "title": "Foundation Repair Permit Wichita | MABCD Rules & Contractor Licensing",
        "desc": "Wichita foundation repair permits and licensing: MABCD handles permits and contractor licensing, classes A-D, $300k insurance, and what to ask before work starts.",
        "quick": "Permits and contractor licensing for foundation repair in Wichita and Sedgwick County come from MABCD, the Metropolitan Area Building and Construction Department. MABCD says changes to a house need a permit, so ask your contractor to confirm in writing whether your repair requires one before work starts.",
        "paras": [
            "MABCD is the joint city-county building department for Wichita and Sedgwick County. It handles building permits and licenses contractors in classes A-D. Its permit page says changes to a house need a permit, though it does not name foundation repair specifically, so the scope of work determines the answer.",
            "MABCD licensing requires at least $300,000 in general liability insurance and does not accept licenses from other jurisdictions. That is a useful filter when you are comparing Wichita contractors.",
        ],
        "sections": [
            ("What to ask your contractor", [
                "Ask for the MABCD license number and a current certificate of insurance. Ask whether the permit is included in the quote and who pulls it. Ask whether the scope includes engineering, inspection and final restoration.",
                "If a contractor says no permit is needed, ask them to confirm that in writing with the specific scope of work. A short email is enough.",
            ]),
            ("Why permits and licensing matter", [
                "A permit creates an inspection record and helps ensure the work meets local standards. Licensing and insurance protect you if something goes wrong or a worker is injured. Kansas leaves contractor licensing to cities and counties, so Wichita's local rules are the ones that apply.",
                "If you are selling the house, permit records and an engineer's letter can make the repair easier for a buyer's lender and inspector to accept.",
            ]),
        ],
        "faqs": [
            ("Who issues foundation repair permits in Wichita?", "MABCD, the Metropolitan Area Building and Construction Department, handles permits for Wichita and Sedgwick County."),
            ("Does foundation repair always need a permit in Wichita?", "Not necessarily. MABCD says changes to a house need a permit, and whether a specific foundation repair requires one depends on the scope. Ask your contractor to confirm with MABCD before work starts."),
            ("Are foundation contractors licensed in Kansas?", "Kansas leaves contractor licensing to cities and counties. In Wichita and Sedgwick County, MABCD licenses contractors in classes A-D and requires at least $300,000 in general liability insurance."),
            ("How do I check a contractor's license?", "Ask for the MABCD license number and insurance certificate, and verify them with MABCD. Also check the company's Google reviews and ask for local references."),
        ],
        "related": ["foundation-repair-wichita", "foundation-inspection-wichita", "foundation-repair-warranty-guide", "foundation-repair-cost-wichita"],
    },
    {
        "slug": "how-long-does-foundation-repair-take",
        "h1": "How Long Does Foundation Repair Take?",
        "title": "How Long Does Foundation Repair Take? | Wichita Timelines",
        "desc": "How long foundation repair takes in Wichita: crack injection hours, piers 1-3 days, wall anchors 1 day, drainage 1-3 days, plus curing and inspection timing.",
        "quick": "Most Wichita foundation repairs take one to three days on site. Crack injection takes a few hours, carbon fiber straps or wall anchors often take one day, a typical 6-8 pier job takes one to three days, and full underpinning with drainage can take three to seven days. Engineered repairs may need extra time for inspections and concrete cure.",
        "paras": [
            "The timeline depends on the repair method and how much of the house is affected. A single crack is a short visit; a full perimeter pier system with drainage and restoration is a multi-day project.",
            "Weather, access, permits and whether the basement is finished can all add time. Ask your contractor for a written schedule with start date, work days, inspection dates and restoration.",
        ],
        "sections": [
            ("Typical timelines by repair", [
                "Crack injection: 1-3 hours per crack, usable the same day. Carbon fiber straps: usually one day. Wall anchors: one to two days depending on the number of anchors and exterior access.",
                "Steel or helical piers: one to three days for a typical residential job. Full perimeter underpinning: three to seven days. Interior drainage and sump: one to three days. Exterior waterproofing: three to seven days including backfill and restoration.",
            ]),
            ("What can delay the job", [
                "Permit approval, utility locates, weather, concrete cure time, and discovery of unexpected obstructions or deeper-than-expected bearing depth. Ask how the contract handles extra days or extra piers.",
                "After the work, ask for a post-repair floor elevation reading and a written warranty. Wait to finish basement walls or flooring until the repair has had time to settle and any concrete has cured.",
            ]),
        ],
        "faqs": [
            ("How long does a pier installation take?", "A typical Wichita residential pier job with 6-8 piers takes one to three days on site. Larger or full-perimeter jobs take longer."),
            ("Can I stay in my house during foundation repair?", "Yes in most cases. Crews work from the exterior or in the basement, and you can usually remain home. Follow the contractor's instructions about areas to avoid."),
            ("How long before I can finish my basement after repair?", "Wait until concrete and repair materials have cured and the contractor confirms the work is complete. Ask your contractor for a specific timeline based on the method used."),
            ("How soon can I use my driveway after slab lifting?", "Polyjacking cures quickly, often within an hour, while mudjacking and concrete repairs need longer. Ask your contractor for the exact cure time before driving on it."),
        ],
        "related": ["foundation-repair-wichita", "steel-pier-foundation-repair-wichita", "basement-wall-repair-wichita", "foundation-inspection-wichita"],
    },
    {
        "slug": "foundation-repair-warranty-guide",
        "h1": "Foundation Repair Warranty Guide for Wichita Homeowners",
        "title": "Foundation Repair Warranty Guide | What to Check Before Signing",
        "desc": "How to read a Wichita foundation repair warranty: lifetime vs 25-year terms, transferability, what is covered, exclusions, and questions to ask before signing.",
        "quick": "Wichita foundation warranties commonly range from 25 years to lifetime on piers, anchors and carbon fiber, but the terms matter more than the headline. Check whether the warranty covers re-adjustment only or also cosmetic damage, whether it is transferable, what voids it, and whether it is backed by a company likely to still be in business.",
        "paras": [
            "A warranty is only valuable if the company is still around and the terms cover the failure you actually have. Many Wichita contractors advertise lifetime warranties on pier systems, but the fine print often limits coverage to re-adjustment, excludes cosmetic cracks, and requires the homeowner to maintain drainage.",
            "Read the warranty before you sign the contract, not after. Ask for a sample copy and compare the scope, exclusions, transferability and claim process across your quotes.",
        ],
        "sections": [
            ("What to look for", [
                "Coverage: does it cover the piers or anchors themselves, the lift, re-adjustment, labor and materials? Does it cover new cracks or cosmetic damage? Is there a cap?",
                "Transferability: can a new owner inherit the warranty? Is there a fee or notice requirement? A transferable warranty can help at resale.",
                "Exclusions: failure to maintain drainage, new plumbing leaks, tree removal or planting, additions, and acts of God are common exclusions. Ask what maintenance you must document.",
            ]),
            ("Questions to ask before signing", [
                "Who backs the warranty — the local company, a manufacturer, or a national network? How long has the company been in business? What is the claim process and response time?",
                "Get the warranty in writing with the contract and keep it with your closing documents. If you sell, ask whether the warranty transfer is automatic or requires paperwork.",
            ]),
        ],
        "faqs": [
            ("Are lifetime foundation warranties real?", "Many Wichita contractors offer 25-year to lifetime warranties, but coverage is usually limited to specific products and may exclude cosmetic damage or require maintenance. Read the terms carefully."),
            ("Is a foundation warranty transferable?", "Some are, some are not. Ask whether the warranty transfers to a new owner, whether there is a fee, and what paperwork is required."),
            ("What voids a foundation warranty?", "Common exclusions include failure to maintain drainage, new plumbing leaks, tree planting or removal near the foundation, unpermitted additions and work by others. Ask for the list in writing."),
            ("Should I choose the contractor with the longest warranty?", "Not by itself. Compare the scope, exclusions, transferability and the company's track record. A long warranty from a company that may not be around is worth less than a clear 25-year warranty from an established local firm."),
        ],
        "related": ["foundation-repair-wichita", "foundation-inspection-wichita", "do-i-need-permit-foundation-repair-wichita", "foundation-repair-cost-wichita"],
    },
]

COMPARISON_PAGES = [
    {
        "slug": "push-piers-vs-helical-piers-wichita",
        "h1": "Push Piers vs Helical Piers in Wichita: Which Is Right?",
        "title": "Push Piers vs Helical Piers Wichita | Costs, Pros & Cons",
        "desc": "Push piers vs helical piers in Wichita: cost per pier, load capacity, when each is used, installation differences, and questions to ask a foundation contractor.",
        "quick": "Steel push piers are generally better for heavy settled homes that need lifting to deep bearing soil, while helical piers are often better for lighter structures like porches, additions and garages, or sites with tight access. Push piers cost $975-$2,900 per pier in Wichita; helical piers cost $1,150-$3,050.",
        "paras": [
            "Both are deep foundation systems that transfer the weight of a structure past weak clay to firmer soil. The difference is how they are installed and how much load they can carry.",
            "Push piers are driven hydraulically against the footing until refusal or a target load; helical piers are screwed in until a target torque. A contractor should choose based on the structure's load, access and soil conditions, not habit.",
        ],
        "table_rows": [
            ("Typical Wichita cost per pier", "$975 - $2,900 (typical $1,450)", "$1,150 - $3,050 (typical $1,750)"),
            ("Best for", "Heavy settled homes needing lift to deep bearing", "Lighter structures, additions, porches, tight access"),
            ("Installation", "Hydraulically driven steel sections", "Screwed steel shaft with helical blades"),
            ("Lift capability", "High; can lift the structure", "Moderate; limited lift"),
            ("Warranty", "Often 25-year to lifetime", "Often 25-year to lifetime"),
        ],
        "sections": [
            ("Choose push piers when...", [
                "The house is heavy, a main wall or corner has settled significantly, and the contractor needs to reach deep bearing and lift the structure back toward level. Push piers are the standard choice for main-house settlement in Wichita's clay.",
            ]),
            ("Choose helical piers when...", [
                "The structure is lighter — a porch, stoop, garage, deck, addition or crawl-space support — or access is too tight for a large rig. Helical piers are also common as helical tiebacks for wall stabilization.",
            ]),
        ],
        "faqs": [
            ("Are push piers or helical piers stronger?", "Push piers are generally used for heavier loads and lifting main structures. Helical piers can carry significant loads too but are often chosen for lighter structures and tight access."),
            ("How much does each cost in Wichita?", "Push piers run $975-$2,900 per pier installed; helical piers run $1,150-$3,050. A typical 6-8 pier job is $4,400-$19,000."),
            ("Can I use helical piers for a house foundation?", "Yes, in some cases. Your contractor should evaluate the load and soil and explain why one system is appropriate for your house."),
            ("Which lasts longer?", "Both steel systems are designed to last the life of the structure when properly installed. The warranty and the contractor's installation quality matter more than the type."),
        ],
        "related": ["steel-pier-foundation-repair-wichita", "helical-pier-installation-wichita", "pier-cost-wichita", "foundation-repair-wichita"],
    },
    {
        "slug": "mudjacking-vs-polyjacking-wichita",
        "h1": "Mudjacking vs Polyjacking in Wichita: Cost & Best Uses",
        "title": "Mudjacking vs Polyjacking Wichita | Costs, Pros & Cons",
        "desc": "Mudjacking vs polyjacking in Wichita: cost per 100 sq ft, cure time, void size, weight and best uses for driveways, sidewalks, patios and garage slabs.",
        "quick": "Mudjacking is usually cheaper per square foot ($295-$670 per 100 sq ft) but heavier and slower to cure; polyjacking ($790-$2,400 per 100 sq ft) uses lighter expanding foam, cures fast and works better for smaller voids and tighter access. Both lift concrete over a void; neither fixes weak deep soil.",
        "paras": [
            "Both methods inject material under a settled slab to fill a void and lift the concrete. The difference is the material: a sand-cement slurry for mudjacking, expanding polyurethane foam for polyjacking.",
            "Wichita's clay soils create voids under driveways, sidewalks, patios and garage floors. The right choice depends on the size of the void, the slab, access and budget.",
        ],
        "table_rows": [
            ("Cost per 100 sq ft", "$295 - $670", "$790 - $2,400"),
            ("Material", "Sand-cement slurry", "Expanding polyurethane foam"),
            ("Weight added", "Heavy", "Very light"),
            ("Cure time", "Longer; keep weight off for a day or more", "Fast; often usable within an hour"),
            ("Best for", "Larger voids, budget projects", "Smaller voids, tight access, fast turnaround"),
        ],
        "sections": [
            ("When mudjacking wins", [
                "Larger voids, deeper fills and budget-sensitive projects. It has been used for decades and is widely available in Wichita.",
            ]),
            ("When polyjacking wins", [
                "Smaller voids, slabs where added weight is a concern, tight access, and projects where fast cure matters. Foam also does not wash out as easily.",
            ]),
        ],
        "faqs": [
            ("Is polyjacking worth the extra cost?", "It can be for small voids, tight access or fast turnaround. For larger voids and budget projects, mudjacking may be sufficient."),
            ("How long before I can drive on the slab?", "Polyjacking often allows use within an hour; mudjacking needs longer. Ask your contractor for the specific cure time."),
            ("Do both methods last?", "They can last years if the soil and drainage problem is addressed. If water keeps washing out or swelling the soil, the slab can settle again."),
            ("Can either fix a foundation?", "These methods lift slabs over voids. They are not a substitute for deep piers when the soil under a footing is weak or the house has settled significantly."),
        ],
        "related": ["concrete-leveling-wichita", "slab-foundation-repair-wichita", "foundation-repair-wichita", "why-wichita-foundations-crack-clay-soil"],
    },
    {
        "slug": "repair-vs-replace-foundation",
        "h1": "Foundation Repair vs Replace: How to Decide",
        "title": "Foundation Repair vs Replace | Costs, Signs & Decision Guide",
        "desc": "Should you repair or replace a foundation? Compare costs, signs that repair is enough, when replacement makes sense, and questions to ask a Wichita contractor.",
        "quick": "Repair is usually the right choice when the foundation is structurally sound and the problem is settlement or wall movement that piers, anchors or drainage can fix. Replacement may make sense when the foundation is severely deteriorated, crumbling or beyond repair, but it costs far more and is rare. Get an independent engineer's opinion before considering replacement.",
        "paras": [
            "Most Wichita foundation problems are movement problems, not deterioration problems. Clay shrinks and swells, footings settle, basement walls bow — and those are repairable with piers, anchors, straps and drainage.",
            "Full replacement is expensive, disruptive and usually unnecessary. It may be considered when the foundation is crumbling, badly cracked through the wall, or has failed in multiple areas beyond economical repair. Even then, an engineer's report should confirm it.",
        ],
        "table_rows": [
            ("Typical cost", "Piers $4,400-$19,000; wall repair $3,900-$14,550; crack injection $240-$760", "Full replacement is a major construction project, typically far more expensive"),
            ("Disruption", "1-7 days, often no need to move out", "Weeks to months; often requires moving out"),
            ("Best for", "Settlement, bowing walls, cracks, drainage", "Severely deteriorated or failed foundation"),
            ("How to decide", "Floor elevations + engineer report", "Engineer report confirming repair is not viable"),
        ],
        "sections": [
            ("Signs repair is likely enough", [
                "A foundation that is intact but has moved, a bowing wall that can be stabilized, or cracks caused by settlement. Most Wichita homes fall into this category and are repaired with piers, anchors, straps or injection.",
            ]),
            ("When replacement is discussed", [
                "Crumbling or disintegrating concrete or masonry, walls that are severely cracked through, or a foundation that has failed in several areas. Even then, get an independent structural engineer's opinion and a second contractor quote before committing.",
            ]),
        ],
        "faqs": [
            ("Is it cheaper to repair or replace a foundation?", "Repair is almost always cheaper. Pier and wall repairs typically cost thousands, while full replacement is a major project costing far more."),
            ("Can a cracked foundation be repaired?", "Yes, most cracks can be injected or stabilized. Whether repair is enough depends on the cause and extent of movement."),
            ("Do I need an engineer to decide?", "For a major repair or any replacement discussion, yes. An engineer's report typically costs $290-$1,400 and gives you an independent opinion."),
            ("Will repair add value to my home?", "A documented repair with a warranty and engineer's letter can make a home easier to sell. Undocumented or cosmetic fixes may raise questions during a buyer's inspection."),
        ],
        "related": ["foundation-repair-wichita", "foundation-inspection-wichita", "foundation-repair-cost-wichita", "foundation-repair-warranty-guide"],
    },
    {
        "slug": "wall-anchors-vs-carbon-fiber-straps",
        "h1": "Wall Anchors vs Carbon Fiber Straps for Basement Walls",
        "title": "Wall Anchors vs Carbon Fiber Straps | Bowing Basement Wall Fixes",
        "desc": "Wall anchors vs carbon fiber straps for bowing basement walls: costs, when each works, whether anchors can pull a wall back, and what to ask a Wichita contractor.",
        "quick": "Carbon fiber straps ($340-$960 per strap) stabilize a wall where it is and are best for minor to moderate bowing that has stopped moving. Wall anchors ($585-$1,900 per anchor) can pull a wall back toward its original position and suit walls that have moved more. Both need drainage correction to last.",
        "paras": [
            "Bowing basement walls are common in Wichita's older block basements, where wet clay pushes against the wall. The repair choice depends on how far the wall has moved and whether it is still moving.",
            "Carbon fiber straps are bonded to the interior face of the wall and hold it in place. Wall anchors connect an exterior anchor plate to an interior plate through the wall and can be tightened over time to recover some movement.",
        ],
        "table_rows": [
            ("Cost", "$340 - $960 per strap", "$585 - $1,900 per anchor"),
            ("Typical wall job", "4-8 straps, $3,500-$7,500", "4-8 anchors, $6,500-$14,000"),
            ("Can pull wall back?", "No; stabilizes in place", "Yes, can recover some movement"),
            ("Best for", "Minor to moderate bowing that has stopped", "Walls that have moved more and need recovery"),
            ("Exterior access", "Not needed", "Needed for anchor plates"),
        ],
        "sections": [
            ("Carbon fiber straps: pros and limits", [
                "Fast, no yard excavation, relatively low cost, and effective at stabilizing a wall that has stopped moving. They do not pull the wall back, so they are not the right choice for a wall that is still moving significantly.",
            ]),
            ("Wall anchors: pros and limits", [
                "Anchors can recover some wall position and are stronger for significant movement, but they need exterior access and cost more. Tight lots or landscaping can make anchors impractical, in which case steel bracing or carbon fiber may be used.",
            ]),
        ],
        "faqs": [
            ("Which is better for a bowing basement wall?", "It depends on how far the wall has moved. Carbon fiber is good for minor, stable bowing; wall anchors are better for larger movement where recovery is needed."),
            ("How much do carbon fiber straps cost?", "About $340-$960 per strap installed, with most walls needing 4-8 straps, so $3,500-$7,500 per wall."),
            ("How much do wall anchors cost?", "About $585-$1,900 per anchor installed, with most walls needing 4-8 anchors, so $6,500-$14,000 per wall."),
            ("Do I still need to fix drainage?", "Yes. Water pressure is usually part of what pushed the wall in. Fixing downspouts, grading and drainage helps the structural repair last."),
        ],
        "related": ["basement-wall-repair-wichita", "basement-wall-repair-cost-wichita", "basement-waterproofing-wichita", "foundation-repair-wichita"],
    },
]

AREAS = [
    ("Derby, KS", "foundation-repair-derby-ks"),
    ("Andover, KS", "foundation-repair-andover-ks"),
    ("Maize, KS", "foundation-repair-maize-ks"),
    ("Bel Aire, KS", "foundation-repair-bel-aire-ks"),
    ("Park City, KS", "foundation-repair-park-city-ks"),
    ("Haysville, KS", "foundation-repair-haysville-ks"),
    ("Valley Center, KS", "foundation-repair-valley-center-ks"),
    ("Goddard, KS", "foundation-repair-goddard-ks"),
    ("College Hill", "foundation-repair-college-hill-wichita"),
    ("Riverside", "foundation-repair-riverside-wichita"),
    ("Delano", "foundation-repair-delano-wichita"),
    ("East Wichita", "foundation-repair-east-wichita"),
]
