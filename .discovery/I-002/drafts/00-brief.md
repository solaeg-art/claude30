# Initiative brief

> Author: business analyst. Gate 1 framing for I-002, the farm planner split
> from I-001, reworked on 2026-12-11 after komy reopened Gate 1
> (MANIFEST.md Invalidations row 2026-12-11T07:57:47Z, receipt
> user-turn:2026-12-11/Yes, reopen), and updated the same day with komy's
> answers to Q-118 to Q-134 (MANIFEST.md Questions, receipts
> user-turn:2026-12-11). Every statement traces to a source in
> `01-stakeholders.md` (SRC-), a recorded question (Q-), or a question
> proposed in this update (PQ-135 to PQ-138, under "Questions"; the lead
> assigns the Q- id when it records them). Older proposed questions (PQ-NN
> up to PQ-115) are listed in `02-requirements.md`. Nothing here is decided
> by the analyst. Open items stay `unknown`. `02-requirements.md` and later
> drafts are NOT yet reworked; where this brief and they disagree, this
> brief records komy's newer answers and the requirements rework follows
> after this brief is approved.

## What changed in this rework (2026-12-11)
komy reopened Gate 1 with a written request and reference pictures
(SRC-064), then answered two batches of questions (MANIFEST.md Questions,
all with receipt user-turn:2026-12-11).

**First batch:**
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

**Second batch (the questions this rework proposed):**
- **Launch (Q-118):** the planner may go public before the vet or livestock
  officer and the fundi or quantity surveyor check it; they become later
  checkers. The translator and the Kenyan lawyer still check before launch.
- **Two steps (Q-119):** kept. Step 1 is a quick result: space check, budget
  check and rough money ranges. Step 2, only after the farmer says yes, adds
  the full mini business plan, our exact drawing, the AI picture, rent
  versus build and the full roadmap.
- **Too small (Q-120):** when the land or the money is far too small for
  even the smallest house, the farmer still gets the full plan and picture,
  with strong warnings.
- **Rent versus build (Q-121):** the plan compares three ways: renting a
  ready-built poultry house, leasing land and building on it, and building
  on the farmer's own land.
- **Drawing (Q-122):** the drawing and lists may name and show the house
  parts (roof, ridge beam, frame, dwarf wall and so on) with overall sizes
  only; no beam or post sizes, post spacing, foundation depth or roof
  strength; the note to have the structure designed by a qualified fundi or
  engineer stays.
- **Bird mix (Q-123):** one plan may mix bird types. All stay on floor (deep
  litter) houses; no cages.
- **Picture company (Q-124):** the design step compares two or three picture
  services (cost per picture, label quality, how long they keep data), then
  komy chooses.
- **Pictures per plan (Q-125):** up to 3 pictures per plan.
- **What the picture company receives (Q-126):** the house sizes, the bird
  type, the number of birds, the names of the parts to draw, and the
  county. Never the budget, the private link or any other answer.
- **Which drawing to build from (Q-127):** our own exact drawing. The AI
  picture always says it is for illustration only, may contain mistakes,
  and that the farmer should use the measured drawing.
- **Money warning (Q-128):** still open (not yet answered).
- **Who looks during a harm pause (Q-129):** komy, against the published
  sources; he records what he found, and a wrong number is replaced from a
  better published source before plans resume.
- **Price updates (Q-130):** komy updates chick, feed, egg, bird, cement and
  iron-sheet prices every 3 months and the rest once a year; every range
  shows the month it was last checked; a range more than 6 months old is
  flagged in the plan.
- **Picture company privacy (Q-131):** lighter for now: the picture company
  is named in the privacy notice only; its keeping terms, a lawyer-checked
  written exception for handling data outside Kenya, and accepted terms come
  later. komy was told this is riskier under Kenya's data protection law.
- **Vaccination cost (Q-132):** the running costs may show a "vaccination
  (plan with your vet)" cost range, with no product, dose or schedule.
- **The Ghana plan (Q-133):** inspiration only for how our mini plan is laid
  out; never copied; no Ghanaian figures used.
- **Exact budget to Claude (Q-134):** yes, Claude receives the exact budget
  the farmer typed; the picture company never does.

## Where komy chose differently from the recommendation
komy holds every capacity and decided these himself, after being told the
trade-offs. They are recorded here, not re-argued, so that later gates see
the risk each one carries.

| Answer | What was recommended | What komy chose | Risk it carries, in plain words |
| --- | --- | --- | --- |
| Q-120 | An honest result page saying what would fit, with no drawing, no picture and no full plan until the answers can hold the smallest house | The full plan and picture anyway, with strong warnings | A farmer may build or spend from a plan his land or money cannot support. Pictures are paid for on plans that cannot be built, which uses the monthly money faster. The strong-warning wording is not yet written (Q-128, PQ-138) |
| Q-121 | Renting a ready-built house versus building | All three: rent a ready-built house, lease land and build, build on own land | More prices to find and keep current. Kenyan evidence for renting a ready-built poultry house is one listing only (SRC-061, low), so that line will be the least reliable in the plan |
| Q-123 | One bird type per plan | One plan may mix bird types (still deep litter, no cages) | Each type has its own space, feed, cycle and money tables (SRC-058, SRC-061); mixing them makes plans harder to get right. Broilers leave every 5 to 6 weeks with a cleaning gap, while layers stay about 17 to 18 months (SRC-061), so whether mixed types share one house is open (PQ-137) |
| Q-125 | One AI picture per full plan | Up to 3 pictures per plan | Up to three times the picture cost per plan. Every preliminary plan sets aside enough money for its final design (Q-074), so the set-aside grows and fewer plans fit in a month. Whether picture costs share the KES 25,000 cap is not confirmed (PQ-135) |
| Q-126 | Never the county | The county is also sent | One more detail about the farmer goes to a second outside company. With farm size and bird numbers, a county can make a farm easier to pick out where few farmers keep birds |
| Q-131 | The same privacy treatment as Claude, all before launch | Lighter for now: named in the notice only; keeping terms, the lawyer-checked exception for handling outside Kenya and accepted terms later | **Data-protection risk.** Farmers' answers would go to a company whose keeping period, place of handling and terms are not known or checked; the notice could not say honestly how long that company keeps them; the platform's own check fails any component handling personal data outside Kenya without an exception (SRC-032). The data-owner and the Kenyan lawyer must see this, and it may need a formal risk acceptance by the risk-owner at a later gate. When "later" ends is open (PQ-136) |

