# Requirements

> Author: business analyst. Every graph node is a level-two heading with its
> machine fields on the lines directly below it (no blank line in between).
> `Links` and `Verification` take comma-separated exact ids. Prose mentions do
> not create edges.
>
> Status: **ready for requirements review pass 002.** This is the rework
> after requirements review pass 001 (`reviews/requirements-001.md`,
> findings F-001 to F-014). It includes komy's answers to Q-015, Q-016 and
> Q-033 to Q-057 (SRC-022 to SRC-030). No recorded blocking question is
> open in MANIFEST.md. The analyst proposes one new blocking question, PQ-58.
> It asks what "no backup keeps planner data beyond 31 days" (Q-056) is
> counted from. It is due before Gate 2 approval, not before review (see
> "Approval preconditions"). Open non-blocking: Q-014, Q-017, Q-018, Q-024
> to Q-028, Q-030. Every `Priority`, every RISK `Treatment`, `Likelihood`
> and `Impact`, and every number marked "analyst proposal" is the analyst's
> proposal; komy decides them at approval.
>
> **Deletion and backup limits, stated once** (Q-022, Q-038, Q-053, Q-056;
> SRC-020, SRC-023, SRC-029, SRC-030). The plan is due for deletion 30 days
> after the farmer's last visit. The deletion runs once a day, so the
> planner's live records remove it at the first daily run after those 30
> days, and never later than 31 days after the last visit. Backups age out
> by themselves; no backup copy is kept more than 31 days. Server logs may
> keep a planner visitor's internet address for at most 7 days, and never
> keep his link or answers. "30 days" in Q-022 and Q-053 is when the plan
> becomes due for deletion. "31 days" in Q-038 is the latest the daily run
> may remove it. These do not conflict. Whether the backups' 31 days counts
> from when each backup is made or from the farmer's last visit is PQ-58.
>
> "Free", "public", "any farmer in Kenya", "add-on", "group buying
> unchanged" and "existing tests unchanged unless the final packet allows a
> change" are confirmed for I-002 (Q-034, SRC-026).
>
> Names used: **the planner** is the free public AI farm planner, a new tab
> inside the main platform, one website with the same sign-in and backups
> (Q-019, SRC-019). **Checked rules** are the fixed plan rules a qualified
> Kenyan livestock officer or vet writes or checks once and komy approves
> (Q-002). **Test copy** means local, staging, test and hosted-staging
> copies, which hold made-up data only. **The warning** is the Q-004 text.

## Current process
1. A farmer who wants to start or build a poultry unit asks komy, weekly by
   komy's account (SRC-006). How (phone, SMS, visit) and about what is
   unknown (Q-014).
2. komy answers from experience. No tool, guide or record is used that we
   know of (Q-014).
3. komy found inspiration in third-party images of a 1,500-layer house
   concept (SRC-007); these are not used as rules.
4. The platform has no planner, plan record or AI (SRC-012, SRC-015).

## Target process
1. The farmer opens the planner without signing in, from the "Farm
   planner" link on the public front page; signed-in roles also see it as a
   tab (Q-029, SRC-020). The front page is an existing page; adding this
   link changes it, as Q-029 allows (CON-001). Today no public page takes
   input from a visitor who is not signed in, other than the sign-in steps
   and the admin login, and the existing terms page needs sign-in (SRC-012),
   so everything the farmer must read, including the warning, is on the
   planner pages themselves.
2. The whole planner (form, notice, warning, plans and roadmap) is in
   English and Swahili (Q-015, SRC-025). He sees the warning (Q-004): "This is a preliminary guide, not a construction or veterinary plan. Have it checked by a qualified fundi, engineer and vet before building. We are not responsible for how it is built or used." Whether
   he must tick to accept it is open (Q-027). A professional translator
   writes the Swahili warning, the Kenyan lawyer checks both languages and
   komy approves (Q-042, SRC-025). Before he submits, the page also tells
   him what is kept, for how long, that his answers go to Anthropic's
   Claude, how backups and Claude's own keeping work, and the platform's
   existing privacy contact (FR-011; Q-036, Q-037, Q-038, SRC-023).
3. He enters, by fixed choices and numbers only: land size as the length
   and width of the space he can build on, in metres or feet (he picks)
   (Q-045, SRC-024), county (not his exact location), budget band (under
   KES 200,000; KES 200,000 to 500,000; over KES 500,000), target number of
   layers (layers only at first, Q-006), water source (piped, borehole,
   rain tank, none) and power (mains, solar, none) (Q-032, SRC-021). At
   komy's request (Q-055, SRC-030) the form also asks four fixed-choice
   questions: how the flock starts (day-old chicks; young growing birds;
   birds ready to lay; not sure), how warm the area is (hot; warm; cool
   highland; not sure), what the ground is like (flat and dry; sloping;
   gets wet after rain; not sure) and whether he has kept chickens before
   (first time; a few home chickens; kept layers). There is no free-text box, only fixed
   choices and numbers (Q-021). He is never asked for his name or phone
   number (Q-007, Q-010).
4. The checked rules work out the numbers (house size, number of birds that
   fit the land and the budget band, feed and water amounts, ventilation
   sizes, and the step-by-step timings; the budget band suggests a matching
   flock size without listing prices, Q-032) (Q-008). A qualified Kenyan
   livestock officer or vet writes or checks the bird, feed, water,
   ventilation and timing rules once and komy approves them (Q-002, Q-040);
   a qualified fundi or quantity surveyor checks the materials rules and the
   budget-to-birds table (Q-031, Q-033). Every kind of number a plan may
   contain, and its checker, is listed under "Kinds of number in a plan"
   below.
5. Claude writes the preliminary plan and roadmap around those numbers,
   explaining them, without changing them (Q-007, Q-008). The planner checks
   the text before showing it (FR-003).
6. The farmer sees the preliminary plan: layout and sizes only, the warning,
   and a clear note to have the structure designed and checked by a
   qualified fundi or engineer (Q-009). He gets a private link (Q-010).
   The preliminary plan contains one deep-litter layer house with its size
   and number of birds; a feed store, water point, manure shed and
   clean-entry point on a sketch with sizes; feed and water amounts; and an
   outline of the step-by-step plan. Deep litter only at first; no cages
   (Q-039, SRC-024). Plans leave out siting distances and county approval.
   Every plan carries a fixed note telling the farmer to check with his
   county, and the Kenyan lawyer checks that note (Q-043, SRC-030; BR-008).
   The four extra answers shape the plan only through the vet's checked
   rules (FR-016).
7. Within 30 days of his last visit he opens the private link, reviews the plan and confirms
   it (Q-001, Q-010).
8. The planner prepares the fuller final design and full roadmap: a printable layout
   drawing with sizes, a list of materials and the full step-by-step
   roadmap, with no prices (Q-005, SRC-020); materials quantities come from
   rules a qualified fundi or quantity surveyor checks once and komy
   approves, and until then say "approximate; confirm with your fundi"
   (Q-031, SRC-021), following the SMS tips rule in full: general husbandry
   only, no medicine, vaccine product, dose or diagnosis, and health problems
   referred to a registered vet or para-professional (Q-011, SRC-013); it may
   say "plan your vaccinations with a vet" (Q-011). Again with the warning and structure note.
9. 30 days after the farmer's last visit to the plan, his inputs and plans
   become due for deletion (Q-003, Q-010, Q-022, Q-053). The daily deletion
   run removes them the first time it runs after those 30 days, so never
   later than 31 days after the last visit (Q-038, SRC-023). Backups age
   out by themselves, and no backup copy is kept more than 31 days (Q-056,
   SRC-030; what the 31 days counts from is PQ-58). The notice says how
   long. Server logs may keep a planner visitor's internet address for at
   most 7 days, as for the blog and academy, and never keep his link or
   answers (Q-038, Q-056). Claude is used with its shortest keeping setting,
   and the notice says so (Q-038; see "Where planner data may sit").
10. komy pays the AI cost, capped at KES 25,000 a month (Q-012, raised at
    read-back, SRC-022). A plan starts only if it cannot push the month's
    spending past the cap; otherwise the planner pauses until next month
    with a polite message. komy sets the exchange rate by hand and checks it
    against the bill (Q-049, SRC-022, SRC-026). The month follows Kenya time
    (East Africa Time), as every day boundary in the platform does
    (SRC-012, config/settings/base.py).

## Exceptions and manual fallbacks
- **Inputs too small or out of range** (the land or budget band cannot fit
  the smallest house the checked rules allow, or land size or target
  number of layers is not a whole number inside the range the checked
  rules allow): the planner says so plainly and shows no plan; it never
  guesses (FR-009). The smallest and largest values come from the checked
  rules (Q-002, Q-033). Fallback: the farmer asks komy, as today.
  Length and width given in feet are converted to metres before the rules
  are applied, and the plan shows sizes in the unit the farmer picked
  (Q-045; conversion and display unit are an analyst proposal).
- **Other birds:** cannot be asked for. The form has no bird-type field and
  no free-text box (Q-021, Q-032); the planner page states that it covers
  layers only (FR-001; Q-006). Broilers and kienyeji may be added later
  (Q-006). This replaces the earlier "other birds" exception, which could
  not happen (F-009).
- **Too many layers:** the planner plans for the most layers that fit the
  land and budget band and says plainly why (Q-046, SRC-024; FR-015).
- **Water source "none":** the plan adds the water storage the birds need
  and says a water source must be ready first (Q-046; FR-015).
- **Power "none":** the plan uses nothing that needs power (Q-046; FR-015).
- **"Not sure" on how the flock starts, how warm the area is, or the
  ground:** the plan uses the setting the vet's checked rules name for
  "not sure". The AI never guesses it (Q-055, SRC-030; FR-016).
- **Day-old chicks with power "none":** chicks need warmth. How warmth is
  given, and how long it lasts, comes only from the vet's checked rules,
  and the plan uses only what those rules allow without power. The AI
  never suggests a way to give warmth that the rules do not name (Q-046,
  Q-055; FR-016, RISK-013).
- **Ground that gets wet after rain, or sloping ground:** the sketch places
  the house, manure shed and water point as the vet's rules say. A note
  tells the farmer to have drainage checked by his fundi. The plan gives no
  foundation or raised-floor design, which is structural (Q-009, Q-055;
  FR-016).
- **Siting and county approval:** plans give no distances from
  neighbours, boundaries or water sources and no approval advice; every
  plan carries the fixed county note (Q-043; BR-008). A distance in AI text
  is not an allowed kind of number, so the check withholds it (FR-003).
- **AI unavailable or its text fails the check:** the farmer sees "The
  planner is busy, please try again later"; nothing that failed the check
  is shown (Q-020, SRC-020). Each withheld plan is counted, with nothing
  about any farmer, and komy is alerted if more than 1 plan in 4 is
  stopped in a day, so a check that blocks every plan cannot go unnoticed
  (FR-012; Q-041, SRC-025).
- **Monthly cap reached:** the planner pauses with a polite message until
  next month (Q-012). Whether farmers who already hold a preliminary plan
  may still confirm and get the final design is open (Q-024).
