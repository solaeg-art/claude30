# Initiative brief

> Author: business analyst. Gate 1 framing for I-002, the farm planner split
> from I-001, reworked on 2026-12-11 after komy reopened Gate 1
> (MANIFEST.md Invalidations row 2026-12-11T07:57:47Z, receipt
> user-turn:2026-12-11/Yes, reopen). Every statement traces to a source in
> `01-stakeholders.md` (SRC-), a recorded question (Q-), or a question
> proposed in this rework (PQ-118 to PQ-134, listed in full under
> "Questions raised by the Gate 1 rework"; the lead assigns the Q- id when
> it records them). Older proposed questions (PQ-NN up to PQ-115) are listed
> in `02-requirements.md`. Nothing here is decided by the analyst. Open items
> stay `unknown`. `02-requirements.md` and later drafts are NOT yet reworked;
> where this brief and they disagree, this brief records komy's newer
> answers and the requirements rework follows after this brief is approved.

## What changed in this rework (2026-12-11)
komy reopened Gate 1 and answered five questions (MANIFEST.md Questions,
all with receipt user-turn:2026-12-11):
- **Birds (Q-006, re-answered):** layers (eggs), broilers (meat) and
  improved kienyeji, not layers only.
- **Inputs (Q-115):** length, width and budget are free manual entries, not
  fixed bands or limits. The planner advises honestly instead of refusing.
- **What the farmer gets (Q-116):** a space check, a budget check, a profit
  estimate and a step-by-step roadmap, as a full mini business plan:
  drawing, space check, budget check, costs and profit as ranges, roadmap,
  and rent versus build. Prices are shown as ranges only.
- **House picture (Q-117):** both our own exact labelled drawing and a
  picture from an AI picture service, and the AI picture may carry labels.
  This changes the earlier rule that Anthropic's Claude is the only AI
  service (CON-003). Before choosing, komy was told that each picture costs
  money per plan, that farm sizes go to one more company, and that labels in
  AI pictures are sometimes wrong.
- **Who checks the numbers (Q-030 and Q-075, re-answered):** for now,
  published sources plus a clear "estimate only" warning instead of re-checks
  by the vet or livestock officer and the fundi or quantity surveyor; a
  qualified checker is added later; komy accepts the risk.

From the lead's dispatch of 2026-12-11 (komy's message is not stored in the
repository; recording it as evidence is proposed, see "Limits of this
rework"): komy wants the house drawing "more appealing and making sense",
like a labelled 3D-style drawing of a poultry house showing a corrugated
iron roof, ridge beam, wooden frame, galvanized mesh walls, a dwarf block
wall, a mesh door, a footbath, a water tank, feed bags and the overall size
(for example 10 m x 5 m). komy's reference was a Ghanaian "Classic Farms"
poultry business plan for 2,000 layers, comparing a rented and a
self-built scenario with cost tables and a conclusion.

## Requester and context
komy, the solo owner of the existing Kenya poultry group-buying platform,
holds all six capacities for I-002 (sponsor, product-owner, architect,
data-owner, risk-owner, delivery-rep), confirmed "for this I-002 too, as for
I-001 confirmed" (SRC-003). komy is non-technical and works from a tablet
(SRC-008). The data handling policy is the project default (SRC-004). The
idea was first raised inside I-001 and moved here by the sponsor's split
(SRC-005). I-001 (public blog and web academy) is a separate initiative and
is not changed by this one (SRC-005).

## Problem
In the owner's words (SRC-001): "what i need to do about the design of the
poultry is to have a AI service". As restated by the lead (SRC-001): the
farmer adds the information he has (the size of the area he can build on,
his money and other inputs) and the system prepares a design and plan for
him to start, including the full roadmap by AI. A preliminary plan comes
first; once the farmer confirms it, a fuller final design follows, with the
warning "we are not responsible for any failures in the implementation"
(Q-001, SRC-002).

Restated plainly, with komy's 2026-12-11 answers: a farmer in Kenya who
wants to start or grow a poultry business keeps layers, broilers or improved
kienyeji (Q-006). He knows roughly how much land he has and how much money,
but not what to build, what it will cost, whether it can make money, or in
what order to do things. komy wants a free public web page where the farmer
types the length and width of his land and his budget freely (Q-115),
answers a few other questions, and gets back an honest opinion and a mini
business plan (Q-116):
- **Space check:** does the land fit the house and the other places he
  needs, and if not, what would fit;
- **Budget check:** is the money enough, and if not, what it would take;
- **Money:** setup costs, running costs per month, an income range and a
  profit range, prices shown as ranges only;
- **Rent versus build:** a comparison of renting against building (what
  "rent" means is open, PQ-121);
- **Roadmap:** the steps to start, in order;
- **Drawings:** our own exact labelled drawing of the house, plus an AI
  picture of it, which may carry labels (Q-117).

The numbers come from published sources, and every plan says clearly that
it is an estimate only; a qualified checker comes later (Q-030, Q-075).
Whether the two steps (preliminary, then final after the farmer confirms,
Q-001) stay, and which parts go in each, is open (PQ-119).

It is an add-on: the SMS group-buying platform stays as it is, apart from a
"Farm planner" link on the public front page and a tab for signed-in roles
(Q-019, Q-029). "Free", "public", "any farmer in Kenya", "add-on" and
"group buying unchanged" first came from the owner's confirmation of the
combined idea in I-001, before the split (SRC-001), and komy has confirmed
them for I-002 (Q-034, SRC-026). The whole planner is in English and
Swahili (Q-015, SRC-025).

