# Review - requirements pass 001

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: requirements
Pass: 001
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/requirements/v001
Candidate-hash: sha256:66cfad04148d921084a67ead857b6412785e14f4623c994140396f718d345be9
Inputs: .discovery/I-002/baselines/requirements/v001/ (MANIFEST.md, artifacts/00-brief.md, 01-stakeholders.md, 02-requirements.md, artifacts/evidence/ as listed in the bundle manifest); .discovery/_toolkit/roles/independent-challenger.md; .discovery/_toolkit/discovery-flow.md; .discovery/_toolkit/templates/initiative/REVIEW.md; project CLAUDE.md; .discovery/I-002/MANIFEST.md (read only to check recorded question answers and receipts, as named in the dispatch). No earlier review exists for this gate. The drafts/ directory was not opened or used.
Verdict: CHANGES_REQUESTED
Residual-risks: none

## Findings

### F-001 - [high] Data-protection status of planner inputs is not addressed; no public privacy notice
- Where: 02-requirements.md BR-005, FR-001, FR-007, CON-003; 00-brief.md "Conflicts and tensions" item 5 and Profile recommendation; MANIFEST Q-003, Q-016
- Problem: The profile is sensitive with customer-data and security-privacy triggers, and farmer inputs (land size, county, budget band) are kept 30 days and sent to an outside, likely overseas, AI service. The candidate never states whether these inputs, combined with the visitor's IP address and the private link, count as personal data. It does not say whether the planner falls under the existing privacy regime (notice, lawful basis, rights requests; SRC-011, SRC-014). It does not say what the farmer is told before submitting. Brief item 5 says this is "a data-owner question (Q-003)", but the recorded Q-003 answer does not touch it. The only notice page today (terms) needs sign-in (SRC-012), so a visitor who is not signed in gets no notice of the transfer to Claude or of the 30-day keeping. Q-016 (does a legal reviewer check data handling) is classed non-blocking with no reason given, although it is the one question that would settle this.
- Why it matters: A public form that sends visitor inputs abroad without a notice or a decided legal position is the main compliance exposure of this initiative. Gate 3 would have to invent the data-protection position.
- Requested change: Add a requirement for what the farmer is told on the planner page before submitting: what is kept, for how long, that it goes to Anthropic's Claude, and who to contact. Record the data-owner's decision on whether planner inputs join the existing privacy regime. Reclassify Q-016, or a new data-protection question, as blocking, or record why it is not, given the sensitive profile.

### F-002 - [high] The 30-day deletion promise ignores backups, logs and the AI provider's copy
- Where: 02-requirements.md BR-005, FR-006, NFR-003, VER-006; Target process step 9; Q-019 answer ("the same sign-in and backups")
- Problem: FR-006 deletes inputs, plans and AI text "in every store the planner uses". The candidate does not say whether that includes: (a) the platform backups, which Q-019 says the planner shares; (b) web-server and application logs, which will record the private-link token in the address and the visitor's IP address; (c) the copy of each request that the AI provider may keep on its side. As written, either the promise cannot be met (backups and the provider's copy outlive 30 days) or "every store" quietly excludes these, and a tester could not tell which.
- Why it matters: A deletion promise made to farmers that the system cannot keep is a privacy failure, and VER-006 would pass while copies remain.
- Requested change: Name every place planner data may sit, including backups, logs that hold link tokens or IP addresses, and the AI provider's keeping. For each, state the data-owner's decided limit, or state the exception explicitly and record it as a risk with an acceptance owner.

