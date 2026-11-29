# Requirements

> Author: business analyst. Every graph node is a level-two heading with its
> machine fields on the lines directly below it (no blank line in between).
> `Links` and `Verification` take comma-separated exact ids. Prose mentions do
> not create edges.
>
> Status: **rework after requirements review pass 001**
> (`reviews/requirements-001.md`, findings F-001 to F-014). **Not ready for
> approval.** Open blocking (proposed): PQ-36 to PQ-47 below, and the
> proposed reclassification to blocking of Q-015, Q-016, Q-033, Q-034 and
> Q-035 (see "Proposed reclassifications"). Open non-blocking: Q-014,
> Q-017, Q-018, Q-024 to Q-028, Q-030, PQ-48 and PQ-49. The per-answer
> read-back of every "all suggestions" answer (SRC-017, SRC-019, SRC-020,
> SRC-021) is a tracked precondition of approval (see "Approval
> preconditions"; PQ-44), not only a note. Every `Priority`, every RISK
> `Treatment`, `Likelihood` and `Impact`, and every number marked "analyst
> proposal" is the analyst's proposal; komy decides them at that approval.
> Where a requirement names a PQ, the text shown is the analyst's
> recommended option and stays a proposal until komy answers.
>
> "Free", "public", "any farmer in Kenya", "add-on" and "group buying
> unchanged" rest on the owner's confirmation of the combined idea in I-001
> before the split, and "existing tests unchanged" on I-001's Q-052 and the
> lead's dispatch (SRC-001, SRC-008); none is restated for I-002 yet
> (Q-034).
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
2. He sees the warning, in English and Swahili (Q-004): "This is a preliminary guide, not a construction or veterinary plan. Have it checked by a qualified fundi, engineer and vet before building. We are not responsible for how it is built or used." Whether
   he must tick to accept it is open (Q-027). Who writes and approves the
   Swahili text is open (PQ-42). Before he submits, the page also tells him
   what is kept, for how long, that his answers go to Anthropic's Claude,
   and whom to contact (FR-011; content and contact open, PQ-36, PQ-37).
3. He enters, by fixed choices and numbers only: land size (meaning the
   area he can build on, SRC-001; unit open, PQ-45), county (not
   his exact location), budget band (under KES 200,000; KES 200,000 to
   500,000; over KES 500,000), target number of layers (layers only at
   first, Q-006), water source (piped, borehole, rain tank, none) and power
   (mains, solar, none) (Q-032, SRC-021). There
   is no free-text box, only fixed choices and numbers (Q-021). He is never
   asked for his name or phone number (Q-007, Q-010).
4. The checked rules work out the numbers (house size, number of birds that
   fit the land and the budget band, feed and water amounts; the budget band
   suggests a matching flock size without listing prices, Q-032) (Q-008). A qualified Kenyan livestock
   officer or vet writes or checks these rules once and komy approves them
   (Q-002). Every kind of number a plan may contain, and its checker, is
   listed under "Kinds of number in a plan" below.
5. Claude writes the preliminary plan and roadmap around those numbers,
   explaining them, without changing them (Q-007, Q-008). The planner checks
   the text before showing it (FR-003).
6. The farmer sees the preliminary plan: layout and sizes only, the warning,
   and a clear note to have the structure designed and checked by a
   qualified fundi or engineer (Q-009). He gets a private link (Q-010).
   Which elements the preliminary plan contains, and which housing system
   (deep litter, cages) it covers, are open (PQ-39).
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
   are deleted (Q-003, Q-010, Q-022), at the first daily deletion run after
   the 30 days, so never later than 31 days (analyst proposal; data-owner
   confirms, PQ-38). What happens to copies in backups, logs and at the AI
   provider is open (PQ-38; see "Where planner data may sit").
10. komy pays the AI cost, capped at KES 5,000 a month; when the cap is
    reached, the planner pauses until next month with a polite message
    (Q-012). The month follows Kenya time (East Africa Time), as every day
    boundary in the platform does (SRC-012, config/settings/base.py).

## Exceptions and manual fallbacks
- **Inputs too small or out of range** (the land or budget band cannot fit
  the smallest house the checked rules allow, or land size or target
  number of layers is not a whole number inside the range the checked
  rules allow): the planner says so plainly and shows no plan; it never
  guesses (FR-009). The smallest and largest values come from the checked
  rules (Q-002, Q-033). Fallback: the farmer asks komy, as today.
- **Other birds:** cannot be asked for. The form has no bird-type field and
  no free-text box (Q-021, Q-032); the planner page states that it covers
  layers only (FR-001; Q-006). Broilers and kienyeji may be added later
  (Q-006). This replaces the earlier "other birds" exception, which could
  not happen (F-009).
- **Inputs that conflict** (the target number of layers is more than the
  land or budget band fits) and **water source "none" or power "none"**:
  behaviour open (PQ-46). Until answered, no requirement says what the
  planner does; the recommended option is in PQ-46.
- **AI unavailable or its text fails the check:** the farmer sees "The
  planner is busy, please try again later"; nothing that failed the check
  is shown (Q-020, SRC-020). Each withheld plan is counted, with nothing
  about any farmer, and komy is alerted when the share withheld in a day
  passes a limit, so a check that blocks every plan cannot go unnoticed
  (FR-012; limit open, PQ-41).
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
  SRC-021), so komy helps from what the farmer tells him. Whether komy may
  open a link that the farmer himself chooses to send him is open (PQ-48);
  until answered, komy does not open it. Whether wrong-plan reports are
  counted and what a report of harm triggers is open (PQ-47).
- **A signed-in party uses the planner:** the plan is not joined to the
  party's account or session identity; it behaves exactly as for a visitor
  who is not signed in (FR-013).

## Kinds of number in a plan
Answers F-004. BR-002 and FR-003 allow only these kinds of number in a plan
or roadmap. Each kind names its checker; a kind marked "open" has no
checker yet, and the plan may not contain it until the question is
answered.

| Kind of number | Example | Comes from | Checker | State |
| --- | --- | --- | --- | --- |
| Bird density, house size, number of birds, feed and water amounts | 300 birds in 60 square metres | checked rules | livestock officer or vet, komy approves (Q-002) | decided |
| Materials quantities | number of iron sheets | checked rules | fundi or quantity surveyor, komy approves; "approximate; confirm with your fundi" until then (Q-031) | decided |
| Suggested flock size from the budget band | (made-up) about 300 layers for KES 200,000 to 500,000 | budget table | open (Q-033, proposed blocking) | open |
| Ventilation sizes (openings, house height) | not yet allowed | checked rules or excluded | open (PQ-40) | open |
| Roadmap timings (ages in weeks, days between steps) | not yet allowed | a fixed, checked timeline or excluded | open (PQ-40) | open |
| Step numbers and counts of steps | "Step 3 of 8" | the roadmap's own order | none needed (analyst proposal, PQ-40) | proposed |
| The farmer's own answers repeated back | "your budget band: KES 200,000 to 500,000" | the form | none needed (analyst proposal, PQ-40) | proposed |
| Fixed texts (the warning, notice, budget band labels) | "under KES 200,000" | approved fixed texts | lawyer for the warning and notice (Q-004, Q-016) | decided for the warning |