Evidence and its limits: before the split, komy answered the question "who
struggles today without such plans" with "Farmers ask me weekly" (SRC-006;
confidence medium: komy's own observation, no count, no list of topics).
What farmers do today instead and what goes wrong for them are `unknown`
(Q-014). Published market evidence (SRC-062, confidence low) names feed
cost, disease, brokers setting prices, chick shortages and little access to
credit and training as smallholders' main difficulties; it does not show
how many farmers would use a planner, and it warns that only 20 to 30 per
cent of Kenyan farmers use any digital farm tool. komy's success measure is
20 final designs a month within 3 months of launch (Q-013, SRC-020, read
back and confirmed, SRC-029); whether it still fits the reworked planner is
asked with PQ-119.

What must not get worse: farmers must not lose money or birds because they
trusted a number that looked exact. komy chose ranges only and a clear
"estimate only" warning for that reason (Q-116, Q-030, Q-075). The privacy,
notice, keeping, text-check, harm-pause and cost-cap rules already agreed
still hold (see "Still holds").

## Still holds
Nothing in komy's 2026-12-11 answers changes these; they stay as recorded:
- Free for farmers, public, any farmer in Kenya, add-on, group buying
  unchanged apart from the front-page link and the signed-in tab (Q-034,
  Q-019, Q-029).
- English and Swahili throughout (Q-015); the planner opens in Swahili first
  (Q-071).
- No name, phone number or exact location asked or sent anywhere; county
  only (Q-007, Q-010); no free-text box, only fixed choices and numbers
  (Q-021). A typed length, width or budget is a number, so Q-115 fits this
  rule.
- Planner answers are treated like other farmer information: notice, lawful
  basis, rights, the platform's existing privacy contact, a lawyer-checked
  written exception for an outside service handling them outside Kenya
  (Q-036, Q-037, Q-016).
- Private link; due for deletion 30 days after the farmer's last visit; no
  platform copy anywhere, backups and logs included, more than 31 days after
  it; logs keep a visitor's internet address at most 7 days (Q-003, Q-010,
  Q-022, Q-056, Q-058, Q-060).
- Anthropic's keeping and komy's confirmed notice sentence about it; the
  safeguards arrangement is never used (Q-061, Q-065, Q-066).
- The AI text check: tested on 50 bad and 50 good texts per language, every
  bad text stopped, at most 1 good text in 10 stopped, komy alerted when more
  than 1 plan in 4 is withheld in a day, payment and messaging-app words
  stopped (Q-041); "The planner is busy" when no plan can be shown (Q-020).
- The full health-tips rule: general husbandry only, no medicine, vaccine
  product, dose or diagnosis, health problems referred to a registered vet
  or para-professional (Q-011, Q-035).
- Wrong-plan reports counted; a report of harm to people or birds pauses
  new plans and final designs, holds results being written, and plans that
  used a rule later found wrong carry a notice and are remade (Q-047, Q-076,
  Q-077, Q-078, Q-079, Q-081). Who "looks" during a pause now that the vet
  comes later is open (PQ-129).
- Cost cap: komy pays, at most KES 25,000 a month; a plan starts only if it
  cannot pass the cap; every preliminary plan sets aside enough for its
  final design; komy sets the exchange rate by hand (Q-012, Q-049, Q-074,
  Q-024). Whether picture costs count in the same cap is open (PQ-125).
- Daily limits: at most 5 new plans a day per internet address and 60 a day
  overall (Q-069, Q-073).
- Layout and sizes only, no structural design, with the note to have the
  structure designed and checked by a qualified fundi or engineer (Q-009).
  How this fits the labelled house drawing komy now wants is open (PQ-122).
- No siting distances or county-approval advice; a fixed note tells the
  farmer to check with his county (Q-043). The new housing evidence found no
  numeric Kenyan setback rule either (SRC-058).
- The warning on every plan (Q-004, Q-057), Swahili by a professional
  translator, checked by a Kenyan lawyer, approved by komy (Q-042). How the
  new "estimate only" wording joins it is open (PQ-128).
- The planner goes public only once the platform's launch preconditions
  are met, including written terms with Anthropic (Q-017).
- komy sees counts and totals only, never an individual plan, except a link
  a farmer chooses to send him (Q-023, Q-048).

## Replaced or changed by komy's 2026-12-11 answers
| Earlier answer | What it said | Now |
| --- | --- | --- |
| Q-006 (first answer) | Layers only at first | Layers, broilers and improved kienyeji (Q-006 re-answered) |
| Q-032, Q-112 | Budget picked from fixed bands (the lowest band later removed) | Budget typed freely, no bands (Q-115) |
| Q-045 | Length and width in metres or feet | Still metres or feet; now free entry with no limits (Q-115) |
| FR-009 wording (Q-111, Q-113, Q-114) | Answers outside allowed ranges refused with a message | Honest advice instead of refusing (Q-115); whether a plan is still given when entries are unrealistic is open (PQ-120) |
| Q-005 | Final design has no prices | Prices and money shown as ranges only (Q-116) |
| Q-039 | Preliminary plan: one deep-litter house, sketch, feed and water, step outline | Mini business plan (Q-116); split between the two steps open (PQ-119); deep litter only for all three bird types open (PQ-123) |
| CON-003 (from Q-007) | Claude is the only AI service | Claude for text plus one AI picture service (Q-117); which company and what it receives open (PQ-124, PQ-126) |
| Q-030 | Vet or livestock officer re-checks every rule change | Published sources plus "estimate only" warning for now; checker later; komy accepts the risk |
| Q-075 | Fundi or quantity surveyor re-checks every materials and budget-table change | Same as Q-030 |
| Q-002, Q-031, Q-033, Q-040, Q-059 | Vet and fundi check the rules once before launch; "approximate" labels only on test copies | Not re-asked. The dispatch reads komy's answer as making the vet and fundi "later" checkers. Whether launch still waits for them is open (PQ-118) |