## Requester and context
komy, the solo owner of the existing Kenya poultry group-buying platform,
holds all six capacities for I-002 (sponsor, product-owner, architect,
data-owner, risk-owner, delivery-rep), confirmed "for this I-002 too, as for
I-001 confirmed" (SRC-003). komy is non-technical and works from a tablet
(SRC-008). The data handling policy is the project default (SRC-004). The
idea was first raised inside I-001 and moved here by the sponsor's split
(SRC-005). I-001 (public blog and web academy) is a separate initiative and
is not changed by this one (SRC-005). komy's 2026-12-11 message also asks
for more academy posts and blogs (SRC-064); that belongs to I-001 and is not
part of this brief.

## Problem
In the owner's words (SRC-001): "what i need to do about the design of the
poultry is to have a AI service". As restated by the lead (SRC-001): the
farmer adds the information he has (the size of the area he can build on,
his money and other inputs) and the system prepares a design and plan for
him to start, including the full roadmap by AI. A preliminary plan comes
first; once the farmer confirms it, a fuller final design follows, with the
warning "we are not responsible for any failures in the implementation"
(Q-001, SRC-002). On 2026-12-11 komy added (SRC-064): the length, width and
budget "should be manual entry; all should be flexible not restricted and
based on the entries we should give an honest opinion and the design should
be more appealing and making sense".

Restated plainly, with komy's 2026-12-11 answers: a farmer in Kenya who
wants to start or grow a poultry business keeps layers, broilers or improved
kienyeji, or a mix of them (Q-006, Q-123). He knows roughly how much land he
has and how much money, but not what to build, what it will cost, whether
it can make money, or in what order to do things. komy wants a free public
web page where the farmer types the length and width of his land and his
budget freely (Q-115), answers a few other questions, and gets back an
honest opinion and a mini business plan (Q-116), in two steps (Q-119):
- **Step 1, quick result:** a space check (does the land fit the house and
  the other places he needs, and if not, what would fit), a budget check (is
  the money enough, and if not, what it would take), and rough money ranges.
- **Step 2, after the farmer says yes:**
  - **Money:** setup costs, running costs per month (including a
    vaccination cost range with no product or dose, Q-132), an income range
    and a profit range, prices shown as ranges only (Q-116);
  - **Rent versus build:** renting a ready-built poultry house, leasing land
    and building, and building on his own land, compared (Q-121);
  - **Roadmap:** the steps to start, in order;
  - **Drawings:** our own exact labelled drawing of the house, which is the
    one to build from, with parts named and overall sizes only (Q-122,
    Q-127); plus up to 3 AI pictures of it, which may carry labels and
    always say they are for illustration only (Q-117, Q-125, Q-127).

If the land or the money is far too small even for the smallest house, he
still gets the full plan and picture, with strong warnings (Q-120).

The numbers come from published sources, and every plan says clearly that
it is an estimate only; a qualified checker comes later (Q-030, Q-075,
Q-118). The exact words of the money warning are still open (Q-128).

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
cent of Kenyan farmers use any digital farm tool. Kenyan press also says
"most new entrants start poultry farming without a cost analysis report and
feasibility studies" (SRC-061, excerpt only), which is the gap the mini
business plan aims at. komy's success measure is 20 final designs a month
within 3 months of launch (Q-013, SRC-020, read back and confirmed,
SRC-029). The two steps stay (Q-119), so a "final design" (step 2) is still
countable; the target itself was not re-asked and stands as recorded.

What must not get worse: farmers must not lose money or birds because they
trusted a number that looked exact. komy chose ranges only and a clear
"estimate only" warning for that reason (Q-116, Q-030, Q-075). The privacy,
notice, keeping, text-check, harm-pause and cost-cap rules already agreed
still hold for Claude and the platform; the picture company is covered
more lightly for now by komy's choice (Q-131; see "Still holds" and "Where
komy chose differently from the recommendation").

## Still holds
Nothing in komy's 2026-12-11 answers changes these, except where a line says
so:
- Free for farmers, public, any farmer in Kenya, add-on, group buying
  unchanged apart from the front-page link and the signed-in tab (Q-034,
  Q-019, Q-029).
- English and Swahili throughout (Q-015); the planner opens in Swahili first
  (Q-071).
- No name, phone number or exact location asked or sent anywhere; county
  only (Q-007, Q-010); no free-text box, only fixed choices and numbers
  (Q-021). A typed length, width or budget is a number, so Q-115 fits this
  rule. Claude receives the exact budget (Q-134); the picture company
  receives house sizes, bird type, number of birds, part names and county
  only (Q-126).
- Planner answers are treated like other farmer information: notice, lawful
  basis, rights, the platform's existing privacy contact, and a
  lawyer-checked written exception for Claude handling them outside Kenya
  (Q-036, Q-037, Q-016). **Changed for the picture company by Q-131:** it is
  named in the notice only for now; its keeping terms, the lawyer-checked
  exception and accepted terms come later (when: PQ-136).
- Private link; due for deletion 30 days after the farmer's last visit; no
  platform copy anywhere, backups and logs included, more than 31 days after
  it; logs keep a visitor's internet address at most 7 days (Q-003, Q-010,
  Q-022, Q-056, Q-058, Q-060). This promise covers the platform only, as for
  Anthropic (Q-061); how long the picture company keeps what it receives is
  `unknown` (Q-131).
- Anthropic's keeping and komy's confirmed notice sentence about it; the
  safeguards arrangement is never used (Q-061, Q-065, Q-066).
- The AI text check: tested on 50 bad and 50 good texts per language, every
  bad text stopped, at most 1 good text in 10 stopped, komy alerted when more
  than 1 plan in 4 is withheld in a day, payment and messaging-app words
  stopped (Q-041); "The planner is busy" when no plan can be shown (Q-020).