## Where planner data may sit
Answers F-002. Every place the farmer's answers, plans, AI text, private
link or visitor address may sit, and the limit for each. Platform facts
below were read by the analyst at base SHA caa931d8 (files named in
brackets) and are not yet an evidence record; the lead may have them
registered (proposed for the researcher).

| Place | What may sit there | Proposed limit (analyst; data-owner decides) | State |
| --- | --- | --- | --- |
| The planner's own records in the application database | answers, plans, AI text, link | deleted at the first daily run after 30 days from the last visit, never later than 31 days (FR-006, NFR-003) | 30 days decided (Q-022); 1-day lag proposed (PQ-38) |
| Platform backups and point-in-time recovery archive (shared with the platform, Q-019; the platform's component list names "backups_and_wal_archive" [apps/ops/inventory.py]; LP-1 asks for a host with point-in-time recovery [docs/evidence/SLICE-001-evidence.md]) | copies of the above until the backup ages out | open (PQ-38) | open |
| Web-server and application logs (the platform's component list names "application_logs" [apps/ops/inventory.py]) | the private link address and the visitor's internet (IP) address, if logged | open (PQ-38); recommended: never hold the link address or answers | open |
| The platform's event log (append-only, kept 3 years [apps/core/models.py, apps/privacy/retention.py, SRC-014]) | anything the planner writes to it | the planner writes no answer, plan text or link into it (analyst proposal, PQ-38) | proposed |
| The AI provider (Anthropic's Claude, Q-007) | each request and reply, for the provider's own keeping period | open (PQ-38); the provider's keeping period is not yet in any evidence record | open |
| Monthly counts (FR-010, FR-012) | numbers only, nothing about any farmer | kept; holds no answers, link or address | decided (Q-023) |

## Approval preconditions
Answers F-008. These must be true before the lead asks komy to approve the
requirements; each is tracked here and in the proposed questions.
1. Each "all suggestions" answer (Q-002 to Q-013, Q-019 to Q-023, Q-029,
   Q-031, Q-032; SRC-017, SRC-019, SRC-020, SRC-021) has been read back to
   komy one at a time in plain words, and komy has confirmed or changed
   it, with the lead recording each receipt (PQ-44).
2. Q-034 and Q-035 are answered (proposed blocking).
3. Every blocking question in "Proposed questions" is answered, and every
   "open" row in "Kinds of number in a plan" and "Where planner data may
   sit" has a decided state.
4. The lead has recorded the owner-required specialist consultations
   (livestock officer or vet, Q-002; fundi or quantity surveyor, Q-031;
   Kenyan lawyer, Q-004, and Q-016 if answered yes) with
   `pex.sh specialist require` (F-014).

## BR-001 - Every plan carries the non-responsibility warning
Owning-gate: 2
Links: OUTCOME-001
Statement: Every preliminary plan and final design, on screen and in any form the farmer can keep, carries the warning in English and Swahili: "This is a preliminary guide, not a construction or veterinary plan. Have it checked by a qualified fundi, engineer and vet before building. We are not responsible for how it is built or used." A Kenyan lawyer checks the wording once before launch.
Source: SRC-002 (Q-001), SRC-019 (Q-004)
Rationale: komy wants it clear that plans are guidance, not a guaranteed or certified construction design.
Owner: risk-owner
Priority: must
Consequence-of-omission: A farmer may treat a plan as guaranteed and hold komy responsible for losses.
Example: Given a farmer's preliminary plan, when it is shown or saved, then the warning is visible on it.
Acceptance-oracle: On every plan screen and every saved or printed form of a made-up plan, the approved warning text appears word for word in English and in the approved Swahili text, and the lawyer's check of the wording is recorded before launch. Not checkable until an approved Swahili text, its writer and its approver are recorded (PQ-42), and whether the lawyer checks both languages is answered (PQ-42).
Assumptions: none
Dependencies: an approved Swahili warning text (PQ-42)
Open-questions: Q-027, PQ-42, Q-015

## BR-002 - Checked rules set every number; the AI only explains
Owning-gate: 2
Links: OUTCOME-001
Statement: A qualified Kenyan livestock officer or vet writes or checks the fixed rules once (bird densities, house sizes, feed and water), a qualified fundi or quantity surveyor checks the materials-quantity rules once, and komy approves them; until the materials rules are checked, the materials list says "approximate; confirm with your fundi". Every number in a plan or roadmap is of a kind listed under "Kinds of number in a plan", comes from the source that table names, and has the checker it names; a kind whose checker is still open does not appear in any plan until it is decided. The AI only explains those numbers and writes the plan and roadmap around them.
Source: SRC-017 (Q-008), SRC-019 (Q-002), SRC-021 (Q-031, Q-032)
Rationale: Wrong numbers can harm birds and waste the farmer's money; fixed rules can be checked, AI text cannot be relied on to.
Owner: product-owner
Priority: must
Consequence-of-omission: The AI could invent densities or sizes that overcrowd birds or overspend the farmer's money.
Example: Given the checked rules give 300 birds for a made-up 60 square metre area, when the AI writes the plan, then the plan says 300 birds, never another number.
Acceptance-oracle: For each made-up fixture, every number in the shown plan and roadmap is of an allowed kind in "Kinds of number in a plan" and equals the value its source gives for those inputs; no number of an "open" kind appears; and each rule set or table in use carries the check of the checker the table names (the livestock officer's or vet's check, the fundi's or quantity surveyor's check of materials rules or the "approximate; confirm with your fundi" label, the budget-table checker once Q-033 is answered) and komy's approval.
Assumptions: none
Dependencies: answers to Q-033 and PQ-40 before the budget table, ventilation sizes or roadmap timings may appear in a plan
Open-questions: Q-033, PQ-40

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
Statement: The planner never asks for a name or phone number; only the county, never the exact location, is used; a farmer's inputs and plans are kept only so he can return by a private link, and are deleted 30 days after his last visit to the plan, at the first daily deletion run after the 30 days (never later than 31 days; lag is an analyst proposal, PQ-38); the form has no free-text box, only fixed choices and numbers; a plan is never joined to a signed-in party's account (FR-013); komy sees only counts and totals, never an individual plan, in the back office, the admin pages or anywhere else the platform shows him.
Source: SRC-017 (Q-003, Q-007, Q-010), SRC-020 (Q-021, Q-022), SRC-021 (Q-023)
Rationale: komy chose to keep as little about farmers as possible while allowing the two-step flow.
Owner: data-owner
Priority: must
Consequence-of-omission: Farmer details would be kept or sent to the AI beyond what the data-owner allowed.
Example: Given a plan last visited on 1 March, when 30 days have passed with no visit, then its inputs and plans no longer exist and its link shows "expired".
Acceptance-oracle: The planner's form has no free-text, name, phone or exact-location field; after any daily deletion run, no stored plan's last visit is more than 30 days before that run, so none is ever older than 31 days (same limit as NFR-003); no planner record holds a party or account id (FR-013); the back office and admin pages show komy no individual plan (FR-013).
Assumptions: Whether planner answers, with the private link and the visitor's address, count as personal data under the platform's existing privacy rules is undecided (PQ-36); this requirement holds either way.
Dependencies: none
Open-questions: PQ-36, PQ-38, PQ-48

## BR-006 - Free for farmers, AI cost capped at KES 5,000 a month
Owning-gate: 2
Links: OUTCOME-001
Statement: The planner is free for farmers; komy pays the AI cost up to KES 5,000 a month, never more; when the next plan could take the month's cost past the cap, the planner pauses until the next month (Kenya time) and shows a polite message (reading of "capped at" proposed by the analyst; sponsor confirms, PQ-49).
Source: SRC-001 ("free" carried over from I-001, Q-034), SRC-017 (Q-012)
Rationale: A free public AI page must not run up costs komy cannot carry.
Owner: sponsor
Priority: must
Consequence-of-omission: Uncapped cost from heavy use or misuse.
Example: Given KES 5,000 of AI cost recorded in a month, when a farmer starts a new plan, then he sees the pause message and no AI request is made.
Acceptance-oracle: In a test copy with a lowered made-up cap, no AI request is made when the recorded cost plus the most one plan can cost would pass the cap, the pause message shows, and the month's recorded cost never passes the cap.
Assumptions: none
Dependencies: none
Open-questions: Q-024, Q-034, PQ-49

## FR-001 - Planner form collects only allowed inputs
Owning-gate: 2
Links: BR-005, BR-004
Verification: VER-001
Statement: A public page, reachable without sign-in, reached from a "Farm planner" link on the public front page and, for signed-in roles, a tab, collects exactly: land size (the area the farmer can build on, SRC-001; unit open, PQ-45), county from the list of Kenya's 47 counties, budget band (under KES 200,000; KES 200,000 to 500,000; over KES 500,000), target number of layers (a whole number), water source (piped, borehole, rain tank, none) and power (mains, solar, none), using only fixed choices and numbers, with no free-text, name, phone, exact-location or bird-type field; the page states that it covers layers only (Q-006). The allowed smallest and largest land size and target number of layers come from the checked rules (Q-002, Q-033); a value outside them gets the FR-009 message.
Source: SRC-001, SRC-017 (Q-007, Q-010), SRC-019 (Q-006, Q-019), SRC-020 (Q-021, Q-029), SRC-021 (Q-032)
Rationale: The flow starts from what the farmer has, without identifying him.
Owner: product-owner
Priority: must
Consequence-of-omission: No plan can be prepared, or identifying details are collected.
Example: Given a visitor not signed in, when he opens the planner, then he sees exactly those six fields, the planner says it covers layers, and there is none for name or phone.
Acceptance-oracle: A client with no session gets the form; its fields are exactly the six listed, with the unit decided in PQ-45 shown beside land size; there is no bird-type field; the page states it covers layers only; a land size or target number of layers that is not a whole number, or outside the range the checked rules give, is refused with the FR-009 message.
Assumptions: Farmers can reach and use a web page on a phone with internet (proposed assumption PA-01 in 00-brief.md); the platform today is SMS-first.
Dependencies: none
Open-questions: PQ-45

## FR-002 - Preliminary plan from checked numbers with AI explanation
Owning-gate: 2
Links: BR-002, BR-003, BR-004, BR-001
Verification: VER-002
Statement: For valid inputs, the planner computes the plan numbers with the checked rules, has Claude write the preliminary plan and roadmap around them, and shows the plan with the warning and the structure note.
Source: SRC-002, SRC-017 (Q-001, Q-007, Q-008, Q-009)
Rationale: The core of the request: a plan to start from what the farmer has.
Owner: product-owner
Priority: must
Consequence-of-omission: No planner.
Example: Given made-up inputs of 60 square metres, Nakuru county, budget band KES 200,000 to 500,000, 300 target layers, borehole water and solar power, when the farmer submits, then he sees a preliminary plan whose numbers match the checked rules, with the warning and the structure note.
Acceptance-oracle: For each made-up fixture, the shown plan's numbers equal the rule outputs and the warning and structure note are present.
Assumptions: none
Dependencies: FR-001; the preliminary plan's contents and housing system (PQ-39)
Open-questions: Q-015, PQ-39, PQ-46

## FR-003 - AI text is checked before it is shown
Owning-gate: 2
Links: BR-002, BR-003
Verification: VER-003
Statement: Before showing AI-written text, the planner checks that every number in it is of an allowed kind in "Kinds of number in a plan" and equals the value its source gives for those inputs, that it contains no structural specification, that it names no medicine, vaccine product, dose or diagnosis (the SMS tips rule in full, Q-011, SRC-013), and that it names no payment or messaging-app term from the platform's existing banned list (for example "M-Pesa", "WhatsApp"; SRC-010; analyst proposal, PQ-41); text that fails is not shown, and the farmer sees "The planner is busy, please try again later". The same message shows when the AI service does not answer. Every withheld plan is counted (FR-012). The check meets the measured standard in NFR-006.
Source: SRC-013, SRC-017 (Q-008, Q-009), SRC-019 (Q-011), SRC-020 (Q-020)
Rationale: The AI may write numbers or details it was told not to.
Owner: risk-owner
Priority: must
Consequence-of-omission: An AI-invented density or structural detail reaches the farmer.
Example: Given a stand-in AI that returns "keep 500 birds" when the rules give 300, when the plan is prepared, then that text is not shown.
Acceptance-oracle: With a stand-in AI returning a wrong number, a number of an "open" kind, a structural specification, a medicine name, a vaccine product name, a dose, a diagnosis or a banned payment or messaging-app term, the farmer never sees that text; a line saying "plan your vaccinations with a vet", a step number or the farmer's own answer repeated back may be shown; with a failing or silent stand-in AI the farmer sees only the busy message; and the check passes the NFR-006 test set.
Assumptions: none
Dependencies: FR-002
Open-questions: Q-035, Q-015, PQ-40, PQ-41

## FR-004 - Private link to return
Owning-gate: 2
Links: BR-004, BR-005
Verification: VER-004
Statement: With each preliminary plan the farmer gets a private link; opening it within 30 days of the last visit shows his plan and the confirm choice; after deletion it shows that the plan has expired and nothing of it.
Source: SRC-017 (Q-010)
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
Statement: When the farmer confirms his preliminary plan, the planner prepares the fuller final design and full roadmap containing a printable layout drawing with sizes, a list of materials and the full step-by-step roadmap, with no prices, all numbers from the checked rules, the warning and the structure note. The roadmap follows the SMS tips rule in full: general husbandry only, no medicine, vaccine product, dose or diagnosis, and wherever it mentions bird health it refers health problems to a registered vet or para-professional (for example "plan your vaccinations with a vet").
Source: SRC-002 (Q-001), SRC-013, SRC-019 (Q-011), SRC-020 (Q-005), SRC-021 (Q-031)
Rationale: The fuller design is what the farmer starts from.
Owner: product-owner
Priority: must
Consequence-of-omission: The farmer gets only a rough plan.
Example: Given a confirmed made-up plan, when the farmer opens his link, then the final design and roadmap show, with the warning and structure note.
Acceptance-oracle: For a confirmed fixture, the final design contains a printable layout drawing with sizes, a materials list and the roadmap, no price or KES amount for materials, materials quantities marked "approximate; confirm with your fundi" while the materials rules are unchecked, the warning and structure note on the drawing and on the page, no medicine, vaccine product, dose or diagnosis in the roadmap, and every roadmap step about bird health referring to a registered vet or para-professional.
Assumptions: none
Dependencies: FR-004
Open-questions: Q-035, PQ-39, PQ-40

## FR-006 - Deletion after 30 days
Owning-gate: 2
Links: BR-005
Verification: VER-006
Statement: Each farmer's inputs, plans, AI text and private link are deleted from the planner's own records at the first daily deletion run after 30 days from the farmer's last visit to his plan, never later than 31 days. Every other place planner data may sit is listed under "Where planner data may sit", each with its own limit; this requirement covers the planner's own records, and the other places are covered once their limits are decided (PQ-38). "Every store" means the places in that list, no fewer.
Source: SRC-017 (Q-003, Q-010), SRC-020 (Q-022)
Rationale: komy allowed keeping only for the return visit.
Owner: data-owner
Priority: must
Consequence-of-omission: Farmer inputs are kept longer than allowed.
Example: Given a made-up plan last visited 31 days ago, when the store is searched, then nothing of it is found.
Acceptance-oracle: After the deletion run on a test copy, no plan whose last visit is more than 30 days before the run is found in the planner's records; and for each place in "Where planner data may sit", the decided limit is met (VER-019).
Assumptions: none
Dependencies: decided limits for backups, logs and the AI provider (PQ-38)
Open-questions: PQ-38

## FR-007 - Only allowed fields go to the AI
Owning-gate: 2
Links: BR-005, BR-002
Verification: VER-007
Statement: What is sent to Claude contains only the allowed inputs (land size, county, budget band, target number of layers, water source, power) and the checked-rule numbers, never a name, phone number or exact location.
Source: SRC-017 (Q-007)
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
Statement: The planner records the AI cost of each request in KES, converted at a rate komy sets and keeps recorded with the cost (analyst proposal, PQ-49); before each new AI request it checks that the month's recorded cost plus the most one request can cost stays within KES 5,000; if not, it makes no request, shows a polite pause message, and resumes on the first day of the next month at midnight Kenya time (East Africa Time, the platform's time zone; SRC-012).
Source: SRC-017 (Q-012)
Rationale: komy's cost limit.
Owner: sponsor
Priority: must
Consequence-of-omission: Costs exceed what komy agreed to pay.
Example: Given a made-up cap of KES 100, a made-up most-per-request cost of KES 10 and recorded cost of KES 95 on 20 June, when a farmer starts a plan, then he sees the pause message and no request is made; at 00:00 East Africa Time on 1 July planning resumes.
Acceptance-oracle: On a test copy with a lowered made-up cap, no request is made that could take the month past the cap, the recorded month's cost never passes the cap, each cost is stored with the rate used, and requests resume at the month change in East Africa Time.
Assumptions: none
Dependencies: none
Open-questions: Q-024, PQ-49

## FR-009 - Plain message when inputs do not fit
Owning-gate: 2
Links: BR-002
Verification: VER-009
Statement: When the land size or budget band cannot fit the smallest house the checked rules allow, or land size or target number of layers is not a whole number inside the range the checked rules allow, the planner says so plainly, makes no AI request and shows no plan. (Birds other than layers cannot be asked for: the form has no bird-type field, FR-001.)
Source: SRC-017 (Q-008)
Rationale: The AI must not guess when the rules give no answer.
Owner: product-owner
Priority: must
Consequence-of-omission: The farmer gets an invented plan.
Example: Given made-up inputs below the rule minimum, when submitted, then the farmer sees the plain message and no plan.
Acceptance-oracle: For each below-minimum, above-maximum or non-whole-number fixture, the plain message shows and no plan and no AI request occur.
Assumptions: none
Dependencies: none
Open-questions: PQ-46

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
Statement: On the planner page, before the submit button, and readable without sign-in, a short notice in the planner's languages tells the farmer: what is kept (his answers and plans), for how long (until 30 days after his last visit), that his answers go to Anthropic's Claude, an outside AI service that may handle them outside Kenya, and whom to contact. The existing terms page needs sign-in (SRC-012), so this notice is on the planner page itself. Its exact content, its contact and its place in the privacy regime depend on PQ-36 and PQ-37; the Kenyan lawyer checks it if Q-016 is answered yes.
Source: review F-001; SRC-012, SRC-017 (Q-007, Q-010), SRC-020 (Q-022); content and contact open (PQ-36, PQ-37)
Rationale: A visitor who is not signed in has no other way to learn that his answers are kept and sent to an outside AI service.
Owner: data-owner
Priority: must
Consequence-of-omission: Farmers' answers are kept and sent abroad without them being told; the main compliance exposure of the initiative (F-001).
Example: Given a visitor not signed in, when he opens the planner form, then above the submit button he reads that his answers are kept until 30 days after his last visit, go to Anthropic's Claude, and whom to contact.
Acceptance-oracle: A client with no session sees, before the submit button, the approved notice text word for word in each planner language, naming what is kept, the 30-day limit, Anthropic's Claude and the decided contact.
Assumptions: none
Dependencies: answers to PQ-36, PQ-37, Q-015
Open-questions: PQ-36, PQ-37, Q-016, Q-015

## FR-012 - Withheld plans are counted and a high share alerts komy
Owning-gate: 2
Links: BR-002, FR-003
Verification: VER-021
Statement: The planner counts, per day and per month, plans requested, plans withheld because the AI text failed the check, and plans not made because the AI service did not answer, with nothing about any farmer; komy sees these counts with the FR-010 count, and is alerted when more than a set share of plans in one day is withheld (share: 1 in 4, analyst proposal; risk-owner decides, PQ-41).
Source: review F-005, F-010; SRC-020 (Q-020), SRC-021 (Q-023)
Rationale: A check that blocks every plan would otherwise stop the service silently, and the farmer would only see "busy".
Owner: risk-owner
Priority: must
Consequence-of-omission: The planner can stop serving farmers for weeks with nobody noticing.
Example: Given 8 made-up plan requests on one day and a stand-in AI whose text fails the check 3 times, when the day's counts are read, then they show 8 requested and 3 withheld, and komy is alerted (3 of 8 is more than 1 in 4).
Acceptance-oracle: With a stand-in AI failing a known number of requests, the daily and monthly counts equal those numbers, hold no inputs, links or addresses, and the alert fires exactly when the withheld share passes the decided limit.
Assumptions: none
Dependencies: FR-003
Open-questions: PQ-41

## FR-013 - Plans are never joined to a signed-in identity, and komy sees counts only
Owning-gate: 2
Links: BR-005
Verification: VER-022
Statement: When a signed-in party uses the planner tab, the planner records nothing that joins the plan to that party's account, phone, role or session; the plan behaves exactly as for a visitor who is not signed in. The back office and the admin pages (config-admin) show komy only the counts of FR-010 and FR-012, never an individual plan, its answers, AI text or link. Direct database access by the operator is not covered by any page and is recorded as an assumption.
Source: review F-011; SRC-012 (one role per session, admin login), SRC-017 (Q-010), SRC-020 (Q-029), SRC-021 (Q-023)
Rationale: Q-010 asked for no name or phone and Q-023 for counts only; joining a plan to a signed-in account would identify the farmer through the account instead.
Owner: data-owner
Priority: must
Consequence-of-omission: A plan made in a signed-in session is quietly tied to a named party, contradicting BR-005.
Example: Given a made-up helper signed in, when he makes a plan from the tab, then the stored plan holds no account id or phone, and komy's back office shows the plan only as a count.
Acceptance-oracle: A plan made in a signed-in made-up session holds no account, party, phone, role or session id; signed in as komy, no back-office or admin page lists or opens an individual plan; the counts are shown.
Assumptions: komy does not read planner records by direct database access; this is not enforced by the planner (proposed assumption PA-03 in 00-brief.md).
Dependencies: none
Open-questions: PQ-48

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
Source: SRC-017 (Q-010)
Owner: data-owner
Priority: must
Scenario: The daily deletion run (source) removes plans past their limit (stimulus) on a test copy with a moved clock (environment), in the planner's own records (artifact); afterwards a check finds none (response).
Measure: 0 plans whose last visit is more than 30 days before the latest daily run, so 0 plans older than 31 days at any moment (same limit as the BR-005 oracle; the 1-day lag is an analyst proposal the data-owner decides, PQ-38)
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
Source: SRC-017 (Q-012)
Owner: sponsor
Priority: must
Scenario: Many farmers (source) request plans near the cap (stimulus) on a test copy (environment), on the planner (artifact); requests stop at the cap (response).
Measure: recorded AI cost for any month at most KES 5,000, with no request started that could pass it (PQ-49)
Verification-method: automated test with made-up costs

## NFR-006 - The AI text check catches bad text without blocking good text
Owning-gate: 2
Links: FR-003
Verification: VER-023
Quality: safety (content check accuracy)
Source: review F-005; analyst proposal; risk-owner decides (PQ-41)
Owner: risk-owner
Priority: must
Scenario: A fixed test set of realistic AI texts (source), written in each planner language (Q-015) and made of bad texts (wrong or open-kind numbers, structural detail, medicine or vaccine product names, doses, diagnoses, banned payment or messaging-app terms) and good texts (plans that follow the rules, including step numbers, answers repeated back and "plan your vaccinations with a vet"), is run through the check (stimulus) on a test copy before launch and after any change to the check or to the AI instructions (environment), on the FR-003 check (artifact); bad texts are withheld and good texts are shown (response).
Measure: at least 50 bad and 50 good texts per planner language; 100 percent of bad texts withheld; at most 10 percent of good texts withheld (analyst proposal; risk-owner decides, PQ-41)
Verification-method: automated test over the fixed test set; the set is reviewed by komy and, for medicine and dose texts, by the livestock officer or vet

## CON-001 - The group-buying platform stays unchanged
Owning-gate: 2
Links: OUTCOME-001
Verification: VER-013
Statement: No group-buying page, SMS text or rule changes, and every test and build check that passes at base SHA caa931d8 still passes unchanged, unless a later packet explicitly allows a change. Allowed exception, which does change existing pages: the existing public front page gets a "Farm planner" link for everyone, and the navigation of signed-in pages gets a new planner tab for every signed-in role (one website, the same sign-in and backups) (Q-019, Q-029); nothing else on those pages changes. I-001's exception for its own tab and link (SRC-018) does not cover these I-002 changes; this statement is I-002's own allowance.
Source: SRC-001 (add-on and group buying unchanged, carried over from I-001), SRC-008 (existing tests unchanged: I-001 Q-052 and the lead's dispatch, medium for I-002), SRC-010, SRC-019 (Q-019), SRC-020 (Q-029)
Owner: sponsor
Rationale: The planner is an add-on inside the platform. The front-page and tab changes rest on owner answers (Q-019, Q-029, accepted as "all suggestions"); the "unchanged" rule and the "existing tests unchanged" rule are carried over from I-001 and need confirming for I-002 (Q-034).

## CON-002 - No banned integrations
Owning-gate: 2
Links: OUTCOME-001
Verification: VER-013
Statement: No SMS-provider, payment, credit-bureau or messaging-app integration, and the existing no-fee and money-path build checks keep passing. These checks scan every application Python file (other than migrations and the check file), every HTML page template and the dependency list, so they cover the planner's own code, fixed page texts and dependencies. They do not cover text the AI writes while the planner runs; banned payment and messaging-app terms in AI text are handled by the FR-003 check if PQ-41 is answered that way.
Source: SRC-008, SRC-010
Owner: architect
Rationale: Dispatch constraint and existing platform rule; coverage restated after review F-014.

## CON-003 - Anthropic's Claude is the only AI service
Owning-gate: 2
Links: FR-002, FR-007
Verification: VER-007
Statement: Farmer inputs go to no AI service other than Anthropic's Claude.
Source: SRC-004, SRC-017 (Q-007)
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
Source: SRC-001 ("free" carried over from I-001, Q-034), SRC-010, SRC-017 (Q-012)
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
Treatment: proposed reduce: rules written or checked once by a qualified Kenyan livestock officer or vet and approved by komy (Q-002); a later rule change would need the same check (Q-030); ventilation and roadmap timings appear only once PQ-40 names a checker or excludes them; the budget table only once Q-033 names a checker; acceptance is the risk-owner's decision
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
Treatment: proposed reduce: the approved wording, checked once by a Kenyan lawyer before launch (Q-004); whether the lawyer also checks data handling is open (Q-016); acceptance is the risk-owner's decision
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
Statement: Automated or repeated requests use the KES 5,000 cap early, pausing the planner for real farmers.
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
Statement: Planner answers, with the private link and the visitor's internet address, may count as personal data. They go to an outside AI service that may handle them outside Kenya, while the platform's own component check fails any component that stores or processes personal data outside Kenya (apps/ops/inventory.py at base SHA caa931d8, analyst read). No notice existed for a visitor who is not signed in (SRC-012). The data-protection position is undecided (PQ-36, Q-016).
Likelihood: medium
Impact: high
Treatment: proposed reduce: decide the position (PQ-36), show the notice (FR-011), have the Kenyan lawyer check data handling (Q-016, proposed blocking); acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-010 - Copies of planner data outlive the 30-day promise
Owning-gate: 2
Links: BR-005, FR-006
Verification: VER-019
Statement: Backups, logs holding link addresses or visitor addresses, or the AI provider's own copy keep planner data after the planner's records are deleted, so the 30-day promise to farmers is not true.
Likelihood: high
Impact: medium
Treatment: proposed reduce: name every place (see "Where planner data may sit"), decide a limit for each (PQ-38), and say in the notice what is kept where (FR-011); any place left with a longer period is recorded as an explicit exception the risk-owner accepts; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-011 - Plans break siting, approval, building, environment or livestock rules
Owning-gate: 2
Links: BR-001, BR-003
Verification: VER-017
Statement: A layout leads a farmer to build too close to neighbours, boundaries or water sources, to handle manure badly, or to build without county approval, harming neighbours or the farmer. This is the part of Q-004 that the recorded answer did not cover (F-007).
Likelihood: medium
Impact: high
Treatment: open: siting and approvals left out of plans with a checked note, or brought in with a checker (PQ-43); acceptance is the risk-owner's decision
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
Method: automated test with an AI stand-in returning wrong numbers, structural details, medicine names, vaccine product names, doses and diagnoses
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
Method: inspection: the rule set carries the written check of a qualified Kenyan livestock officer or vet, the materials rules the check of a qualified fundi or quantity surveyor (or the "approximate" label is shown), and komy's recorded approval (Q-002, Q-031)
Environment: not applicable: review of the rule set
Evidence-owner: product-owner

## VER-017 - Warning and rules reviewed
Owning-gate: 2
Method: inspection: the Kenyan lawyer's check of the warning wording in the languages decided by PQ-42, recorded before launch (Q-004), the shown text compared word for word with the approved English and Swahili wording, and, once PQ-43 is answered, the siting and approvals note or checked siting rules on every plan
Environment: not applicable: document review
Evidence-owner: risk-owner

## VER-018 - Monthly count survives deletion
Owning-gate: 2
Method: automated test with a moved clock: create, confirm and delete made-up plans, then read the monthly count
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-019 - Every place planner data may sit meets its limit
Owning-gate: 2
Method: inspection of each row of "Where planner data may sit" against its decided limit (backup keeping period, log contents searched for made-up link addresses and answers, the AI provider setting in use), plus an automated search of test-copy logs for made-up link addresses after a run
Environment: test copy with made-up data, and the production configuration description (no farmer data)
Evidence-owner: data-owner; tester (building team) for the automated search

## VER-020 - Notice shown before submit and data-protection position recorded
Owning-gate: 2
Method: automated test: a client with no session opens the planner form and finds the approved notice text before the submit button; inspection: the data-owner's PQ-36 decision and, if Q-016 is yes, the lawyer's check of the notice are recorded before launch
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

## Proposed questions
Ranked by decision impact; the lead assigns Q- ids (suggested: PQ-36 becomes
Q-036, and so on). Each lists plain-language options for komy and a
labelled analyst recommendation; the recommendation is never an answer.
Q-034 and Q-035 are recorded (proposed reclassification below). Recorded
open questions not repeated: Q-014 to Q-018, Q-024 to Q-028, Q-030, Q-033.

| PQ | Class | Gate | Finding | Question (plain words for komy) | Why it matters | Options | Recommendation (analyst) | Answer owner | Due |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| PQ-36 | blocking | 2 | F-001 | The planner never asks a farmer's name or phone, but it keeps his answers (land size, county, budget band) with his private link, and the website sees his internet address. Should we treat these answers like other farmer information under your privacy rules? Note: your platform today refuses to keep personal information outside Kenya, and Claude may handle the answers outside Kenya. | Decides the notice, rights requests, the Kenya-only rule and what the lawyer checks (FR-011, RISK-009); Gate 3 would otherwise invent the position | a) Yes: treat them like other farmer information (notice, lawful basis, rights requests, deletion), and make a written exception to the Kenya-only rule for Claude, checked by the Kenyan lawyer. b) No: they are not personal information (no name, phone or exact place), with the reason written down and checked by the Kenyan lawyer; the planner keeps its own short notice. c) Send Claude only the worked-out numbers (house size, birds, feed, water), never the farmer's answers, so nothing he typed leaves Kenya (changes Q-007). | a: the link, address and answers together may point to one person; the platform already has the machinery; safest under the sensitive profile | data-owner | Gate 2 approval |
| PQ-37 | blocking | 2 | F-001 | Before a farmer presses "submit", the page will say what is kept, for how long, and that his answers go to Claude. Whose contact should it give for questions? | FR-011 cannot be written or tested without a contact | a) The platform's existing privacy contact, the same one registered farmers are given. b) A planner support number or email shown on the front page. c) No contact, only a link to the full privacy notice, made readable without sign-in. | a: one contact for all privacy questions, already handled by the platform's rights-request process | data-owner | Gate 2 approval |
| PQ-38 | blocking | 2 | F-002, F-013 | Plans are deleted 30 days after the farmer's last visit. Copies can also sit in backups, in website logs (which may record the private link and the visitor's internet address) and at Claude's provider. What limit do you set for each, and may deletion happen up to one day late because it runs once a day? | The 30-day promise is only true if every copy has a limit (FR-006, RISK-010); BR-005 and NFR-003 must agree on the day-31 lag | a) Deletion runs daily, so at most 31 days; backups drop old plans when each backup expires, and the notice says how long backups last; logs never record the private link or answers; Claude's provider is used with its shortest keeping setting, and the notice states that period. b) As a, but logs may keep the link and address for up to 30 days. c) Accept that backups and the provider keep copies for their own periods without saying so. | a: the only option that keeps the promise true and tells the farmer honestly; c is not recommended | data-owner | Gate 2 approval |
| PQ-39 | blocking | 2 | F-003 | What exactly is in the first (rough) plan, and which kind of layer house does the planner cover? | The vet's rules, the text check and the tests for FR-002 and FR-005 all depend on the plan's contents; house type changes house size and bird numbers | a) Rough plan: one layer house (length, width, number of birds), feed store, water point, manure shed and clean-entry (biosecurity) point placed on a simple sketch with sizes, plus feed and water amounts and a short roadmap outline; house type: deep litter (birds on the floor) only at first, cages later. b) Same contents, but the farmer chooses deep litter or cages (one more fixed choice; the vet checks rules for both). c) Rough plan is numbers only (house size, birds, feed, water), no sketch; deep litter only. | a: one house type halves the rules the vet must check, as "layers only at first" did; the list follows the earlier idea (SRC-005) without cages | product-owner | Gate 2 approval |
| PQ-40 | blocking | 2 | F-004 | Plans may contain numbers no checker covers yet: air openings and house height (ventilation), and roadmap times such as "at 18 weeks" or "after 7 days". Who checks these, or should plans leave them out? Step numbers ("step 3 of 8") and the farmer's own answers repeated back would need no check. | BR-002 says every number is checked; heat stress is a leading welfare risk; without an answer the text check would stop ordinary roadmaps | a) The vet or livestock officer also checks ventilation sizes and one fixed roadmap timeline, with the Q-002 rules; step numbers and repeated answers need no check. b) No ventilation numbers in plans, only a note "have ventilation set by your fundi and vet"; timeline as in a. c) No ventilation numbers and no times; the roadmap lists steps in order only. | a: same checker, one review, and the welfare risk is covered | product-owner | Gate 2 approval |
| PQ-41 | blocking | 2 | F-005, F-014 | The planner checks Claude's text before showing it. How strict should the test of that check be, and when should you be warned that it is stopping too many plans? Should it also stop payment and messaging-app words such as "M-Pesa" or "WhatsApp"? | NFR-006 and FR-012 need numbers decided by you as risk-owner; an over-strict check would silently stop the service | a) Before launch, test on at least 50 bad and 50 good sample texts per planner language; it must stop every bad text and may wrongly stop at most 1 in 10 good texts; you get an alert when more than 1 in 4 plans in a day are stopped; payment and messaging-app words are stopped too. b) As a, but up to 1 in 5 good texts may be stopped, and no daily alert, only the monthly count. c) Your own numbers. | a: no unsafe text gets through, and a stuck check is noticed within a day | risk-owner | Gate 2 approval |
| PQ-42 | blocking | 2 | F-006 | The warning must appear in English and Swahili, but only the English words are agreed. Who writes the Swahili warning (and notice), and does the lawyer check both languages? | BR-001 cannot be tested without an approved Swahili text | a) A professional translator writes the Swahili; the Kenyan lawyer checks both languages; you approve. b) You write the Swahili; the lawyer checks both languages. c) You write the Swahili; the lawyer checks only the English. | a: the warning is a legal protection, so both languages should be checked; c leaves the Swahili unchecked | risk-owner | Gate 2 approval |
| PQ-43 | blocking | 2 | F-007 | Kenyan rules about where a poultry house may stand (distance from neighbours, boundaries and water sources), manure handling and county building approval were asked in Q-004 but never answered. Should plans deal with them? | Plans include a layout; a layout that breaks siting or approval rules can harm neighbours and the farmer (RISK-011) | a) Leave them out of plans, and add a fixed note on every plan: "Check with your county about building approval and distances from neighbours, boundaries and water sources before building", checked by the Kenyan lawyer with the warning. b) Plans include siting distances from rules written or checked by a qualified person (for example a county public health or environment officer). c) Leave them out with no note. | a: keeps the plan simple while telling the farmer clearly; b needs another specialist; c hides the risk | risk-owner | Gate 2 approval |
| PQ-44 | blocking | 2 | F-008 | About 20 answers were accepted together as "all suggestions", including the warning, sending answers to Claude, the 30 days and the safety scope. Before you approve, may I go through each one with you, one at a time in plain words, so you can confirm or change it? | Approval precondition 1; the requirements treat these answers as firm decisions | a) Yes, one at a time, in groups of up to five. b) Yes, as one list I read and then reply to. c) No, keep them as they are (the lead records this choice; the reviewer's concern stays open). | a: matches the planning rule to reflect each answer back, and is easy on a tablet | sponsor | before Gate 2 approval |
| PQ-45 | blocking | 2 | F-009 | How does the farmer give his land size? | FR-001's test needs the unit; the rules must work in the same unit | a) The area he can build on, in square metres. b) The length and width of the space he can build on, in metres or feet (he picks). c) The size of his whole farm, in acres. | b (analyst view): many farmers know their plot as "length by width", and the house must fit the shape, not only the area; c does not say how much can be built on | product-owner | Gate 2 approval |
| PQ-46 | blocking | 2 | F-009 | What should the planner do when the farmer asks for more layers than his land or budget fits, or picks water "none" or power "none"? | Without an answer the building team would decide planner behaviour | a) Plan for the largest number that fits and say plainly why; water "none": include the water storage the birds need and say a water source must be ready before birds arrive; power "none": plan without anything that needs power, and say so. b) Show no plan and say which answer to change; water "none" or power "none" also get no plan. c) As a for too many layers, but water "none" gets no plan. | a: the farmer still gets a useful plan, and every number still comes from checked rules | product-owner | Gate 2 approval |
| PQ-47 | blocking | 2 | F-010 | When a farmer tells you a plan was wrong, should you count those reports, and what should happen if a report says people or birds were harmed? | OUTCOME-001 needs a harm guardrail that can be counted with nothing about any farmer | a) You keep a monthly count of wrong-plan reports (no farmer details); any report of harm to people or birds pauses new plans until the rule checker has looked at it. b) Count only, no pause. c) Nothing beyond helping the farmer. | a: success cannot be reported while harm is being reported | risk-owner | Gate 2 approval |
| PQ-48 | non-blocking | 2 | F-011 | If a farmer chooses to send you his private link so you can help him, may you open it? | Q-023 says you never see an individual plan; the support fallback needs a clear rule | a) Yes, only when the farmer sends it himself; you keep no copy. b) No, you never open a farmer's link; you help only from what he tells you. | a (analyst view): it is the farmer's choice and anyone with the link can already see it (RISK-005); until answered the drafts follow b | data-owner | Gate 2 approval |
| PQ-49 | non-blocking | 2 | F-012 | Claude's provider bills in a foreign currency. Should the planner stop before a plan could take the month past KES 5,000, and who sets the exchange rate it uses? The month runs on Kenya time. | FR-008 and NFR-005 must agree; recorded spend should match the bill | a) Stop before the cap could be passed; you set the exchange rate and check it against your monthly bill. b) The cap may be passed by at most one plan's cost; you set the rate. c) Stop before the cap; the rate updates itself from a published source (a Gate 3 choice). | a: "capped at KES 5,000" is then always true; the drafts follow a until answered | sponsor | Gate 2 approval |
| Q-034 | blocking (proposed, recorded non-blocking) | 2 | F-008 | For I-002, do these points confirmed for the combined idea in I-001 still hold: the planner is free for farmers; any farmer in Kenya may use it without signing in; it is an add-on, so group-buying pages, SMS texts and rules stay as they are, apart from the front-page "Farm planner" link and the signed-in tab; and existing tests stay unchanged unless the final packet allows a change? | GOAL-001, BR-006, CON-001 and CON-006 rest on I-001's confirmation and the lead's dispatch (SRC-001, SRC-008) | a) yes, all of them; b) yes, except existing tests may change where the packet says; c) it may charge farmers later | a (analyst view): matches everything recorded so far | sponsor | before Gate 2 approval (read-back) |
| Q-035 | blocking (proposed, recorded non-blocking) | 2 | F-008 | The roadmap follows the SMS tips rule (Q-011). The full rule is: general husbandry only, no medicine, vaccine product, dose or diagnosis, and health problems referred to a registered vet or para-professional. Q-011's wording left out "vaccine product" and the referral. Should the roadmap follow the full rule? | FR-003 and FR-005 use the full rule (SRC-013) | a) yes, the full rule; b) only what Q-011 says | a: a narrower reading would let vaccine product names through | product-owner | before Gate 2 approval (read-back) |