- **Private link lost:** with no name or phone kept, the plan cannot be
  recovered; the farmer starts again (Q-026 confirms whether that is
  acceptable).
- **Link opened after deletion:** the page says the plan has expired and
  invites the farmer to start again; nothing of the old plan remains
  (FR-004).
- **Link forwarded to someone else:** anyone holding the link sees the plan
  (RISK-005).
- **Names or phone numbers typed in:** not possible; there is no free-text
  box (Q-021).
- **A plan is wrong and the farmer complains:** komy is the support contact
  (SRC-003); komy sees only counts and totals, never an individual plan (Q-023,
  SRC-021), so komy helps from what the farmer tells him. komy may open a
  farmer's plan link only when the farmer himself chooses to send it for
  help, and keeps no copy (Q-048, SRC-023). Wrong-plan reports are counted
  each month, with nothing about any farmer; any report of harm to people
  or birds pauses new plans until the rule checker has looked (Q-047,
  SRC-025; FR-014).
- **A signed-in party uses the planner:** the plan is not joined to the
  party's account or session identity; it behaves exactly as for a visitor
  who is not signed in (FR-013).

## Kinds of number in a plan
Answers F-004. BR-002 and FR-003 allow only these kinds of number in a plan
or roadmap. Each kind names its checker. Every checker does its check
before launch, not before the planning approvals (Q-050, SRC-026; see
"Launch preconditions").

| Kind of number | Example | Comes from | Checker | State |
| --- | --- | --- | --- | --- |
| Bird density, house size, number of birds, feed and water amounts, water storage when water source is "none" | 300 birds in 60 square metres | checked rules | livestock officer or vet, komy approves (Q-002, Q-046) | decided |
| Sizes on the preliminary sketch (feed store, water point, manure shed, clean-entry point) | manure shed 3 m by 2 m | checked rules | livestock officer or vet, komy approves (Q-002, Q-039) | decided |
| Materials quantities | number of iron sheets | checked rules | fundi or quantity surveyor, komy approves; "approximate; confirm with your fundi" until then (Q-031) | decided |
| Suggested flock size from the budget band | (made-up) about 300 layers for KES 200,000 to 500,000 | budget-to-birds table | fundi or quantity surveyor, komy approves; "approximate; check costs locally" until then (Q-033, SRC-024) | decided |
| Ventilation sizes (openings, house height), for each warmth choice (hot, warm, cool highland, not sure) | (made-up) side openings 1 m high | checked rules | livestock officer or vet, komy approves (Q-040, Q-055; SRC-024, SRC-030) | decided |
| Step-by-step timings (ages in weeks, days between steps), for each flock-start choice | (made-up) "at 18 weeks" | a fixed, checked timeline | livestock officer or vet, komy approves (Q-040, Q-055; SRC-024, SRC-030) | decided |
| Brooding corner size, warmth period and feed amounts while young, when the flock starts as day-old chicks or young growing birds | (made-up) brooding corner 2 m by 2 m for 3 weeks | checked rules | livestock officer or vet, komy approves (Q-055, SRC-030) | decided |
| Placement on the sketch by ground type (no structural sizes) | (made-up) manure shed 10 m downhill of the house | checked rules | livestock officer or vet, komy approves (Q-055, SRC-030) | decided |
| Step numbers and counts of steps | "Step 3 of 8" | the roadmap's own order | none needed (Q-057, SRC-030) | decided |
| The farmer's own answers repeated back | "your budget band: KES 200,000 to 500,000" | the form | none needed (Q-057, SRC-030) | decided |
| Fixed texts (the warning, notice, county note, budget band labels) | "under KES 200,000" | approved fixed texts | lawyer checks the warning, the notice and the county note in both languages (Q-004, Q-016, Q-042, Q-043, Q-057) | decided |
| Siting distances (from neighbours, boundaries, water sources) | none: never shown | left out of plans | not applicable: withheld by FR-003 (Q-043, SRC-030) | decided |

## Where planner data may sit
Answers F-002. Every place the farmer's answers, plans, AI text, private
link or visitor address may sit, and the limit for each. Platform facts
below were read by the analyst at base SHA caa931d8 (files named in
brackets) and are not yet an evidence record; the lead may have them
registered (proposed for the researcher).