- The full health-tips rule: general husbandry only, no medicine, vaccine
  product, dose or diagnosis, health problems referred to a registered vet
  or para-professional (Q-011, Q-035). A vaccination cost range with no
  product, dose or schedule fits it (Q-132).
- Wrong-plan reports counted; a report of harm to people or birds pauses
  new plans and final designs, holds results being written, and plans that
  used a rule later found wrong carry a notice and are remade (Q-047, Q-076,
  Q-077, Q-078, Q-079, Q-081). The person who looks during a pause is komy,
  against the published sources, until a qualified checker is added (Q-129).
- Cost cap: komy pays, at most KES 25,000 a month; a plan starts only if it
  cannot pass the cap; every preliminary plan sets aside enough for its
  final design; komy sets the exchange rate by hand (Q-012, Q-049, Q-074,
  Q-024). Whether picture costs count in the same cap is not confirmed
  (Q-125 chose only the number of pictures; PQ-135).
- Daily limits: at most 5 new plans a day per internet address and 60 a day
  overall (Q-069, Q-073).
- Layout and sizes only, no structural design, with the note to have the
  structure designed and checked by a qualified fundi or engineer (Q-009).
  The drawing may name parts with overall sizes only (Q-122).
- No siting distances or county-approval advice; a fixed note tells the
  farmer to check with his county (Q-043). The housing evidence found no
  numeric Kenyan setback rule either (SRC-058).
- The warning on every plan (Q-004, Q-057), Swahili by a professional
  translator, checked by a Kenyan lawyer, approved by komy (Q-042); the
  translator and the lawyer still check before launch (Q-118). How the
  "estimate only" money wording joins it is open (Q-128).
- The planner goes public only once the platform's launch preconditions
  are met, including written terms with Anthropic (Q-017). The vet and fundi
  checks are no longer launch preconditions (Q-118). Terms with the picture
  company are not a launch precondition for now (Q-131; PQ-136).
- komy sees counts and totals only, never an individual plan, except a link
  a farmer chooses to send him (Q-023, Q-048).

## Replaced or changed by komy's 2026-12-11 answers
| Earlier answer | What it said | Now |
| --- | --- | --- |
| Q-006 (first answer) | Layers only at first | Layers, broilers and improved kienyeji (Q-006 re-answered); one plan may mix them (Q-123) |
| Q-032, Q-112 | Budget picked from fixed bands (the lowest band later removed) | Budget typed freely, no bands (Q-115); the exact amount goes to Claude, never the picture company (Q-134, Q-126) |
| Q-045 | Length and width in metres or feet | Still metres or feet; now free entry with no limits (Q-115) |
| FR-009 wording (Q-111, Q-113, Q-114) | Answers outside allowed ranges refused with a message | Honest advice instead of refusing (Q-115); a full plan and picture are given even when the land or money is far too small, with strong warnings (Q-120) |
| Q-005 | Final design has no prices | Prices and money shown as ranges only (Q-116); prices updated by komy every 3 months or yearly, with the month last checked shown (Q-130) |
| Q-039 | Preliminary plan: one deep-litter house, sketch, feed and water, step outline | Step 1: space check, budget check, rough money ranges; step 2 after the farmer says yes: full mini business plan, exact drawing, AI pictures, rent versus build, full roadmap (Q-119); deep litter only, no cages, for every type and for mixes (Q-123) |
| CON-003 (from Q-007) | Claude is the only AI service | Claude for text plus one AI picture service (Q-117); chosen by komy at design after a comparison of two or three (Q-124); up to 3 pictures per plan (Q-125); receives house sizes, bird type, number of birds, part names and county (Q-126) |
| Q-036, Q-016, Q-017 (for the picture company only) | Every outside service handling planner answers outside Kenya needs a lawyer-checked written exception, a notice line on how long it keeps them, and accepted terms before launch | Picture company named in the notice only for now; the rest later (Q-131); Claude's treatment unchanged |
| Q-030 | Vet or livestock officer re-checks every rule change | Published sources plus "estimate only" warning for now; checker later; komy accepts the risk |
| Q-075 | Fundi or quantity surveyor re-checks every materials and budget-table change | Same as Q-030 |
| Q-002, Q-031, Q-033, Q-040, Q-059 | Vet and fundi check the rules once before launch; "approximate" labels only on test copies | The vet and fundi are later checkers; launch does not wait for them; the translator and the lawyer still check before launch (Q-118). What replaces the "approximate" labels follows the money-warning wording (Q-128) |
| Q-047, Q-079 (who looks) | The rule checker (the vet or fundi) looks during a harm pause | komy looks, against the published sources, and replaces a wrong number from a better published source before resuming (Q-129) |
| Q-009 | Layout and sizes only | Unchanged; the drawing may name and show parts with overall sizes only (Q-122) |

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
  homes found. No official Ministry housing standard was found. Full pages
  later confirmed FAO's "should not exceed 8 m in width", FAO's 3 layers
  per square metre, and 12 to 14 broilers per square metre in a 2026
  Kenyan article (SRC-063).
- **Published prices are low-confidence and move fast** (SRC-059,
  confidence low; SRC-060, confidence low overall, medium for chick prices,
  cement, iron sheets, minimum wage, water tariffs and retail egg prices).
  A full-page check (SRC-063) confirmed some 2026 figures (broiler day-old
  chick about Sh105, March 2026; layers feed about Sh3,500 per 70 kg bag,
  February 2026; feed up to 70 per cent of broiler costs) and corrected
  others: several Kenya News Agency prices thought to be from 2026 are from
  2023 (for example layers mash Sh4,500 and an egg crate Sh450 to 500) and
  must not be used as 2026 prices; feed works out at about Sh68 to 84 per
  kg in 2024 50 kg bags, above the earlier Sh50 to 70, so the range is
  widened to about Sh50 to 85; and the same shilling price appears for
  50 kg and 70 kg bags, so every feed price must be kept with its bag size.
  Building materials, wages, utilities and land lease could not be checked
  (SRC-063). This supports komy's 3-monthly price updates with the month
  last checked shown (Q-130).
