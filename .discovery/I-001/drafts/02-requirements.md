# Requirements

> Author: business analyst. Every graph node is a level-two heading with its
> machine fields on the lines directly below it (no blank line in between).
> `Links` and `Verification` take comma-separated exact ids. Prose mentions do
> not create edges.
>
> Status: **draft, not ready.** Blocking questions Q-007 and Q-008, and the
> proposed blocking questions PQ-12, PQ-13 and PQ-14, are open; the nodes each
> one blocks are listed under "Open items" below. Every `Priority` value is
> the analyst's proposal for the product-owner (komy) to confirm or change at
> the Gate 2 approval; none is decided.

## Open items
| Question | Class | Blocks | What stays unknown until answered |
| --- | --- | --- | --- |
| Q-007 success measure | blocking | OUTCOME-001 (Metric, Target), RISK-005, VER-011 | What is measured, the target and the date |
| Q-008 authorship, approval, tip content rule, reuse of SMS tips | blocking | BR-003, BR-004, BR-005, FR-004, FR-005, FR-008, NFR-002, RISK-002, RISK-004, VER-003, VER-004, VER-008 | Who writes, who approves, which content rule applies, whether SMS tips appear on the web |
| PQ-12 (proposed) housing guidance with dimensions | blocking | BR-004, CON-003, RISK-001 | Whether articles may give dimensions, densities or specifications; possible profile impact |
| PQ-13 (proposed) what counts as reader details | blocking | BR-002, FR-003, CON-004, RISK-005, VER-002 | Whether technical traces (server-log addresses, anonymous visit counts) are allowed |
| PQ-14 (proposed) commercial mentions | blocking | BR-006, RISK-003, VER-012 | Whether articles may name products, brands, prices, suppliers or other sites |
| Q-010 languages | non-blocking | FR-007, VER-010 | English, Swahili or both |
| Q-011 link to group buying | non-blocking | BR-006, FR-001 | Whether pages point to group buying or registered farmers |
| Q-012 going live before launch preconditions | non-blocking | BR-001, CON-001 | When real readers can see the pages |
| PQ-15 (proposed) weekly topics, today's answers, blog vs academy | non-blocking | FR-002, OUTCOME-001 | What the first content covers; how the academy differs from the blog |
| PQ-16 (proposed) correcting wrong content | non-blocking | FR-006, RISK-006 | Who notices, how fast it is corrected or withdrawn |

## Current process
1. A farmer with a question about poultry keeping asks komy; komy reports
   this happens every week (SRC-015). How farmers reach komy (call, SMS, in
   person, through a helper) and how komy answers is `unknown` (PQ-15).
2. The platform has no public article or learning pages: the only public
   pages are the front page, sign-in, terms and health (SRC-007).
3. The existing SMS tips academy lets komy alone write an English and a
   Swahili tip, check it against the tip content rule, approve it and order
   it for a weekly SMS send to registered farmers; editing an approved tip
   clears its approval (SRC-006). This pillar is switched off in Release 1
   (SRC-013), so no tips reach farmers today.
4. Nothing about readers is collected today because there are no readers;
   group-buying farmer records are entered by helpers and are unaffected
   (SRC-004).

## Target process
1. An author writes a blog article or a web academy item. Who may author is
   `unknown` (Q-008).
2. The item is checked against the content rule that applies (the tip
   content rule, another rule, or none: `unknown`, Q-008) and against the
   housing and commercial-mention limits (`unknown`, PQ-12, PQ-14).
3. The approver approves it; only then does it become public. Who approves
   is `unknown` (Q-008). Whether approved SMS tips also appear on the web
   academy is `unknown` (Q-008).
4. Any reader in Kenya opens the blog or academy pages on the web, free,
   without signing in, and reads. The reader enters nothing and nothing about
   the reader is kept (SRC-014); what counts as "nothing kept" is open
   (PQ-13). Pages appear in the language or languages set by Q-010.
5. If an item turns out to be wrong, it is taken off the public pages or
   corrected (PQ-16).
6. Success is measured as Q-007 decides. The group-buying platform carries on
   exactly as before (SRC-001, SRC-012).