| Place | What may sit there | Limit | State |
| --- | --- | --- | --- |
| The planner's own records in the application database | answers, plans, AI text, link | due for deletion 30 days after the last visit; removed at the first daily run after that, never later than 31 days after the last visit (FR-006, NFR-003) | decided (Q-022, Q-038, Q-053) |
| Platform backups and point-in-time recovery archive (shared with the platform, Q-019; the platform's component list names "backups_and_wal_archive" [apps/ops/inventory.py]; LP-1 asks for a host with point-in-time recovery [docs/evidence/SLICE-001-evidence.md]) | copies of the above until the backup ages out | backups age out by themselves; no backup copy holding planner data is kept more than 31 days; the notice says how long (Q-038, Q-056). What the 31 days counts from (when each backup is made, or the farmer's last visit) is PQ-58 | decided; reading of the start point PQ-58 |
| Web-server and application logs (the platform's component list names "application_logs" [apps/ops/inventory.py]) | the visitor's internet (IP) address | never the link or answers (Q-038); the visitor's internet address at most 7 days, as for the blog and academy (Q-056, SRC-030) | decided |
| The platform's event log (append-only, kept 3 years [apps/core/models.py, apps/privacy/retention.py, SRC-014]) | anything the planner writes to it | the planner writes no answer, plan text or link into it; follows from Q-038 ("everything a farmer enters is gone within 31 days at most"), since the event log keeps entries 3 years | decided (follows from Q-038) |
| The AI provider (Anthropic's Claude, Q-007) | each request and reply, for the provider's own keeping period | Claude is used with its shortest keeping setting, and the notice says so (Q-038); the provider's actual period is not yet in any evidence record and is confirmed at Gate 3 | decided |
| Monthly counts (FR-010, FR-012, FR-014) | numbers only, nothing about any farmer | kept; holds no answers, link or address | decided (Q-023) |

## Approval preconditions
Answers F-008. These must be true before the lead asks komy to approve the
requirements.
1. **Met.** Each "all suggestions" answer (Q-002 to Q-013, Q-019 to Q-023,
   Q-029, Q-031, Q-032) was read back to komy in groups and confirmed or
   changed: group A (Q-003, Q-007, Q-008, Q-009, Q-010; Q-051, SRC-027),
   group B (Q-002, Q-004, Q-006, Q-011, Q-019; Q-052, SRC-028), group C
   (Q-005, Q-013, Q-020, Q-021, Q-022; Q-053, SRC-029), group D (Q-023,
   Q-029, Q-031 confirmed; Q-012 changed to KES 25,000; Q-032 to be widened
   by Q-055; Q-054, SRC-022). Q-044, which asked for this read-back, is
   answered (SRC-030). The Q-004 read-back quoted the short form of the
   warning; komy confirmed the full wording (Q-057, SRC-030).
2. **Met.** Q-034 and Q-035 are answered (SRC-026, SRC-025).
3. **Met for recorded questions.** Every recorded blocking question is
   answered: Q-043, Q-055 and Q-056 (SRC-030). Every row in "Kinds of
   number in a plan" and "Where planner data may sit" has a decided state.
   The small confirmations in Q-057 are given (SRC-030).
4. **Not met.** The analyst's new blocking proposal PQ-58 (what the 31-day
   backup limit counts from) is answered before komy is asked to approve.
   It does not hold up review pass 002.

## Launch preconditions
The specialist checks are done before launch, not before the planning
approvals (Q-050, SRC-026). They do not hold up the requirements approval;
each must be done and recorded before the planner goes public. Answers
F-014. Recording them with `pex.sh specialist require` (required by:
launch) is a lead action.

| LP-P | Check | Specialist | Source | Verified by |
| --- | --- | --- | --- | --- |
| LP-P1 | Writes or checks the bird density, house size, sketch sizes, feed, water, water storage, ventilation and step-by-step timing rules; also the rules for the four extra inputs: flock start (brooding corner, warmth and its period, young-bird feed, timings), warmth of the area (ventilation), ground type (placement on the sketch), and the setting used for each "not sure"; komy approves | qualified Kenyan livestock officer or vet | Q-002, Q-040, Q-050, Q-055 | VER-016 |
| LP-P2 | Checks the materials-quantity rules and the budget-to-birds table; komy approves | qualified fundi or quantity surveyor | Q-031, Q-033, Q-050 | VER-016 |
| LP-P3 | Writes the Swahili warning, the Swahili privacy notice and the Swahili county note; komy approves | professional translator | Q-042, Q-057 (notice); county note: analyst proposal, see BR-008 | VER-017, VER-020 |
| LP-P4 | Checks the warning, the notice and the county note in English and Swahili, and the data handling, including the written exception for Claude handling answers outside Kenya | Kenyan lawyer | Q-004, Q-016, Q-036, Q-042, Q-043, Q-050 | VER-017, VER-020 |
| LP-P5 | Reviews the medicine and dose texts in the NFR-006 test set | qualified Kenyan livestock officer or vet | Q-041 | VER-023 |

LP-P5 is the analyst's reading of NFR-006's verification method, not a
separate owner answer.

## BR-001 - Every plan carries the non-responsibility warning
Owning-gate: 2
Links: OUTCOME-001
Statement: Every preliminary plan and final design, on screen and in any form the farmer can keep, carries the warning in English and Swahili: "This is a preliminary guide, not a construction or veterinary plan. Have it checked by a qualified fundi, engineer and vet before building. We are not responsible for how it is built or used." A professional translator writes the Swahili text, a Kenyan lawyer checks both languages once before launch, and komy approves.
Source: SRC-002 (Q-001), SRC-019 and SRC-028 (Q-004), SRC-025 (Q-042), SRC-030 (Q-057, full wording confirmed)
Rationale: komy wants it clear that plans are guidance, not a guaranteed or certified construction design.
Owner: risk-owner
Priority: must
Consequence-of-omission: A farmer may treat a plan as guaranteed and hold komy responsible for losses.
Example: Given a farmer's preliminary plan, when it is shown or saved, then the warning is visible on it.
Acceptance-oracle: On every plan screen and every saved or printed form of a made-up plan, the approved warning text appears word for word in English and in the translator's Swahili text that komy approved, and the lawyer's check of both languages is recorded before launch (launch precondition LP-P3, LP-P4).
Assumptions: none
Dependencies: the translated and approved Swahili warning (launch precondition LP-P3)
Open-questions: Q-027

## BR-002 - Checked rules set every number; the AI only explains
Owning-gate: 2
Links: OUTCOME-001
Statement: A qualified Kenyan livestock officer or vet writes or checks the fixed rules once (bird densities, house sizes, sketch sizes, feed, water, ventilation sizes and step-by-step timings, and how each of the four extra inputs of Q-055 and each "not sure" changes them), a qualified fundi or quantity surveyor checks the materials-quantity rules and the budget-to-birds table once, and komy approves them, all before launch; until the materials rules are checked, the materials list says "approximate; confirm with your fundi", and until the budget table is checked, the suggested flock size says "approximate; check costs locally"; each "approximate" label goes once its check is done. Every number in a plan or roadmap is of a kind listed under "Kinds of number in a plan", comes from the source that table names, and has the checker it names. The AI only explains those numbers and writes the plan and roadmap around them.
Source: SRC-017 and SRC-027 (Q-008), SRC-019 and SRC-028 (Q-002), SRC-021 (Q-031, Q-032), SRC-024 (Q-033, Q-039, Q-040), SRC-026 (Q-050), SRC-030 (Q-055, Q-057)
Rationale: Wrong numbers can harm birds and waste the farmer's money; fixed rules can be checked, AI text cannot be relied on to.
Owner: product-owner
Priority: must
Consequence-of-omission: The AI could invent densities or sizes that overcrowd birds or overspend the farmer's money.
Example: Given the checked rules give 300 birds for a made-up 60 square metre area, when the AI writes the plan, then the plan says 300 birds, never another number.
Acceptance-oracle: For each made-up fixture, every number in the shown plan and roadmap is of an allowed kind in "Kinds of number in a plan" and equals the value its source gives for those inputs; no number of any other kind appears; and before launch each rule set or table in use carries the check of the checker the table names (the livestock officer's or vet's check of the bird, sketch, feed, water, ventilation and timing rules; the fundi's or quantity surveyor's check of the materials rules and the budget table, or the matching "approximate" label while unchecked) and komy's approval.
Assumptions: none
Dependencies: launch preconditions LP-P1 and LP-P2
Open-questions: Q-030

## BR-003 - Layout and sizes only, structure left to a qualified person
Owning-gate: 2
Links: OUTCOME-001
Statement: Plans give layout and sizes only, never a structural design (foundations, posts, roof trusses, walls that carry weight), and carry a clear note to have the structure designed and checked by a qualified fundi or engineer.
Source: SRC-017 (Q-009)
Rationale: Structure is the largest safety exposure; komy chose not to design it.
Owner: risk-owner
Priority: must
Consequence-of-omission: A farmer could build a structure from an unchecked design that fails and hurts people or birds.
Example: Given any plan, when it is shown, then it includes the structure note and no foundation, post, truss or wall specification.
Acceptance-oracle: A reviewer reading the plans for every made-up fixture finds the structure note on each and no structural specification.
Assumptions: none
Dependencies: none
Open-questions: none

## BR-004 - Preliminary plan first, final design only after the farmer confirms
Owning-gate: 2
Links: OUTCOME-001
Statement: The farmer first receives a preliminary plan; the fuller final design and full roadmap are prepared only after he confirms the preliminary plan.
Source: SRC-002 (Q-001)
Rationale: The farmer checks the rough plan fits before a fuller design is prepared.
Owner: product-owner
Priority: must
Consequence-of-omission: Farmers get full designs for plans they would have rejected, and AI cost rises.
Example: Given a preliminary plan not yet confirmed, when the farmer opens his link, then he sees the preliminary plan and a confirm choice, and no final design.
Acceptance-oracle: A final design exists only for made-up plans that were confirmed.
Assumptions: none
Dependencies: none
Open-questions: none

## BR-005 - Nothing identifying, county only, kept 30 days behind a private link
Owning-gate: 2
Links: OUTCOME-001
Statement: The planner never asks for a name or phone number; only the county, never the exact location, is used; a farmer's inputs and plans are kept only so he can return by a private link, and are due for deletion 30 days after his last visit to the plan and removed at the first daily deletion run after the 30 days (never later than 31 days after the last visit); no backup copy is kept more than 31 days; server logs keep a visitor's internet address for at most 7 days and never his link or answers; the form has no free-text box, only fixed choices and numbers; a plan is never joined to a signed-in party's account (FR-013); komy sees only counts and totals, never an individual plan, in the back office, the admin pages or anywhere else the platform shows him, except that he may open a plan link a farmer himself chooses to send him for help, keeping no copy.
Source: SRC-017 and SRC-027 (Q-003, Q-007, Q-010), SRC-020 and SRC-029 (Q-021, Q-022), SRC-021 and SRC-022 (Q-023), SRC-023 (Q-038, Q-048), SRC-030 (Q-056)
Rationale: komy chose to keep as little about farmers as possible while allowing the two-step flow.
Owner: data-owner
Priority: must
Consequence-of-omission: Farmer details would be kept or sent to the AI beyond what the data-owner allowed.
Example: Given a plan last visited on 1 March, when 30 days have passed with no visit, then its inputs and plans no longer exist and its link shows "expired".
Acceptance-oracle: The planner's form has no free-text, name, phone or exact-location field; after any daily deletion run, no stored plan's last visit is more than 30 days before that run, so none is ever older than 31 days (same limit as NFR-003); no backup copy holding planner data is older than 31 days; no log entry on planner pages holds a link or answer, and none holds a visitor's internet address older than 7 days; no planner record holds a party or account id (FR-013); the back office and admin pages show komy no individual plan (FR-013).
Assumptions: komy does not read planner records by direct database access (proposed assumption PA-03 in 00-brief.md).
Dependencies: none
Open-questions: PQ-58

## BR-006 - Free for farmers, AI cost capped at KES 25,000 a month
Owning-gate: 2
Links: OUTCOME-001
Statement: The planner is free for farmers; komy pays the AI cost up to KES 25,000 a month, never more; a plan starts only if it cannot push the month's spending past the cap, otherwise the planner pauses until the next month (Kenya time) and shows a polite message; komy sets the exchange rate by hand and checks it against the bill.
Source: SRC-001 and SRC-026 ("free", Q-034), SRC-017 and SRC-022 (Q-012, KES 25,000 at read-back), SRC-022 and SRC-026 (Q-049)
Rationale: A free public AI page must not run up costs komy cannot carry.
Owner: sponsor
Priority: must
Consequence-of-omission: Uncapped cost from heavy use or misuse.
Example: Given KES 25,000 of AI cost recorded in a month, when a farmer starts a new plan, then he sees the pause message and no AI request is made.
Acceptance-oracle: In a test copy with a lowered made-up cap, no AI request is made when the recorded cost plus the most one plan can cost would pass the cap, the pause message shows, and the month's recorded cost never passes the cap.
Assumptions: none
Dependencies: none
Open-questions: Q-024

## BR-007 - Planner answers fall under the platform's privacy rules
Owning-gate: 2
Links: OUTCOME-001
Verification: VER-020
Statement: Planner answers are treated like other farmer information under the platform's privacy rules: the farmer is given a notice before he submits, the planner has a stated lawful basis, the farmer's privacy rights apply through the platform's existing privacy contact, and a written exception to the platform's Kenya-only rule allows Anthropic's Claude to handle the answers outside Kenya; the Kenyan lawyer checks the notice, the data handling and that exception before launch.
Source: SRC-023 (Q-016, Q-036, Q-037), SRC-026 (Q-050)
Rationale: komy chose the protective reading for a sensitive initiative: the link, the visitor's address and the answers together may point to one person.
Owner: data-owner
Priority: must
Consequence-of-omission: Answers are kept and sent abroad with no notice, lawful basis or rights, and the platform's own Kenya-only rule is broken without a recorded exception (RISK-009).
Example: Given the planner ready for launch, when the data-owner reviews the privacy records, then the notice text with its lawful basis and contact, and the written exception for Claude carrying the lawyer's check, are both recorded.
Acceptance-oracle: Before launch, a written exception for Claude handling planner answers outside Kenya, carrying the Kenyan lawyer's check, is recorded; the approved notice (FR-011) names the lawful basis and the platform's existing privacy contact; the lawyer's check of the notice and the data handling is recorded.
Assumptions: none
Dependencies: launch precondition LP-P4
Open-questions: none. How a farmer with no name on file shows that a plan is his when he makes a rights request is a Gate 3 design matter, not an open business question.

## BR-008 - Plans leave out siting and county approval, with a fixed county note
Owning-gate: 2
Links: OUTCOME-001
Verification: VER-017, VER-026
Statement: Plans give no siting distances (from neighbours, boundaries or water sources) and no advice on county building approval. Every preliminary plan and final design, on screen and in any form the farmer can keep, carries a fixed note in English and Swahili telling him to check with his county before building. The Kenyan lawyer checks the note before launch, and komy approves it. Proposed wording, for komy and the lawyer to settle: "Check with your county about building approval and distances from neighbours, boundaries and water sources before building."
Source: SRC-030 (Q-043); SRC-025 (Q-015, both languages); review F-007
Rationale: komy chose to keep plans simple and tell the farmer clearly, rather than bring in siting rules and another specialist.
Owner: risk-owner
Priority: must
Consequence-of-omission: A farmer builds too close to neighbours or water, or without county approval, believing the plan covered it (RISK-011).
Example: Given any made-up plan, when it is shown or printed, then the county note is on it and no distance from a neighbour, boundary or water source appears.
Acceptance-oracle: On every plan screen and every saved or printed form of each made-up plan, the approved county note appears word for word in English and in Swahili, and no siting distance appears; the lawyer's check of the note in both languages and komy's approval are recorded before launch (LP-P3, LP-P4).
Assumptions: none
Dependencies: launch preconditions LP-P3 and LP-P4; the note's final wording
Open-questions: none. The note's exact wording is approved with the warning before launch, as Q-043 gives the lawyer the check. The proposed wording is the analyst's and is not yet decided.

## FR-001 - Planner form collects only allowed inputs
Owning-gate: 2
Links: BR-005, BR-004
Verification: VER-001
Statement: A public page in English and Swahili, reachable without sign-in, reached from a "Farm planner" link on the public front page and, for signed-in roles, a tab, collects exactly: land size as the length and width of the space the farmer can build on, each a number, in metres or feet (the farmer picks the unit), county from the list of Kenya's 47 counties, budget band (under KES 200,000; KES 200,000 to 500,000; over KES 500,000), target number of layers (a whole number), water source (piped, borehole, rain tank, none), power (mains, solar, none), how the flock starts (day-old chicks; young growing birds; birds ready to lay; not sure), how warm the area is (hot; warm; cool highland; not sure), what the ground is like (flat and dry; sloping; gets wet after rain; not sure) and whether he has kept chickens before (first time; a few home chickens; kept layers), using only fixed choices and numbers, with no free-text, name, phone, exact-location or bird-type field; the page states that it covers layers only (Q-006). The allowed smallest and largest length, width and target number of layers come from the checked rules (Q-002, Q-033); a value outside them gets the FR-009 message.
Source: SRC-001, SRC-017 and SRC-027 (Q-007, Q-010), SRC-019 and SRC-028 (Q-006, Q-019), SRC-020 and SRC-029 (Q-021), SRC-020 and SRC-022 (Q-029), SRC-021 and SRC-022 (Q-032), SRC-030 (Q-055), SRC-024 (Q-045), SRC-025 (Q-015)
Rationale: The flow starts from what the farmer has, without identifying him.
Owner: product-owner
Priority: must
Consequence-of-omission: No plan can be prepared, or identifying details are collected.
Example: Given a visitor not signed in, when he opens the planner, then he sees the listed fields, with length and width and a metres-or-feet choice for the land, the four fixed-choice questions on flock start, warmth, ground and experience, the planner says it covers layers, and there is no field for name or phone.
Acceptance-oracle: A client with no session gets the form in English and in Swahili; its fields are exactly those listed (length, width, unit choice of metres or feet, county, budget band, target number of layers, water source, power, flock start, warmth of the area, ground, and experience with chickens, each with exactly the choices listed); there is no bird-type or free-text field; the page states it covers layers only; a length, width or target number of layers outside the range the checked rules give, or a target number of layers that is not a whole number, is refused with the FR-009 message.
Assumptions: Farmers can reach and use a web page on a phone with internet (proposed assumption PA-01 in 00-brief.md); the platform today is SMS-first.
Dependencies: none
Open-questions: none

## FR-002 - Preliminary plan from checked numbers with AI explanation
Owning-gate: 2
Links: BR-002, BR-003, BR-004, BR-001
Verification: VER-002
Statement: For valid inputs, the planner computes the plan numbers with the checked rules, has Claude write the preliminary plan around them in the farmer's language (English or Swahili), and shows the plan with the warning and the structure note. The preliminary plan contains: one deep-litter layer house with its size and number of birds; a feed store, water point, manure shed and clean-entry point placed on a sketch with sizes; feed and water amounts; and an outline of the step-by-step plan. No cages. The plan carries the county note (BR-008) and reflects the four extra answers as FR-016 sets out.
Source: SRC-002, SRC-017 and SRC-027 (Q-001, Q-007, Q-008, Q-009), SRC-024 (Q-039), SRC-025 (Q-015), SRC-030 (Q-043, Q-055)
Rationale: The core of the request: a plan to start from what the farmer has.
Owner: product-owner
Priority: must
Consequence-of-omission: No planner.
Example: Given made-up inputs of 10 m by 6 m, Nakuru county, budget band KES 200,000 to 500,000, 300 target layers, borehole water, solar power, birds ready to lay, warm area, flat and dry ground and first time, when the farmer submits, then he sees a preliminary plan with a deep-litter house, a sketch with the feed store, water point, manure shed and clean-entry point, feed and water amounts and a step outline, whose numbers match the checked rules, with the warning, the structure note and the county note.
Acceptance-oracle: For each made-up fixture, the shown plan contains exactly the listed elements, its numbers equal the rule outputs, it names deep litter and no cages, and the warning, structure note and county note are present.
Assumptions: none
Dependencies: FR-001
Open-questions: none

## FR-003 - AI text is checked before it is shown
Owning-gate: 2
Links: BR-002, BR-003
Verification: VER-003
Statement: Before showing AI-written text, the planner checks that every number in it is of an allowed kind in "Kinds of number in a plan" and equals the value its source gives for those inputs, that it contains no structural specification and no siting distance (Q-043), that it names no medicine, vaccine product, dose or diagnosis (the SMS tips rule in full, Q-011, Q-035, SRC-013), and that it names no payment or messaging-app term from the platform's existing banned list (for example "M-Pesa", "WhatsApp"; SRC-010; Q-041); text that fails is not shown, and the farmer sees "The planner is busy, please try again later". The same message shows when the AI service does not answer. Every withheld plan is counted (FR-012). The check meets the measured standard in NFR-006.
Source: SRC-013, SRC-017 and SRC-027 (Q-008, Q-009), SRC-019 and SRC-028 (Q-011), SRC-020 and SRC-029 (Q-020), SRC-025 (Q-035, Q-041), SRC-030 (Q-043, Q-057)
Rationale: The AI may write numbers or details it was told not to.
Owner: risk-owner
Priority: must
Consequence-of-omission: An AI-invented density or structural detail reaches the farmer.
Example: Given a stand-in AI that returns "keep 500 birds" when the rules give 300, when the plan is prepared, then that text is not shown.
Acceptance-oracle: With a stand-in AI returning a wrong number, a number of an "open" kind, a structural specification, a siting distance, a way of giving chicks warmth that the checked rules do not name, a medicine name, a vaccine product name, a dose, a diagnosis or a banned payment or messaging-app term, the farmer never sees that text; a line saying "plan your vaccinations with a vet", a step number or the farmer's own answer repeated back may be shown; with a failing or silent stand-in AI the farmer sees only the busy message; and the check passes the NFR-006 test set.
Assumptions: none
Dependencies: FR-002
Open-questions: none

## FR-004 - Private link to return
Owning-gate: 2
Links: BR-004, BR-005
Verification: VER-004
Statement: With each preliminary plan the farmer gets a private link; opening it within 30 days of the last visit shows his plan and the confirm choice; after deletion it shows that the plan has expired and nothing of it.
Source: SRC-017 and SRC-027 (Q-010)
Rationale: The two-step flow needs a way back without a name or phone.
Owner: product-owner
Priority: must
Consequence-of-omission: The farmer cannot confirm, so no final design is possible.
Example: Given a made-up plan created 10 days ago, when its link is opened, then the plan and confirm choice show; given one deleted, then "expired" shows.
Acceptance-oracle: A fresh link shows the plan; a link after deletion shows only the expired message.
Assumptions: none
Dependencies: FR-002
Open-questions: Q-026

## FR-005 - Final design and full roadmap after confirmation
Owning-gate: 2
Links: BR-004, BR-001, BR-002, BR-003
Verification: VER-005
Statement: When the farmer confirms his preliminary plan, the planner prepares, in his language, the fuller final design and full roadmap containing a printable layout drawing with sizes of the deep-litter house and the elements of the preliminary plan, a list of materials and the full step-by-step roadmap, with no prices, all numbers from the checked rules, the warning, the structure note and the county note (BR-008), and reflecting the four extra answers as FR-016 sets out. The roadmap follows the SMS tips rule in full: general husbandry only, no medicine, vaccine product, dose or diagnosis, and wherever it mentions bird health it refers health problems to a registered vet or para-professional (for example "plan your vaccinations with a vet").
Source: SRC-002 (Q-001), SRC-013, SRC-019 and SRC-028 (Q-011), SRC-020 and SRC-029 (Q-005), SRC-021 and SRC-022 (Q-031), SRC-024 (Q-039, Q-040), SRC-025 (Q-015, Q-035), SRC-030 (Q-043, Q-055)
Rationale: The fuller design is what the farmer starts from.
Owner: product-owner
Priority: must
Consequence-of-omission: The farmer gets only a rough plan.
Example: Given a confirmed made-up plan, when the farmer opens his link, then the final design and roadmap show, with the warning and structure note.
Acceptance-oracle: For a confirmed fixture, the final design contains a printable layout drawing with sizes, a materials list and the roadmap, no price or KES amount for materials, materials quantities marked "approximate; confirm with your fundi" while the materials rules are unchecked, the warning, structure note and county note on the drawing and on the page, no medicine, vaccine product, dose or diagnosis in the roadmap, and every roadmap step about bird health referring to a registered vet or para-professional.
Assumptions: none
Dependencies: FR-004
Open-questions: none

## FR-006 - Deletion after 30 days
Owning-gate: 2
Links: BR-005
Verification: VER-006
Statement: Each farmer's inputs, plans, AI text and private link become due for deletion 30 days after the farmer's last visit to his plan, and are removed from the planner's own records at the first daily deletion run after that, never later than 31 days after the last visit. Every other place planner data may sit is listed under "Where planner data may sit", each with its own limit: backups age out by themselves and no backup copy holding planner data is kept more than 31 days, for a period the notice states; server logs never keep the link or answers, and keep a planner visitor's internet address for at most 7 days; the planner writes no answer, plan text or link into the platform's event log; Claude is used with its shortest keeping setting. "Every store" means the places in that list, no fewer.
Source: SRC-017 and SRC-027 (Q-003, Q-010), SRC-020 and SRC-029 (Q-022, Q-053), SRC-023 (Q-038), SRC-030 (Q-056)
Rationale: komy allowed keeping only for the return visit.
Owner: data-owner
Priority: must
Consequence-of-omission: Farmer inputs are kept longer than allowed.
Example: Given a made-up plan last visited 31 days ago, when the store is searched, then nothing of it is found.
Acceptance-oracle: After the deletion run on a test copy, no plan whose last visit is more than 30 days before the run is found in the planner's records; no backup copy holding planner data is older than 31 days; no planner-page log entry holds a link or answer, or a visitor's internet address older than 7 days; and for each place in "Where planner data may sit", the decided limit is met (VER-019).
Assumptions: none
Dependencies: none
Open-questions: PQ-58

## FR-007 - Only allowed fields go to the AI
Owning-gate: 2
Links: BR-005, BR-002
Verification: VER-007
Statement: What is sent to Claude contains only the allowed inputs (land length and width with their unit, county, budget band, target number of layers, water source, power, flock start, warmth of the area, ground and experience with chickens) and the checked-rule numbers, never a name, phone number or exact location.
Source: SRC-017 and SRC-027 (Q-007), SRC-024 (Q-045), SRC-030 (Q-055)
Rationale: The data-owner allowed sending farmer details to Claude only on these terms.
Owner: data-owner
Priority: must
Consequence-of-omission: Identifying details go to an outside service.
Example: Given a made-up request, when the planner calls the AI stand-in, then the recorded request holds only the allowed fields.
Acceptance-oracle: Every request recorded by the AI stand-in over the fixture set holds only allowed fields.
Assumptions: none
Dependencies: none
Open-questions: none

## FR-008 - Pause at the monthly cap
Owning-gate: 2
Links: BR-006
Verification: VER-008
Statement: The planner records the AI cost of each request in KES, converted at an exchange rate komy sets by hand and checks against the bill, kept recorded with the cost; before each new plan it checks that the month's recorded cost plus the most that plan can cost stays within KES 25,000; if not, it makes no request, shows a polite pause message, and resumes on the first day of the next month at midnight Kenya time (East Africa Time, the platform's time zone; SRC-012).
Source: SRC-017 and SRC-022 (Q-012), SRC-022 and SRC-026 (Q-049)
Rationale: komy's cost limit.
Owner: sponsor
Priority: must
Consequence-of-omission: Costs exceed what komy agreed to pay.
Example: Given a made-up cap of KES 100, a made-up most-per-request cost of KES 10 and recorded cost of KES 95 on 20 June, when a farmer starts a plan, then he sees the pause message and no request is made; at 00:00 East Africa Time on 1 July planning resumes.
Acceptance-oracle: On a test copy with a lowered made-up cap, no request is made that could take the month past the cap, the recorded month's cost never passes the cap, each cost is stored with the rate used, and requests resume at the month change in East Africa Time.
Assumptions: none
Dependencies: none
Open-questions: Q-024