- **Bird performance and money** (SRC-061, confidence low overall, medium
  for some figures; search excerpts only). It gives ranges per bird type:
  broilers sold at about 5 to 6 weeks, 5 to 6 batches a year, 6 to 8 per
  cent deaths typical; layers laying from 18 to 20 weeks, 70 to 80 per cent
  on average, kept about 12 to 13 months of lay; improved kienyeji 180 to
  250 eggs a year, 10 to 20 per cent deaths, with disease able to kill a
  whole flock without a vaccination programme planned with a vet. Margins
  are thin: per broiler placed, from about Sh34 lost in a bad batch to
  about Sh112 gained in a good one; 100 laying hens about break-even at
  65 per cent lay; improved kienyeji on bought feed only from about Sh100
  lost to Sh100 gained per bird. One bad broiler batch wipes out one to two
  average ones. No authoritative (KALRO, FAO, ILRI) farm budget for 100 to
  1,000 birds was found. The researcher advises showing bad, typical and
  good cases rather than one number (SRC-061).
- **Rent versus build** (SRC-061, confidence low): town land rent about
  Sh20,000 to 30,000 a month; a 20 m x 100 m lease about Sh40,000 a month;
  one former contract poultry farm offered for rent at about Sh200,000 a
  month (one listing); a simple house for 1,000 broilers up to about
  Sh125,000, or about Sh250,000 for 1,000 layers (SRC-058, SRC-059); a town
  business permit about Sh5,000 to 10,000. No lease terms, house lifespan or
  rent per bird for a finished poultry house were found. Land lease figures
  also exist in SRC-060 but could not be checked (SRC-063).
- **Brooding risks** (SRC-061): charcoal heat can poison chicks with carbon
  monoxide, bulbs can start fires, and heat lost in a power or fuel failure
  kills chicks; these support the warmth safety point (RISK-013).
- **Market** (SRC-062, confidence low): about 71 to 72 million chickens in
  2024, about three quarters of them indigenous or improved indigenous;
  December price peaks, January egg gluts, import price shocks from Uganda,
  brokers setting prices. It lists claims the planner must not make, such as
  guaranteed profit or a fixed December rise. The full-page check could not
  open most of the market pages and found official egg totals ranging from
  1.7 to 6.65 billion a year, so the size of the egg gap stays low
  confidence (SRC-063).
- **komy's inspiration**: 14 third-party TikTok images of a 1,500-layer
  house concept, 30 m x 10 m (SRC-007; inspiration only, never reproduced);
  7 labelled 3D-style pictures of a small naturally ventilated house with
  the parts named and the overall size written on (SRC-064); and a Ghanaian
  "Classic Farms" 2,000-layer business plan in Ghana cedis comparing a
  rented farm with a self-built one (SRC-064). All are inspiration only,
  never copied, and no Ghanaian figure is used (Q-133).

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
komy's 2026-12-11 answers touch them. Items 18 to 24 were raised by this
rework; item 25 is new in this update.
1. **Outside AI services.** Claude was to be the only outside AI service
   (Q-007, CON-003). Q-117 adds a picture service: a second outside company
   that receives house sizes, bird type, number of birds, part names and the
   county (Q-126). komy chooses it at design from two or three compared
   (Q-124). How long it keeps what it receives and where it handles it are
   `unknown`; for now it is named in the notice only, with the keeping
   terms, the lawyer-checked exception and accepted terms later (Q-131). The
   component check accepts only Claude's exception today (Q-063, SRC-032),
   so a picture company handling data outside Kenya would fail it until an
   exception is recorded. See conflict 25.
2. **Who sets and checks the numbers.** Fixed tables set every number and
   the AI only explains (Q-008); that is not re-asked and still holds for
   the text. komy chose published sources plus an "estimate only" warning
   for now, with a checker later, and accepts the risk (Q-030, Q-075);
   launch does not wait for the vet or the fundi (Q-118). The labels inside
   an AI picture are not set by the tables; komy accepted that they can be
   wrong (Q-117); the farmer builds from our exact drawing, and every AI
   picture says so (Q-127).
3. **Structure.** Plans give layout and sizes only, with a structure note
   (Q-009). The drawing may name and show parts (roof, ridge beam, frame,
   dwarf wall) with overall sizes only, never beam or post sizes, post
   spacing, foundation depth or roof strength (Q-122).
4. **Keeping inputs and coming back to confirm.** Resolved by Q-003 and
   Q-010: a private link, no name or phone, deleted after 30 days (SRC-017).
   Unchanged.
5. **Existing privacy regime.** Resolved for Claude: planner answers are
   treated like other farmer information (Q-036), with the platform's
   privacy contact (Q-037) and the lawyer's check (Q-016) (SRC-023). The
   notice sits on the planner page because the terms page needs sign-in
   (SRC-012). The picture company is named in the notice (Q-131); see
   conflict 25.
6. **Money as an input.** The farmer's budget is financial information
   about a person, not a payment. It is now a typed amount, not a band
   (Q-115), so it says more about him. Claude receives the exact amount
   (Q-134); the picture company never does (Q-126).
7. **Wording checks.** Cost lists are now in scope (Q-116). A cost line
   such as a county business permit (SRC-061) or licence fee, or words like
   "levy" or "M-Pesa", would fail the existing build checks (SRC-010).
   Where cost text lives decides whether this bites; a Gate 3 matter.
8. **Health in the roadmap.** Resolved by Q-011 and Q-035: the full
   health-tips rule. A vaccination cost range may appear, with no product,
   dose or schedule (Q-132). The evidence names a vaccination programme
   planned with a vet as the standard protection against flock-wide
   disease losses (SRC-061).
9. **Bird types.** The platform already knows broiler, layer and kienyeji
   farmers, with a 500-bird broiler limit in the group-buying pilot
   (SRC-011); that limit binds group buying, not the planner. Q-006 is now
   layers, broilers and improved kienyeji, and one plan may mix them, all on
   deep litter (Q-123). Their houses, densities, feed, cycles and money
   differ (SRC-058, SRC-061). Whether mixed types share one house or each
   gets its own house or section is open (PQ-137).
10. **Prices and costs.** No prices in plans (Q-005) is replaced by ranges
    only (Q-116). Budget bands (Q-032) are replaced by a typed budget
    (Q-115). The evidence is low-confidence, partly out of date and goes
    out of date in months (SRC-059, SRC-060, SRC-063); komy refreshes the
    ranges every 3 months or yearly (Q-130). Every feed price must carry its
    bag size (SRC-063). Currency is not confirmed (PQ-135).
