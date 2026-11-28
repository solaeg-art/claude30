# Requirements

> Author: business analyst. Every graph node is a level-two heading with its
> machine fields on the lines directly below it (no blank line in between).
> `Links` and `Verification` take comma-separated exact ids. Prose mentions do
> not create edges.
>
> Status: **Gate 2 first draft, not ready for review.** Blocking questions
> still open: Q-002, Q-004, Q-005, Q-006, Q-011, Q-013, plus the new
> blocking proposals PQ-19, PQ-21, PQ-23, PQ-24 and PQ-26 below. Answers to
> Q-003, Q-007, Q-008, Q-009, Q-010 and Q-012 were given as "a, yes I-002
> too" (accepting all suggestions, SRC-017); the lead should read each back
> to komy at the Gate 2 approval. Every `Priority`, every RISK `Treatment`,
> `Likelihood` and `Impact`, and every NFR number marked "analyst proposal"
> is the analyst's proposal; komy decides them at that approval.
>
> Names used: **the planner** is the free public AI farm planner page.
> **Checked rules** are the fixed plan rules whose source is Q-002. **Test
> copy** means local, staging, test and hosted-staging copies, which hold
> made-up data only. Where the planner lives (inside the main platform, as
> I-001 was decided, or apart) is open (PQ-19); nothing below assumes either.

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
1. The farmer opens the planner page without signing in (SRC-001, Q-010).
2. He sees the warning that the platform is not responsible for failures in
   the implementation (Q-001; wording Q-004; whether he must accept it,
   PQ-27).
3. He enters what he has: the area he can build on, his money, his county
   (not his exact location), the birds he wants (Q-006) and other inputs
   (Q-005). He is never asked for his name or phone number (Q-007, Q-010).
4. The checked rules work out the numbers (house size, number of birds that
   fit the area and money, feed and water amounts) (Q-008, Q-002).
5. Claude writes the preliminary plan and roadmap around those numbers,
   explaining them, without changing them (Q-007, Q-008). The planner checks
   the text before showing it (FR-003).
6. The farmer sees the preliminary plan: layout and sizes only, the warning,
   and a clear note to have the structure designed and checked by a
   qualified fundi or engineer (Q-009). He gets a private link (Q-010).
7. Within 30 days he opens the private link, reviews the plan and confirms
   it (Q-001, Q-010).
8. The planner prepares the fuller final design and full roadmap (contents
   Q-005; health content Q-011), again with the warning and structure note.
9. After 30 days the farmer's inputs and plans are deleted (Q-003, Q-010;
   start of the 30 days, PQ-24).
10. komy pays the AI cost, capped at KES 5,000 a month; when the cap is
    reached, the planner pauses until next month with a polite message
    (Q-012).

## Exceptions and manual fallbacks
- **Inputs too small or out of range** (area or money cannot fit the
  smallest house the checked rules allow, or a bird type is not covered):
  the planner says so plainly and shows no plan; it never guesses (FR-010).
  The smallest values come from the checked rules (Q-002). Fallback: the
  farmer asks komy, as today.
- **AI unavailable or its text fails the check:** what the farmer sees is
  open (PQ-21): a plan with numbers only, or a "try again later" message.
- **Monthly cap reached:** the planner pauses with a polite message until
  next month (Q-012). Whether farmers who already hold a preliminary plan
  may still confirm and get the final design is open (PQ-20).
- **Private link lost:** with no name or phone kept, the plan cannot be
  recovered; the farmer starts again (PQ-25 confirms whether that is
  acceptable).
- **Link opened after deletion:** the page says the plan has expired and
  invites the farmer to start again; nothing of the old plan remains
  (FR-004).
- **Link forwarded to someone else:** anyone holding the link sees the plan
  (RISK-005).
- **Farmer types his name or phone into a free-text box:** whether a free-
  text box exists, and what stops such details reaching the AI, is open
  (PQ-23).
- **A plan is wrong and the farmer complains:** komy is the support contact
  (SRC-003); whether komy may see a farmer's plan to help is open (PQ-26).