## Current state and evidence
- **A planner exists on test copies only.** At the recorded base SHA
  1756d3c the platform holds a planner area (apps/planner) with a form,
  made-up rule tables marked "UNCHECKED", an answer-limits validator that
  refuses answers outside fixed ranges, budget bands, a flat site sketch
  drawn by planner code, and a stand-in that replaces Claude on every copy
  (analyst read-only inspection with `git ls-tree` and `git show` at
  1756d3c). Production keeps the planner switched off. komy approved
  leaving it on, with no end date, on the hosted test copy (MANIFEST.md
  Approvals, handoff v018), where strangers could enter real answers.
- **Claude is wired but never called.** The Anthropic library is now a
  dependency, but the planner's client sends every request to the stand-in;
  its own comment says the real path is never reached in this slice
  (analyst inspection of apps/planner/client.py at 1756d3c).
- **Farmers today get answers from komy directly**, weekly (SRC-006;
  confidence medium). How komy answers (phone, SMS, visits) and whether any
  printed guide is used is `unknown` (Q-014).
- **Published housing norms exist but are thin** (SRC-058, confidence
  medium for floor space, house width, orientation and feeders; low for
  heights, plot layout, costs and distances). Kenyan sources agree on about
  5 adult layers or kienyeji per square metre on deep litter and about
  10 to 12 broilers per square metre in open houses; naturally ventilated
  houses no wider than about 8 to 9 m; a dwarf wall up to about 0.9 m with
  fine mesh above; a footbath at the entrance; no numeric distance from
  homes found. No official Ministry housing standard was found.
- **Published prices are low-confidence and move fast** (SRC-059,
  confidence low; SRC-060, confidence low overall, medium for chick prices,
  cement, iron sheets, minimum wage, water tariffs and retail egg prices).
  Every figure came from search excerpts, not full pages. Feed is 60 to 80
  per cent of running cost and has moved by about a quarter within a year;
  layer chick prices rose in November 2026. The researcher's worked examples
  show small, fragile margins: for example, a Sh50 drop in broiler price or
  5 more points of deaths wipes out most of the margin (SRC-059). Land lease
  figures exist (SRC-060); no price for renting a ready-built poultry house
  was found.
- **Bird performance** (feed use, laying rate, growth): partly in SRC-059;
  a fuller record (SRC-061) is research pending.
- **Market** (SRC-062, confidence low): about 71 to 72 million chickens in
  2024, about three quarters of them indigenous or improved indigenous;
  December price peaks, January egg gluts, import price shocks from Uganda,
  brokers setting prices. It lists claims the planner must not make, such as
  guaranteed profit or a fixed December rise.
- **komy's inspiration**: 14 third-party TikTok images of a 1,500-layer
  house concept, 30 m x 10 m (SRC-007; inspiration only, never reproduced),
  and now a Ghanaian "Classic Farms" 2,000-layer business plan (lead's
  dispatch; not recorded as evidence; how it may be used is PQ-133).

## Brownfield baseline
Repository: https://github.com/solaeg-art/kenya-poultry, recorded base SHA
`1756d3c5e3c9eb47913f6513d4eab1c386cfd8ad` (MANIFEST.md Repository), local
copy /home/user/nakuru-poultry-platform, inspected read-only. The sources
SRC-009 to SRC-015 and SRC-032 to SRC-034 were read at the earlier base
caa931d8 (or 315ec4d, which differs only in two runbooks); the platform
parts they describe are not known to have changed, but they were not
re-read at 1756d3c. The planner parts below were read by the analyst at
1756d3c.

**Boundaries.** One server-rendered web application with no script
framework, plus one worker process for the SMS outbox and scheduled jobs;
PostgreSQL is the only service (SRC-009). Functional areas: core, parties,
farmers, sms, orders (group buying), ledger, privacy, ops, web, academy,
demo and test phones (SRC-009), and now planner (analyst inspection).

**Interfaces.** Reachable without party sign-in: the front page, the
sign-in steps, sign-out and health; the SMS webhook and an uptime callback,
each with a token in the address; and the admin login (SRC-012). The terms
page needs a signed-in party (SRC-012). The planner adds its own public
pages and form behind a switch that is off in production (analyst
inspection; MANIFEST.md Approvals).

**Data stores and flows.** One application database and a separate
insert-only ledger store, both behind adapters; SMS goes through an adapter
with a stand-in until a provider is chosen (SRC-009). Registered farmers are
stored with name, county, location, bird type (broiler, layer or kienyeji),
flock size and language, each with a retain-until date (SRC-011). The
platform keeps privacy notice versions, handles rights requests and
deletion, and purges on retention dates (SRC-011, SRC-014). The planner has
its own database (DEC-003) and its own fixed tables for every plan number
(analyst inspection). The only outside AI path is the planner's Claude
client, which is never live on any copy today (analyst inspection).