## Exceptions and manual fallbacks
| Situation | What happens | Manual fallback |
| --- | --- | --- |
| Reader has no smartphone or no data bundle | Cannot read web pages | As today: ask komy (PQ-15); the SMS group buying is unchanged; SMS tips stay off in Release 1 (SRC-013) |
| Reader wants to ask a question or comment | No form exists: no details are entered (SRC-014) | As today: ask komy by the existing route (PQ-15) |
| Article touches a sick bird, medicine or dose | Depends on the content rule (Q-008) | If the tip rule applies: article refers the reader to a registered vet or para-professional (SRC-006) |
| An error is found in a published item | Item is withdrawn or corrected (FR-006) | Until withdrawn, the wrong item stays visible; who notices and how fast is open (PQ-16) |
| Approver (komy) is unavailable | Nothing new is published; published items stay as they are | None needed; no deadline (SRC-016) |
| Content wording trips an existing build check (for example "WhatsApp" or a fee word) | The build fails or the wording must change (SRC-009) | Reword the item; any change to the checks themselves is outside this initiative (CON-001) |
| A page fails to load | Reader sees an error | Reader tries later or asks komy; no other fallback identified |
| Production is not yet live | Real readers cannot reach the pages | Depends on Q-012; test copies show made-up content only (SRC-008, SRC-012) |

## BR-001 - Anyone in Kenya can read the blog and web academy free, without signing in
Owning-gate: 2
Links: OUTCOME-001
Statement: Every published blog article and web academy item can be read by anyone, free of charge, without signing in or registering.
Source: SRC-001, SRC-014
Rationale: The sponsor scoped I-001 to free public pages for any farmer in Kenya.
Owner: product-owner
Priority: must
Consequence-of-omission: Readers who are not registered group-buying farmers could not read the content, defeating the purpose.
Example: A person in Kisumu who has never used the platform opens the blog and reads an article without any sign-in step.
Acceptance-oracle: A visitor with no account and no session can open every published item and sees no sign-in prompt and no charge.
Assumptions: none
Dependencies: CON-001
Open-questions: Q-012

## BR-002 - No reader details are entered or kept
Owning-gate: 2
Links: OUTCOME-001
Statement: No reader enters any personal details on the blog or web academy, and the platform keeps no details about readers.
Source: SRC-014
Rationale: The sponsor removed the customer-data trigger by excluding reader details; the profile decision rests on it.
Owner: data-owner
Priority: must
Consequence-of-omission: Reader data would become personal data under the existing privacy rules and would reopen the profile decision.
Example: A reader reads three articles and leaves; afterwards nothing on the platform records a name, phone number, location or other detail about that reader.
Acceptance-oracle: No public blog or academy page offers any field for reader input, and no stored record about readers exists after visits; whether technical traces count is set by PQ-13.
Assumptions: none
Dependencies: none
Open-questions: PQ-13 (proposed)

## BR-003 - Only content approved under the authorship and approval rule is public
Owning-gate: 2
Links: OUTCOME-001
Statement: A blog article or academy item becomes public only under the authorship and approval rule the product-owner sets; who may write and who approves is unknown (Q-008).
Source: SRC-006, Q-008
Rationale: Public advice to farmers carries the platform's name; the existing SMS tips already require komy's approval (SRC-006).
Owner: product-owner
Priority: must
Consequence-of-omission: Unchecked or draft content could reach the public.
Example: Given an article saved but not approved, when a reader opens the blog, then that article does not appear.
Acceptance-oracle: unknown beyond "an unapproved item is never public" until Q-008 names the author and approver.
Assumptions: none
Dependencies: none
Open-questions: Q-008

