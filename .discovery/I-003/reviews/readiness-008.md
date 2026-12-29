# Review - readiness pass 008

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 008
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v008
Candidate-hash: sha256:588568886cd9365b765332246c8808bdebab5f74ef1d63d9616ccbd7e22731fd
Inputs: .discovery/I-003/baselines/handoff/v008 (artifacts/07-execution-handoff.md, decisions DEC-007, DEC-008, DEC-014, DEC-016, MANIFEST.md). The approved parents the packet cites: delivery v004 06-delivery-map (SLICE-013, SLICE-014, Dependencies); requirements v017 02-requirements (FR-001, FR-002, FR-024, FR-025, FR-027, FR-028, NFR-003, NFR-008, VER-001, VER-002, VER-025, VER-040, VER-041, VER-042, VER-043, VER-051); design v011 04-system-design (Containers, Trust boundaries, Runtime flow 1, alerts table) and 05-data-and-risk (Data concepts, Classification). Also .discovery/I-003/MANIFEST.md (Repository, Approvals, Questions, Assumptions, Risks, Transition log); charter .discovery/_toolkit/roles/independent-challenger.md; template REVIEW.md; CLAUDE.md; .discovery/_toolkit/SYSTEM.md; prior reviews readiness-001.md to readiness-007.md; a read-only look at /home/user/kenya-rentals/.git (HEAD, refs/heads/main, refs/remotes/origin/main). The dispatch carried background text copied from the coordinator session (an owner message and a note about an earlier interruption) and a memory index. This reviewer did not use either, and relied on owner answers only as MANIFEST.md records them. This reviewer has no shell, so it did not recompute the aggregate hash. The hash above is the one in the dispatch, and it matches the MANIFEST.md Baselines row for handoff/v008.
Verdict: READY
Residual-risks: none

Checks that passed:
- Repository and base. The clone's HEAD is refs/heads/main. refs/heads/main and refs/remotes/origin/main are both 0365907da9036805ca1fa4417b7d715d52ae65fe, which equals Base-sha. Target branch main, with Q-125 and its receipt. The MANIFEST.md "Repository" section now also shows 0365907, so the earlier note about 3daa11d is settled.
- Questions. The blocking list is empty. Q-170 and Q-171 are blocking and answered, with receipts, and the packet quotes them faithfully. Q-168 (R-B) and Q-172 (R-C) are registered, non-blocking, due "at handoff approval for SLICE-013". The packet says that declining either one means a new handoff version, not a planner choice. Q-169, Q-166, Q-167, Q-117 and Q-094 do not bind a local copy with made-up people.
- R-C and TASK-009 AC2 agree. I checked each listed time by hand: Monday 10:00 to Tuesday 10:00 is 1, Tuesday 09:59 is 0, Friday 10:00 to Monday 10:00 is 1, a Saturday submission is 0 at Monday 23:59 and 1 at Tuesday 00:00.
- Traceability and size. The three tasks have 6, 7 and 7 criteria. Together they carry every delivery v004 SLICE-013 link and verification. The parts moved to later slices are named out of scope: publishing (VER-001) and listing approval go to SLICE-014, the renter role of VER-025 goes to SLICE-004, and the landlord-ID part of VER-040 and the landlord no-subscription check go to SLICE-014. MANIFEST.md assumption A-001 records these carry-forwards. No source files or estimates are prescribed.
- Constraints, risks and stops. Local environment only, no emulator (Q-133), made-up data (Q-115, RISK-123), local secrets kept out of the repository, the cost limit (Q-121) and the byte-for-byte trial paths are carried. S1 to S6 still apply. RISK-002, RISK-006, RISK-007, RISK-103, RISK-106, RISK-117, RISK-121 and RISK-123 are named with their acceptance owners, and MANIFEST.md records komy's acceptance of each.
- Every state used in TASK-009 AC4 to AC6 is now one the product can reach, with one decision per registration (Q-171, 05-data-and-risk "Registration").

## Findings