**Deployment constraints.** Environments: local, staging, test, hosted
staging and production. Every copy except production holds made-up data
only, with the planner exception komy accepted for the hosted test copy
(handoff v018); production waits for launch preconditions LP-1 to LP-11
(SRC-009). Secrets come only from environment variables (SRC-009). A
100 KB first-load page budget is measured and reported, not enforced
(SRC-009).

**Automated rules that already guard the platform** (SRC-010): the build
fails if any application Python file or HTML template names a fee,
commission, subscription or levy (except to state the no-fee rule), or
names payment, credit-bureau or messaging-app terms (including "M-Pesa",
"wallet", "WhatsApp", "payout", "escrow"); page and job code must read
farmer data through the policy module; every farmer-facing SMS text needs
English and Swahili. The platform's component check fails any component
that stores or processes personal data outside Kenya (SRC-032); Claude has
a recorded exception (Q-063).

**Conflicts and tensions between the request and current reality** (for the
owner and the designer; no source-level change is prescribed here). Items
1 to 17 were raised and resolved earlier; they are kept and updated where
komy's 2026-12-11 answers touch them. Items 18 to 24 are new.
1. **Outside AI services.** Claude was to be the only outside AI service
   (Q-007, CON-003). Q-117 adds a picture service: a second outside company
   that receives farm details. Which company, what it receives, how long it
   keeps it, whether it handles data outside Kenya, and how the notice and
   the lawyer's check cover it are open (PQ-124, PQ-126, PQ-131). The
   component check accepts only Claude's exception today (Q-063).
2. **Who sets and checks the numbers.** Fixed tables set every number and
   the AI only explains (Q-008); that is not re-asked and still holds for
   the text. The tables were to be checked by a vet or livestock officer and
   a fundi or quantity surveyor before launch (Q-002, Q-031, Q-033, Q-040,
   Q-059). komy now chose published sources plus an "estimate only" warning
   for now, with a checker later, and accepts the risk (Q-030, Q-075).
   Whether launch still waits for the first checks is open (PQ-118). The
   labels inside an AI picture are not set by the tables; komy accepted
   that they can be wrong (Q-117); which drawing a farmer should build from
   is open (PQ-127).
3. **Structure.** Plans give layout and sizes only, with a structure note
   (Q-009). komy's wished-for drawing names structural parts (roof, ridge
   beam, wooden frame, dwarf wall). How far the drawing and the materials
   and cost lists may go is open (PQ-122).
4. **Keeping inputs and coming back to confirm.** Resolved by Q-003 and
   Q-010: a private link, no name or phone, deleted after 30 days (SRC-017).
   Unchanged.
5. **Existing privacy regime.** Resolved: planner answers are treated like
   other farmer information (Q-036), with the platform's privacy contact
   (Q-037) and the lawyer's check (Q-016) (SRC-023). The notice sits on the
   planner page because the terms page needs sign-in (SRC-012). The picture
   company must join the notice (PQ-131).
6. **Money as an input.** The farmer's budget is financial information
   about a person, not a payment. It is now a typed amount, not a band
   (Q-115), so it says more about him. Claude may receive farmer answers
   (Q-007); whether the exact amount goes to Claude is asked in PQ-134; it
   should not reach the picture company unless komy allows it (PQ-126).
7. **Wording checks.** Cost lists are now in scope (Q-116). A cost line
   such as a county licence fee, or words like "levy" or "M-Pesa", would
   fail the existing build checks (SRC-010). Where cost text lives decides
   whether this bites; a Gate 3 matter.
8. **Health in the roadmap.** Resolved by Q-011 and Q-035: the full
   health-tips rule. Running costs per month now include vaccination costs
   in the evidence (SRC-059, SRC-060 list vaccines only as a cost line).
   Whether a vaccination cost range may appear, with no product or dose, is
   PQ-132.
9. **Bird types.** The platform already knows broiler, layer and kienyeji
   farmers, with a 500-bird broiler limit in the group-buying pilot
   (SRC-011); that limit binds group buying, not the planner. Q-006 is now
   layers, broilers and improved kienyeji. Their houses, densities, feed,
   cycles and money differ (SRC-058, SRC-059). Whether one plan covers one
   type or a mix, and whether all three stay on deep litter, is PQ-123.
10. **Prices and costs.** No prices in plans (Q-005) is replaced by ranges
    only (Q-116). Budget bands (Q-032) are replaced by a typed budget
    (Q-115). The evidence is low-confidence, excerpt-only and goes out of
    date in months (SRC-059, SRC-060). Who refreshes the ranges and how
    often is PQ-130. Currency is open (PQ-125 asks units and currency).
11. **Running cost of a free AI service.** Resolved by Q-012 and Q-049:
    KES 25,000 a month cap, exact (Q-074). AI pictures add a cost per plan
    (Q-117); whether it counts in the same cap and the most one plan may
    cost is PQ-125.
12. **Going public before launch.** Resolved by Q-017: only once the
    launch preconditions are met, including written terms with Anthropic
    (SRC-031, SRC-037). Q-059 (every expert check before launch) now
    conflicts with komy's "checker later" (PQ-118). Terms with the picture
    company are a new precondition if PQ-131 is answered yes.
13. **Language and page weight.** English and Swahili throughout (Q-015);
    the translator and the lawyer cover the warning (Q-042). A mini business
    plan, a labelled house drawing and an AI picture will weigh more than
    the 100 KB page budget (SRC-009); farmers on phones pay for data
    (A-001).