11. **Running cost of a free AI service.** Resolved by Q-012 and Q-049:
    KES 25,000 a month cap, exact (Q-074). AI pictures add a cost per plan
    (Q-117), up to 3 pictures per plan (Q-125). Whether picture costs share
    the cap, how the set-aside for each final design (Q-074) covers 3
    pictures, and the most one plan's pictures may cost are not confirmed
    (PQ-135).
12. **Going public before launch.** Resolved by Q-017: only once the
    launch preconditions are met, including written terms with Anthropic
    (SRC-031, SRC-037). Resolved for the experts by Q-118: the translator
    and the lawyer check before launch; the vet and the fundi later. Terms
    with the picture company are not a launch precondition for now (Q-131;
    PQ-136).
13. **Language and page weight.** English and Swahili throughout (Q-015);
    the translator and the lawyer cover the warning (Q-042). A mini business
    plan, a labelled house drawing and up to 3 AI pictures will weigh more
    than the 100 KB page budget (SRC-009); farmers on phones pay for data
    (A-001).
14. **Where the planner lives.** Resolved by Q-019 and Q-029: inside the
    platform as a tab, with a front-page link (CON-001). Unchanged.
15. **Personal data outside Kenya.** Resolved for Claude by Q-036, Q-038,
    Q-056, Q-058, Q-060, Q-061, Q-065 and Q-066: a lawyer-checked written
    exception; no platform copy more than 31 days after the last visit;
    Anthropic's own keeping stated honestly in komy's confirmed sentence;
    zero retention may be applied for; the safeguards arrangement never
    used; ODPC registration and a DPIA are part of the lawyer's check
    (LP-P4). Not resolved for the picture company: komy chose a lighter
    treatment for now (Q-131); see conflict 25.
16. **Siting and approval rules.** Resolved by Q-043: no siting distances,
    a fixed county note the lawyer checks. SRC-058 found no numeric Kenyan
    setback and reports that some urban residential zones forbid poultry,
    which supports the county note; town plots also need a business permit
    (SRC-061).
17. **More form inputs.** Resolved by Q-055: flock start, warmth of the
    area, ground and experience. Day-old chicks with no power raise a
    warmth safety point (RISK-013); SRC-061 adds carbon monoxide from
    charcoal and fire from bulbs. These inputs were written for layers;
    whether they suit broilers, kienyeji and mixes is a Gate 2 matter.
18. **Refusing versus advising.** The built planner refuses answers outside
    fixed ranges with a message naming each one (FR-009, the separate
    validator, DEC-018). komy now wants free entry and honest advice instead
    (Q-115), and a full plan and picture even when nothing fits, with strong
    warnings (Q-120). What house the plan is drawn for in that case is open
    (PQ-138).
19. **The drawing.** The built sketch is a flat site plan drawn by planner
    code from rule numbers, with "no image" of any kind (CON-005 as
    designed). komy now wants an appealing labelled 3D-style house drawing
    (SRC-064) plus AI pictures (Q-117). Our own drawing can show exact sizes
    from the tables and is the one to build from; the AI pictures cannot be
    relied on for sizes and say so (Q-117, Q-127).
20. **Profit is a promise people may act on.** A profit range is a forecast
    about a person's money. Farmers may borrow or sell assets on the
    strength of it. The evidence shows margins that a small price change or
    one bad batch can wipe out (SRC-059, SRC-061) and lists claims not to
    make (SRC-062). The warning today speaks about building and veterinary
    matters only (Q-004). The money wording and whether the lawyer checks
    money estimates before launch are open (Q-128). Q-120 sharpens this: a
    plan for a farm that cannot hold it still shows a profit range.
21. **Out-of-date prices.** Prices in a plan are only as good as the date
    they were last checked (SRC-060); some figures thought current were
    years old (SRC-063). A plan kept 30 days may show prices that moved
    meanwhile. Resolved in part by Q-130: the month last checked is shown,
    and ranges older than 6 months are flagged.
22. **Rent versus build.** Resolved by Q-121: three ways are compared. The
    evidence has land rent and lease signals and one ready-built farm rent
    listing (SRC-061, low); no lease terms, house lifespan or Kenyan rent
    per bird for a finished house were found. komy's reference plan compared
    a rented facility with a self-built one (SRC-064).
23. **Remade plans and pictures.** Plans that used a rule later found wrong
    are remade (Q-081), and results held during a harm pause may be remade
    (Q-078). With up to 3 AI pictures per plan (Q-125), a remake may also
    mean new pictures and their cost. A Gate 2 matter, after PQ-135.
24. **The approved build work is paused.** TASK-016 (hosted deploy of
    1756d3c) was approved on 2026-12-10 (handoff v032); the reopen
    invalidated that packet. Whether the hosted test copy keeps the current
    planner on meanwhile was decided earlier (no end date, handoff v018) and
    is not changed by this brief.
25. **Privacy promises and the picture company.** The notice must tell
    farmers truthfully where their answers go and how long they are kept
    (Q-036, Q-061 set this standard for Anthropic). Under Q-131 the notice
    names the picture company but cannot yet say how long it keeps what it
    receives or where it handles it, and no lawyer has checked the transfer.
    The county now goes to it as well (Q-126). The hosted test copy already
    lets strangers enter real answers (handoff v018), so if the picture path
    were switched on there, real answers could reach the picture company
    before any check. This is a data-protection risk under Kenya's data
    protection law that komy was told about (Q-131). The data-owner and the
    Kenyan lawyer must see it, and the risk-owner may need to accept it
    formally at a later gate. When "later" ends is open (PQ-136).

## Affected users and stakeholders
Full map in `01-stakeholders.md`. In short:
- **Users:** any farmer in Kenya keeping or planning layers, broilers or
  improved kienyeji, or a mix, using the free public planner page (SRC-001;
  Q-034; Q-029; Q-006; Q-123).
- **People whose work changes:** komy, as operator, owner of the plan
  tables and price ranges (updated every 3 months or yearly, Q-130), the
  person who looks during a harm pause (Q-129), payer of the AI text and
  picture costs, and support contact (SRC-003, Q-012, Q-117).