## Proposed reclassifications
For the lead to record; the analyst never relabels. Each is an upgrade to
blocking, never a downgrade.

| Question | From | To | Reason | Suggested options for komy |
| --- | --- | --- | --- | --- |
| Q-016 (Kenyan legal reviewer checks warning and data handling) | non-blocking | blocking | F-001: the one question that settles the data-protection review under a sensitive profile with customer-data and compliance triggers; FR-011 and RISK-009 depend on it | a) Yes, the same Kenyan lawyer checks the warning, the notice and the data handling once before launch (recommended). b) The lawyer checks only the warning. c) A separate data-protection adviser checks data handling. |
| Q-015 (planner languages) | non-blocking | blocking | F-006: BR-001, FR-002, FR-003, FR-011 and NFR-006 depend on it; it decides what Claude writes and what the check must read | a) English and Swahili for the whole planner: form, notice, plans and roadmap (recommended; every farmer-facing SMS text is already in both, SRC-010). b) English pages and plans; only the warning and notice in both. c) The farmer picks one language at the start. |
| Q-033 (who checks the budget-to-flock-size table) | non-blocking | blocking | F-004: the table puts a number in every plan, so BR-002's oracle cannot pass without a checker | a) The vet or livestock officer, with the Q-002 rules. b) The fundi or quantity surveyor, with the materials rules (Q-031), and until then the suggested flock size says "approximate; check costs locally" (recommended: it is about what money builds, and mirrors Q-031). c) komy alone, labelled as a rough guide. |
| Q-034 (I-001 carry-overs) | non-blocking | blocking | F-008: due "before Gate 2 approval", so blocking in effect; GOAL-001, BR-006, CON-001, CON-006 depend on it | as in the table above |
| Q-035 (full tips rule) | non-blocking | blocking | F-008: due "before Gate 2 approval"; FR-003, FR-005 depend on it | as in the table above |
| Q-004 (warning and Kenyan rules) | answered | stays answered for the warning; its unanswered rules part is raised as PQ-43 (blocking) | F-007: the recorded answer covers only the warning and the lawyer's check | not applicable |
| Q-017 (go public before launch preconditions) | non-blocking | consider blocking | LP-4 (processor terms) and LP-5 (notice and lawful basis inspected) bear directly on PQ-36 and the AI provider; the lead may judge it blocking for Gate 2 or leave it for Gate 3 | a) No, the planner waits for the platform's launch steps (analyst view). b) Yes, it may go public first, with its own notice. |