## BR-001 - Every plan carries the non-responsibility warning
Owning-gate: 2
Links: OUTCOME-001
Statement: Every preliminary plan and final design, on screen and in any form the farmer can keep, carries the warning that the platform is not responsible for any failures in the implementation.
Source: SRC-002 (Q-001)
Rationale: komy wants it clear that plans are guidance, not a guaranteed or certified construction design.
Owner: risk-owner
Priority: must
Consequence-of-omission: A farmer may treat a plan as guaranteed and hold komy responsible for losses.
Example: Given a farmer's preliminary plan, when it is shown or saved, then the warning is visible on it.
Acceptance-oracle: On every plan screen and every saved or printed form of a made-up plan, the warning text appears.
Assumptions: none
Dependencies: none
Open-questions: Q-004, Q-016, PQ-27

## BR-002 - Checked rules set every number; the AI only explains
Owning-gate: 2
Links: OUTCOME-001
Statement: Every number in a plan (birds per square metre, house size, number of birds, feed and water amounts, and any quantity) comes from fixed, checked rules; the AI only explains those numbers and writes the plan and roadmap around them.
Source: SRC-017 (Q-008)
Rationale: Wrong numbers can harm birds and waste the farmer's money; fixed rules can be checked, AI text cannot be relied on to.
Owner: product-owner
Priority: must
Consequence-of-omission: The AI could invent densities or sizes that overcrowd birds or overspend the farmer's money.
Example: Given the checked rules give 300 birds for a made-up 60 square metre area, when the AI writes the plan, then the plan says 300 birds, never another number.
Acceptance-oracle: For each made-up fixture, every number in the shown plan equals a number computed by the checked rules for those inputs.
Assumptions: none
Dependencies: none
Open-questions: Q-002, Q-006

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
Open-questions: Q-005

## BR-005 - Nothing identifying, county only, kept 30 days behind a private link
Owning-gate: 2
Links: OUTCOME-001
Statement: The planner never asks for a name or phone number; only the county, never the exact location, is used; a farmer's inputs and plans are kept only so he can return by a private link, and are deleted after 30 days.
Source: SRC-017 (Q-003, Q-007, Q-010)
Rationale: komy chose to keep as little about farmers as possible while allowing the two-step flow.
Owner: data-owner
Priority: must
Consequence-of-omission: Farmer details would be kept or sent to the AI beyond what the data-owner allowed.
Example: Given a plan created on 1 March, when 30 days have passed, then its inputs and plans no longer exist and its link shows "expired".
Acceptance-oracle: The planner's form has no name, phone or exact-location field; no stored plan is older than the 30-day limit.
Assumptions: none
Dependencies: none
Open-questions: PQ-23, PQ-24, PQ-26

## BR-006 - Free for farmers, AI cost capped at KES 5,000 a month
Owning-gate: 2
Links: OUTCOME-001
Statement: The planner is free for farmers; komy pays the AI cost up to KES 5,000 a month; when the cap is reached the planner pauses until next month and shows a polite message.
Source: SRC-001, SRC-017 (Q-012)
Rationale: A free public AI page must not run up costs komy cannot carry.
Owner: sponsor
Priority: must
Consequence-of-omission: Uncapped cost from heavy use or misuse.
Example: Given KES 5,000 of AI cost recorded in a month, when a farmer starts a new plan, then he sees the pause message and no AI request is made.
Acceptance-oracle: In a test copy with a lowered made-up cap, no AI request is made once recorded cost reaches the cap, and the pause message shows.
Assumptions: none
Dependencies: none
Open-questions: PQ-20