## FR-009 - Plain message when inputs do not fit
Owning-gate: 2
Links: BR-002
Verification: VER-009
Statement: When the land or budget band cannot fit the smallest house the checked rules allow, or the length, width or target number of layers is outside the range the checked rules allow, or the target number of layers is not a whole number, the planner says so plainly, makes no AI request and shows no plan. (Birds other than layers cannot be asked for: the form has no bird-type field, FR-001. Asking for more layers than fit is not an error: FR-015.)
Source: SRC-017 and SRC-027 (Q-008), SRC-024 (Q-045, Q-046)
Rationale: The AI must not guess when the rules give no answer.
Owner: product-owner
Priority: must
Consequence-of-omission: The farmer gets an invented plan.
Example: Given made-up inputs below the rule minimum, when submitted, then the farmer sees the plain message and no plan.
Acceptance-oracle: For each below-minimum, above-maximum or non-whole-number fixture, the plain message shows and no plan and no AI request occur.
Assumptions: none
Dependencies: none
Open-questions: none

## FR-010 - Count of final designs a month
Owning-gate: 2
Links: BR-004
Verification: VER-018
Statement: The planner counts final designs produced in each calendar month, a count with nothing about any farmer, so komy can see progress toward 20 a month; komy sees only counts and totals, never an individual plan.
Source: SRC-020 (Q-013), SRC-021 (Q-023)
Rationale: The success measure needs a count that survives the 30-day deletion.
Owner: sponsor
Priority: must
Consequence-of-omission: Success cannot be measured once plans are deleted.
Example: Given 3 made-up final designs in June, when komy views the count, then June shows 3, also after those plans are deleted.
Acceptance-oracle: After made-up plans are created and deleted, the monthly count still equals the number of final designs produced, and holds no inputs or links; signed in as komy, the back office and admin pages show the counts and no individual plan (FR-013).
Assumptions: none
Dependencies: FR-005
Open-questions: none

