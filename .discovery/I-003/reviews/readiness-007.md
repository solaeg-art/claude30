# Review - readiness pass 007

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 007
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v007
Candidate-hash: sha256:8af0fc40424e3e9909b06ffb291a7f4582ccd5de4c643d42327ff64f79dce625
Inputs: .discovery/I-003/baselines/handoff/v007 (artifacts/07-execution-handoff.md, decisions DEC-007, DEC-008, DEC-014, DEC-016, MANIFEST.md). The approved parents the packet cites: delivery v004 06-delivery-map (Now, SLICE-013, SLICE-014, Dependencies); requirements v017 02-requirements (BR-006, BR-007, BR-011, BR-014, FR-001, FR-002, FR-024, FR-025, FR-027, FR-028, NFR-003, NFR-008, VER-001, VER-002, VER-025, VER-028, VER-040, VER-042, VER-051); design v011 04-system-design (Containers, Integrations, Deployment, Trust boundaries, Vault permissions, Runtime flow 1, Support clock), 05-data-and-risk (Data concepts, Classification, Retention) and ADR-005. Also .discovery/I-003/MANIFEST.md (Repository, Approvals, Questions, Risks, Decisions, Invalidations, Transition log); charter .discovery/_toolkit/roles/independent-challenger.md; template REVIEW.md; CLAUDE.md; .discovery/_toolkit/SYSTEM.md; prior reviews reviews/readiness-001.md to readiness-006.md; a read-only look at /home/user/kenya-rentals (.git HEAD, refs/heads/main, refs/remotes/origin/main, shallow file; top-level, docs/, release/ and report/ entries). The dispatch carried background text copied from the coordinator session (earlier owner questions and answers, including "Use the swap") and a memory index. This reviewer did not use either, and relied on owner answers only as MANIFEST.md records them. This reviewer has no shell, so it did not recompute the aggregate hash. The hash above is the one in the dispatch. It matches the MANIFEST.md Baselines row for handoff/v007.
Verdict: NOT READY
Residual-risks: none

Checks that passed:
- Repository and base. The clone's HEAD is refs/heads/main. Both refs/heads/main and refs/remotes/origin/main are 0365907da9036805ca1fa4417b7d715d52ae65fe, which equals the packet's Base-sha. The clone is shallow, as the packet says. Target branch main and Q-125 are cited with the receipt. The prohibited trial paths match what is in the clone. docs/ holds only the two prohibited files, so new product docs can sit beside them. Note for the lead, not a finding: the MANIFEST.md "Repository" section still shows Base-sha 3daa11d (as readiness-006 noted).
- Questions. The blocking list is empty. Q-166 (blocking) is answered "Before part 3" and gates only SLICE-015. Q-167, Q-168 (R-B) and Q-169 are non-blocking, registered, and quoted faithfully. Q-117 and Q-094 do not bind a local copy with made-up people.
- Traceability and size. TASK-007, TASK-008 and TASK-009 have 6, 7 and 7 criteria. Together they carry every SLICE-013 link in delivery v004 (BR-006, BR-011, BR-014, FR-001, FR-002, FR-024, FR-027, FR-028, NFR-003, NFR-008, CON-001, CON-002, CON-006, CON-008, the eight RISK ids, ADR-001, ADR-004, ADR-005, ADR-007, ADR-009, DEC-014) and every listed verification (VER-001, VER-002, VER-025, VER-028, VER-040, VER-042, VER-051). The parts of VER-001 (publishing) and VER-002 (withdrawn approvals) that belong to later slices are named out of scope. No source files or estimates are prescribed.
- Constraints. Local environment only, no emulator (Q-133), made-up data (Q-115, RISK-123), local secrets kept out of the repository, and the cost limit (Q-121) are carried. Stop conditions S1 to S6 cover real data, outside services, trial paths, design gaps, emulator needs and vault exposure.
- Risks. RISK-002, RISK-006, RISK-007, RISK-103, RISK-106, RISK-117, RISK-121 and RISK-123 are named, each with its acceptance owner (risk-owner, or sponsor for RISK-117), and MANIFEST.md records komy's acceptance of each. Execution accepts nothing.

## Findings