## BR-004 - Content follows the applicable content rule and housing limit
Owning-gate: 2
Links: OUTCOME-001
Statement: Every published item obeys the content rule set for the blog and web academy (whether the tip content rule applies is unknown, Q-008) and the limit on housing guidance with dimensions or specifications (unknown, PQ-12).
Source: SRC-006, SRC-014, Q-008
Rationale: Medicine and dose advice, or building specifications, could harm birds or people and would reintroduce the safety trigger the split removed.
Owner: product-owner
Priority: must
Consequence-of-omission: Harmful or out-of-scope advice could be published, and the standard profile might no longer fit.
Example: If the tip rule applies: an article on sick birds names no medicine or dose and refers the reader to a registered vet or para-professional.
Acceptance-oracle: unknown until Q-008 and PQ-12 are answered.
Assumptions: none
Dependencies: none
Open-questions: Q-008, PQ-12 (proposed)

## BR-005 - The web academy's relationship to SMS tips is as the product-owner decides
Owning-gate: 2
Links: OUTCOME-001
Statement: Whether the web academy shows the existing SMS tips, separate content, or both is unknown (Q-008); whichever is chosen, the SMS tips rules and sending stay unchanged.
Source: SRC-006, SRC-013, Q-008
Rationale: "Academy" already names the SMS tips area with its own rules; the two must not be confused or the SMS rules changed.
Owner: product-owner
Priority: must
Consequence-of-omission: Content could be duplicated or mismatched, or the SMS tips area could be changed by accident.
Example: unknown until Q-008 is answered.
Acceptance-oracle: unknown until Q-008 is answered; in every case, SMS tips tests at the base SHA still pass unchanged.
Assumptions: none
Dependencies: CON-001
Open-questions: Q-008

## BR-006 - Content does not name a fee, payment path or messaging app, and follows the commercial-mention limit
Owning-gate: 2
Links: OUTCOME-001
Verification: VER-012
Statement: Published content states no komy fee, charge or subscription and promotes no payment, credit or messaging-app path; whether it may name products, brands, prices, suppliers, group buying or other sites is unknown (PQ-14, Q-011).
Source: SRC-009, SRC-001, PQ-14
Rationale: The platform's no-fee and no-money-path rules already bind all code and templates; the pages are free.
Owner: product-owner
Priority: must
Consequence-of-omission: Content could contradict the platform's no-fee promise or fail its build checks.
Example: An article about feeding does not tell readers to "pay by M-Pesa" or "share on WhatsApp".
Acceptance-oracle: No published item contains a komy fee word or a payment or messaging-app word as listed in the existing build checks; the remainder is unknown until PQ-14.
Assumptions: none
Dependencies: CON-002
Open-questions: PQ-14 (proposed), Q-011

## FR-001 - Public blog pages
Owning-gate: 2
Links: BR-001
Verification: VER-001
Statement: The platform shows a public list of published blog articles and a page for each article, open without sign-in.
Source: SRC-001, SRC-014
Rationale: Delivers the blog part of the scope.
Owner: product-owner
Priority: must
Consequence-of-omission: There is no blog.
Example: Given two published articles and one unpublished, when a visitor with no session opens the blog list, then the two published articles are listed and each opens.
Acceptance-oracle: With no session, the blog list returns the published articles only and each article page shows its text with no sign-in prompt.
Assumptions: none
Dependencies: none
Open-questions: Q-011

## FR-002 - Public web academy pages
Owning-gate: 2
Links: BR-001
Verification: VER-001
Statement: The platform shows public web academy pages listing published academy items and a page for each item, open without sign-in; how items are grouped or ordered is unknown (PQ-15).
Source: SRC-001, SRC-014
Rationale: Delivers the academy part of the scope.
Owner: product-owner
Priority: must
Consequence-of-omission: There is no web academy.
Example: Given one published academy item, when a visitor with no session opens the academy, then the item is listed and opens.
Acceptance-oracle: With no session, the academy pages return the published items only, each readable with no sign-in prompt.
Assumptions: none
Dependencies: none
Open-questions: PQ-15 (proposed)

## FR-003 - No reader input on public content pages
Owning-gate: 2
Links: BR-002
Verification: VER-002
Statement: Blog and academy pages offer no form, comment box, sign-up or contact field, and the platform stores nothing about readers.
Source: SRC-014
Rationale: Implements "no farmer details entered or kept".
Owner: data-owner
Priority: must
Consequence-of-omission: Reader details could be entered and kept.
Example: Given any blog or academy page, when it is inspected, then it contains no input field.
Acceptance-oracle: Inspection of every public blog and academy page finds zero input fields, and after scripted visits no new stored record about a reader exists; treatment of technical traces per PQ-13.
Assumptions: none
Dependencies: none
Open-questions: PQ-13 (proposed)

