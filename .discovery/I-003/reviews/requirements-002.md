# Review - requirements pass 002

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: requirements
Pass: 002
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/requirements/v003
Candidate-hash: sha256:a793947403232209292e5f9eaa928f9bafe0922700c44eade9b7a826aabbd03b
Inputs: .discovery/I-003/baselines/requirements/v003/ (MANIFEST.md, artifacts/00-brief.md, artifacts/01-stakeholders.md, artifacts/02-requirements.md read in full; artifacts/evidence/SRC-013.md, SRC-014.md, SRC-015.md read in full; other evidence files listed only; v002 02-requirements.md searched once to check whether the R-01 to R-14 readings appeared in a frozen bundle), .discovery/_toolkit/roles/independent-challenger.md, .discovery/_toolkit/templates/initiative/REVIEW.md, CLAUDE.md, .discovery/pex.config, .discovery/I-003/reviews/requirements-001.md. The dispatch context also carried copies of the owner's chat messages to the lead; they were not used. The drafts/ folder and the initiative-level MANIFEST.md (Questions register) are outside the frozen candidate and were not read, so the recorded answers were checked only against the frozen evidence records SRC-013 to SRC-015. I recomputed none of the hashes. I had no Bash tool, so I did not recompute the aggregate hash. The value above is the one in the dispatch.
Verdict: CHANGES_REQUESTED
Residual-risks: none

## Findings

### F-013 - [high] E7 (landlord absent, so the renter is refunded) and E13 (no verdict, so the landlord gets the fee) cannot be told apart from the records the candidate defines
- Where: artifacts/02-requirements.md FR-029 (Statement, Acceptance-oracle 4), Hold end states E5, E7, E13, VER-044, RISK-018
- Problem: FR-029 says the app records the viewing request, the landlord's confirmation, any offered time, and the renter's check-in with phone location. Oracle (4) says these records alone show which of E5, E6, E7, E12, E13 and E14 applies. But E7 (the renter checked in and the landlord was absent, so the renter is refunded) and E13 (the renter checked in, the landlord was present, and the renter recorded no verdict, so the landlord gets the fee) differ only in whether the landlord was there. No requirement records that. No landlord check-in exists, and nothing says how the renter reports that the landlord was absent. E5 has the same gap the other way: if the renter does not check in, the landlord gets the fee even when the landlord also did not come. RISK-018 admits that "a landlord may claim to have been present", but no rule sets the default outcome before anyone raises a disagreement.
- Why it matters: The fee decision depends on a fact the app does not capture, so oracle (4) cannot pass as written. The builder would have to decide how presence is proved, and that decides who gets the money in a `sensitive` profile.
- Requested change: Decide how the landlord's presence or absence becomes a record, for example a landlord check-in or a renter "landlord not here" report and how either side can challenge it. Decide what happens by default when neither side records anything. Then make FR-029 oracle (4) and VER-044 match. If this needs komy, ask it as a blocking question.

### F-014 - [medium] Must-level oracles already decide PQ-56 (is the home still held during the 5 signing days?), while PQ-56 is marked non-blocking
- Where: artifacts/02-requirements.md BR-008 (Statement, Acceptance-oracle 1 and 2), FR-020 (oracle 5), NFR-001 (Measure), Hold end states E9 and E17, PQ-56
- Problem: The 5-day signing window (Q-054) starts at the match and can run past the 3-day hold. BR-008 oracle (2), FR-020 oracle (5) and NFR-001 say the hold ends after 3 days and is "never extended otherwise" except in E11 and E14, so once 3 days pass a second renter could reserve a home whose first renter is still waiting to sign. In effect that answers PQ-56 "no", even though PQ-56 is still open. During that time the first renter's fee is still held. E9 (landlord rents elsewhere, so the renter is refunded) covers only "during the hold", so a landlord who takes a second renter's fee and contract in the signing window has no end state. E17 (a) would give a strike, but nothing says what happens to the second renter.
- Why it matters: If komy answers "yes, held", the tests would check the wrong rule. If komy answers "no", there is no rule for two renters paying for one home. Either way the builder has to guess.
- Requested change: Either get komy's answer to PQ-56 before approval, or make the hold oracles and the NFR-001 measure neutral on the signing window, and mark the PQ-56 gap in E9 and E17 as open.