## FR-001 - Planner form collects only allowed inputs
Owning-gate: 2
Links: BR-005, BR-004
Verification: VER-001
Statement: A public page, reachable without sign-in, collects the area the farmer can build on, his money in KES, his county from the list of Kenya's 47 counties, the bird type, and the other inputs fixed by Q-005, and has no name, phone or exact-location field.
Source: SRC-001, SRC-017 (Q-007, Q-010)
Rationale: The flow starts from what the farmer has, without identifying him.
Owner: product-owner
Priority: must
Consequence-of-omission: No plan can be prepared, or identifying details are collected.
Example: Given a visitor not signed in, when he opens the planner, then he sees fields for area, money, county and bird type, and none for name or phone.
Acceptance-oracle: A client with no session gets the form; its fields are exactly the approved list.
Assumptions: none
Dependencies: none
Open-questions: Q-005, Q-006, PQ-19, PQ-23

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
Example: Given made-up inputs of 60 square metres, KES 200,000, Nakuru county and layers, when the farmer submits, then he sees a preliminary plan whose numbers match the checked rules, with the warning and the structure note.
Acceptance-oracle: For each made-up fixture, the shown plan's numbers equal the rule outputs and the warning and structure note are present.
Assumptions: none
Dependencies: FR-001
Open-questions: Q-002, Q-006, Q-015

## FR-003 - AI text is checked before it is shown
Owning-gate: 2
Links: BR-002, BR-003
Verification: VER-003
Statement: Before showing AI-written text, the planner checks that every number in it matches a checked-rule number for those inputs and that it contains no structural specification; text that fails is not shown.
Source: SRC-017 (Q-008, Q-009)
Rationale: The AI may write numbers or details it was told not to.
Owner: risk-owner
Priority: must
Consequence-of-omission: An AI-invented density or structural detail reaches the farmer.
Example: Given a stand-in AI that returns "keep 500 birds" when the rules give 300, when the plan is prepared, then that text is not shown.
Acceptance-oracle: With a stand-in AI returning a wrong number or a structural specification, the farmer never sees that text.
Assumptions: none
Dependencies: FR-002
Open-questions: PQ-21, Q-011

## FR-004 - Private link to return
Owning-gate: 2
Links: BR-004, BR-005
Verification: VER-004
Statement: With each preliminary plan the farmer gets a private link; opening it within 30 days shows his plan and the confirm choice; after deletion it shows that the plan has expired and nothing of it.
Source: SRC-017 (Q-010)
Rationale: The two-step flow needs a way back without a name or phone.
Owner: product-owner
Priority: must
Consequence-of-omission: The farmer cannot confirm, so no final design is possible.
Example: Given a made-up plan created 10 days ago, when its link is opened, then the plan and confirm choice show; given one deleted, then "expired" shows.
Acceptance-oracle: A fresh link shows the plan; a link after deletion shows only the expired message.
Assumptions: none
Dependencies: FR-002
Open-questions: PQ-24, PQ-25

## FR-005 - Final design and full roadmap after confirmation
Owning-gate: 2
Links: BR-004, BR-001, BR-002, BR-003
Verification: VER-005
Statement: When the farmer confirms his preliminary plan, the planner prepares the fuller final design and full roadmap with the contents fixed by Q-005, numbers from the checked rules, the warning and the structure note.
Source: SRC-002 (Q-001)
Rationale: The fuller design is what the farmer starts from.
Owner: product-owner
Priority: must
Consequence-of-omission: The farmer gets only a rough plan.
Example: Given a confirmed made-up plan, when the farmer opens his link, then the final design and roadmap show, with the warning and structure note.
Acceptance-oracle: For a confirmed fixture, the final design contains each content item approved under Q-005, and the warning and structure note.
Assumptions: none
Dependencies: FR-004
Open-questions: Q-005, Q-011

## FR-006 - Deletion after 30 days
Owning-gate: 2
Links: BR-005
Verification: VER-006
Statement: Each farmer's inputs, plans and AI text are deleted 30 days after the start date fixed by PQ-24, in every store the planner uses.
Source: SRC-017 (Q-003, Q-010)
Rationale: komy allowed keeping only for the return visit.
Owner: data-owner
Priority: must
Consequence-of-omission: Farmer inputs are kept longer than allowed.
Example: Given a made-up plan whose 30 days ended yesterday, when the store is searched, then nothing of it is found.
Acceptance-oracle: After the deletion run on a test copy, no plan past its 30 days is found.
Assumptions: none
Dependencies: none
Open-questions: PQ-24