### F-028 - [medium] Whether an agent's registration needs a named landlord is contradictory, and the packet ties a per-listing rule to registration
- Where: 07-execution-handoff.md TASK-008 Outcome ("An agent or caretaker names the landlord"), AC2 (agent set "ID plus estate-agent licence", with no landlord, while the caretaker set adds "a named landlord account"), AC3 ("For an agent's and a caretaker's registration, the named landlord opens their own account"); TASK-009 AC5 (approval of an agent's registration cannot be recorded until the landlord's ID check is recorded). Requirements v017 BR-006, BR-007 Example, FR-024 (5), FR-028 (1) and (5).
- Problem: AC2 lets an agent submit without a landlord. AC3 and TASK-009 AC5 assume every agent registration has one, and AC5 blocks the agent's approval until that landlord's ID is checked. The requirements tie the landlord account and its ID check to each listing an agent or caretaker makes ("For an agent's or caretaker's listing ..."), not to the agent's registration. BR-007's example has one agent listing for three landlords. For a caretaker, the landlord's proof is part of the registration, so the link at registration is clear. For an agent, it is not.
- Why it matters: The planner has to decide whether an agent may register before having any landlord, whether the agent's approval waits for one landlord's ID check, and how the second and third landlords' ID checks happen. That is a business rule that belongs to the product-owner, not the planner. A wrong guess either blocks agents who have no landlord yet or lets a listing's landlord go unchecked in SLICE-014.
- Requested change: State, for agents and for caretakers separately, whether a named landlord is part of the registration, whether registration approval waits for that landlord's ID check, and where the ID check for any further landlord is recorded (this slice or SLICE-014). Make TASK-008 AC2 and AC3 and TASK-009 AC5 agree with that. If the requirements do not settle it, register it as a product-owner question first.

### F-029 - [medium] Criteria rely on approving each document separately, which the design does not define
- Where: 07-execution-handoff.md TASK-009 AC4 ("A registration whose only approved document would be the ID is refused") and AC6 ("A lister whose proof is not approved, and a caretaker with only one of the two approved, are not eligible"); design v011 05-data-and-risk "Data concepts" (Registration: one decision, reason, who and when; Identity document and proof: stored, viewed, deleted, with no approval state); requirements v017 FR-002 (1) and (4).
- Problem: The design has one decision per registration. TASK-008 AC2 already refuses submission without the full set for the role. With only a registration-level decision, an approved registration whose proof is "not approved", or a caretaker with "only one of the two approved", cannot happen. The negative cases of AC6 and the AC4 refusal therefore need approval per document, plus a rule for what a partly approved registration becomes. Neither the design nor the packet gives these.
- Why it matters: The planner must either invent a per-document approval model and its outcome rules, which is a data-model and business decision (stop S4), or build fixtures by hand-editing states the product can never reach, which makes AC6 prove nothing.
- Requested change: Have the right owner decide whether the approver approves each document or the registration as a whole, and how a partly accepted set ends (refused with a reason, or kept waiting). Then state it in TASK-009 and rewrite the AC4 and AC6 cases so each one is a state the product can reach.

### F-030 - [low] Reading R-B is built into a criterion, but the packet says neither what applies if it is declined nor how ages count outside working days
- Where: 07-execution-handoff.md "Accepted non-blocking uncertainties" (R-B), TASK-009 Fixed-decisions, Open-questions and AC2; MANIFEST.md Q-168 (open, "at handoff approval for SLICE-013").
- Problem: Q-168 is registered, which meets the first half of the earlier F-025 request. But the packet does not say that declining R-B means a new handoff version, rather than a choice for the planner. AC2 also fixes ages only for submissions at 10:00 on working days. It does not say when the age starts for a submission on a Saturday, a Sunday or a listed holiday, or whether the age shown is whole working days elapsed, rounded down.
- Why it matters: If komy declines R-B, the planner has nothing to build AC2 against. For a weekend submission, two reasonable implementations show different ages and alert times, so the 1-working-day alert can fire on different days.
- Requested change: Say that declining R-B means a new handoff version. State how the age counts for a submission outside working time, and that it is whole working days elapsed. Add one weekend or holiday submission case to AC2.

### F-031 - [low] TASK-009 AC1 does not refuse the registration queue itself to support and owner accounts
- Where: 07-execution-handoff.md TASK-009 AC1 (support and owner accounts "cannot open the queue's decision actions or the ID viewer"); design v011 04-system-design Containers ("registration queue and ID viewer for the approver and backup only") and Trust boundaries.
- Problem: The design keeps the whole queue to the approver and backup. AC1 only refuses decision actions and the viewer, so a build that shows support and owner accounts the queue list (names, roles, ages, phone numbers) passes.
- Why it matters: It shows applicants' personal details to roles the design keeps out, and the criterion would not catch it.
- Requested change: Make AC1 refuse the queue list itself to the support and owner accounts, as well as the decision actions and the viewer.