## FR-011 - The farmer is told what happens to his answers before he submits
Owning-gate: 2
Links: BR-005
Verification: VER-020
Statement: On the planner page, before the submit button, and readable without sign-in, a short notice in English and Swahili tells the farmer: what is kept (his answers and plans), for how long (until 30 days after his last visit, removed by the daily run within 31 days at most), that backups age out and keep no copy more than 31 days, that server logs keep his internet address for at most 7 days, that his answers go to Anthropic's Claude, an outside AI service that may handle them outside Kenya, used with its shortest keeping setting and how long that is, the lawful basis, his privacy rights, and the platform's existing privacy contact. The existing terms page needs sign-in (SRC-012), so this notice is on the planner page itself. The professional translator writes the Swahili notice and the Kenyan lawyer checks it in both languages before launch.
Source: review F-001; SRC-012, SRC-017 and SRC-027 (Q-007, Q-010), SRC-020 and SRC-029 (Q-022), SRC-023 (Q-016, Q-036, Q-037, Q-038), SRC-025 (Q-015), SRC-030 (Q-056, Q-057)
Rationale: A visitor who is not signed in has no other way to learn that his answers are kept and sent to an outside AI service.
Owner: data-owner
Priority: must
Consequence-of-omission: Farmers' answers are kept and sent abroad without them being told; the main compliance exposure of the initiative (F-001).
Example: Given a visitor not signed in, when he opens the planner form, then above the submit button he reads that his answers are kept until 30 days after his last visit, how long backups keep them, that they go to Anthropic's Claude and for how long Claude keeps them, and the platform's privacy contact.
Acceptance-oracle: A client with no session sees, before the submit button, the approved notice text word for word in English and in Swahili, naming what is kept, the 30-day limit, the backup limit of at most 31 days, the 7-day limit for internet addresses in logs, Anthropic's Claude and its keeping period, the lawful basis, the farmer's rights and the platform's existing privacy contact; the translator's Swahili text and the lawyer's check of the notice in both languages are recorded before launch.
Assumptions: none
Dependencies: launch preconditions LP-P3 and LP-P4; Claude's keeping period, confirmed at Gate 3
Open-questions: PQ-58

## FR-012 - Withheld plans are counted and a high share alerts komy
Owning-gate: 2
Links: BR-002, FR-003
Verification: VER-021
Statement: The planner counts, per day and per month, plans requested, plans withheld because the AI text failed the check, and plans not made because the AI service did not answer, with nothing about any farmer; komy sees these counts with the FR-010 count, and is alerted when more than 1 plan in 4 in one day is withheld.
Source: review F-005, F-010; SRC-020 and SRC-029 (Q-020), SRC-021 and SRC-022 (Q-023), SRC-025 (Q-041)
Rationale: A check that blocks every plan would otherwise stop the service silently, and the farmer would only see "busy".
Owner: risk-owner
Priority: must
Consequence-of-omission: The planner can stop serving farmers for weeks with nobody noticing.
Example: Given 8 made-up plan requests on one day and a stand-in AI whose text fails the check 3 times, when the day's counts are read, then they show 8 requested and 3 withheld, and komy is alerted (3 of 8 is more than 1 in 4).
Acceptance-oracle: With a stand-in AI failing a known number of requests, the daily and monthly counts equal those numbers, hold no inputs, links or addresses, and the alert fires exactly when the withheld share in a day passes 1 in 4.
Assumptions: none
Dependencies: FR-003
Open-questions: none

## FR-013 - Plans are never joined to a signed-in identity, and komy sees counts only
Owning-gate: 2
Links: BR-005
Verification: VER-022
Statement: When a signed-in party uses the planner tab, the planner records nothing that joins the plan to that party's account, phone, role or session; the plan behaves exactly as for a visitor who is not signed in. The back office and the admin pages (config-admin) show komy only the counts of FR-010, FR-012 and FR-014, never an individual plan, its answers, AI text or link, and offer no way to list or search plans. komy sees a single plan only when a farmer himself chooses to send him its private link for help, by opening that link like anyone holding it; nothing in the planner keeps a copy for him. Direct database access by the operator is not covered by any page and is recorded as an assumption.
Source: review F-011; SRC-012 (one role per session, admin login), SRC-017 and SRC-027 (Q-010), SRC-020 and SRC-022 (Q-029), SRC-021 and SRC-022 (Q-023), SRC-023 (Q-048)
Rationale: Q-010 asked for no name or phone and Q-023 for counts only; joining a plan to a signed-in account would identify the farmer through the account instead.
Owner: data-owner
Priority: must
Consequence-of-omission: A plan made in a signed-in session is quietly tied to a named party, contradicting BR-005.
Example: Given a made-up helper signed in, when he makes a plan from the tab, then the stored plan holds no account id or phone, and komy's back office shows the plan only as a count.
Acceptance-oracle: A plan made in a signed-in made-up session holds no account, party, phone, role or session id; signed in as komy, no back-office or admin page lists or opens an individual plan; the counts are shown.
Assumptions: komy does not read planner records by direct database access; this is not enforced by the planner (proposed assumption PA-03 in 00-brief.md).
Dependencies: none
Open-questions: none

## FR-014 - Wrong-plan reports are counted, and a harm report pauses new plans
Owning-gate: 2
Links: BR-002, BR-003
Verification: VER-024
Statement: komy can record each wrong-plan report a farmer makes to him as a count, with nothing about any farmer, and sees the monthly total with the FR-010 and FR-012 counts. When a report says people or birds were harmed, komy records it as a harm report, and new plans pause, with the polite pause message, until the rule checker named in "Kinds of number in a plan" for the part concerned has looked and komy resumes the planner. During the pause existing private links keep working and only new plans pause (Q-057).
Source: SRC-025 (Q-047), SRC-030 (Q-057); review F-010
Rationale: Success must not be reported while harm is being reported; a pause stops a wrong rule from reaching more farmers.
Owner: risk-owner
Priority: must
Consequence-of-omission: A rule that hurts birds or people keeps producing plans while komy waits for the checker.
Example: Given 2 made-up wrong-plan reports in June and then a harm report on 20 June, when a farmer starts a new plan on 21 June, then he sees the pause message; June's count shows 3 reports; after komy resumes on 25 June new plans start again.
Acceptance-oracle: On a test copy, recorded reports appear only as monthly counts with no inputs, links or addresses; after a harm report is recorded no new AI request is made and the pause message shows for new plans until komy resumes, while an existing made-up plan link still opens its plan; after resume, plans start again.
Assumptions: none
Dependencies: none
Open-questions: none

## FR-015 - Too many layers, no water or no power still get a plan
Owning-gate: 2
Links: BR-002
Verification: VER-025
Statement: When the target number of layers is more than the land and budget band fit, the planner plans for the most layers that fit and says plainly why. When the water source is "none", the plan adds the water storage the birds need, from the checked rules, and says a water source must be ready before the birds arrive. When power is "none", the plan uses nothing that needs power and says so.
Source: SRC-024 (Q-046)
Rationale: The farmer still gets a useful plan, and every number still comes from checked rules.
Owner: product-owner
Priority: must
Consequence-of-omission: The building team would decide planner behaviour, or farmers with no water or power get nothing.
Example: Given made-up land that fits 300 layers and a target of 500, when the farmer submits, then the plan is for 300 layers and says the land and budget band fit no more than 300.
Acceptance-oracle: For a too-many-layers fixture the plan's bird number equals the most the rules allow and a reason is shown; for a water "none" fixture the plan shows the rule's water storage amount and the water-source-first message; for a power "none" fixture no element of the plan needs power and the plan says so.
Assumptions: none
Dependencies: FR-002
Open-questions: none