- **People affected but not in the room:** builders (fundis) who build from
  a plan or a picture; workers and family on farms built from plans; family
  members or lenders who put money in on the strength of a profit range;
  neighbours; the birds' welfare; vets and para-professionals; the AI text
  provider (Anthropic) and a new AI picture company; publishers of the
  published sources; Kenyan building, environment, livestock and
  data-protection authorities; landlords who rent out land or ready-built
  poultry houses (Q-121).
- **Later checkers:** a qualified vet or livestock officer and a fundi or
  quantity surveyor, after launch (Q-030, Q-075, Q-118).
- **Still before launch:** a professional translator and a Kenyan lawyer
  (Q-042, Q-016, Q-050, Q-118).
- **People who must not be affected:** existing group-buying parties and
  registered farmers (SRC-001; Q-034).
- **Decision authority:** komy holds all six capacities (SRC-003).

## Urgency
unknown. I-001's "No deadline" answer was given for I-001 only; whether it
also applies to I-002 has not been asked (Q-018). komy wrote "take as much
as you want time" about the research (SRC-064); that is not a deadline
answer.

## Non-goals
From the owner's idea, the dispatch constraints and the recorded answers
(SRC-001, SRC-002, SRC-008, Q-034). Updated for komy's 2026-12-11 answers:
- No change to the SMS group-buying platform, its pages, SMS texts or rules,
  and no change to its existing tests unless a later packet allows it; the
  only changes to existing pages are the "Farm planner" link on the public
  front page and the tab for signed-in roles (Q-019, Q-029, Q-034).
- No change to I-001 (blog and web academy); komy's request for more
  academy posts (SRC-064) belongs there.
- No fee, charge or subscription for farmers; the planner is free.
- No SMS-provider, payment, credit-bureau or messaging-app integration.
- No real personal data outside production (made-up data only in local,
  staging, test and hosted-staging copies), except the hosted test copy
  exposure komy accepted (handoff v018).
- No copying or reproduction of the 14 third-party TikTok images, the
  labelled reference pictures or the Ghanaian business plan komy showed,
  and no Ghanaian figures used (SRC-007, SRC-064, Q-133).
- No plan presented as certified, approved or guaranteed for construction;
  every plan carries the warning (SRC-002, Q-004).
- No money figure presented as exact or guaranteed: prices, costs, income
  and profit are ranges only and marked "estimate only" (Q-116, Q-030,
  Q-075). Promising a profit or a buyer is also out (analyst reading of
  "estimate only", supported by SRC-062; the exact wording is Q-128, open).
- No structural design: layout and sizes only; parts named with overall
  sizes only, no beam or post sizes, post spacing, foundation depth or roof
  strength; the structure is left to a qualified fundi or engineer (Q-009,
  Q-122).
- No AI picture presented as the one to build from; our exact drawing is
  (Q-127).
- No name, phone number or exact location asked or sent to any AI service
  (Q-007, Q-010); no budget, private link or other answer sent to the
  picture company (Q-126).
- No medicine, vaccine product, dose, schedule or diagnosis anywhere in a
  plan; health problems referred to a registered vet or para-professional
  (Q-011, Q-035, Q-132).
- No free-text box on the form; fixed choices and typed numbers only
  (Q-021, Q-115).
- No fixed bands or upper or lower limits on length, width or budget; the
  planner advises instead of refusing (Q-115, Q-120).
- No siting distances and no county-approval advice; a fixed county note
  instead (Q-043).
- No AI service other than Anthropic's Claude for text and one AI picture
  service for the house pictures (Q-117, Q-124).
- No cage houses: deep litter only, for every bird type and for mixes
  (Q-039, Q-123).
- Not before launch: checks by a vet or livestock officer or a fundi or
  quantity surveyor; a qualified checker comes later (Q-030, Q-075, Q-118).
- Removed from the non-goals by this rework: "no broiler or kienyeji plans
  at first" (Q-006 re-answered) and "no prices in plans" (Q-005 replaced by
  Q-116).

## Profile recommendation
Decided by the sponsor: **sensitive**, triggers safety, customer-data,
compliance and security-privacy (MANIFEST.md Profile; SRC-016). The rework
does not lower any trigger and strengthens three. New evidence for the
sponsor's record:
- **Safety:** plans now cover three bird types, mixes and money as well as
  building; the numbers rest on published sources, not a qualified checker,
  until after launch (Q-030, Q-075, Q-118). A full plan is given even for
  land or money far too small (Q-120). Margins in the evidence are thin and
  one bad batch can wipe them out (SRC-061).
- **Customer data and security-privacy:** a second outside company (the
  picture service) receives house sizes, bird type, number of birds and the
  county (Q-117, Q-126), with a lighter privacy treatment for now (Q-131);
  the budget is now an exact typed amount sent to Claude (Q-115, Q-134).
- **Compliance:** money estimates (profit ranges) people may act on, whose
  wording and lawyer check are open (Q-128); a transfer to the picture
  company that the lawyer has not checked (Q-131).
- Identity, payments, irreversible migration: none found (no sign-in, no
  name or phone; the budget is an input, not a payment; an add-on).
Project policy keeps sensitive work fail-closed unless the project enables
sensitive workflows; komy accepted lifting that lock without the toolkit's
live acceptance run (Q-097).

## Questions
### Answered in this rework
Proposed as PQ-118 to PQ-134 and recorded by the lead under the same
numbers (MANIFEST.md Questions; every receipt user-turn:2026-12-11, label
shown). "Recommended?" says whether komy chose the recommended option.