## FR-007 - Only allowed fields go to the AI
Owning-gate: 2
Links: BR-005, BR-002
Verification: VER-007
Statement: What is sent to Claude contains only the allowed inputs (area, money, county, bird type, the other approved inputs) and the checked-rule numbers, never a name, phone number or exact location.
Source: SRC-017 (Q-007)
Rationale: The data-owner allowed sending farmer details to Claude only on these terms.
Owner: data-owner
Priority: must
Consequence-of-omission: Identifying details go to an outside service.
Example: Given a made-up request, when the planner calls the AI stand-in, then the recorded request holds only the allowed fields.
Acceptance-oracle: Every request recorded by the AI stand-in over the fixture set holds only allowed fields.
Assumptions: none
Dependencies: none
Open-questions: PQ-23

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
Open-questions: PQ-20

## FR-009 - Plain message when inputs do not fit
Owning-gate: 2
Links: BR-002
Verification: VER-009
Statement: When the area or money cannot fit the smallest house the checked rules allow, or the bird type is not covered, the planner says so plainly and shows no plan.
Source: SRC-017 (Q-008)
Rationale: The AI must not guess when the rules give no answer.
Owner: product-owner
Priority: must
Consequence-of-omission: The farmer gets an invented plan.
Example: Given made-up inputs below the rule minimum, when submitted, then the farmer sees the plain message and no plan.
Acceptance-oracle: For each below-minimum fixture, no plan and no AI request occur.
Assumptions: none
Dependencies: none
Open-questions: Q-002, Q-006

## NFR-001 - Planner pages are light for phone data
Owning-gate: 2
Links: FR-001, FR-002
Verification: VER-010
Quality: performance (page weight)
Source: SRC-009
Owner: product-owner
Priority: should
Scenario: A farmer on a phone (source) opens the planner form or a plan (stimulus) on a test copy (environment), on the planner pages (artifact); the page loads (response).
Measure: first load at most 100 KB per page, the platform's existing budget (drawings, if Q-005 adds them, measured separately)
Verification-method: page-weight measurement

## NFR-002 - A plan appears without a long wait
Owning-gate: 2
Links: FR-002, FR-005
Verification: VER-011
Quality: performance (response time)
Source: analyst proposal; komy decides (PQ-22)
Owner: product-owner
Priority: should
Scenario: A farmer (source) submits valid inputs or confirms a plan (stimulus) on a test copy with the AI stand-in timed like the real service (environment), on the planner (artifact); the plan is shown (response).
Measure: 95 percent of plans shown within 60 seconds (analyst proposal pending PQ-22)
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
Measure: 0 plans older than 31 days (30 days plus at most 1 day for the daily run; analyst proposal)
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
Statement: No group-buying page, SMS text or rule changes, and every test and build check that passes at base SHA caa931d8 still passes unchanged, unless a later packet explicitly allows a change; any exception for placement inside the platform depends on PQ-19.
Source: SRC-001, SRC-008
Owner: sponsor
Rationale: The planner is an add-on.

## CON-002 - No banned integrations
Owning-gate: 2
Links: OUTCOME-001
Verification: VER-013
Statement: No SMS-provider, payment, credit-bureau or messaging-app integration, and the existing no-fee and money-path build checks keep passing.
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
Source: SRC-001, SRC-010
Owner: sponsor
Rationale: Free service; existing no-fee rule.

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
Treatment: proposed reduce: rules supplied and checked by a qualified person (Q-002); likelihood is a placeholder until Q-002 is answered; acceptance is the risk-owner's decision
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
Treatment: proposed reduce: legal review of the wording and rules (Q-004, Q-016); likelihood is a placeholder until those are answered; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-005 - A private link reaches someone else
Owning-gate: 2
Links: BR-005
Verification: VER-012
Statement: A forwarded or overheard link lets another person see a farmer's area, money and county.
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
Treatment: proposed reduce: a per-day or per-visitor limit, if komy wants one (PQ-28); acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-007 - The roadmap gives medicine or vaccine advice
Owning-gate: 2
Links: FR-005
Verification: VER-003
Statement: A start-up roadmap names a medicine, vaccine product, dose or diagnosis, which could harm birds if wrong.
Likelihood: medium
Impact: high
Treatment: unknown until Q-011 is answered; acceptance is the risk-owner's decision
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
Method: automated test with an AI stand-in returning wrong numbers, structural details and medicine words
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-004 - Link shows plan, then expired
Owning-gate: 2
Method: automated test with a moved clock
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-005 - Final design only after confirmation and with approved contents
Owning-gate: 2
Method: automated test plus product-owner inspection against the Q-005 list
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
Method: inspection: the rule set is signed off by the person named under Q-002
Environment: not applicable: review of the rule set
Evidence-owner: product-owner