### F-015 - [medium] The rule that a removed person cannot sign up again with the same ID conflicts with the deletion schedule
- Where: artifacts/02-requirements.md FR-031 (Statement, Acceptance-oracle 7), BR-006 (oracle 7), FR-025 (Statement, oracles 3 and 7), BR-014; 00-brief.md (Accounts and data)
- Problem: Removal stops a person's listings from being shown, so their "last listing ends" at removal. FR-025 oracle (3) then deletes their ID and proofs one year later, and oracle (7) deletes strike records after 2 years. After that, nothing is left to match a new sign-up against, so FR-031 oracle (7) can only hold for about a year. The candidate has no keeping rule for whatever record blocks re-registration: what it holds (the ID number, an ID copy, or a derived marker), how long it is kept, and who may see it. Under NFR-003 only the approver and backup may open IDs, yet the sign-up check has to compare against removed IDs automatically.
- Why it matters: Either the ban quietly ends, or personal data is kept with no stated rule. Both matter under BR-014 and CON-002.
- Requested change: Ask komy (as data-owner) what is kept to enforce the ban, for how long, and who can see it. Then add it to FR-025, BR-014 and the VER-041 cases.

### F-016 - [medium] The 5% example and the 5% oracle use different reference points and disagree at the boundary (carried forward from F-007)
- Where: artifacts/02-requirements.md BR-010 (Example, Acceptance-oracle 5), NFR-005 (Measure), FR-008 (oracle 4), VER-007
- Problem: BR-010 oracle (5) and NFR-005 measure the error against the tape area: a shown area "more than 5% above or below the floor area worked out from tape photos" is a mismatch. The BR-010 example measures it against the shown area: shown 12.0, tape 11.4, "5% less", "within the limit". Measured against the tape area, as the oracle says, 12.0 is about 5.3% above 11.4, so the same example is a breach. F-007 asked where the 5% is measured from. The candidate now gives two answers.
- Why it matters: A breach is a confirmed mismatch, which means a refund, a landlord strike, and a count towards the guardrail pause. Testers and the support team will decide the same boundary case in opposite ways.
- Requested change: Pick one reference point (shown area or tape area). Make the example, BR-010 oracle (5), NFR-005 and VER-007 all agree. Add a boundary test case on each side of the limit.

### F-017 - [medium] When an agent or caretaker lists, nothing says who confirms viewings, attends them, answers questions or attaches the contract
- Where: artifacts/02-requirements.md FR-029, Hold end states E5 to E8 and E13, FR-018, FR-016, FR-004 vs FR-023 and Target process step 6, FR-031 (oracle 1)
- Problem: FR-029 and E5 to E8 say "the landlord" confirms the viewing time within 12 hours and must be present (E7). FR-018 says "the lister" runs the live viewing. FR-016 does not say who answers questions. FR-004 has the lister attach the contract, while FR-023 and step 6 say the landlord uploads it. Agents and caretakers are allowed to list (Q-006), and in an agent-listed home it is usually the agent who shows the home. The candidate does not say whether an agent or caretaker account may confirm a viewing time, whether their presence counts as "landlord present" for E7 and E13, or whether a missed confirmation or absence by the agent gives the landlord a strike (E8, FR-031). F-003 asked for one consistent term for who handles the contract, and that is still not fixed.
- Why it matters: These steps decide refunds and strikes. The builder would have to invent permissions for the go-between account.
- Requested change: Ask komy which hold-time actions an agent or caretaker may take for the landlord (confirm times, attend, answer questions, attach the contract, run live viewings), and whose strike results when they fail. Then use the right party name in each requirement.

### F-018 - [low] At launch volumes, the guardrail can pause a whole country's new listings over a single mismatch
- Where: 00-brief.md OUTCOME-001 Guardrail; artifacts/02-requirements.md BR-002 (oracle 5), FR-034
- Problem: The threshold is a rate ("1 or more per 20 in-person viewings") with no minimum count. With few viewings, such as early months on the way to 50 reservations a month across two countries, one confirmed mismatch among fewer than 20 viewings goes over the rate and pauses all new listings in that country until komy lifts the pause. Nothing says whether a month with fewer than 20 viewings is judged the same way.
- Why it matters: The guardrail may often stop growth at launch in ways komy may not have meant. It also works against RISK-015 (too few landlords).
- Requested change: Ask komy whether there is a minimum number of viewings or mismatches before the pause applies, or record that the rate applies at any volume.