| Id | Question (short) | komy's answer | Recommended? | Receipt label |
| --- | --- | --- | --- | --- |
| Q-118 | Launch before the vet and fundi check? | Yes; vet and fundi later; translator and lawyer before launch | yes | Launch: Yes, vet/fundi later (Recommended) |
| Q-119 | Keep two steps? | Yes: quick result, then full mini plan, exact drawing, AI picture, rent versus build and roadmap after the farmer says yes | yes | Two steps: Yes, two steps (Recommended) |
| Q-120 | Full plan when land or money is far too small? | Full plan and picture anyway, with strong warnings | no | Too small: Full plan anyway |
| Q-121 | What does "rent" mean? | Show all three: rent a ready-built house, lease land and build, build on own land | no (recommended: ready-built house only) | Rent: Show both |
| Q-122 | May the drawing name structural parts? | Parts with overall sizes only; no structural design numbers; structure note stays | yes | Drawing: Parts + overall sizes (Recommended) |
| Q-123 | One bird type or a mix; deep litter only? | A mix allowed; deep litter only, no cages | no | Bird mix: Allow a mix |
| Q-124 | Which picture company? | Design compares 2 or 3; komy chooses | yes | Company: Compare 2-3, I choose (Recommended) |
| Q-125 | Picture costs, pictures per plan, units | Up to 3 pictures per plan; cap, per-plan limit and units not separately chosen (PQ-135) | no (recommended: 1 picture) | Picture cost: Up to 3 pictures |
| Q-126 | What goes to the picture company? | House sizes, bird type, number of birds, part names and the county; never budget, private link or other answers | no (recommended: without county) | Send what: Also the county |
| Q-127 | Which drawing to build from? | Our exact drawing; the AI picture says illustration only | yes | Build from: Our exact drawing (Recommended) |
| Q-129 | Who looks during a harm pause? | komy, against published sources; wrong numbers replaced before resuming | yes | Harm check: You check sources (Recommended) |
| Q-130 | Who updates prices, how often? | komy; fast-moving prices every 3 months, the rest yearly; month shown; flag over 6 months | yes | Prices: You, every 3 months (Recommended) |
| Q-131 | Same privacy treatment as Claude for the picture company? | Lighter for now: named in the notice only; keeping terms, lawyer-checked exception and accepted terms later; komy told it is riskier under Kenya's data protection law | no | Privacy: Lighter for now |
| Q-132 | Vaccination cost range? | Yes, cost range only | yes | Vaccines: Yes, cost range only (Recommended) |
| Q-133 | Ghana plan inspiration only? | Yes, inspiration only, no Ghanaian figures | yes | Ghana plan: Inspiration only (Recommended) |
| Q-134 | Does Claude get the exact budget? | Yes; never the picture company | yes | Budget: Yes, Claude gets it (Recommended) |

### Still open
| Id | Class | Gate | Question | Answer owner | Due |
| --- | --- | --- | --- | --- | --- |
| Q-128 | blocking | 2 | What does the "estimate only" money warning say, and does the lawyer check money estimates before launch? (The proposed wording: "All prices, costs and profits are estimates from published sources last checked in [month]. They change. Check prices locally before you spend money. We do not promise any profit.") The "strong warnings" for a too-small plan (Q-120) are proposed to be settled with it (analyst reading; see PQ-138) | product-owner, risk-owner | requirements approval |
| Q-014, Q-018 | non-blocking | 2, 1 | What farmers ask today; deadline | product-owner, sponsor | as recorded |
| Q-025, Q-026, Q-027 | non-blocking | 2 | Wait time, lost link, tick box for the warning | as recorded | as recorded |
| Q-062 | non-blocking | 3 | Sealed copy counts as "no copy"? | data-owner | before DEC-003 decision |

### Proposed in this update
Ranked by how much later work each answer unblocks. Written for komy in
plain words. Owner: komy in the named capacity. Resolution owner: the lead.
None blocks Gate 1; all four are needed before the requirements are
approved. For PQ-136 and PQ-138 the analyst gives no recommendation,
because komy has already chosen; these only make his choice precise.

| Id | Class | Gate | Question (plain words) | Why it matters | Example answers | Answer owner | Due |
| --- | --- | --- | --- | --- | --- | --- | --- |
| PQ-136 | blocking | 2 | For the picture company you chose "lighter for now": it is named in the privacy notice, and its keeping terms, the lawyer's check and accepted terms come later. When is "later"? | Decides whether any real farmer's answers reach an unchecked company, what the notice can truthfully say, and whether a formal risk acceptance is needed | (a) Before the planner goes public: the lighter version applies only while testing with made-up answers, and the hosted test copy does not send anything to the picture company; (b) after launch, by a date you set, with the risk written down and accepted by you as risk-owner at the requirements gate, and the notice saying plainly that we do not yet know how long that company keeps what it receives; (c) other | data-owner, risk-owner | before requirements freeze |
| PQ-135 | blocking | 2 | You chose up to 3 pictures per plan. Please confirm the rest: do picture costs come out of the same KES 25,000 a month? Does every first-step plan set aside enough for 3 pictures, as it does for the final text (Q-074)? Is the most one plan's pictures may cost set once real prices are known, with you confirming the number? Are all money figures in Kenya shillings, with land in metres or feet as now? | Without these, the monthly money cannot be protected and tables cannot be written | (a) Recommended: yes to all four; (b) a separate picture budget; (c) other | sponsor | before requirements freeze |
| PQ-137 | blocking | 2 | When a plan mixes bird types, do they share one house, or does each type get its own house or walled section on the same plot? | Broilers leave every 5 to 6 weeks and their house is cleaned and left empty 7 to 14 days; layers stay about 17 to 18 months (SRC-061). Sharing a house changes space, cleaning and disease risk, and the drawing | (a) Recommended: each type gets its own house or walled section, each sized from its own table, on one plot; (b) all in one house; (c) other | product-owner, risk-owner | before requirements freeze |
| PQ-138 | blocking | 2 | When land or money is far too small, you chose a full plan and picture with strong warnings. Which house is the plan drawn for? | Decides what the drawing, the costs and the profit range describe, and what the warning must say | (a) The smallest sensible house for his bird type, with a clear top line such as "Your land or money is not enough for this house; you would need about X more"; (b) the house for the number of birds he asked for, with the same top line; (c) other | product-owner | before requirements freeze |

## Assumptions
Recorded: A-001 and A-002 open, A-003 validated (MANIFEST.md Assumptions).
Proposed in this rework: PA-04, PA-05 and PA-06.