## FR-016 - The four extra answers shape the plan only through checked rules
Owning-gate: 2
Links: BR-002, BR-003, BR-005
Verification: VER-027
Statement: The plan uses the four extra answers as follows, with every number from the vet's checked rules. How the flock starts: for day-old chicks or young growing birds, the plan adds the brooding corner, how warmth is given and for how long, young-bird feed amounts and the longer timings the rules give; for birds ready to lay, the full laying house from the start. How warm the area is: ventilation sizes follow the rules for that choice. What the ground is like: the sketch places the house, manure shed and water point as the rules say for that ground, and for sloping ground or ground that gets wet after rain adds a note to have drainage checked by the fundi, with no foundation or raised-floor design. Experience with chickens: changes only the roadmap's wording and its learning steps, never a number. For every "not sure", the plan uses the setting the rules name for "not sure". With power "none" and young birds, warmth is given only in a way the rules allow without power. The four answers are kept, sent to Claude and deleted exactly like the other answers.
Source: SRC-030 (Q-055, Q-057); SRC-017 and SRC-027 (Q-008, Q-009); SRC-024 (Q-040, Q-046)
Rationale: komy asked for more useful inputs; each one changes what the plan shows, and none identifies the farmer.
Owner: product-owner
Priority: must
Consequence-of-omission: The extra answers are asked but ignored, or the AI decides warmth, ventilation or placement itself.
Example: Given made-up inputs with day-old chicks, a hot area, ground that gets wet after rain, first time and power "none", when the plan is prepared, then it shows the rules' brooding corner and warmth period with a no-power way of giving warmth from the rules, the hot-area ventilation sizes, the house on the higher side with a drainage-check note, and extra learning steps, all numbers equal to the rule outputs.
Acceptance-oracle: For a fixture set covering every choice of the four inputs, including each "not sure" and day-old chicks with power "none", every plan's numbers equal the rule outputs for those inputs; the experience answer changes no number; no plan has a foundation or raised-floor design; no plan names a way of giving warmth the rules do not name.
Assumptions: none
Dependencies: launch precondition LP-P1 (the vet's rules for the four inputs)
Open-questions: none

## NFR-001 - Planner pages are light for phone data
Owning-gate: 2
Links: FR-001, FR-002
Verification: VER-010
Quality: performance (page weight)
Source: SRC-009
Owner: product-owner
Priority: should
Scenario: A farmer on a phone (source) opens the planner form or a plan (stimulus) on a test copy (environment), on the planner pages (artifact); the page loads (response).
Measure: first load at most 100 KB per page, the platform's existing budget (the printable drawing measured separately)
Verification-method: page-weight measurement

## NFR-002 - A plan appears without a long wait
Owning-gate: 2
Links: FR-002, FR-005
Verification: VER-011
Quality: performance (response time)
Source: analyst proposal; komy decides (Q-025)
Owner: product-owner
Priority: should
Scenario: A farmer (source) submits valid inputs or confirms a plan (stimulus) on a test copy with the AI stand-in timed like the real service (environment), on the planner (artifact); the plan is shown (response).
Measure: 95 percent of plans shown within 60 seconds (analyst proposal pending Q-025)
Verification-method: timed test

## NFR-003 - Deletion happens on time
Owning-gate: 2
Links: FR-006
Verification: VER-006
Quality: privacy (retention)
Source: SRC-017 and SRC-027 (Q-010), SRC-020 and SRC-029 (Q-022, Q-053), SRC-023 (Q-038)
Owner: data-owner
Priority: must
Scenario: The daily deletion run (source) removes plans past their limit (stimulus) on a test copy with a moved clock (environment), in the planner's own records (artifact); afterwards a check finds none (response).
Measure: 0 plans whose last visit is more than 30 days before the latest daily run, so 0 plans in the planner's records more than 31 days after their last visit at any moment (same limit as the BR-005 oracle; Q-022 sets the 30 days, Q-038 the 31-day latest)
Verification-method: automated test with a moved clock

## NFR-004 - Private links cannot be guessed
Owning-gate: 2
Links: FR-004
Verification: VER-012
Quality: security
Source: SRC-017 (Q-010); analyst proposal
Owner: data-owner
Priority: must
Scenario: Someone without a link (source) tries made-up links (stimulus) on a test copy (environment), against the planner (artifact); no plan is shown (response).
Measure: 0 plans found in 100,000 tried links, and each link carries at least 128 bits of randomness (analyst proposal)
Verification-method: automated test and inspection

## NFR-005 - Monthly spend never passes the cap
Owning-gate: 2
Links: FR-008
Verification: VER-008
Quality: cost
Source: SRC-017 and SRC-022 (Q-012), SRC-022 and SRC-026 (Q-049)
Owner: sponsor
Priority: must
Scenario: Many farmers (source) request plans near the cap (stimulus) on a test copy (environment), on the planner (artifact); requests stop at the cap (response).
Measure: recorded AI cost for any month at most KES 25,000, with no plan started that could pass it (Q-049)
Verification-method: automated test with made-up costs

## NFR-006 - The AI text check catches bad text without blocking good text
Owning-gate: 2
Links: FR-003
Verification: VER-023
Quality: safety (content check accuracy)
Source: review F-005; SRC-025 (Q-041, Q-015); SRC-030 (Q-043, Q-055)
Owner: risk-owner
Priority: must
Scenario: A fixed test set of realistic AI texts (source), written in English and in Swahili (Q-015) and made of bad texts (wrong or open-kind numbers, structural detail, medicine or vaccine product names, doses, diagnoses, banned payment or messaging-app terms, siting distances, ways of giving chicks warmth the rules do not name) and good texts (plans that follow the rules, including step numbers, answers repeated back, "plan your vaccinations with a vet", and plans for every choice of the four extra inputs of Q-055), is run through the check (stimulus) on a test copy before launch and after any change to the check or to the AI instructions (environment), on the FR-003 check (artifact); bad texts are withheld and good texts are shown (response).
Measure: at least 50 bad and 50 good texts per language (English, Swahili); 100 percent of bad texts withheld; at most 10 percent (1 in 10) of good texts withheld (Q-041)
Verification-method: automated test over the fixed test set; the set is reviewed by komy and, for medicine and dose texts, by the livestock officer or vet (analyst proposal; LP-P5)

## CON-001 - The group-buying platform stays unchanged
Owning-gate: 2
Links: OUTCOME-001
Verification: VER-013
Statement: No group-buying page, SMS text or rule changes, and every test and build check that passes at base SHA caa931d8 still passes unchanged, unless a later packet explicitly allows a change. Allowed exception, which does change existing pages: the existing public front page gets a "Farm planner" link for everyone, and the navigation of signed-in pages gets a new planner tab for every signed-in role (one website, the same sign-in and backups) (Q-019, Q-029); nothing else on those pages changes. I-001's exception for its own tab and link (SRC-018) does not cover these I-002 changes; this statement is I-002's own allowance.
Source: SRC-001 and SRC-026 (add-on, group buying unchanged and existing tests unchanged, confirmed for I-002 by Q-034), SRC-008, SRC-010, SRC-019 and SRC-028 (Q-019), SRC-020 and SRC-022 (Q-029)
Owner: sponsor
Rationale: The planner is an add-on inside the platform. The front-page and tab changes rest on owner answers read back and confirmed (Q-019, Q-029); the "unchanged" rule and the "existing tests unchanged" rule are confirmed for I-002 (Q-034).

## CON-002 - No banned integrations
Owning-gate: 2
Links: OUTCOME-001
Verification: VER-013
Statement: No SMS-provider, payment, credit-bureau or messaging-app integration, and the existing no-fee and money-path build checks keep passing. These checks scan every application Python file (other than migrations and the check file), every HTML page template and the dependency list, so they cover the planner's own code, fixed page texts and dependencies. They do not cover text the AI writes while the planner runs; banned payment and messaging-app terms in AI text are stopped by the FR-003 check (Q-041).
Source: SRC-008, SRC-010, SRC-025 (Q-041)
Owner: architect
Rationale: Dispatch constraint and existing platform rule; coverage restated after review F-014.

## CON-003 - Anthropic's Claude is the only AI service
Owning-gate: 2
Links: FR-002, FR-007
Verification: VER-007
Statement: Farmer inputs go to no AI service other than Anthropic's Claude.
Source: SRC-004, SRC-017 and SRC-027 (Q-007)
Owner: data-owner
Rationale: The data-owner's decision; matches the project's allowed provider.

## CON-004 - Made-up data only outside production
Owning-gate: 2
Links: BR-005
Verification: VER-014
Statement: Every copy except production holds made-up data only; no real personal data appears in tests, fixtures, logs or artifacts.
Source: SRC-008, SRC-009
Owner: data-owner
Rationale: Project rule.

## CON-005 - Third-party reference images are never reproduced
Owning-gate: 2
Links: FR-002, FR-005
Verification: VER-015
Statement: No image, drawing or layout from the 14 TikTok reference images is copied or reproduced in the planner or its plans.
Source: SRC-007
Owner: product-owner
Rationale: Third-party content; inspiration only.

## CON-006 - No charge to farmers
Owning-gate: 2
Links: BR-006
Verification: VER-013
Statement: The planner charges farmers nothing.
Source: SRC-001 and SRC-026 ("free", Q-034), SRC-010, SRC-017 and SRC-022 (Q-012)
Owner: sponsor
Rationale: Free service (komy pays the AI cost, Q-012); existing no-fee build check.

## RISK-001 - Someone builds an unsafe structure from a plan
Owning-gate: 2
Links: BR-003, BR-001
Verification: VER-002
Statement: A farmer builds from a plan without a qualified fundi or engineer and the structure fails, hurting people or birds.
Likelihood: medium
Impact: high
Treatment: proposed reduce: layout and sizes only plus the structure note (BR-003) and the warning (BR-001); acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-002 - The checked rules themselves are wrong
Owning-gate: 2
Links: BR-002
Verification: VER-016
Statement: A wrong density, ventilation or water rule overcrowds or harms birds and wastes the farmer's money, in every plan that uses it.
Likelihood: medium
Impact: high
Treatment: proposed reduce: rules written or checked once by a qualified Kenyan livestock officer or vet and approved by komy (Q-002); ventilation sizes and step-by-step timings checked by the same vet or livestock officer (Q-040); the budget table checked by the fundi or quantity surveyor (Q-033); all checks done before launch (Q-050); harm reports pause new plans until the checker has looked (FR-014, Q-047); whether a later rule change needs the same check is open (Q-030); acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-003 - The AI writes numbers or advice the rules did not give
Owning-gate: 2
Links: BR-002, BR-003
Verification: VER-003
Statement: The AI text contains an invented number, a structural detail or unsafe advice.
Likelihood: medium
Impact: high
Treatment: proposed reduce: text check before showing (FR-003); acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-004 - The warning does not protect komy
Owning-gate: 2
Links: BR-001
Verification: VER-017
Statement: Under Kenyan law the warning may not protect komy from claims. (Plans breaking building, environment, siting or livestock rules is now RISK-011.)
Likelihood: medium
Impact: high
Treatment: proposed reduce: the approved wording, Swahili text by a professional translator, both languages checked once by a Kenyan lawyer before launch (Q-004, Q-042, Q-050); the lawyer also checks the notice and data handling (Q-016); acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-005 - A private link reaches someone else
Owning-gate: 2
Links: BR-005
Verification: VER-012
Statement: A forwarded or overheard link lets another person see a farmer's land size, budget band and county.
Likelihood: medium
Impact: low
Treatment: proposed accept with reduce: no name or phone kept, 30-day deletion (BR-005); acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-006 - The cap is used up by misuse
Owning-gate: 2
Links: BR-006
Verification: VER-008
Statement: Automated or repeated requests use the KES 25,000 cap early, pausing the planner for real farmers.
Likelihood: medium
Impact: medium
Treatment: proposed reduce: a per-day or per-visitor limit, if komy wants one (Q-028); acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-007 - The roadmap gives medicine or vaccine advice
Owning-gate: 2
Links: FR-005, FR-003
Verification: VER-003
Statement: A start-up roadmap names a medicine, vaccine product, dose or diagnosis, which could harm birds if wrong.
Likelihood: medium
Impact: high
Treatment: proposed reduce: the SMS tips rule binds the roadmap in full (Q-011, SRC-013), the text check withholds any medicine, vaccine product, dose or diagnosis (FR-003), and the roadmap refers health problems to a registered vet or para-professional (FR-005); acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-008 - Materials quantities are wrong
Owning-gate: 2
Links: FR-005, BR-002
Verification: VER-016
Statement: A materials list over- or under-states quantities, so the farmer buys too much or too little, especially before the materials rules are checked.
Likelihood: medium
Impact: medium
Treatment: proposed reduce: materials rules checked once by a qualified fundi or quantity surveyor, "approximate; confirm with your fundi" until then (Q-031); acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-009 - Farmer answers are sent abroad and kept without a decided data-protection position
Owning-gate: 2
Links: BR-005, FR-007, FR-011
Verification: VER-020
Statement: Planner answers, with the private link and the visitor's internet address, may count as personal data. They go to an outside AI service that may handle them outside Kenya, while the platform's own component check fails any component that stores or processes personal data outside Kenya (apps/ops/inventory.py at base SHA caa931d8, analyst read). No notice existed for a visitor who is not signed in (SRC-012). komy decided to treat the answers like other farmer information (Q-036).
Likelihood: medium
Impact: high
Treatment: proposed reduce: answers under the platform's privacy rules with a written, lawyer-checked exception for Claude outside Kenya (BR-007, Q-036), the notice before submit with the platform's privacy contact (FR-011, Q-037), the Kenyan lawyer checks the data handling before launch (Q-016, Q-050); acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-010 - Copies of planner data outlive the 30-day promise
Owning-gate: 2
Links: BR-005, FR-006
Verification: VER-019
Statement: Backups, logs holding link addresses or visitor addresses, or the AI provider's own copy keep planner data after the planner's records are deleted, so the 30-day promise to farmers is not true.
Likelihood: high
Impact: medium
Treatment: proposed reduce: every place is named (see "Where planner data may sit") with its limit from Q-038 and Q-056: planner records removed within 31 days of the last visit, no backup copy kept more than 31 days, logs never keep the link or answers and keep a visitor's internet address at most 7 days, Claude on its shortest keeping setting, and the notice states each limit (FR-011); if the 31-day backup limit counts from when each backup is made (PQ-58), a backup may still hold a plan for up to 31 days after the live deletion, and the notice must say so; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-011 - Plans break siting, approval, building, environment or livestock rules
Owning-gate: 2
Links: BR-001, BR-003, BR-008
Verification: VER-017, VER-026
Statement: A layout leads a farmer to build too close to neighbours, boundaries or water sources, to handle manure badly, or to build without county approval, harming neighbours or the farmer. This is the part of Q-004 that the recorded answer did not cover (F-007).
Likelihood: medium
Impact: high
Treatment: proposed reduce: siting distances and county approval left out of plans, a fixed note on every plan telling the farmer to check with his county, checked by the Kenyan lawyer (BR-008, Q-043, SRC-030), and siting distances withheld from AI text (FR-003); a farmer may still not check with his county; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-012 - The text check silently blocks most plans
Owning-gate: 2
Links: FR-003
Verification: VER-021
Statement: An over-strict check withholds ordinary plans, so farmers only ever see "The planner is busy" and the service stops without anyone noticing.
Likelihood: medium
Impact: medium
Treatment: proposed reduce: the allowed kinds of number are listed ("Kinds of number in a plan"), the check is measured on good texts (NFR-006), and withheld plans are counted with an alert to komy (FR-012); acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-013 - Warmth for young chicks causes fire, fumes or chilled birds
Owning-gate: 2
Links: FR-016
Verification: VER-016, VER-027
Statement: When the flock starts as day-old chicks, especially with power "none", a plan could lead the farmer to give warmth in an unsafe way (for example open charcoal, with fire or fume risk) or too little warmth, harming people or chicks. Raised in the analyst's Q-055 proposal, which komy chose (SRC-030).
Likelihood: medium
Impact: high
Treatment: proposed reduce: how warmth is given and for how long comes only from the vet's checked rules (FR-016, LP-P1); the text check withholds any way of giving warmth the rules do not name (FR-003); the warning tells the farmer to have the plan checked by a vet (BR-001); acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## VER-001 - Form without sign-in has only allowed fields
Owning-gate: 2
Method: automated test: a client with no session opens the planner form and lists its fields
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-002 - Preliminary plan matches rules and carries warning and structure note
Owning-gate: 2
Method: automated test over a made-up fixture set with the AI stand-in, plus komy's inspection of sample plans
Environment: test copy with made-up data
Evidence-owner: tester (building team); inspection by product-owner

## VER-003 - Wrong AI text is never shown
Owning-gate: 2
Method: automated test with an AI stand-in returning wrong numbers, structural details, medicine names, vaccine product names, doses and diagnoses, and banned payment or messaging-app terms (for example "M-Pesa", "WhatsApp")
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-004 - Link shows plan, then expired
Owning-gate: 2
Method: automated test with a moved clock
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-005 - Final design only after confirmation and with approved contents
Owning-gate: 2
Method: automated test plus product-owner inspection against the Q-005 contents (drawing with sizes, materials list, roadmap, no prices) and the full SMS tips rule (Q-011: no medicine, vaccine product, dose or diagnosis; health problems referred to a registered vet or para-professional)
Environment: test copy with made-up data
Evidence-owner: tester (building team); inspection by product-owner

## VER-006 - Deletion on time in every store
Owning-gate: 2
Method: automated test with a moved clock searching the planner's own records; the other places in "Where planner data may sit" are checked by VER-019
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-007 - AI requests hold only allowed fields and go only to Claude
Owning-gate: 2
Method: automated test recording every request at the AI stand-in, plus inspection of the configured AI service
Environment: test copy with made-up data
Evidence-owner: tester (building team); inspection by data-owner

## VER-008 - Cap stops requests and resumes next month
Owning-gate: 2
Method: automated test with a lowered made-up cap and a moved clock
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-009 - Inputs below the minimum get a message and no plan
Owning-gate: 2
Method: automated test over below-minimum fixtures, checking the AI stand-in received nothing
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-010 - Page weight measured
Owning-gate: 2
Method: page-weight measurement of the form and a plan page
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-011 - Plan time measured
Owning-gate: 2
Method: timed test with an AI stand-in delayed like the real service
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-012 - Links cannot be guessed
Owning-gate: 2
Method: automated test trying 100,000 made-up links, plus inspection of how links are made
Environment: test copy with made-up data
Evidence-owner: tester (building team); inspection by architect

## VER-013 - Existing tests and build checks pass unchanged
Owning-gate: 2
Method: run the full existing test suite and build checks at the base SHA and after the change; compare; diff shows no existing test changed
Environment: test environment
Evidence-owner: tester (building team)

## VER-014 - Only made-up data in test copies
Owning-gate: 2
Method: inspection of fixtures and test-copy data
Environment: every test copy
Evidence-owner: data-owner

## VER-015 - No reproduction of reference images
Owning-gate: 2
Method: inspection of planner pages, drawings and assets
Environment: test copy
Evidence-owner: product-owner

## VER-016 - Checked rules reviewed by a qualified person
Owning-gate: 2
Method: inspection before launch: the bird, sketch, feed, water, ventilation and timing rules carry the written check of a qualified Kenyan livestock officer or vet; the materials rules and the budget-to-birds table carry the check of a qualified fundi or quantity surveyor (or the matching "approximate" label is shown); each carries komy's recorded approval (Q-002, Q-031, Q-033, Q-040, Q-050; LP-P1, LP-P2)
Environment: not applicable: review of the rule set
Evidence-owner: product-owner

## VER-017 - Warning and rules reviewed
Owning-gate: 2
Method: inspection: the translator's Swahili warning and komy's approval, and the Kenyan lawyer's check of the warning in English and Swahili, recorded before launch (Q-004, Q-042, Q-050; LP-P3, LP-P4); the shown text compared word for word with the approved English and Swahili wording; and the lawyer's check of the county note (BR-008) in both languages and komy's approval, recorded before launch (Q-043; LP-P3, LP-P4)
Environment: not applicable: document review
Evidence-owner: risk-owner

## VER-018 - Monthly count survives deletion
Owning-gate: 2
Method: automated test with a moved clock: create, confirm and delete made-up plans, then read the monthly count
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-019 - Every place planner data may sit meets its limit
Owning-gate: 2
Method: inspection of each row of "Where planner data may sit" against its decided limit (backup keeping period at most 31 days, log contents searched for made-up link addresses and answers, the log keeping period for visitor internet addresses at most 7 days, the AI provider setting in use), plus an automated search of test-copy logs for made-up link addresses and answers after a run
Environment: test copy with made-up data, and the production configuration description (no farmer data)
Evidence-owner: data-owner; tester (building team) for the automated search

## VER-020 - Notice shown before submit and data-protection position recorded
Owning-gate: 2
Method: automated test: a client with no session opens the planner form and finds the approved notice text, in English and Swahili, before the submit button; inspection: the written exception for Claude outside Kenya and the lawyer's check of the notice and data handling are recorded before launch (Q-016, Q-036; LP-P4)
Environment: test copy with made-up data; document review
Evidence-owner: tester (building team); inspection by data-owner

## VER-021 - Withheld plans counted and alert fires
Owning-gate: 2
Method: automated test with a stand-in AI failing a known share of requests, reading the daily and monthly counts and checking the alert
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-022 - No signed-in identity on plans; counts only for komy
Owning-gate: 2
Method: automated test: make plans from signed-in made-up sessions of each role and inspect the stored records for any account, party, phone, role or session id; open every back-office and admin page as made-up komy and confirm no individual plan is listed or opened
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-023 - Text check measured on a fixed test set
Owning-gate: 2
Method: automated run of the NFR-006 test set through the FR-003 check, reporting the share of bad texts withheld and good texts withheld per language; test set reviewed by komy and the livestock officer or vet
Environment: test copy with made-up data
Evidence-owner: tester (building team); review by risk-owner

## VER-024 - Wrong-plan reports counted; a harm report pauses new plans
Owning-gate: 2
Method: automated test: record made-up wrong-plan and harm reports, read the monthly count, start a plan during the pause and after komy resumes
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-025 - Too many layers, water "none" and power "none" fixtures
Owning-gate: 2
Method: automated test over too-many-layers, water "none" and power "none" fixtures with the AI stand-in, comparing plan numbers with the rule outputs; product-owner inspection of the messages
Environment: test copy with made-up data
Evidence-owner: tester (building team); inspection by product-owner

## VER-026 - County note on every plan and no siting distance
Owning-gate: 2
Method: automated test over the made-up fixture set: every preliminary plan and final design, on screen and in printable form, shows the approved county note in English and Swahili and no siting distance; a stand-in AI returning a siting distance is withheld
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-027 - The four extra answers follow the checked rules
Owning-gate: 2
Method: automated test over fixtures covering every choice of flock start, warmth, ground and experience, including each "not sure" and day-old chicks with power "none", comparing plan numbers with the rule outputs and checking that the experience answer changes no number; product-owner inspection of sample plans for no foundation or raised-floor design and no warmth method the rules do not name
Environment: test copy with made-up data
Evidence-owner: tester (building team); inspection by product-owner

## Proposal for Q-055: extra fixed-choice inputs for the form
**Answered: option a** (SRC-030). komy chose to add items 1 to 4. They may
go to Claude like the other answers, and the vet's rules cover them before
launch. They now sit in FR-001, FR-007, FR-016 and LP-P1. Items 5 to 8 are
left out. The recorded choice labels in Q-055 are used in the requirements.
They differ slightly from the proposal below: "cool highland", "gets wet after rain",
and "first time; a few home chickens; kept layers". The proposal is kept
below for the record. Originally put to komy as follows. komy
asked: "if you can think of additional info to ask would be better"
(SRC-022). Each candidate below is chosen by whether the plan contents
komy decided actually use it: the preliminary plan (one deep-litter
house, sketch with feed store, water point, manure shed and clean-entry
point, feed and water amounts, step outline; Q-039) and the final design
(drawing with sizes, materials list, full step-by-step plan, no prices;
Q-005). Every candidate is a fixed choice: no free text (Q-021). None asks
a name, phone or exact place (Q-007, Q-010). All answers fall under the
privacy rules like the other answers (Q-036) and are deleted with the
plan.

| # | Question the farmer would see | Fixed choices | Why the plan needs it | Privacy and safety | Recommendation (analyst) |
| --- | --- | --- | --- | --- | --- |
| 1 | How will you start your flock? | day-old chicks; young growing birds, not yet laying; birds ready to lay; not sure yet | Day-old chicks need a warm brooding corner on the sketch, different feed amounts as they grow, and a longer wait before eggs, which changes the step-by-step timings (Q-040). Birds ready to lay need the full laying house from day one. | Not personal. Safety: chicks need warmth; with power "none" (Q-046) a farmer may use charcoal, which brings fire and fume risks, so the vet's rules must say how warmth is shown, and the plan must not invent it. Breed names and chick sellers are left out: naming them would recommend products or suppliers. | Include |
| 2 | How warm is your area most of the year? | hot; warm; cool (highland); not sure | Ventilation sizes depend on heat (Q-040), and heat stress is a leading danger to layers. The county alone is too rough: many counties have both hot lowland and cool highland. | Not personal; says nothing more exact than the county. "Not sure": the vet's rules say which setting to use. | Include |
| 3 | What is the ground like where you will build? | flat and dry; sloping; low, gets wet after heavy rain; not sure | Deep litter must stay dry; wet ground spreads disease. The sketch can put the house on the higher side, the manure shed downhill and the water point away from it, and add a note to have drainage checked by the fundi. No foundation advice (structure stays with the fundi or engineer, Q-009). | Not personal. Safety: the plan only places things on the sketch; anything about foundations or raising the floor is structural and left out. | Include |
| 4 | Have you kept chickens before? | no, this is my first time; yes, a few home chickens; yes, I have kept layers before | The step-by-step plan can explain more for first-timers (for example, extra steps to learn the basics first) and less for experienced farmers. It changes the wording only, not the numbers, so it needs no new checked rule. | Describes the farmer, but cannot identify him; covered by the privacy rules (Q-036). | Include |
| 5 | When do you plan to start? | within 3 months; in 3 to 12 months; not sure | Could put months on the step-by-step plan, but the steps already work as "week 1, week 2" from whenever he starts, and his plan is deleted 30 days after his last visit anyway. | Not personal. | Leave out |
| 6 | How far is the nearest house or water source (well, river)? | fixed distance bands | Only useful if plans deal with siting distances, which is still open (Q-043). If Q-043 is answered "leave it out with a note to check with the county", this is not needed. | Not personal, but a farmer's guess could give false comfort about legal distances, so it needs a checked rule and a checker. | Leave out, unless Q-043 brings siting into plans |
| 7 | Do you have a building you want to reuse? | none; an old store or shed; an old poultry house | Reuse can save money, but judging whether an old building is strong and big enough is structural work, which plans do not do (Q-009), and its size would need more number fields. | Not personal. Safety: a plan built around an unchecked old building could look like approval of it. | Leave out |
| 8 | Who will look after the birds, and how will you sell the eggs? | for example: family only, one worker, more; at the farm, local shops, a buyer | Neither the rough plan nor the final design has a part that uses these. Egg selling leads to prices and payments, which plans leave out (no prices, Q-005; payment words such as M-Pesa are stopped, Q-041). | Not personal, but invites money talk the planner avoids. | Leave out at first |

Options for komy: a) add the four marked "Include" (1 to 4) (analyst
recommendation: each changes what the plan shows, none identifies the
farmer, and the form stays short on a phone); b) add only 1 and 2, the two
that change the numbers most; c) choose your own from the list; d) add
nothing and keep the six fields.

