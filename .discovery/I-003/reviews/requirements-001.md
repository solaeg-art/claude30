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
Candidate: baselines/requirements/v002
Candidate-hash: sha256:54c704137b07ca45bc063a7f812df2e8cd36f0e0c9574022e7ddc6c265bff8ab
Inputs: .discovery/I-003/baselines/requirements/v002/ (MANIFEST.md, artifacts/00-brief.md, artifacts/01-stakeholders.md, artifacts/02-requirements.md, artifacts/evidence/SRC-008.md read in full; other evidence files listed only), .discovery/_toolkit/roles/independent-challenger.md, .discovery/_toolkit/templates/initiative/REVIEW.md, CLAUDE.md, .discovery/pex.config. No earlier reviews for this gate. The dispatch context also carried copies of the owner's chat messages to the lead; they were not used. The initiative-level MANIFEST.md (Questions register) is outside the frozen candidate and was not read, so this review did not check the recorded answers' exact wording against what the candidate says about them.
Verdict: CHANGES_REQUESTED
Residual-risks: none

## Findings

### F-001 - [high] The reservation fee has no defined ending when the hold runs out, when change of mind happens, or when a deal falls through after confirmation
- Where: artifacts/02-requirements.md BR-008, FR-020, FR-021, FR-010, BR-001 (Acceptance-oracle 2), Exceptions table
- Problem: FR-021 oracle (1) says the landlord never receives the fee before the renter confirms a match. But a renter who changes their mind never confirms, and BR-008 oracle (5) says that renter gets no refund. So the fee has nowhere to go: the landlord cannot receive it, and the renter is not refunded. Who keeps it is only the analyst's guess (Q-033). Several end states are not covered at all: (a) the 3-day hold ends and the renter records nothing (no confirm, no mismatch, no refund claim); (b) the renter confirms a match but the landlord then refuses to rent, or the two cannot agree a contract (see F-005); (c) the renter says they "cannot view within the 3 days", which gets a refund, while "changed my mind" gets none, and the system cannot tell the two apart from the renter's word. BR-001 oracle (2) says every viewing ends with a recorded result, but nothing makes that happen.
- Why it matters: This is money in a `sensitive` profile, and it is the flow RISK-001 and RISK-004 rely on. If the end states are left open, the builder has to make up business rules about who keeps money. The app may also end up holding funds with no end date, which bears directly on the payment-authorisation exposure in RISK-004.
- Requested change: List every way a hold can end, including timeout with no action, change of mind, confirmed-then-landlord-refuses, and contract not agreed. For each one, state who gets the fee and when, and who decides when the parties' claims conflict. Either get komy's decision on Q-033 or mark it as blocking. Make sure the FR-021 and BR-008 oracles cannot contradict each other.

### F-002 - [high] The data deletion rule contradicts the rule that a tour stays valid until the home is rented, and may delete records still needed
- Where: artifacts/00-brief.md (Accounts and data); 02-requirements.md BR-003, BR-014, FR-025, FR-011, FR-002
- Problem: BR-014 and the brief say "unrented or lapsed listings are deleted after 6 months". Read plainly, a listing that has gone 6 months without being rented is deleted. That contradicts BR-003 and FR-011: the tour stays valid with no expiry until the home is rented. FR-025 settles the conflict only by the analyst's reading ("6 months after the listing stops being shown", Q-038), and Q-038 is marked non-blocking, Gate 3. FR-025 also deletes "lister ID" one year after a home is rented. A lister with other active listings still needs that ID behind the badge (FR-002 oracle 1). The rule also deletes the payment, refund and dispute records of rented homes after one year. No source says whether Kenyan tax, anti-money-laundering or consumer duties (SRC-008 points c, d, f; RISK-005, RISK-014) require keeping them longer. Nothing covers renter accounts that never reserve, or a person asking for their data to be deleted.
- Why it matters: Oracles that contradict each other cannot all pass. Deleting an ID that is still in use breaks the badge, and deleting money records early may break a legal duty to keep them.
- Requested change: Have the data-owner settle Q-038 before approval, or make it blocking. State what each retention period covers and when it starts, for each kind of data: lister ID and proofs, listings and tours, renter accounts, payments and refunds, dispute decisions, deletion logs. Bring BR-003 and BR-014 into line, and record legal record-keeping as an open constraint for the specialist (Q-015).