### F-034 - [low] The items carried to SLICE-014 are not in the approved SLICE-014, which marks RISK-106 not applicable
- Where: 07-execution-handoff.md TASK-008 and TASK-009 Out-of-scope (the landlord's ID check per listing, the landlord-ID part of VER-040, Q-170) and TASK-008 AC3 (landlord account "does not appear in the registration queue"); delivery v004 SLICE-014 (Links have no FR-024, NFR-008 or RISK-106; verifications have no VER-040; Not-applicable: "RISK-106 - no ID or marker is added in this slice, IDs are handled in SLICE-013"); requirements v017 NFR-008 Scenario (a landlord whose go-between lists "submits a registration ... to the registration approval queue"); MANIFEST.md A-001.
- Problem: After Q-170, the approver checks the landlord's ID in SLICE-014, where IDs are released to the approver. That brings in RISK-106, FR-024 (5), the landlord part of VER-040 and NFR-008's 2-working-day limit for landlords. The approved SLICE-014 text still says IDs belong to SLICE-013 and leaves these links out. A-001 covers VER-040 and the subscription check. It does not cover RISK-106, FR-024 or NFR-008.
- Why it matters: This does not block this slice. But a SLICE-014 packet drafted from delivery v004 could leave out the landlord's ID check, its queue time limit, or the RISK-106 controls on that release.
- Requested change: Widen the carry-forward record (A-001 or its equivalent) to say that SLICE-014 takes FR-024 (5), NFR-008 for landlord accounts and RISK-106 for the landlord ID release. Or correct SLICE-014 at the next delivery version.

### F-035 - [low] The landlord-only account's marker check, and where its typed ID number goes, are not stated
- Where: 07-execution-handoff.md TASK-008 In-scope (the landlord's own account; typed ID type and number "kept in the vault with the registration's ID document"), Delegated-choices (same wording), AC3 and AC6; design v011 05-data-and-risk "Data concepts" (an identity document belongs to a registration).
- Problem: The landlord-only account uploads an ID but is "not placed in the registration queue in this slice". The packet does not say whether that account has a registration record for its ID document and typed number to sit with. It also does not say whether the removed-person marker check runs on its sign-up. AC6 tests only a generic sign-up.
- Why it matters: The planner must choose where the landlord's ID and typed number live, which is a data-model choice the design ties to a registration. If the marker check is not applied to landlord-only sign-ups, a removed landlord could open a new landlord account. That would go against FR-025 ("refuses a sign-up with that number").
- Requested change: State that the marker check applies to every sign-up that types an ID, the landlord-only account included. State what record holds that account's ID document and typed number in this slice, or name that choice as delegated within ADR-005.

### F-036 - [low] The walk-through's steps do not add up as written
- Where: 07-execution-handoff.md TASK-009 Documentation ("a made-up landlord and a made-up caretaker sign up, the approver approves one and refuses one with a reason, the backup decides another") and AC7 ("follows the Documentation item").
- Problem: Two people sign up, but three decisions are described. A third decision works only if the refused person resubmits, and the packet does not say so.
- Why it matters: AC7 checks the walk-through against this item, so a tester has to guess which run counts.
- Requested change: Say that the backup decides the refused person's new submission, or add a third made-up lister.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed in readiness-006 on the SLICE-001 packet. SLICE-001 is parked unchanged and is not in this candidate. |
| F-002 | 001 | fixed | As F-001. No measuring item is in this candidate (DEC-014). |
| F-003 | 001 | fixed | As F-001 (Q-127, Q-160). |
| F-004 | 001 | fixed | As F-001 (Q-128). |
| F-005 | 001 | fixed | As F-001 (Q-129). |
| F-006 | 001 | fixed | As F-001 (Q-130). |
| F-007 | 001 | fixed | As F-001. |
| F-008 | 001 | fixed | Clean-tree-policy cites Q-125 with its receipt. |
| F-009 | 001 | fixed | The shallow clone and refs are stated, and confirmed in the clone. |
| F-010 | 002 | fixed | Every automated criterion is computer-run with no device or emulator (Q-133), and S5 covers the rest. |
| F-011 | 002 | fixed | As F-001. |
| F-012 | 002 | fixed | As F-001. |
| F-013 | 002 | fixed | As F-001. |
| F-014 | 003 | fixed | As F-001 (Q-134). |
| F-015 | 003 | fixed | As F-001. |
| F-016 | 003 | fixed | Every automated criterion says "computer-run, no device or emulator", and test tools are delegated. |
| F-017 | 003 | fixed | As F-001. |
| F-018 | 003 | fixed | As F-001 (Q-134). |
| F-019 | 003 | fixed | As F-001. |
| F-020 | 004 | fixed | As F-001 (Q-136). |
| F-021 | 004 | fixed | As F-001 (Q-137). |
| F-022 | 004 | fixed | As F-001. |
| F-023 | 005 | fixed | As F-001. |
| F-024 | 005 | fixed | As F-001. |
| F-025 | 006 | fixed | R-A answered (Q-161). The same pattern is now applied to R-B and R-C. |
| F-026 | 006 | fixed | Trial paths, report/ included, are pinned byte-for-byte to Base-sha (TASK-007 AC5). |
| F-027 | 006 | fixed | Q-162 answered. |
| F-028 | 007 | fixed | Q-170 (per listing) is applied throughout. No set asks for a named landlord (TASK-008 AC2). Agent and caretaker registrations reach "awaiting approval" and are approved with no landlord account (TASK-008 AC3, TASK-009 AC5). The landlord's ID check is placed in SLICE-014. The follow-on trace gap is F-034. |
| F-029 | 007 | fixed | Q-171 (whole registration) is applied. Documents have no approval state (TASK-009 Outcome, Fixed-decisions, AC4). AC6's negative cases are awaiting-approval and refused registrations, reached through the product with no hand-set states. |
| F-030 | 007 | fixed | The packet says declining R-B means a new handoff version. R-C states rounding down and the start of the count outside working days, raised as Q-172. AC2 adds Friday, Saturday and holiday cases and the rounding boundary. |
| F-031 | 007 | fixed | TASK-009 AC1 refuses the queue list itself (names, roles, ages, phone numbers) to the support and owner accounts, in the page and through the interface. |
| F-032 | 007 | fixed | The marker input is ID type plus number (ADR-005). The typed type and number are kept in the vault with the registration's ID document, readable by the server for SLICE-005 (TASK-008 In-scope, AC6). The landlord-only case is F-035. |
| F-033 | 007 | fixed | The renter-role run of VER-025 is carried to SLICE-004, and the no-subscription check to SLICE-014 (TASK-008 Out-of-scope, AC5; MANIFEST.md A-001). The AC3 subscription result is removed. |
