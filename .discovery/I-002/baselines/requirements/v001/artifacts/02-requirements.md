# Requirements

> Author: business analyst. Every graph node is a level-two heading with its
> machine fields on the lines directly below it (no blank line in between).
> `Links` and `Verification` take comma-separated exact ids. Prose mentions do
> not create edges.
>
> Status: **ready for requirements review (pass 001).** No blocking
> question remains. Open non-blocking: Q-014 to Q-018, Q-024 to Q-028,
> Q-030, Q-033, and new Q-034 and Q-035 below (raised after the evidence
> review of SRC-001, SRC-008, SRC-010, SRC-012, SRC-019 and SRC-020). Answers given as "all suggestions" (SRC-017,
> SRC-019, SRC-020, SRC-021) should be read back to komy one at a time at
> the Gate 2 approval. Every `Priority`, every RISK `Treatment`,
> `Likelihood` and `Impact`, and every NFR number marked "analyst proposal"
> is the analyst's proposal; komy decides them at that approval.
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
   he must tick to accept it is open (Q-027).
3. He enters, by fixed choices and numbers only: land size, county (not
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
   (Q-002).
5. Claude writes the preliminary plan and roadmap around those numbers,
   explaining them, without changing them (Q-007, Q-008). The planner checks
   the text before showing it (FR-003).
6. The farmer sees the preliminary plan: layout and sizes only, the warning,
   and a clear note to have the structure designed and checked by a
   qualified fundi or engineer (Q-009). He gets a private link (Q-010).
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
   are deleted (Q-003, Q-010, Q-022).
10. komy pays the AI cost, capped at KES 5,000 a month; when the cap is
    reached, the planner pauses until next month with a polite message
    (Q-012).

## Exceptions and manual fallbacks
- **Inputs too small or out of range** (the land or budget band cannot fit the
  smallest house the checked rules allow, or a bird type other than layers is asked about):
  the planner says so plainly and shows no plan; it never guesses (FR-009).
  The smallest values come from the checked rules (Q-002); broilers and
  kienyeji may be added later (Q-006). Fallback: the
  farmer asks komy, as today.
- **AI unavailable or its text fails the check:** the farmer sees "The
  planner is busy, please try again later"; nothing that failed the check
  is shown (Q-020, SRC-020).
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
  SRC-021), so komy helps from what the farmer tells him.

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
Acceptance-oracle: On every plan screen and every saved or printed form of a made-up plan, the approved warning text appears word for word in English and in Swahili, and the lawyer's check is recorded before launch.
Assumptions: none
Dependencies: none
Open-questions: Q-027

## BR-002 - Checked rules set every number; the AI only explains
Owning-gate: 2
Links: OUTCOME-001
Statement: A qualified Kenyan livestock officer or vet writes or checks the fixed rules once (bird densities, house sizes, feed and water), a qualified fundi or quantity surveyor checks the materials-quantity rules once, and komy approves them; until the materials rules are checked, the materials list says "approximate; confirm with your fundi". Every number in a plan (birds per square metre, house size, number of birds, feed and water amounts, and any quantity) comes from fixed, checked rules; the AI only explains those numbers and writes the plan and roadmap around them.
Source: SRC-017 (Q-008), SRC-019 (Q-002), SRC-021 (Q-031, Q-032)
Rationale: Wrong numbers can harm birds and waste the farmer's money; fixed rules can be checked, AI text cannot be relied on to.
Owner: product-owner
Priority: must
Consequence-of-omission: The AI could invent densities or sizes that overcrowd birds or overspend the farmer's money.
Example: Given the checked rules give 300 birds for a made-up 60 square metre area, when the AI writes the plan, then the plan says 300 birds, never another number.
Acceptance-oracle: For each made-up fixture, every number in the shown plan equals a number computed by the checked rules for those inputs, and the rule set carries the livestock officer's or vet's check, the fundi's or quantity surveyor's check of materials rules (or the materials list shows "approximate; confirm with your fundi"), and komy's approval.
Assumptions: none
Dependencies: none
Open-questions: none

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
Statement: The planner never asks for a name or phone number; only the county, never the exact location, is used; a farmer's inputs and plans are kept only so he can return by a private link, and are deleted 30 days after his last visit to the plan; the form has no free-text box, only fixed choices and numbers; komy sees only counts and totals, never an individual plan.
Source: SRC-017 (Q-003, Q-007, Q-010), SRC-020 (Q-021, Q-022), SRC-021 (Q-023)
Rationale: komy chose to keep as little about farmers as possible while allowing the two-step flow.
Owner: data-owner
Priority: must
Consequence-of-omission: Farmer details would be kept or sent to the AI beyond what the data-owner allowed.
Example: Given a plan last visited on 1 March, when 30 days have passed with no visit, then its inputs and plans no longer exist and its link shows "expired".
Acceptance-oracle: The planner's form has no free-text, name, phone or exact-location field; no stored plan's last visit is older than the 30-day limit.
Assumptions: none
Dependencies: none
Open-questions: none