### F-032 - [low] The marker's input and where the typed ID number is kept are not stated
- Where: 07-execution-handoff.md TASK-008 In-scope ("the ID number taken in a form the marker can be made from"), Delegated-choices (marker method), AC6 and AC7 (no ID number in clear in the database); design v011 ADR-005 and 05-data-and-risk "Data concepts" (marker is "a keyed scramble of ID type + number"); delivery v004 (removal is SLICE-005).
- Problem: ADR-005 builds the marker from the ID type and the number. The packet speaks only of the number. The packet also does not say whether the typed number is kept after the sign-up check, or where. AC7 rules out the database in clear, and removal in SLICE-005 needs the number again to make a marker.
- Why it matters: A planner could match on the number alone, which does not follow ADR-005. Or it could discard the number after the check, which leaves SLICE-005 unable to make a marker without the approver retyping it from the ID image.
- Requested change: State that the marker input is ID type plus number, as ADR-005 says. State where the typed number is kept (for example in the vault with the registration), or say explicitly that this slice must keep it recoverable by the server only, for SLICE-005.

### F-033 - [low] The VER-025 renter role and the R-07 subscription check cannot be exercised in this slice, and the packet does not say where they go
- Where: 07-execution-handoff.md TASK-008 AC5 and TASK-009 AC3 (the account lists leave out a renter); TASK-008 AC3 ("zero subscription charges to the landlord account"); requirements v017 VER-025 (method includes a renter account) and FR-028 (landlord account pays no subscription); delivery v004 (subscription in SLICE-014).
- Problem: VER-025 tests access as a renter as well, but this slice has no renter accounts and the packet does not carry that case forward. No subscription exists before SLICE-014, so the AC3 "zero subscription charges" result is true whatever is built.
- Why it matters: Both checks could be counted as done when they never ran. Nothing tells SLICE-003, SLICE-004 or SLICE-014 to pick them up.
- Requested change: Name the renter-role access test, and the check that the landlord account pays no subscription, as carried to the slices that first create renter accounts and subscriptions. Or seed a renter account here. Drop or reword the AC3 subscription result.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed fixed in readiness-006 on the SLICE-001 packet. SLICE-001 is parked unchanged (delivery v004) and is not part of this candidate. |
| F-002 | 001 | fixed | As F-001: closed in readiness-006. No measuring or area item is in this candidate (DEC-014). |
| F-003 | 001 | fixed | As F-001: closed in readiness-006 (Q-127, Q-160). |
| F-004 | 001 | fixed | As F-001: closed in readiness-006 (Q-128). |
| F-005 | 001 | fixed | As F-001: closed in readiness-006 (Q-129). |
| F-006 | 001 | fixed | As F-001: closed in readiness-006 (Q-130 narrowed). |
| F-007 | 001 | fixed | As F-001: closed in readiness-006. |
| F-008 | 001 | fixed | Clean-tree-policy cites Q-125 with its receipt, which matches MANIFEST.md. |
| F-009 | 001 | fixed | The history row states that the clone is shallow, with Base-sha 0365907 resting on the refs. This was confirmed in the clone. |
| F-010 | 002 | fixed | Every automated criterion is computer-run with no device or emulator (Build-test constraint (2), Q-133), and S5 covers one that cannot be run. |
| F-011 | 002 | fixed | As F-001: closed in readiness-006. |
| F-012 | 002 | fixed | As F-001: closed in readiness-006. |
| F-013 | 002 | fixed | As F-001: closed in readiness-006. |
| F-014 | 003 | fixed | As F-001: closed in readiness-006 (Q-134). |
| F-015 | 003 | fixed | As F-001: closed in readiness-006. |
| F-016 | 003 | fixed | Every automated criterion here also says "computer-run, no device or emulator", and test tools are delegated. |
| F-017 | 003 | fixed | As F-001: closed in readiness-006. |
| F-018 | 003 | fixed | As F-001: closed in readiness-006 (Q-134). |
| F-019 | 003 | fixed | As F-001: closed in readiness-006. |
| F-020 | 004 | fixed | As F-001: closed in readiness-006 (Q-136). |
| F-021 | 004 | fixed | As F-001: closed in readiness-006 (Q-137). |
| F-022 | 004 | fixed | As F-001: closed in readiness-006. |
| F-023 | 005 | fixed | As F-001: closed in readiness-006. |
| F-024 | 005 | fixed | As F-001: closed in readiness-006. |
| F-025 | 006 | fixed | Reading R-A was registered as Q-161 and answered "Agree (Recommended)" with a receipt, which says declining it would mean a new handoff version. The same pattern for R-B in this packet is raised as F-030. |
| F-026 | 006 | fixed | komy's handoff v006 approval records that the fixtures and expected values come from Base-sha a1048ee, and Q-163 kept every C-fixture input and expected result. Here the trial paths, report/ included, are pinned byte-for-byte to Base-sha (Prohibited-paths, TASK-007 AC5). |
| F-027 | 006 | fixed | Q-162 answered: all four Q-145 phones take part, and a phone that cannot finish is an S10 case for komy. |