## FR-004 - Unapproved content is never public
Owning-gate: 2
Links: BR-003
Verification: VER-003
Statement: An item that has not been approved under the Q-008 rule, or whose approval was removed, never appears on a public page.
Source: SRC-006, Q-008
Rationale: Keeps drafts and unchecked edits away from readers, as the SMS tips do.
Owner: product-owner
Priority: must
Consequence-of-omission: Drafts could be read by the public.
Example: Given an approved article, when its text is edited and not yet re-approved, then the public sees unknown (Q-008: previous approved text, or nothing).
Acceptance-oracle: A draft item is absent from every public list and its page is not reachable; behaviour after an edit is unknown until Q-008.
Assumptions: none
Dependencies: none
Open-questions: Q-008

## FR-005 - Content rule shown and confirmed at approval
Owning-gate: 2
Links: BR-004
Verification: VER-004
Statement: When an item is approved, the applicable content rule and housing limit are shown in full and the approver confirms they were applied; which rule applies is unknown (Q-008, PQ-12).
Source: SRC-006, Q-008
Rationale: The SMS tips already show the tip rule in full at approval and record komy's confirmation (SRC-006).
Owner: product-owner
Priority: should
Consequence-of-omission: Approvers could forget the rule; nothing would show it was applied.
Example: If the tip rule applies: the approver sees "General husbandry only: no medicine, vaccine product, dose or diagnosis..." and confirms before approving.
Acceptance-oracle: Approval cannot complete without the confirmation; rule text unknown until Q-008 and PQ-12.
Assumptions: none
Dependencies: none
Open-questions: Q-008, PQ-12 (proposed)

## FR-006 - Withdraw a published item
Owning-gate: 2
Links: BR-003
Verification: VER-003
Statement: The approver can take a published item off the public pages at once; who may do so and the expected speed are unknown (Q-008, PQ-16).
Source: analyst exception sweep; to be confirmed by the product-owner (PQ-16)
Rationale: A wrong article needs a way off the public pages.
Owner: product-owner
Priority: should
Consequence-of-omission: A wrong item stays public until a code change.
Example: Given a published article, when the approver withdraws it, then a visitor with no session no longer finds it in the list or at its address.
Acceptance-oracle: After withdrawal the item is absent from every public list and its page is not reachable.
Assumptions: none
Dependencies: FR-004
Open-questions: Q-008, PQ-16 (proposed)

## FR-007 - Page language
Owning-gate: 2
Links: BR-001
Verification: VER-010
Statement: Each public item is shown in the language or languages the product-owner sets; English, Swahili or both is unknown (Q-010).
Source: SRC-009, Q-010
Rationale: Every farmer-facing SMS text today is in English and Swahili.
Owner: product-owner
Priority: should
Consequence-of-omission: Readers who read only one of the languages may be left out.
Example: unknown until Q-010 is answered.
Acceptance-oracle: Every published item exists in each language Q-010 requires.
Assumptions: none
Dependencies: none
Open-questions: Q-010

## FR-008 - Web academy follows the SMS-tips choice
Owning-gate: 2
Links: BR-005
Verification: VER-008
Statement: The web academy shows SMS tips, separate items, or both, as Q-008 decides, without changing how SMS tips are written, approved, switched or sent.
Source: SRC-006, SRC-013, Q-008
Rationale: Implements BR-005.
Owner: product-owner
Priority: must
Consequence-of-omission: The relationship would be decided by accident in design.
Example: unknown until Q-008 is answered.
Acceptance-oracle: unknown until Q-008; in every case the SMS tips tests at the base SHA still pass unchanged.
Assumptions: none
Dependencies: CON-001
Open-questions: Q-008