## BR-006 - Free for farmers, AI cost capped at KES 5,000 a month
Owning-gate: 2
Links: OUTCOME-001
Statement: The planner is free for farmers; komy pays the AI cost up to KES 5,000 a month; when the cap is reached the planner pauses until next month and shows a polite message.
Source: SRC-001 ("free" carried over from I-001, Q-034), SRC-017 (Q-012)
Rationale: A free public AI page must not run up costs komy cannot carry.
Owner: sponsor
Priority: must
Consequence-of-omission: Uncapped cost from heavy use or misuse.
Example: Given KES 5,000 of AI cost recorded in a month, when a farmer starts a new plan, then he sees the pause message and no AI request is made.
Acceptance-oracle: In a test copy with a lowered made-up cap, no AI request is made once recorded cost reaches the cap, and the pause message shows.
Assumptions: none
Dependencies: none
Open-questions: Q-024, Q-034

## FR-001 - Planner form collects only allowed inputs
Owning-gate: 2
Links: BR-005, BR-004
Verification: VER-001
Statement: A public page, reachable without sign-in, reached from a "Farm planner" link on the public front page and, for signed-in roles, a tab, collects exactly: land size, county from the list of Kenya's 47 counties, budget band (under KES 200,000; KES 200,000 to 500,000; over KES 500,000), target number of layers, water source (piped, borehole, rain tank, none) and power (mains, solar, none) (layers only at first, Q-006), using only fixed choices and numbers, with no free-text, name, phone or exact-location field.
Source: SRC-001, SRC-017 (Q-007, Q-010), SRC-019 (Q-006, Q-019), SRC-020 (Q-021, Q-029), SRC-021 (Q-032)
Rationale: The flow starts from what the farmer has, without identifying him.
Owner: product-owner
Priority: must
Consequence-of-omission: No plan can be prepared, or identifying details are collected.
Example: Given a visitor not signed in, when he opens the planner, then he sees exactly those six fields, the planner says it covers layers, and there is none for name or phone.
Acceptance-oracle: A client with no session gets the form; its fields are exactly the approved list.
Assumptions: none
Dependencies: none
Open-questions: none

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
Dependencies: FR-001
Open-questions: Q-015

## FR-003 - AI text is checked before it is shown
Owning-gate: 2
Links: BR-002, BR-003
Verification: VER-003
Statement: Before showing AI-written text, the planner checks that every number in it matches a checked-rule number for those inputs, that it contains no structural specification, and that it names no medicine, vaccine product, dose or diagnosis (the SMS tips rule in full, Q-011, SRC-013); text that fails is not shown, and the farmer sees "The planner is busy, please try again later". The same message shows when the AI service does not answer.
Source: SRC-013, SRC-017 (Q-008, Q-009), SRC-019 (Q-011), SRC-020 (Q-020)
Rationale: The AI may write numbers or details it was told not to.
Owner: risk-owner
Priority: must
Consequence-of-omission: An AI-invented density or structural detail reaches the farmer.
Example: Given a stand-in AI that returns "keep 500 birds" when the rules give 300, when the plan is prepared, then that text is not shown.
Acceptance-oracle: With a stand-in AI returning a wrong number, a structural specification, a medicine name, a vaccine product name, a dose or a diagnosis, the farmer never sees that text; a line saying "plan your vaccinations with a vet" may be shown; with a failing or silent stand-in AI the farmer sees only the busy message.
Assumptions: none
Dependencies: FR-002
Open-questions: Q-035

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
Open-questions: Q-035

## FR-006 - Deletion after 30 days
Owning-gate: 2
Links: BR-005
Verification: VER-006
Statement: Each farmer's inputs, plans and AI text are deleted 30 days after the farmer's last visit to his plan, in every store the planner uses.
Source: SRC-017 (Q-003, Q-010), SRC-020 (Q-022)
Rationale: komy allowed keeping only for the return visit.
Owner: data-owner
Priority: must
Consequence-of-omission: Farmer inputs are kept longer than allowed.
Example: Given a made-up plan last visited 31 days ago, when the store is searched, then nothing of it is found.
Acceptance-oracle: After the deletion run on a test copy, no plan whose last visit is more than 30 days ago is found.
Assumptions: none
Dependencies: none
Open-questions: none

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
Statement: The planner records the AI cost of each plan in KES; once the month's recorded cost reaches KES 5,000, it makes no new AI request, shows a polite pause message, and resumes on the first day of the next month.
Source: SRC-017 (Q-012)
Rationale: komy's cost limit.
Owner: sponsor
Priority: must
Consequence-of-omission: Costs exceed what komy agreed to pay.
Example: Given recorded cost of KES 5,000 on 20 June, when a farmer starts a plan, then he sees the pause message; on 1 July planning resumes.
Acceptance-oracle: On a test copy with a lowered made-up cap, requests stop at the cap and resume after the month changes.
Assumptions: none
Dependencies: none
Open-questions: Q-024