14. **Where the planner lives.** Resolved by Q-019 and Q-029: inside the
    platform as a tab, with a front-page link (CON-001). Unchanged.
15. **Personal data outside Kenya.** Resolved for Claude by Q-036, Q-038,
    Q-056, Q-058, Q-060, Q-061, Q-065 and Q-066: a lawyer-checked written
    exception; no platform copy more than 31 days after the last visit;
    Anthropic's own keeping stated honestly in komy's confirmed sentence;
    zero retention may be applied for; the safeguards arrangement never
    used; ODPC registration and a DPIA are part of the lawyer's check
    (LP-P4). The picture company is not covered by any of this yet
    (PQ-131).
16. **Siting and approval rules.** Resolved by Q-043: no siting distances,
    a fixed county note the lawyer checks. SRC-058 found no numeric Kenyan
    setback and reports that some urban residential zones forbid poultry,
    which supports the county note.
17. **More form inputs.** Resolved by Q-055: flock start, warmth of the
    area, ground and experience. Day-old chicks with no power raise a
    warmth safety point (RISK-013). These inputs were written for layers;
    whether they suit broilers and kienyeji is a Gate 2 matter.
18. **Refusing versus advising.** The built planner refuses answers outside
    fixed ranges with a message naming each one (FR-009, the separate
    validator, DEC-018). komy now wants free entry and honest advice instead
    (Q-115). What the farmer gets when nothing fits is PQ-120.
19. **The drawing.** The built sketch is a flat site plan drawn by planner
    code from rule numbers, with "no image" of any kind (CON-005 as
    designed). komy now wants an appealing labelled 3D-style house drawing
    plus an AI picture (Q-117). Our own drawing can show exact sizes from
    the tables; the AI picture cannot be relied on for them (Q-117).
20. **Profit is a promise people may act on.** A profit range is a forecast
    about a person's money. Farmers may borrow or sell assets on the
    strength of it. The evidence shows margins that a small price change can
    wipe out (SRC-059) and lists claims not to make (SRC-062). The warning
    today speaks about building and veterinary matters only (Q-004). The
    wording and the lawyer's check of money estimates are PQ-128.
21. **Out-of-date prices.** Prices in a plan are only as good as the date
    they were last checked (SRC-060). A plan kept 30 days may show prices
    that moved meanwhile. PQ-130.
22. **Rent versus build.** The evidence has land lease prices only
    (SRC-060); no Kenyan price for renting a ready-built poultry house was
    found. komy's reference compared a rented facility with a self-built
    one. PQ-121.
23. **Remade plans and pictures.** Plans that used a rule later found wrong
    are remade (Q-081), and results held during a harm pause may be remade
    (Q-078). With AI pictures, a remake may also mean a new picture and its
    cost. A Gate 2 matter, after PQ-119 and PQ-125.
24. **The approved build work is paused.** TASK-016 (hosted deploy of
    1756d3c) was approved on 2026-12-10 (handoff v032); the reopen
    invalidated that packet. Whether the hosted test copy keeps the current
    planner on meanwhile was decided earlier (no end date, handoff v018) and
    is not changed by this brief.

## Affected users and stakeholders
Full map in `01-stakeholders.md`. In short:
- **Users:** any farmer in Kenya keeping or planning layers, broilers or
  improved kienyeji, using the free public planner page (SRC-001; Q-034;
  Q-029; Q-006).
- **People whose work changes:** komy, as operator, owner of the plan
  tables and price ranges, payer of the AI text and picture costs, and
  support contact (SRC-003, Q-012, Q-117).
- **People affected but not in the room:** builders (fundis) who build from
  a plan or a picture; workers and family on farms built from plans; family
  members or lenders who put money in on the strength of a profit range;
  neighbours; the birds' welfare; vets and para-professionals; the AI text
  provider (Anthropic) and a new AI picture company; publishers of the
  published sources; Kenyan building, environment, livestock and
  data-protection authorities; landlords or owners renting out land or
  poultry houses, if "rent" is in the plan (PQ-121).
- **Later checkers:** a qualified vet or livestock officer and a fundi or
  quantity surveyor, now "later" (Q-030, Q-075; whether before launch is
  PQ-118).
- **Still before launch:** a professional translator and a Kenyan lawyer
  (Q-042, Q-016, Q-050; not re-asked).
- **People who must not be affected:** existing group-buying parties and
  registered farmers (SRC-001; Q-034).
- **Decision authority:** komy holds all six capacities (SRC-003).

## Urgency
unknown. I-001's "No deadline" answer was given for I-001 only; whether it
also applies to I-002 has not been asked (Q-018).

## Non-goals
From the owner's idea, the dispatch constraints and the recorded answers
(SRC-001, SRC-002, SRC-008, Q-034). Updated for komy's 2026-12-11 answers:
- No change to the SMS group-buying platform, its pages, SMS texts or rules,
  and no change to its existing tests unless a later packet allows it; the
  only changes to existing pages are the "Farm planner" link on the public
  front page and the tab for signed-in roles (Q-019, Q-029, Q-034).
- No change to I-001 (blog and web academy).
- No fee, charge or subscription for farmers; the planner is free.
- No SMS-provider, payment, credit-bureau or messaging-app integration.
- No real personal data outside production (made-up data only in local,
  staging, test and hosted-staging copies), except the hosted test copy
  exposure komy accepted (handoff v018).
- No copying or reproduction of the 14 third-party TikTok images, their
  drawings or their layout (SRC-007). The Ghanaian business plan komy
  showed is proposed to be treated the same way (PQ-133).