### F-019 - [low] The frozen bundle cannot show what komy confirmed for the R-01 to R-14 readings
- Where: artifacts/02-requirements.md "Readings confirmed by komy"; artifacts/evidence/SRC-014.md (Analysis: "Q-051 confirms readings by reference to drafts/02-requirements.md; this record does not reproduce R-01 to R-14")
- Problem: The candidate states R-01 to R-14 as komy's rules, cited to Q-051. But the evidence record says komy confirmed them by reference to a working draft that is not frozen, and it does not quote them. The readings do not appear by id in the v002 baseline either. A reviewer or later gate cannot check that the table matches what komy approved.
- Why it matters: Several must-level oracles now rest on these readings, for example R-06, R-07, R-10 and R-13. Without a frozen record, their authority is the author's word.
- Requested change: Record the exact text of R-01 to R-14 as komy confirmed it (with R-08 corrected) in a frozen evidence record, or have komy confirm the table in this candidate.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | "Hold end states" E1 to E17 now name who gets the fee and when, including timeout with no action (E12, E13), change of mind (E2), confirmed then landlord refuses (E8), contract refused or changed (E3, E4) and a missing signature (E17). Q-033 has been answered, and the FR-021 and BR-008 oracles agree. E16 is still open as Q-043 and is excluded from the oracles. Leftover gaps are raised as F-013 (E7 vs E13 evidence) and F-014 (hold vs signing window). |
| F-002 | 001 | fixed | FR-025 gives a period and a start point for each kind of data. "Never deleted while live" brings BR-003 and BR-014 into line. Payment, dispute and deletion records are kept until a lawyer confirms the legal period (CON-005). Renter accounts are covered. A new conflict with the re-registration ban is raised as F-015. |
| F-003 | 001 | fixed | Q-034 (one subscription per lister account) and Q-040 (fee only to the landlord's own account; the landlord's ID is checked and the landlord approves each listing, which counts as agreement to the uploaded proof) are recorded in BR-007, FR-028 and E1. The contract-handler term is still inconsistent and is carried into F-017 with the other go-between roles. |
| F-004 | 001 | fixed | FR-033 sets what the listing shows about checks. GOAL-001 and the glossary now say "checked by renters at their viewings" (Q-046). |
| F-005 | 001 | fixed | FR-032 shows the full contract before payment and stores the version shown. E3 and E4 cover refusing the contract and the landlord changing it. |
| F-006 | 001 | fixed | The guardrail now has a threshold, a period, a per-country scope and an action (FR-034), and viewings per rental is tracked against the goal. A small-numbers concern is raised as F-018. |
| F-007 | 001 | fixed | Floor area in square metres, tape length times width, the main rectangle for odd-shaped rooms, and absent areas not listed (Q-048) are all now stated. The reference point for the 5% was part of F-007 and is still not settled; it is carried forward as F-016. |
| F-008 | 001 | fixed | Limits are 24 hours for alerts (NFR-007), 48 hours for other disagreements with a refund if missed (NFR-009), 2 working days for registrations (NFR-008), and a named backup approver who may open IDs. What happens when an alert misses its 24 hours is still a reading (R-20, Q-055) and is openly marked. |
| F-009 | 001 | fixed | FR-031 sets strikes, 12-month expiry, removal at 3 strikes, immediate removal for forgery, the effect on listings, E15 refunds and no re-registration. R-18 and E15 for a removed go-between are openly asked in Q-055. |
| F-010 | 001 | fixed | CON-006 records the privacy-notice, request and consent duties as an open constraint with an owner (data-owner, Q-015). NFR-010 sets 14 days for requests. FR-035 makes tenant permission provable. FR-028 records the landlord's agreement. Q-036 is now limited to live viewings and neighbours. |
| F-011 | 001 | fixed | R-01 to R-14 are listed and confirmed (Q-051). New readings R-15 to R-20 are listed in one place and asked in Q-055, and each oracle that relies on one says so. The abuse path is in RISK-011, and alerts no longer hide a listing at once (Q-042). How the confirmation is evidenced is raised as F-019. |
| F-012 | 001 | fixed | Homes with more than 4 bedrooms may use tours of up to 12 minutes, hand measurement covers phones that cannot measure, and a fallback is set if the spike fails (Q-050, Q-051 R-08). A phone that cannot film in the app still cannot list, and the candidate says so openly. |