### F-003 - [high] What a preliminary plan contains is undefined
- Where: 02-requirements.md FR-002, Target process steps 4 to 6, BR-003; 00-brief.md item 2 (plan contents from SRC-005, "not re-confirmed for I-002")
- Problem: FR-005 lists what the final design contains, but nothing says what the preliminary plan contains beyond "layout and sizes only" and "numbers". The candidate also never confirms for I-002 which plan elements are in scope. The earlier list (house, stores, water, manure shed, biosecurity entry, cages, ventilation, dimensioned floor plan; SRC-005) is explicitly not re-confirmed. The housing system (cages, deep litter or free range) is neither an input nor a fixed choice, yet it changes house size and density.
- Why it matters: The rules a vet must check, the text check in FR-003, and the acceptance oracles for FR-002 and FR-005 all depend on which elements a plan contains. The execution planner would have to invent a product decision.
- Requested change: State the product-owner's decided list of plan elements for the preliminary plan and for the final design, and the housing system or systems covered, with a source, or record the gap as a blocking question.

### F-004 - [high] "Every number comes from checked rules" (BR-002) has numbers that nobody checks
- Where: 02-requirements.md BR-002, FR-003, VER-016, RISK-002; MANIFEST Q-002, Q-031, Q-033
- Problem: BR-002 says every number in a plan comes from fixed, checked rules. But the recorded checkers cover only densities, house sizes, feed and water (vet or livestock officer, Q-002) and materials quantities (fundi or quantity surveyor, Q-031). Three gaps remain. (a) The budget-band-to-flock-size table produces a number in every plan, and who checks it is open (Q-033, classed non-blocking), so BR-002's oracle cannot be satisfied for it. (b) Ventilation appears in RISK-002 and in the earlier plan contents, but no checker covers it, and heat stress is a leading welfare risk in layer houses. (c) A roadmap naturally contains numbers that come from no rule, such as ages in weeks, days between steps and step counts. Either those need rules and a checker, or BR-002 and FR-003 must say which kinds of number are allowed.
- Why it matters: The core safety control of the initiative is stated as complete but has uncovered parts, so a must-priority requirement cannot pass its own oracle.
- Requested change: List every kind of number a plan or roadmap may contain, and name the checker for each. Make Q-033 blocking, or state why the budget table is safe without a checker. Bring ventilation into scope with a checker, or explicitly exclude ventilation numbers from plans.

### F-005 - [high] The AI text check (FR-003) has no measurable pass standard and may block every plan
- Where: 02-requirements.md FR-003, VER-003, RISK-003, RISK-007
- Problem: The oracle only tests a stand-in AI that returns known bad strings. Nothing measures how well the check catches structural detail, medicine names, doses or diagnoses in real, varied AI text, possibly in Swahili (Q-015 open), and no NFR gives a scenario or a threshold. The check also requires "every number" in the text to match a rule number. Taken literally, ordinary roadmap numbers (see F-004 c) fail it, so the farmer could see "The planner is busy" for every plan, and no requirement or guardrail detects that.
- Why it matters: This check is the only control between unreviewed AI text and a farmer on a safety-sensitive topic (RISK-003, RISK-007 are high impact). An unmeasurable check gives false comfort, and an over-strict one silently stops the service.
- Requested change: Add a measurable scenario for the check: a test set of realistic bad and good texts in each planner language, with a required catch rate and an acceptable false-block rate decided by the risk-owner. Also add a guardrail or count for plans withheld by the check, so a silent full block would be visible.

### F-006 - [medium] No approved Swahili warning exists; the planner's languages are open
- Where: 02-requirements.md BR-001, VER-017, FR-002, FR-003; MANIFEST Q-004, Q-015
- Problem: The BR-001 oracle needs "the approved warning text ... word for word in English and in Swahili", but the Q-004 answer records only the English wording. No Swahili text, translator or approver is recorded, and the lawyer's check is described only for "the wording". Q-015 (planner languages) is open and non-blocking, yet FR-002, FR-003 (the text check) and BR-001 all depend on it.
- Why it matters: The BR-001 oracle cannot be checked without an approved Swahili text. The language decision changes what the AI is asked to write and what the check has to understand.
- Requested change: Record who writes and approves the Swahili warning, and whether the lawyer checks both languages. Make Q-015 blocking, or state the language assumption the requirements rely on.