- No plan presented as certified, approved or guaranteed for construction;
  every plan carries the warning (SRC-002, Q-004).
- No money figure presented as exact or guaranteed: prices, costs, income
  and profit are ranges only and marked "estimate only" (Q-116, Q-030,
  Q-075). Promising a profit or a buyer is also out (analyst reading of
  "estimate only", supported by SRC-062; confirmed through PQ-128).
- No structural design: layout and sizes only; the structure is left to a
  qualified fundi or engineer (Q-009; how this fits the labelled drawing is
  PQ-122).
- No name, phone number or exact location asked or sent to any AI service
  (Q-007, Q-010).
- No medicine, vaccine product, dose or diagnosis anywhere in a plan; health
  problems referred to a registered vet or para-professional (Q-011, Q-035).
- No free-text box on the form; fixed choices and typed numbers only
  (Q-021, Q-115).
- No fixed bands or upper or lower limits on length, width or budget; the
  planner advises instead of refusing (Q-115).
- No siting distances and no county-approval advice; a fixed county note
  instead (Q-043).
- No AI service other than Anthropic's Claude for text and one AI picture
  service for the house picture (Q-117).
- Not now: re-checks by a vet or livestock officer or a fundi or quantity
  surveyor; a qualified checker comes later (Q-030, Q-075).
- Removed from the non-goals by this rework: "no broiler or kienyeji plans
  at first" (Q-006 re-answered) and "no prices in plans" (Q-005 replaced by
  Q-116). "No cage houses at first, deep litter only" (Q-039) stays unless
  komy changes it with PQ-123.

## Profile recommendation
Decided by the sponsor: **sensitive**, triggers safety, customer-data,
compliance and security-privacy (MANIFEST.md Profile; SRC-016). The rework
does not lower any trigger and strengthens three. New evidence for the
sponsor's record:
- **Safety:** plans now cover three bird types and money as well as
  building; the numbers rest on published sources, not a qualified checker,
  for now (Q-030, Q-075). Farmers may build from a picture whose labels can
  be wrong (Q-117).
- **Customer data and security-privacy:** a second outside company (the
  picture service) receives farm details (Q-117); the budget is now an exact
  typed amount (Q-115).
- **Compliance:** money estimates (profit ranges) people may act on; the
  lawyer's check must cover them and the picture company (PQ-128, PQ-131).
- Identity, payments, irreversible migration: none found (no sign-in, no
  name or phone; the budget is an input, not a payment; an add-on).
Project policy keeps sensitive work fail-closed unless the project enables
sensitive workflows; komy accepted lifting that lock without the toolkit's
live acceptance run (Q-097).

## Questions raised by the Gate 1 rework
Ranked by how much later work each answer unblocks. Each is written for
komy in plain words, with a recommended option. "Blocking" means the named
gate cannot pass without an answer. Owner: komy in the named capacity.
Resolution owner: the lead. The first five blocking ones are the proposed
first batch.