## FR-009 - Plain message when inputs do not fit
Owning-gate: 2
Links: BR-002
Verification: VER-009
Statement: When the land size or budget band cannot fit the smallest house the checked rules allow, or the farmer asks for birds other than layers, the planner says so plainly and shows no plan.
Source: SRC-017 (Q-008)
Rationale: The AI must not guess when the rules give no answer.
Owner: product-owner
Priority: must
Consequence-of-omission: The farmer gets an invented plan.
Example: Given made-up inputs below the rule minimum, when submitted, then the farmer sees the plain message and no plan.
Acceptance-oracle: For each below-minimum fixture, no plan and no AI request occur.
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
Acceptance-oracle: After made-up plans are created and deleted, the monthly count still equals the number of final designs produced, and holds no inputs or links.
Assumptions: none
Dependencies: FR-005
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
Source: SRC-017 (Q-010)
Owner: data-owner
Priority: must
Scenario: A daily check (source) looks for plans past their limit (stimulus) on a test copy (environment), in every planner store (artifact); none is found (response).
Measure: 0 plans whose last visit is more than 31 days ago (30 days plus at most 1 day for the daily run; analyst proposal)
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
Measure: recorded AI cost for any month at most KES 5,000
Verification-method: automated test with made-up costs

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
Statement: No SMS-provider, payment, credit-bureau or messaging-app integration, and the existing no-fee and money-path build checks keep passing. These checks scan every application Python file (other than migrations and the check file) and every HTML page template, so they cover the planner's own code and page texts.
Source: SRC-008, SRC-010
Owner: architect
Rationale: Dispatch constraint and existing platform rule.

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
Treatment: proposed reduce: rules written or checked once by a qualified Kenyan livestock officer or vet and approved by komy (Q-002); a later rule change would need the same check (Q-030); acceptance is the risk-owner's decision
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
Statement: Under Kenyan law the warning may not protect komy from claims, or plans may break building, environment or livestock rules.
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
Method: automated test with a moved clock searching every planner store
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
Method: inspection: the Kenyan lawyer's check of the warning wording, recorded before launch (Q-004), and the shown text compared word for word with the approved English and Swahili wording
Environment: not applicable: document review
Evidence-owner: risk-owner

## VER-018 - Monthly count survives deletion
Owning-gate: 2
Method: automated test with a moved clock: create, confirm and delete made-up plans, then read the monthly count
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## Proposed questions
Ranked by decision impact; the lead assigns Q- ids. Recorded open
questions (Q-014 to Q-018, Q-024 to Q-028, Q-030 and Q-033, all
non-blocking) are not repeated. PQ-33 is recorded as Q-033.

| PQ | Class | Gate | Question | Why it matters | Example answers | Answer owner | Due |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Q-034 | non-blocking | 2 | For I-002, do these points confirmed for the combined idea in I-001 still hold: the planner is free for farmers; any farmer in Kenya may use it without signing in; it is an add-on, so group-buying pages, SMS texts and rules stay as they are, apart from the front-page "Farm planner" link and the signed-in tab; and existing tests stay unchanged unless the final packet allows a change? | GOAL-001, BR-006, CON-001 and CON-006 rest on I-001's confirmation (I-001 transition log, I-001 Q-052) and the lead's dispatch, not on an I-002 answer (SRC-001, SRC-008) | a) yes, all of them; b) yes, except existing tests may change where the packet says; c) it may charge farmers later | sponsor | before Gate 2 approval (read-back) |
| Q-035 | non-blocking | 2 | The roadmap follows the SMS tips rule (Q-011). The full rule is: general husbandry only, no medicine, vaccine product, dose or diagnosis, and health problems referred to a registered vet or para-professional. Q-011's wording left out "vaccine product" and the referral. Should the roadmap follow the full rule? | FR-003 and FR-005 use the full rule (SRC-013); a narrower reading would let vaccine product names through | a) yes, the full rule; b) only what Q-011 says | product-owner | before Gate 2 approval (read-back) |