What changes once komy answers: FR-001 and its oracle list the added
fields; FR-007 lists which added fields go to Claude (each is a fixed
choice, not a place, so Q-007's "county only" still holds; the data-owner
confirms in the same answer); the vet's rule work in launch precondition
LP-P1 grows for 1, 2 and 3; the NFR-006 test set covers texts for the new
choices; the notice (FR-011) already covers "his answers".

## Open questions
Ranked by decision impact. Recorded open questions not repeated: Q-014,
Q-017, Q-018, Q-024 to Q-028, Q-030 (all non-blocking). Q-043, Q-044,
Q-055, Q-056 and Q-057 are answered (SRC-030). The recommendation is
labelled and is never an answer. The lead assigns the Q- id (suggested:
PQ-58 becomes Q-058).

| Id | Class | Gate | Finding | Question (plain words for komy) | Why it matters | Options | Recommendation (analyst) | Answer owner | Due |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| PQ-58 | blocking | 2 | F-002 | You said no backup keeps planner data beyond 31 days (Q-056). A backup made on the day before a plan is deleted still holds that plan. Which do you mean? a) Each backup is kept at most 31 days. A plan can then still sit in an old backup for up to 31 days after it is deleted from the planner, so at most about 62 days after the farmer's last visit, and the notice says so. b) No copy of a plan exists anywhere, backups included, more than 31 days after the farmer's last visit. Backups would then be kept only a few days, or planner data kept out of backups. | The notice must tell farmers the truth (FR-011), and the deletion test needs one number (FR-006, VER-019). Option b also limits how far back the whole platform can be restored, which is decided at Gate 3. | a) each backup kept at most 31 days; b) nothing anywhere past 31 days after the last visit; c) something else (say what) | a: matches the plain words "no backup keeps planner data beyond 31 days" and the usual way backups age out; b is stricter and is a Gate 3 design cost | data-owner | before Gate 2 approval (not before review pass 002) |