| Id | Class | Gate | Question (plain words) | Why it matters | Example answers (recommended first) | Answer owner | Due |
| --- | --- | --- | --- | --- | --- | --- | --- |
| PQ-118 | blocking | 1 | Earlier you said every expert (vet or livestock officer, fundi or quantity surveyor, translator, lawyer) checks before the planner goes public (Q-059). You now chose published sources and an "estimate only" warning, with a checker later. Does the planner go public before the vet and the fundi check? | Decides who is in the launch list and whether real farmers see unchecked numbers | (a) Recommended: yes, the vet and the fundi come later; the translator and the lawyer still check before launch; (b) no, launch still waits for all four; (c) other | product-owner, risk-owner | before brief approval |
| PQ-119 | blocking | 1 | Do we keep two steps: a quick first result, then the full plan after the farmer says yes? If yes, what goes where? | Sets the outcome measure (20 final plans a month) and when the paid AI picture is made | (a) Recommended: keep two steps; step 1 shows the space check, budget check and rough cost and profit ranges; step 2, after he says yes, adds the full mini business plan, our exact house drawing, the AI picture, rent versus build and the full roadmap, so pictures are paid for only for serious farmers; keep the target of 20 full plans a month; (b) one step, everything at once; (c) other | product-owner, sponsor | before brief approval |
| PQ-120 | blocking | 2 | When the land or the money is far too small for even the smallest house, does the farmer still get a plan? | Free entry means some answers will never fit; this decides what the page shows and what it costs | (a) Recommended: he always gets an honest result page that says what fits and how much land or money he would need, but no house drawing, no AI picture and no full plan until his answers can hold the smallest house; (b) he gets a full plan for the smallest house anyway, marked "not enough"; (c) other | product-owner | before requirements freeze |
| PQ-121 | blocking | 2 | In "rent versus build", what does rent mean? | The costs, the evidence and the comparison differ completely | (a) Recommended: renting a ready-built poultry house versus building your own, like the Ghana plan you showed; we have no Kenyan rent prices for built houses yet, so more research is needed, and until then that line says "ask locally"; (b) leasing land and building on it versus building on your own land (we have land lease prices); (c) show both | product-owner | before requirements freeze |
| PQ-122 | blocking | 2 | The house drawing you want names the roof, ridge beam, wooden frame and dwarf wall. Until now plans gave layout and sizes only, no structural design (Q-009). May the drawing and the materials and cost lists name these parts and give overall sizes only? | Showing parts is not the same as designing them safely; a wrong beam or post size can hurt people | (a) Recommended: yes, name and show the parts with overall sizes only (house length, width and height, dwarf wall height, door size), and amounts for costing, but no beam or post sizes, post spacing, foundation depth or roof strength, and keep the note to have the structure designed by a qualified fundi or engineer; (b) also give post and beam sizes from published sources (needs an engineer's check first); (c) other | risk-owner, product-owner | before requirements freeze |
| PQ-123 | blocking | 2 | Does one plan cover one bird type, or a mix? And do all three types stay on floor (deep litter) houses, no cages? | Each type needs different space, equipment, cycles and money tables | (a) Recommended: one type per plan (a farmer can make another plan for another type); deep litter only for all three at first, no cages; (b) a mix in one plan; (c) cages allowed for layers | product-owner | before requirements freeze |
| PQ-124 | blocking | 3 | Which picture AI company? | Cost per picture, quality of labels and how long the company keeps what it receives all depend on it | (a) Recommended: let the design step compare two or three picture services and bring you a short choice with cost per picture, label quality and keeping terms; you then choose; (b) you name a company now | architect | before design approval |
| PQ-125 | blocking | 2 | Picture costs and money units: do picture costs come out of the same KES 25,000 a month? How many pictures per plan, and what is the most one plan's picture may cost? And are all money figures in Kenya shillings, with land in metres or feet as now? | Without a limit, pictures could use up the month's money; units must be fixed before tables are written | (a) Recommended: same KES 25,000 cap; one AI picture per full plan, no free remakes; the per-plan limit set once real prices are known and you confirm the number; money in KES only; land in metres or feet as now (Q-045); (b) a separate picture budget; (c) other | sponsor | before requirements freeze |
| PQ-126 | blocking | 2 | What may we send to the picture company? | It is a new outside company; less sent means less risk | (a) Recommended: only the house's sizes, bird type, number of birds and the names of the parts to draw; never the county, budget, private link or any other answer; (b) also the county; (c) other | data-owner | before requirements freeze |
| PQ-127 | blocking | 2 | AI pictures can get labels wrong. Which drawing should a farmer build from? | A farmer may trust a wrong number in a nice picture | (a) Recommended: our own exact drawing is the one to build from; the AI picture always carries a fixed line such as "Picture for illustration only, it may contain mistakes; use the measured drawing"; (b) treat both as equal; (c) other | risk-owner, product-owner | before requirements freeze |
| PQ-128 | blocking | 2 | What exactly does the "estimate only" warning say, and does the lawyer also check money estimates? | Profit ranges are forecasts people may borrow against; today's warning covers building and vet matters only | (a) Recommended: add a second warning, for example "All prices, costs and profits are estimates from published sources last checked in [month]. They change. Check prices locally before you spend money. We do not promise any profit." You approve the words, the translator writes the Swahili, and the lawyer checks both before launch, together with the existing warning; (b) change the existing warning instead; (c) other | risk-owner | before requirements freeze |
| PQ-129 | blocking | 2 | When a farmer reports harm, new plans pause "until the rule checker has looked" (Q-047, Q-079). With no vet for now, who looks? | Without a named person the pause has no end | (a) Recommended: you look, against the published sources; the pause lasts until you record what you found; if a number was wrong you replace it from a better published source before you resume; (b) the pause waits for a qualified vet or fundi each time; (c) other | risk-owner | before requirements freeze |
| PQ-131 | blocking | 2 | Does the picture company get the same privacy treatment as Claude: named in the notice with how long it keeps things, a written lawyer-checked exception if it works outside Kenya, and accepted terms before launch? | The privacy promises to farmers must stay true | (a) Recommended: yes, the same as Claude, all before launch; (b) other | data-owner | before requirements freeze |
| PQ-130 | non-blocking | 2 | Who updates the price ranges, and how often? | Prices go out of date in months | (a) Recommended: you update chick, feed, egg, bird, cement and iron-sheet prices every 3 months and the rest once a year; every range shows the month it was last checked; if a range is more than 6 months old the plan says so; (b) other | product-owner | before requirements freeze |
| PQ-132 | non-blocking | 2 | May the running-cost list show a "vaccination (plan with your vet)" cost range, with no product name or dose? | Vaccination is a real cost, but the health-tips rule forbids products and doses | (a) Recommended: yes, a cost range only, with no product, dose or schedule; (b) leave vaccination costs out | product-owner | before requirements freeze |
| PQ-133 | non-blocking | 2 | Is the Ghanaian "Classic Farms" plan you showed treated like the TikTok images: inspiration for the layout of our mini plan only, never copied? | It is someone else's work, and Ghana's prices are not Kenya's | (a) Recommended: yes, inspiration only, never copied, no Ghanaian figures used; (b) other | product-owner | before requirements freeze |
| PQ-134 | non-blocking | 2 | Does Claude receive the exact budget the farmer typed? | The exact amount says more about him than a band did | (a) Recommended: yes, like his other answers (Q-007 already allows it), never the picture company; (b) only a rounded amount; (c) other | data-owner | before requirements freeze |

Older open questions, unchanged: Q-014 and Q-018 (non-blocking), Q-025,
Q-026, Q-027 (non-blocking), Q-062 (Gate 3).

## Assumptions
Recorded: A-001 and A-002 open, A-003 validated (MANIFEST.md Assumptions).
Proposed in this rework: PA-04 and PA-05.

| Id | Assumption | Why it matters | Validation owner | How it could be checked |
| --- | --- | --- | --- | --- |
| A-001 (PA-01) | Farmers who would use the planner can reach and use a web page on a phone with internet; the existing platform is SMS-first (SRC-009) | If false, OUTCOME-001 cannot be met; a heavier plan with drawings makes it harder (conflict 13) | product-owner | ask a few farmers who ask komy today (Q-014), or count visits to the planner link after launch |
| A-002 (PA-02) | The 20 final designs a month target is a suggestion komy accepted with no demand baseline (SRC-006, SRC-020) | The target cannot be judged until a baseline exists | sponsor | Q-014 and the first 3 months of counts |
| A-003 (PA-03) | komy does not read planner records by direct database access; only the pages are checked | Q-023 promises counts only | data-owner | validated (SRC-031) |
| PA-04 | Farmers read money ranges marked "estimate only" as estimates and check prices locally before spending | If false, the "estimate only" approach komy chose does not protect them (conflict 20) | product-owner | a short read-through with a few farmers before launch |
| PA-05 | Published sources are good enough to give honest ranges for the three bird types | The evidence so far is medium for housing (SRC-058) and low for prices (SRC-059, SRC-060) | product-owner | the researcher's records, and the qualified checker later (Q-030, Q-075) |

## Limits of this rework
- komy's drawing wishes and the Ghanaian reference come only from the
  lead's dispatch of 2026-12-11; recording them, and komy's 2026-12-11
  answers, as evidence by the researcher is proposed, as was done for
  earlier answers (SRC-030 and others).
- SRC-061 (bird performance) is research pending.
- `02-requirements.md` and later drafts still describe the earlier scope
  (layers only, budget bands, refusals, no prices, Claude only, vet and
  fundi checks before launch). They are reworked after this brief is
  approved.

## GOAL-001 - Free AI farm planner and mini business plan for any farmer in Kenya
Owning-gate: 1
Statement: Any farmer in Kenya keeping or planning layers, broilers or improved kienyeji can use a free public web page to type the length and width of his land and his budget freely and answer a few other questions, and receive an honest AI-written opinion and mini business plan: whether his space and money are enough, our own exact labelled drawing of the house and an AI picture of it, setup costs, running costs per month, an income range and a profit range shown as ranges only, a comparison of renting against building, and a step-by-step roadmap, all from published sources and marked as an estimate only, each carrying the warning that the platform is not responsible for how it is built or used; a preliminary result comes first and the fuller plan follows after the farmer confirms (which parts go where: PQ-119); it is an add-on that leaves the SMS group-buying platform unchanged apart from a "Farm planner" link on the public front page and a tab for signed-in roles.
Source: SRC-001 and SRC-026 (free, public, any farmer in Kenya and add-on; Q-034), SRC-002 (Q-001), SRC-005, SRC-008, SRC-019 (Q-019), SRC-020 and SRC-022 (Q-029); Q-006, Q-115, Q-116, Q-117, Q-030 and Q-075 (komy, user-turn:2026-12-11)

## OUTCOME-001 - Farmers start from a confirmed plan
Owning-gate: 1
Links: GOAL-001
Metric: final designs (the fuller plan after the farmer confirms) produced a month, counted without anything about any farmer (Q-013, SRC-020, SRC-029); whether the two-step plan and this measure stay is PQ-119
Baseline: 0 final designs a month for real farmers; at base SHA 1756d3c the planner exists on test copies only, with a stand-in instead of Claude, and is switched off in production (analyst inspection; MANIFEST.md Approvals handoff v018); farmers ask komy weekly, no count (SRC-006)
Target: 20 final designs a month within 3 months of launch (Q-013, SRC-020); an accepted "all suggestions" target with no demand baseline (A-002, open); deadline unknown (Q-018)
Guardrail: The SMS group-buying platform does not change: every test and build check that passes at the base SHA still passes unchanged, and no group-buying page, SMS text or rule changes, apart from the "Farm planner" link on the public front page and the tab for signed-in roles (SRC-001, SRC-008 and SRC-026, Q-034; SRC-010; Q-019, Q-029); no fee, payment, SMS-provider, credit-bureau or messaging-app integration appears (SRC-008, SRC-010); no plan is shown without the warning (SRC-002, Q-004) and the "estimate only" wording (Q-030, Q-075; exact wording PQ-128); no price, cost, income or profit is shown as a single exact figure, only as a range (Q-116); every number in a plan traces to a fixed table whose source is a recorded published source or a qualified checker (Q-008, Q-030, Q-075), except the labels inside the AI picture, which komy accepted may be wrong (Q-117; PQ-127); no name, phone number or exact location reaches any AI service (Q-007, Q-010), and nothing beyond what komy allows reaches the picture company (PQ-126); no real personal data exists outside production, apart from the hosted test copy exposure komy accepted (SRC-008, SRC-009; handoff v018); nothing of the third-party TikTok images is reproduced (SRC-007); the month's AI spending never passes KES 25,000 (Q-012, Q-074). Harm and quality guardrails, counted with nothing about any farmer: komy is alerted whenever more than 1 plan in 4 in a day is withheld by the text check (Q-041, SRC-025); wrong-plan reports are counted monthly and any report of harm to people or birds pauses new plans and final designs until the person who checks the rules has looked (who that is for now: PQ-129) and, if a rule was found wrong, until the corrected version is approved, and plans already shown that used a rule found wrong carry a fixed notice and are remade at the farmer's next visit (Q-047, Q-076 a, Q-077 b, Q-078 c, Q-079 a, Q-081 a)