## VER-017 - Warning and rules reviewed
Owning-gate: 2
Method: inspection: legal review record, if Q-016 asks for one; otherwise risk-owner acceptance record
Environment: not applicable: document review
Evidence-owner: risk-owner

## Proposed questions
Ranked by decision impact; the lead assigns Q- ids. Recorded open
questions (Q-002, Q-004, Q-005, Q-006, Q-011, Q-013 blocking; Q-014 to
Q-018 non-blocking) are not repeated.

| PQ | Class | Gate | Question | Why it matters | Example answers | Answer owner | Due |
| --- | --- | --- | --- | --- | --- | --- | --- |
| PQ-19 | blocking | 2 | Does the planner live inside the main platform, like the blog and academy (a new tab), or apart from it as its own site? | Decides which changes to the platform are allowed (CON-001), where it runs, who runs it, and when it can go public (Q-017) | a) inside, as another tab; b) a separate site linked from the platform; c) not sure, explain the difference | sponsor | before Gate 2 approval |
| PQ-21 | blocking | 2 | When the AI is down or its text fails the check, what does the farmer see? | Sets FR-003's fallback | a) the numbers only, without the AI explanation; b) "please try again later"; c) other | product-owner | before Gate 2 approval |
| PQ-23 | blocking | 2 | May the form have a free-text box for "other inputs"? If yes, should it be checked for names and phone numbers before anything goes to the AI? | Free text could carry a name or phone to the AI, against Q-007 | a) no free text, choices only; b) free text, phone-like and name-like text removed; c) free text with a warning not to type personal details | data-owner | before Gate 2 approval |
| PQ-24 | blocking | 2 | When do the 30 days start: when the preliminary plan is made, or again when the farmer confirms? | Sets FR-006; a farmer who confirms on day 29 may lose his final design next day | a) from the preliminary plan; b) restart on confirmation; c) restart on each visit | data-owner | before Gate 2 approval |
| PQ-26 | blocking | 2 | May komy see farmers' plans (to help a farmer who complains, or to improve the rules), and may komy see counts such as plans made a month? | Sets who can access kept plans and what Q-013 can measure | a) counts only, no plans; b) plans too, for support only; c) nothing | data-owner | before Gate 2 approval |
| PQ-20 | non-blocking | 2 | When the monthly cap is reached, may farmers who already have a preliminary plan still confirm it and get the final design? | Farmers mid-way could be stuck until next month | a) yes, only new plans pause; b) no, everything pauses | sponsor | before Gate 2 approval |
| PQ-22 | non-blocking | 2 | How long may a farmer wait for a plan to appear? | Sets NFR-002 (analyst proposed 60 seconds) | a) 30 seconds; b) 1 minute; c) 2 minutes | product-owner | before Gate 2 approval |
| PQ-25 | non-blocking | 2 | If a farmer loses his private link, is it acceptable that he must start again, since no name or phone is kept? | Confirms the lost-link fallback | a) yes; b) no, offer a way back (which would need some contact detail) | product-owner | before Gate 2 approval |
| PQ-27 | non-blocking | 2 | Must the farmer tick "I understand" to the warning before seeing a plan, or is showing it enough? | Shapes BR-001; may matter legally (Q-004) | a) tick before the first plan; b) shown on every plan, no tick | risk-owner | before Gate 2 approval |
| PQ-28 | non-blocking | 2 | Should there be a limit of plans per day or per visitor so misuse cannot use up the monthly cap? | Treats RISK-006 | a) yes, a small daily limit; b) no limit | sponsor | before Gate 2 approval |