| Id | Assumption | Why it matters | Validation owner | How it could be checked |
| --- | --- | --- | --- | --- |
| A-001 (PA-01) | Farmers who would use the planner can reach and use a web page on a phone with internet; the existing platform is SMS-first (SRC-009) | If false, OUTCOME-001 cannot be met; a heavier plan with drawings makes it harder (conflict 13) | product-owner | ask a few farmers who ask komy today (Q-014), or count visits to the planner link after launch |
| A-002 (PA-02) | The 20 final designs a month target is a suggestion komy accepted with no demand baseline (SRC-006, SRC-020) | The target cannot be judged until a baseline exists | sponsor | Q-014 and the first 3 months of counts |
| A-003 (PA-03) | komy does not read planner records by direct database access; only the pages are checked | Q-023 promises counts only | data-owner | validated (SRC-031) |
| PA-04 | Farmers read money ranges marked "estimate only" as estimates and check prices locally before spending | If false, the "estimate only" approach komy chose does not protect them (conflict 20) | product-owner | a short read-through with a few farmers before launch |
| PA-05 | Published sources are good enough to give honest ranges for the three bird types | The evidence is medium for housing (SRC-058) and low for prices and performance (SRC-059, SRC-060, SRC-061), with some figures found to be years old (SRC-063) | product-owner | the researcher's records, and the qualified checker later (Q-030, Q-075) |
| PA-06 | A farmer given a full plan for land or money far too small (Q-120) reads the strong warning and does not build or borrow as if the plan fitted | If false, Q-120 leads farmers to spend on plans they cannot carry out (conflict 20) | product-owner, risk-owner | the same read-through as PA-04, using a too-small example |

## Limits of this rework
- komy's request and reference material are now recorded (SRC-064). His
  answers Q-115 to Q-134 are recorded in MANIFEST.md Questions with their
  receipts; no separate evidence record of them exists.
- SRC-061 and SRC-063 rest partly on search excerpts; several price groups
  (building materials, wages, utilities, land lease) could not be checked
  on full pages (SRC-063).
- `02-requirements.md` and later drafts still describe the earlier scope
  (layers only, budget bands, refusals, no prices, Claude only, vet and
  fundi checks before launch). They are reworked after this brief is
  approved.

## GOAL-001 - Free AI farm planner and mini business plan for any farmer in Kenya
Owning-gate: 1
Statement: Any farmer in Kenya keeping or planning layers, broilers or improved kienyeji, or a mix of them on deep litter, can use a free public web page to type the length and width of his land and his budget freely and answer a few other questions, and receive in two steps an honest AI-written opinion and mini business plan: first a space check, a budget check and rough money ranges; then, after he confirms, our own exact labelled drawing of the house to build from (parts with overall sizes only) and up to 3 AI pictures of it marked for illustration only, setup costs, running costs per month, an income range and a profit range shown as ranges only, a comparison of renting a ready-built house, leasing land and building, and building on his own land, and a step-by-step roadmap, all from published sources and marked as an estimate only, each carrying the warning that the platform is not responsible for how it is built or used, and given with strong warnings even when his land or money is far too small; it is an add-on that leaves the SMS group-buying platform unchanged apart from a "Farm planner" link on the public front page and a tab for signed-in roles.
Source: SRC-001 and SRC-026 (free, public, any farmer in Kenya and add-on; Q-034), SRC-002 (Q-001), SRC-005, SRC-008, SRC-019 (Q-019), SRC-020 and SRC-022 (Q-029), SRC-064; Q-006, Q-115, Q-116, Q-117, Q-030 and Q-075, Q-119 to Q-123, Q-125, Q-127 (komy, user-turn:2026-12-11)

## OUTCOME-001 - Farmers start from a confirmed plan
Owning-gate: 1
Links: GOAL-001
Metric: final designs (the second step, after the farmer confirms) produced a month, counted without anything about any farmer (Q-013, SRC-020, SRC-029); the two steps stay (Q-119)
Baseline: 0 final designs a month for real farmers; at base SHA 1756d3c the planner exists on test copies only, with a stand-in instead of Claude, and is switched off in production (analyst inspection; MANIFEST.md Approvals handoff v018); farmers ask komy weekly, no count (SRC-006)
Target: 20 final designs a month within 3 months of launch (Q-013, SRC-020); an accepted "all suggestions" target with no demand baseline (A-002, open); deadline unknown (Q-018)
Guardrail: The SMS group-buying platform does not change: every test and build check that passes at the base SHA still passes unchanged, and no group-buying page, SMS text or rule changes, apart from the "Farm planner" link on the public front page and the tab for signed-in roles (SRC-001, SRC-008 and SRC-026, Q-034; SRC-010; Q-019, Q-029); no fee, payment, SMS-provider, credit-bureau or messaging-app integration appears (SRC-008, SRC-010); no plan is shown without the warning (SRC-002, Q-004) and the "estimate only" wording (Q-030, Q-075; exact wording Q-128, open); no price, cost, income or profit is shown as a single exact figure, only as a range with the month it was last checked (Q-116, Q-130); every number in a plan traces to a fixed table whose source is a recorded published source or a qualified checker (Q-008, Q-030, Q-075), except the labels inside the AI pictures, which komy accepted may be wrong and which always say they are for illustration only (Q-117, Q-127); no name, phone number or exact location reaches any AI service (Q-007, Q-010), and nothing but house sizes, bird type, number of birds, part names and the county reaches the picture company (Q-126); no real personal data exists outside production, apart from the hosted test copy exposure komy accepted (SRC-008, SRC-009; handoff v018); nothing of the third-party TikTok images, the reference pictures or the Ghanaian plan is reproduced (SRC-007, SRC-064, Q-133); the month's AI spending never passes KES 25,000 (Q-012, Q-074; whether picture costs share it: PQ-135). Harm and quality guardrails, counted with nothing about any farmer: komy is alerted whenever more than 1 plan in 4 in a day is withheld by the text check (Q-041, SRC-025); wrong-plan reports are counted monthly and any report of harm to people or birds pauses new plans and final designs until komy has looked against the published sources (Q-129) and, if a rule was found wrong, until the number is replaced from a better published source and the corrected version is approved, and plans already shown that used a rule found wrong carry a fixed notice and are remade at the farmer's next visit (Q-047, Q-076 a, Q-077 b, Q-078 c, Q-079 a, Q-081 a, Q-129)