### F-003 - [high] When an agent or caretaker lists, it is not clear who pays the subscription and who receives the reservation fee
- Where: 02-requirements.md BR-007, FR-003, BR-008, FR-021 (oracle 2), FR-023, Target process steps 3, 9 and 10; 01-stakeholders.md (Landlords row)
- Problem: The rules name "the landlord" as the one who pays the subscription and receives the fee. But Q-006 lets agents and caretakers list, and nothing requires the landlord to have an account. FR-003 oracle (1) ("listings of a landlord with no paid subscription") cannot be checked when only an agent's account exists. Who pays is Q-034, open and non-blocking. Who receives the fee is not asked anywhere. If a caretaker or agent receives it, that is the scam pattern in SRC-007 and the agent/AML exposure in RISK-005. The landlord's ownership proof is uploaded by someone else, and the landlord is a data subject who never agreed to it (SRC-008 treats property details as sensitive personal data). Target step 10 says "the lister uploads" the contract, while FR-023 says "the landlord uploads".
- Why it matters: The payee is the core of the money flow and of RISK-002. Without one, the builder has to invent who gets paid and how a landlord exists in the system.
- Requested change: Ask komy who pays the subscription and who is the payee when an agent or caretaker lists, and whether the landlord must have an account, or at least be identified and agree. Make Q-034 and the payee question blocking, or record answers. Use one consistent term for who handles the contract.

### F-004 - [medium] "Checked tour" is promised to renters, but the first renter sees a tour nobody has checked, and no rule says what the listing shows
- Where: 00-brief.md GOAL-001 and Problem; 01-stakeholders.md Glossary "Checked"; 02-requirements.md BR-001, FR-010, CON-003, RISK-011
- Problem: GOAL-001 says renters decide "from a recent, checked tour". Under Q-019, a listing is published with no check, and "checked" now means a past renter's match result. No requirement says what a renter sees about a listing's check status: never checked, checked on a date, or mismatches in its history. BR-001 oracle (3) only says results are kept.
- Why it matters: If renters believe tours are checked when the first one is not, that may be a misleading representation under CON-003 (Consumer Protection Act s.12, SRC-008). It also weakens the trust that RISK-001 depends on.
- Requested change: Add a requirement, with an oracle, for what the listing shows renters about its check history. Reword GOAL-001 or the glossary so the promise matches the rule komy chose.

### F-005 - [medium] The renter sees the contract terms only after paying and confirming, and there is no path for a contract they cannot accept
- Where: 02-requirements.md BR-013, FR-023 (oracle 1), FR-021, Exceptions table
- Problem: The contract step opens only after the renter confirms the match, and by then the fee has gone to the landlord. The landlord may amend the generic contract freely (Q-025). Nothing shows the key terms (deposit, notice, rent, rules) before payment. There is no exception for a renter who refuses the contract or for terms that differ from the listing.
- Why it matters: The renter can lose the fee over terms they could not see when they paid. This is the "pay before you know" pattern consumer advice warns about (SRC-007), and it adds to RISK-001 and RISK-008.
- Requested change: Ask komy whether key contract terms must be visible before reserving, and what happens to the fee when the renter refuses the contract. Add that case to the exceptions table and to F-001's list of end states.

### F-006 - [medium] The outcome guardrail has no threshold, and the metric does not measure the goal
- Where: 00-brief.md OUTCOME-001
- Problem: The guardrail "a home never looks better in the tour than in reality, checked through confirmed mismatch reports" has no number: no acceptable rate of confirmed mismatches, no time window, no point that triggers action. The metric (reservations per month) can rise while renters still travel to many homes, so it does not show GOAL-001 ("without travelling to see lots of places") being met. The trips baseline is unknown (Q-008, RN-01). Mismatches spotted in a live viewing, or by people who never reserve, are never counted.
- Why it matters: An outcome with a guardrail no one can measure cannot be judged at launch or later. The charter treats this as a gap.
- Requested change: Ask komy for a measurable guardrail threshold, for example an acceptable confirmed-mismatch rate per period. Either add a measure tied to the goal, such as viewings per rental, or record openly that the outcome measures reservations only.

### F-007 - [medium] The 5% measurement rule cannot be checked as written
- Where: 02-requirements.md NFR-005, BR-010, FR-008, FR-013, VER-007, Exceptions row "A measurement is more than 5% off"
- Problem: The rule does not say what is measured: length and width, or floor area. A 5% error in each side gives roughly a 10% error in area. The unit is an unconfirmed assumption. It does not say how a renter "with a tape" measures the area of a room with an odd shape, or where the 5% is measured from. Every measurement over 5% counts as a mismatch and triggers a refund, so the definition decides money outcomes. BR-010 says every listing shows "the balcony" and the hall, kitchen and living room, but the BR-010 and FR-008 oracles cover only rooms, bathrooms and balconies, and say nothing about homes with no balcony or hall.
- Why it matters: Testers and the support team cannot apply the rule the same way twice. Disputes over 5% will be decided case by case.
- Requested change: Define what each measurement is (dimension or area), the unit, the reference method, and how a renter or the support team establishes a breach. Make the area list and the oracles match, and state what happens when an area does not exist.