## NFR-001 - Article pages are light enough for low data use
Owning-gate: 2
Links: FR-001, FR-002
Verification: VER-006
Quality: performance (page weight)
Source: SRC-005
Owner: product-owner
Priority: should
Scenario: A visitor with no session (source) opens a blog article or academy item for the first time (stimulus) on a phone with an empty cache (environment) on the public pages (artifact); the page loads (response).
Measure: first-load transfer of at most 100 KB per page, the existing platform budget (SRC-005); whether it is enforced or report-only is for the product-owner to confirm
Verification-method: measurement of transferred bytes per page on the test copy

## NFR-002 - Publishing works from the owner's tablet
Owning-gate: 2
Links: FR-004, FR-005
Verification: VER-007
Quality: usability
Source: SRC-012, Q-008
Owner: product-owner
Priority: should
Scenario: The approver (komy, if Q-008 confirms) (source) writes, approves and withdraws an item (stimulus) from the Claude app's tablet environment with no PC (environment) in the back office (artifact); each step completes (response).
Measure: 100% of authoring, approval and withdrawal steps complete on a tablet browser; 0 steps need a PC
Verification-method: manual check by komy on a tablet against the test copy

## CON-001 - The existing platform does not change
Owning-gate: 2
Links: BR-001, BR-005
Verification: VER-005
Statement: No group-buying page, SMS text, rule, switch or existing test changes; every test and build check that passes at base SHA caa931d8 still passes unchanged, unless a later packet explicitly allows a test change.
Source: SRC-001, SRC-012
Owner: product-owner
Rationale: The request is an add-on; the existing platform serves real parties under recorded decisions.

## CON-002 - Free, with no money path or messaging-app integration
Owning-gate: 2
Links: BR-006
Verification: VER-005
Statement: No fee, charge or subscription for readers or anyone; no payment, SMS-provider, credit-bureau or messaging-app integration; the existing no-fee and no-money-path build checks stay in force.
Source: SRC-001, SRC-009, SRC-012
Owner: product-owner
Rationale: The sponsor asked for free pages; the existing platform's rules forbid fees and money paths.

## CON-003 - No farm planner or building plans in I-001
Owning-gate: 2
Links: BR-004
Verification: VER-009
Statement: No page takes farm inputs or produces a farm plan, building layout or construction drawing; that work belongs to I-002.
Source: SRC-014
Owner: sponsor
Rationale: The sponsor's split removed the safety and customer-data triggers on this basis; the standard profile depends on it.

## CON-004 - Made-up data only outside production
Owning-gate: 2
Links: BR-002
Verification: VER-002
Statement: Local, staging, test and hosted-staging copies hold made-up content and data only; no real personal data appears there.
Source: SRC-004, SRC-012
Owner: data-owner
Rationale: An existing platform rule recorded by the earlier initiative.

## RISK-001 - Housing guidance in articles reintroduces the safety impact
Owning-gate: 2
Links: BR-004
Verification: VER-004
Statement: An article giving house dimensions, bird densities, ventilation or water specifications could be built from and harm people or birds, reintroducing the safety trigger the split removed (SRC-014).
Likelihood: medium
Impact: high
Treatment: proposed reduce: the PQ-12 limit applied at approval (FR-005); treatment and acceptance are the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-002 - Health or medicine advice harms birds or farmers
Owning-gate: 2
Links: BR-004
Verification: VER-004
Statement: If no content rule binds the blog and academy, an article could name a medicine, vaccine product or dose that harms birds or readers.
Likelihood: medium
Impact: high
Treatment: proposed reduce: the Q-008 content rule applied at approval (FR-005); treatment and acceptance are the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-003 - Content wording trips the existing build checks
Owning-gate: 2
Links: BR-006
Verification: VER-005
Statement: Everyday words such as "vet fees", "M-Pesa" or "WhatsApp" in content could fail the existing no-fee and no-money-path checks, blocking releases or tempting a change to the checks (SRC-009).
Likelihood: medium
Impact: medium
Treatment: proposed reduce: the PQ-14 limit and where content lives (a Gate 3 matter); acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-004 - Readers or the owner confuse the web academy with the SMS tips
Owning-gate: 2
Links: BR-005
Verification: VER-008
Statement: Using "academy" for both the SMS tips and the web pages could lead to content approved for one appearing in the other, or to changes in the SMS tips area (SRC-006).
Likelihood: medium
Impact: medium
Treatment: proposed reduce: the Q-008 answer on reuse, carried into FR-008; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-005 - Success cannot be shown without keeping reader details
Owning-gate: 2
Links: OUTCOME-001
Verification: VER-011
Statement: With no success measure yet (Q-007) and no reader details allowed (SRC-014), there may be no way to show the pages help farmers; any visit counting may conflict with BR-002 (PQ-13).
Likelihood: high
Impact: medium
Treatment: proposed reduce: answer Q-007 and PQ-13 together; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-006 - Wrong or outdated content stays public
Owning-gate: 2
Links: BR-003
Verification: VER-003
Statement: With one owner holding every role (SRC-003), a wrong or outdated item may stay public until someone notices; who notices and how fast is unknown (PQ-16).
Likelihood: medium
Impact: medium
Treatment: proposed reduce: withdrawal (FR-006) and the PQ-16 answer; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## VER-001 - Public pages open without sign-in
Owning-gate: 2
Method: automated test: a client with no session requests the blog and academy lists and item pages; published items return, drafts do not, no sign-in redirect
Environment: test environment with made-up content
Evidence-owner: tester (building team)