## Notes for the lead (outside the drafts)
- **Specialist consultations (F-014):** the owner required three human
  specialists: a qualified Kenyan livestock officer or vet (Q-002), a
  qualified fundi or quantity surveyor (Q-031) and a Kenyan lawyer (Q-004;
  data handling too if Q-016 is answered yes). The MANIFEST table is empty;
  recording them with `pex.sh specialist require` is a lead action.
- **MANIFEST receipts (review observation):** Profile-receipt and
  Framing-receipt quote "Q-025 none, Q-026 there will be videos in english
  and swahili", and Policy-receipt quotes "Q-023 b, Q-024 yes, Q-025 yes".
  These look like I-001 question numbers; in I-002, Q-023 is answered
  (counts only) and Q-024 to Q-026 are open with other meanings. The lead
  may want to make the receipts unambiguous (for example "I-001 Q-025").
- **Brownfield facts not yet in evidence:** the component check that fails
  on personal data outside Kenya (apps/ops/inventory.py), the backups and
  application-logs components, the 3-year append-only event log
  (apps/core/models.py, apps/privacy/retention.py) and LP-1 (Kenyan host
  with point-in-time recovery, docs/evidence/SLICE-001-evidence.md), all at
  base SHA caa931d8, are cited from the analyst's read-only inspection. The
  lead may have the researcher register them as evidence.