### F-008 - [medium] No time limit for support-team decisions or registration approvals
- Where: 02-requirements.md FR-022, NFR-006, FR-024, Exceptions rows "Lister disputes..." and "Registration approver unavailable"
- Problem: NFR-006 starts the 3-day refund clock at "the support team's decision", and no time limit applies to the decision itself. FR-022 hides a disputed listing until the decision, so a slow decision leaves both the renter's money and the landlord's listing stuck. Approval turnaround has no measure either, and the approver-unavailable exception is "open". A single named approver is also the only person who may open IDs (NFR-003), which leaves no cover when they are away.
- Why it matters: The 3-day refund promise depends on a step with no limit, so a renter could wait indefinitely while the rule technically holds. RISK-011 already names the approval backlog without a measure.
- Requested change: Add measurable time limits for dispute decisions and registration decisions, or ask komy for them. State what happens when the approver or support team is unavailable, including whether a backup approver may open IDs.

### F-009 - [medium] No rule for suspending a lister after fraud or repeated confirmed mismatches
- Where: 02-requirements.md BR-006, FR-002 (oracle 3 "approval withdrawn"), FR-022, RISK-002
- Problem: FR-002 says the badge is removed "if the approval is withdrawn", but no requirement says who withdraws it, on what grounds, or what happens to the lister's other listings and active holds. A confirmed mismatch only hides one listing until it is filmed again. A lister proven to be fraudulent could keep listing.
- Why it matters: RISK-002 (fake listings) is rated high impact, and its treatment has no step that removes a bad lister.
- Requested change: Ask komy for the rule on withdrawing approval: what triggers it, who decides, and what happens to the lister's live listings and to the fees held on them. Add it to the requirements with an oracle.

### F-010 - [medium] Data-subject rights and privacy notices are missing for a sensitive profile
- Where: 02-requirements.md CON-002, BR-014, FR-019, FR-001, FR-004; 01-stakeholders.md (tenants, neighbours, landlords whose proof is uploaded by others)
- Problem: The candidate limits what data is collected and how long it is kept, but has no requirement for telling people what is collected and why. It also has nothing on access, correction or deletion requests, on the landlord's agreement when someone else uploads their ownership proof, or on a tenant later withdrawing permission to be filmed. Tenant permission is the lister's own claim (FR-004 oracle 3), with no record that anyone can check (Q-036, non-blocking).
- Why it matters: The profile is `sensitive` (SRC-011), and SRC-008 points a and b mark these as likely duties under Kenya's Data Protection Act. Leaving them for Gate 3 means building without the rules.
- Requested change: Add requirements, or explicitly recorded open constraints with an owner, for privacy notices, data-subject requests, and consent that can be shown (tenant permission, landlord consent when the lister is not the landlord). Say whether Q-036 blocks the occupied-home flow.

### F-011 - [low] Analyst and lead readings are built into must-level oracles as if they were decisions
- Where: 02-requirements.md BR-001 Assumptions (Q-019 "first renter" widened to "any renter"), FR-022 Assumptions and oracle 2 (listing hidden as soon as an alert is raised), FR-006 Assumptions, BR-008 Assumptions; 01-stakeholders.md SRC-012 note ("lead's recorded reading" for Q-014, Q-019 to Q-024)
- Problem: Several must-level oracles depend on readings that komy has not confirmed. FR-022's "hide on alert" also lets any renter who reserves take down a competitor's listing by raising a false alert. The candidate flags these readings honestly, but leaves them for komy to "confirm when approving" instead of listing them as decisions to make.
- Why it matters: Approving the bundle would quietly turn these readings into rules.
- Requested change: List these readings in one place as explicit decisions for komy at approval, or ask them as questions. Note the abuse path in RISK-011.

### F-012 - [low] The tour length limit and camera-only rule have no fallback
- Where: 02-requirements.md NFR-002, FR-004, FR-013, Exceptions row "Lister's phone cannot film or measure"
- Problem: Every area must appear in a tour of at most 8 minutes, along with measurement, so a large home may not fit. A lister whose phone cannot measure cannot list at all. If the Gate 3 spike (RISK-017, VER-039) fails, no fallback is stated.
- Why it matters: It may shut out listers, which feeds RISK-015, or force the limits to change later.
- Requested change: Record what happens when a home cannot be covered in 8 minutes, and when the phone or spike cannot measure. If that is not yet known, record it as a question for komy.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| none | - | - | First pass for this gate |