### F-007 - [medium] Q-004 is recorded as answered, but its question about Kenyan building, environment and livestock rules was never answered
- Where: MANIFEST Q-004; 01-stakeholders.md (Neighbours row: "rules open (Q-004)"; Kenyan authorities row); 02-requirements.md RISK-004
- Problem: Q-004 asked three things, including "which Kenyan building, environment or livestock rules apply?". The recorded answer covers only the warning wording and the lawyer's check. The stakeholder map still treats those rules as open under Q-004, which contradicts its "answered" state. RISK-004 names "plans may break building, environment or livestock rules", but its treatment (the lawyer checks the warning) does nothing about that half of the risk. Siting and distances from neighbours, boundaries and water sources, manure handling and county approval are not mentioned in any requirement.
- Why it matters: Plans include a layout, and a layout that breaks siting or approval rules can harm neighbours and the farmer. The unanswered part is hidden behind an "answered" question.
- Requested change: Raise the unanswered part as its own question, classed by its safety and compliance impact. Either add requirements for siting and approval guidance in plans, or record an explicit non-goal with a matching risk treatment.

### F-008 - [medium] Blocking answers were recorded without read-back, and questions due before approval are labelled non-blocking
- Where: 02-requirements.md status note; 01-stakeholders.md SRC-017 to SRC-021 notes; MANIFEST Q-002 to Q-013, Q-019 to Q-023, Q-029, Q-031, Q-032, Q-034, Q-035
- Problem: About 20 blocking questions were each answered with a single "all suggestions" reply. Among them are the legal warning wording, the transfer of data to an outside AI, retention, and the safety scope. discovery-flow.md requires reflecting each answer back and asking for correction before recording it. The candidate itself says the read-back is "advisable at Gate 2 approval", so it has not happened, yet every dependent requirement is a must. Q-034 (carry-over of free, public, add-on and existing tests unchanged) and Q-035 are classed non-blocking but due "before Gate 2 approval". GOAL-001, BR-006, CON-001 and CON-006 depend on Q-034. A question that must be settled before approval is blocking in effect, and the flow forbids relabelling.
- Why it matters: The answers that set safety, legal and privacy behaviour are lead suggestions the owner accepted in bulk. The requirements treat them as firm decisions.
- Requested change: Make the per-answer read-back a tracked precondition for approval, not only a note. Reclassify Q-034 and Q-035 as blocking, or explain why approval could proceed with either one unresolved.

### F-009 - [medium] Input exceptions are missing and one exception cannot happen
- Where: 02-requirements.md FR-001, FR-009, Exceptions section, BR-002 Example
- Problem: (a) The unit and allowed range of "land size" (square metres or acres, and whether it means the total land or the area to build on, as GOAL-001 says) and of "target number of layers" are not stated, so the FR-001 oracle "fields are exactly the approved list" cannot be checked. (b) Nothing says what happens when the target number of layers is more than the land or the budget band fits: is it reduced, or is the farmer told no? The same gap applies to water source "none" and power "none". (c) FR-009 and the exceptions list cover "the farmer asks for birds other than layers", but the form has no bird-type field and no free-text box, so this cannot happen and cannot be tested.
- Why it matters: The execution team would have to decide what the planner does in these cases.
- Requested change: State the units and ranges of the inputs. Add the product-owner's decided behaviour when inputs conflict and when water or power is "none". Remove or restate the "other birds" exception so it can be tested.

### F-010 - [medium] The outcome has no harm guardrail and rests on unrecorded assumptions about users
- Where: 00-brief.md OUTCOME-001; 01-stakeholders.md farmer row
- Problem: OUTCOME-001 is titled "Farmers start from a confirmed plan", but it measures only final designs produced. No guardrail covers wrong-plan reports, complaints or plans withheld by the check, although the safety trigger is the main reason for the sensitive profile. The 20-a-month target is a suggestion the owner accepted, with no demand baseline (SRC-006 has no count; Q-014 open). No farmer has been consulted. The page assumes farmers can use a web page, while the existing platform is SMS-first, and that assumption is not recorded or checked.
- Why it matters: Success could be reported while farmers are being harmed or are unable to reach the page. A target invented without a baseline cannot be judged.
- Requested change: Add a harm or quality guardrail that can be counted without anything about any farmer. Record the smartphone and internet access assumption, with a validation owner. Mark the 20-a-month target as an accepted suggestion with no baseline.