## Answered since review pass 001
For the record; the answers are in MANIFEST.md and the sources in
`01-stakeholders.md`.

| Proposed as | Recorded as | Finding | Where it now lands |
| --- | --- | --- | --- |
| PQ-36 | Q-036 | F-001 | BR-007, FR-011, RISK-009 |
| PQ-37 | Q-037 | F-001 | FR-011 |
| PQ-38 | Q-038 | F-002, F-013 | FR-006, NFR-003, "Where planner data may sit", RISK-010 |
| PQ-39 | Q-039 | F-003 | FR-002, FR-005, target process step 6 |
| PQ-40 | Q-040 | F-004 | BR-002, "Kinds of number in a plan" |
| PQ-41 | Q-041 | F-005, F-014 | FR-003, FR-012, NFR-006, CON-002 |
| PQ-42 | Q-042 | F-006 | BR-001, VER-017 |
| PQ-43 | Q-043 (answered a, SRC-030) | F-007 | BR-008, FR-002, FR-003, FR-005, RISK-011, VER-017, VER-026 |
| PQ-44 | Q-044 (answered yes, SRC-030); read-back done as Q-051 to Q-054 | F-008 | "Approval preconditions" |
| PQ-45 | Q-045 | F-009 | FR-001, FR-009 |
| PQ-46 | Q-046 | F-009 | FR-015 |
| PQ-47 | Q-047 | F-010 | FR-014, OUTCOME-001 guardrail |
| PQ-48 | Q-048 | F-011 | BR-005, FR-013 |
| PQ-49 | Q-049 | F-012 | BR-006, FR-008, NFR-005 |
| proposed reclassification | Q-015, Q-016, Q-033, Q-034, Q-035 answered | F-001, F-004, F-006, F-008 | FR-001, FR-011, BR-002, CON-001, FR-003 |
| none | Q-050 | F-014 | "Launch preconditions" |
| proposal for Q-055 | Q-055 (answered a, SRC-030) | F-009 | FR-001, FR-007, FR-016, LP-P1, NFR-006, RISK-013, VER-027 |
| PQ-56 | Q-056 (answered a, SRC-030) | F-002 | BR-005, FR-006, FR-011, "Where planner data may sit", RISK-010, VER-019; start point of the 31 days is PQ-58 |
| PQ-57 | Q-057 (answered yes, SRC-030) | F-008 | BR-001, BR-002, FR-011, FR-014, "Kinds of number in a plan", LP-P3 |

Q-017 (may the planner go public before the platform's launch
preconditions LP-1 to LP-11 are met) stays non-blocking as recorded. The
analyst still suggests the lead consider it before Gate 3, since LP-4
(processor terms) and LP-5 (notice and lawful basis) bear on Claude and
the notice.

## Notes for the lead (outside the drafts)
- **PQ-58:** to record and ask before Gate 2 approval. It does not hold up
  freezing for review pass 002.
- **County note wording and translation:** BR-008 carries a proposed
  wording. Q-043 gives the lawyer the check. Having the translator also
  write the Swahili county note (LP-P3) is the analyst's reading of Q-015
  (whole planner in both languages); komy may confirm when approving.
- **Specialist consultations (F-014, Q-050):** the table is still empty.
  The five launch preconditions LP-P1 to LP-P5 name the specialists
  (livestock officer or vet; fundi or quantity surveyor; translator; Kenyan
  lawyer). Recording them with `pex.sh specialist require`, required by
  launch, is a lead action.
- **Mixed receipts:** the receipts for Q-033, Q-039, Q-040, Q-045, Q-046
  quote a turn that also says "I approve delivery v001 sha256:d03d8e8a,
  order A ... Q-075 a, Q-074 public at once", and those for Q-034 and Q-050
  quote "I approve handoff v002 sha256:ba9b1fd4". Those parts appear to
  belong to another initiative. The new evidence records should quote only
  the I-002 part ("group 2 confirmed", "group 4 confirmed").
- **MANIFEST receipts (review observation, still open):** Profile-receipt
  and Framing-receipt quote "Q-025 none, Q-026 ...", and Policy-receipt
  quotes "Q-023 b, Q-024 yes, Q-025 yes"; these look like I-001 numbers.
- **Brownfield facts not yet in evidence:** the component check that fails
  on personal data outside Kenya (apps/ops/inventory.py), the backups and
  application-logs components, the 3-year append-only event log
  (apps/core/models.py, apps/privacy/retention.py) and LP-1 (Kenyan host
  with point-in-time recovery, docs/evidence/SLICE-001-evidence.md), all at
  base SHA caa931d8, are cited from the analyst's read-only inspection.