## VER-002 - No reader input and nothing kept about readers
Owning-gate: 2
Method: inspection of every public blog and academy page for input fields, plus an automated test that stored records about readers are unchanged after scripted visits; non-production copies checked for made-up data only
Environment: test environment and hosted staging
Evidence-owner: tester (building team)

## VER-003 - Unapproved and withdrawn items are not public
Owning-gate: 2
Method: automated test covering draft, approved, edited-after-approval and withdrawn items
Environment: test environment with made-up content
Evidence-owner: tester (building team)

## VER-004 - Content rule and housing limit applied at approval
Owning-gate: 2
Method: automated test that approval needs the confirmation, plus a manual review by the approver of the first published items against the Q-008 rule and the PQ-12 limit
Environment: test environment, then hosted staging
Evidence-owner: tester (building team); product-owner for the manual review

## VER-005 - Existing platform unchanged and build checks pass
Owning-gate: 2
Method: automated: the full existing test suite and build checks from base SHA caa931d8 run unchanged and pass; a comparison shows no change to existing tests, SMS texts or switches
Environment: continuous test run on the execution repository
Evidence-owner: tester (building team)

## VER-006 - Page weight measured
Owning-gate: 2
Method: measurement of first-load transferred bytes for the blog list, one article, the academy list and one academy item with an empty cache
Environment: hosted staging
Evidence-owner: tester (building team)

## VER-007 - Tablet publishing check
Owning-gate: 2
Method: manual check: komy writes, approves and withdraws a made-up item on a tablet
Environment: hosted staging
Evidence-owner: product-owner

## VER-008 - SMS tips relationship and isolation
Owning-gate: 2
Method: automated test of the Q-008 reuse choice, plus the existing SMS tips tests running unchanged
Environment: test environment
Evidence-owner: tester (building team)

## VER-009 - Scope boundary inspection
Owning-gate: 2
Method: inspection of the delivered pages and the packet: no farm-input form, plan, layout or drawing exists
Environment: hosted staging and the execution packet
Evidence-owner: reviewer (building team)

## VER-010 - Language check
Owning-gate: 2
Method: automated test that each published item has text in every language Q-010 requires
Environment: test environment
Evidence-owner: tester (building team)

## VER-011 - Success measure in place
Owning-gate: 2
Method: inspection that the Q-007 measure can be produced without keeping reader details beyond what PQ-13 allows; method otherwise unknown until Q-007
Environment: production, after launch
Evidence-owner: sponsor

## VER-012 - Content wording check
Owning-gate: 2
Method: automated check of every published item against the existing no-fee and no-money-path word lists, plus a manual review of the first items against the PQ-14 limit
Environment: test environment, then hosted staging
Evidence-owner: tester (building team); product-owner for the manual review