### F-011 - [medium] Signed-in users and komy's own access are not specified
- Where: 02-requirements.md BR-005, FR-001, FR-010, Exceptions ("A plan is wrong"); CON-001
- Problem: Every signed-in role sees the planner tab, in the same website with the same sign-in. Nothing says whether a plan made in a signed-in session is linked to that party's account, which would identify the farmer and contradict BR-005. "komy sees only counts and totals, never an individual plan" has no oracle. komy is also the operator with database and back-office access, so whether this rule covers the back office and admin is unstated. The support fallback, where a farmer may share his link with komy, sits uneasily with the rule as written.
- Why it matters: A planner tab inside a signed-in session can quietly join plans to identities. A privacy promise with no oracle cannot be verified.
- Requested change: State whether planner records are ever linked to a signed-in party. Add an oracle for the "counts only" rule that covers the back office and admin. State what happens when a farmer chooses to show his plan to komy for support.

### F-012 - [low] Cap arithmetic and units are ambiguous
- Where: 02-requirements.md FR-008, NFR-005, BR-006
- Problem: FR-008 stops new requests only once recorded cost "reaches" KES 5,000. NFR-005 requires the month's cost to stay at most KES 5,000. A request started just under the cap can push past it. The AI service bills in a foreign currency, and the conversion rate used to record "cost in KES" is not given. The time zone of the month boundary is not given either.
- Why it matters: VER-008 and NFR-005 could disagree on the same run, and the recorded spend may not match komy's actual bill.
- Requested change: State whether the cap may be slightly exceeded or must stop before it would be, who sets the KES conversion rate, and the time zone of the monthly reset.

### F-013 - [low] 30 days in BR-005 versus 31 days in NFR-003
- Where: 02-requirements.md BR-005 Acceptance-oracle, FR-006, NFR-003
- Problem: The BR-005 oracle allows no stored plan with a last visit older than 30 days. NFR-003 allows up to 31 days to account for the daily run.
- Why it matters: The two checks contradict each other at day 31.
- Requested change: Make the limits agree, and have the data-owner decide the allowed lag.

### F-014 - [low] Specialist checks the owner requires are not recorded as specialist consultations, and AI text is outside the build checks
- Where: 01-stakeholders.md Decision rights note; MANIFEST Specialist consultations (empty); 02-requirements.md CON-002
- Problem: The owner has required a vet or livestock officer (Q-002), a fundi or quantity surveyor (Q-031) and a Kenyan lawyer (Q-004). discovery-flow.md records owner-required human specialist consultation with `pex.sh specialist require`, but the table is empty, so nothing in the status surface tracks these as launch preconditions beyond VER-016 and VER-017. Separately, CON-002 says the build checks "cover the planner's own code and page texts". They do not scan AI text written at runtime, which could name payment or messaging-app terms such as "M-Pesa" or "WhatsApp", and FR-003 does not check for them.
- Why it matters: Required human reviews can be skipped without the status surface showing it, and CON-002 overstates its coverage.
- Requested change: Have the lead record the required specialist consultations. Restate CON-002's coverage, and decide whether the FR-003 check also covers banned payment and messaging terms.

## Observation (not a finding; outside the candidate)
- In .discovery/I-002/MANIFEST.md, the Profile-receipt and Policy-receipt text mentions answers to "Q-023", "Q-024", "Q-025" and "Q-026". These appear to be I-001 question numbers that clash with I-002's own Q-023 to Q-026 (Q-024 to Q-026 are still open in I-002). The lead may want to make the receipts unambiguous.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| none | - | - | First pass for this gate; no earlier findings. |
