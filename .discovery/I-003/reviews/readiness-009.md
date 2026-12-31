# Review - readiness pass 009

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 009
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v009
Candidate-hash: sha256:7e79e2d9c69ca75eb425c8e780266ba132c9e8f4d5d2c4256cefed2762f71b3e
Inputs: .discovery/I-003/baselines/handoff/v009 (artifacts/07-execution-handoff.md, the decisions directory listing DEC-007, DEC-008, DEC-014, DEC-015, DEC-016, and MANIFEST.md). The approved parents the packet cites: delivery v005 06-delivery-map (PQ-181, SLICE-013, SLICE-014, SLICE-015); requirements v017 02-requirements (FR-003, FR-004, FR-011, FR-028, FR-035, NFR-008, VER-001, VER-003, VER-005, VER-006, VER-010, VER-024, VER-025, VER-031, VER-040, VER-043, VER-050, VER-051, VER-058); design v011 04-system-design (Hold flow, tour-removed row) and 05-data-and-risk (Data concepts, Classification, abuse table). Also .discovery/I-003/MANIFEST.md (Repository, Baselines, Approvals, Questions, Assumptions, Risks, Invalidations, Transition log); charter .discovery/_toolkit/roles/independent-challenger.md; template REVIEW.md; CLAUDE.md; prior reviews readiness-007.md and readiness-008.md (readiness-008 carries the closure rows of passes 001 to 007); a read-only look at /home/user/kenya-rentals/.git (HEAD, refs/heads/main, refs/remotes/origin/main). The dispatch carried background text copied from the coordinator session (owner answers about delivery v005 and Q-181, and a note about an earlier interruption) and a memory index. This reviewer did not use either, and relied on owner answers only as MANIFEST.md records them. This reviewer has no shell, so it did not recompute the aggregate hash. The hash above is the one in the MANIFEST.md Baselines row for handoff/v009 (state candidate).
Verdict: READY
Residual-risks: none

Checks that passed:
- Repository and base. The clone's HEAD is refs/heads/main. refs/heads/main and refs/remotes/origin/main are both 691d7e8afd3b2992402e4d9589a1808015a65d92, which equals Base-sha. Target branch main, with Q-125 and its receipt. Note for the lead, not a finding: the packet's "Note for the lead" says MANIFEST.md "Repository" still reads 0365907. It now reads 691d7e8, so that note is out of date and can be ignored.
- Questions. The blocking list is empty. Q-181 is blocking and answered with a receipt, and the packet quotes (a), (b) and (c) faithfully and applies each one (TASK-012 In-scope, AC2, AC5). Q-182 (readings R-D, R-E) and Q-183 are registered, non-blocking, and the packet says what declining each one means. Q-055, Q-027, Q-030, Q-169 and Q-117 are open but do not bind a local copy with made-up data, and each has a stated stand-in.
- Traceability and size. Four tasks with 7 criteria each. Together their Links cover every SLICE-014 link in delivery v005 except OUTCOME-001, which each task's Business-value names. Their Verification lists cover every SLICE-014 verification (VER-001, VER-003 to VER-008, VER-010, VER-012, VER-024, VER-025, VER-031, VER-037, VER-040, VER-042, VER-043, VER-050, VER-051, VER-058, VER-108). The phone-only parts of VER-005, VER-012, VER-024 and VER-108 are named and carried by MANIFEST.md A-003. No source files or estimates are prescribed.
- Carry-forwards. A-001 and A-002 are met: the landlord-ID parts of VER-025 and VER-040, NFR-008 for the check (TASK-012 AC2), RISK-106 (TASK-012 Links and Constraints), and the landlord no-subscription check (TASK-013 AC4). The renter-role run of VER-025 stays with SLICE-004.
- Arithmetic. TASK-012 AC2 ages agree with R-B and R-C when no holiday falls in the windows. TASK-011 AC4: 5% of 12.0 is 0.6, so 12.6 and 11.4 are within and 12.7 and 11.3 are outside, and 10.5 and 9.5 are exactly 5% of 10.0. TASK-010 AC4 lists the exact VER-024 lengths.
- Constraints, risks and stops. Local environment only, no emulator (Q-133), made-up data (Q-115, RISK-123), local secrets, the cost limit (Q-121) and the byte-for-byte trial paths are carried. S1 to S7 apply, and S7 (a go-between's listing live without both gates) is new and right for FR-028. Every linked risk is named with its acceptance owner, and MANIFEST.md records komy's acceptance of each. Execution accepts nothing.

## Findings

### F-037 - [low] Re-filming after a tenant withdrawal: "only when empty" is not tested, and the go-between case is not stated
- Where: 07-execution-handoff.md TASK-013 In-scope (withdrawal) and AC6; "Owner answers that hold" Q-014, Q-049 ("the home is re-filmed when empty"); reading R-E (ii) (relisting after rented only); requirements v017 FR-035 Statement.
- Problem: AC6 checks that the tour goes within 24 hours and stays gone "until the home is re-filmed". It does not check how re-filming may happen. Q-049 and FR-035 say the home is filmed again when it is empty. No criterion checks that the withdrawn permission no longer opens filming, or that a new tenant code cannot stand in for "empty". The packet also does not say whether a go-between's re-filmed listing needs the landlord's approval again. R-E (ii) settles that only for a home relisted after it was rented.
- Why it matters: The planner could let the same tenant confirm a new code and re-film an occupied home, against komy's Q-049 answer. Or a re-filmed go-between listing could go live on content the landlord never saw.
- Requested change: Add to TASK-013 AC6 that after a withdrawal filming opens again only for the home marked empty. State whether a go-between's re-filmed listing returns to "awaiting landlord", as R-E (ii) does for relisting, or add it to PQ-182.

### F-038 - [low] TASK-012 AC2's holiday is not placed, so the "exact ages" can conflict
- Where: 07-execution-handoff.md TASK-012 AC2 (Fixtures "one made-up holiday (a weekday)", Tolerance "exact ages at each listed time").
- Problem: The listed ages hold only if the holiday falls outside Wednesday to Thursday for L1 and Monday to Wednesday for L2. A holiday on Thursday or Tuesday would change an age the criterion fixes.
- Why it matters: The tester must choose where to put the holiday and what age to expect, so two testers could produce different evidence for the same criterion.
- Requested change: Name the holiday's day in relation to the listed times and its expected age, or make it a separate case.

### F-039 - [low] "End of day 7" of the subscription grace has no fixed clock time
- Where: 07-execution-handoff.md TASK-013 AC2 ("stop being shown at the end of day 7", Tolerance "exact shown or not shown at each day boundary") and Delegated-choices (due-date rule).
- Problem: The packet does not say whether day 7 ends at 7 x 24 hours after the due moment or at midnight Kenya time at the end of the seventh calendar day. For registrations, R-B and R-C fixed this kind of counting. Here, the delegated choice covers only the due date.
- Why it matters: "Exact" at a boundary needs a defined boundary. A listing could stay shown for up to a day longer, or a day less, than komy expects.
- Requested change: State the time zone and the moment day 7 ends, or name it as delegated with the condition that the tester checks it.

### F-040 - [low] TASK-010 AC7 bars the tenant's phone number from the database, but the design treats it as ordinary personal data
- Where: 07-execution-handoff.md TASK-010 AC7 ("finds no ... tenant number in clear" in the server logs, the database and the repository) and Observability; design v011 05-data-and-risk "Data concepts" (Tenant permission holds the tenant phone) and "Classification" (phone number is personal, not sensitive).
- Problem: AC7 needs the tenant's number to be stored either encrypted or in the vault. The design does not decide either. The packet does not say where the number lives, and does not name the choice as delegated.
- Why it matters: The planner has to make a storage choice the design left open, and it would differ from how SLICE-013 stores listers' phone numbers.
- Requested change: State where the tenant's number is held (the vault or an encrypted field), or name the choice as delegated. Or narrow AC7 to logs and the repository for this value.

### F-041 - [low] TASK-010's "every listing action" refusal for landlord-only accounts conflicts with the landlord's own listing actions
- Where: 07-execution-handoff.md TASK-010 In-scope ("server-side refusal of every listing action for an account that is not an approved lister of a listing role") and AC1 (landlord-only account refused "when they call the listing routes directly"); TASK-012 AC6 (landlord approves or refuses a listing); TASK-013 In-scope and AC5 (the landlord account marks a go-between's listing rented).
- Problem: Read literally, the TASK-010 rule refuses the landlord-only account's approve, refuse and mark-rented actions, which TASK-012 and TASK-013 require.
- Why it matters: The planner must decide which routes the rule covers. A too-wide rule breaks TASK-012 and TASK-013, and a too-narrow one weakens the T-030 info 10 protection.
- Requested change: Limit the TASK-010 rule to starting and editing a listing as its lister, and list the landlord-only account's allowed actions on listings that name it.

### F-042 - [low] No listing state for a listing the landlord refused
- Where: 07-execution-handoff.md TASK-013 In-scope (states this slice reaches: draft, awaiting landlord, live, in grace, not shown after grace, rented, removed by withdrawal); TASK-012 AC6 ("never becomes ready to publish"); design v011 05-data-and-risk "Home and listing" states.
- Problem: FR-028 (4) makes a refused listing final, but neither the packet nor the design names its state. The packet also uses "ready to publish" and "not shown after grace", which are not in the design's list ("hidden" may be meant).
- Why it matters: A small data-model choice is left to the planner, and the tester's "exact states" checks depend on it.
- Requested change: Name the state a landlord-refused listing takes, for example the design's "removed" with a reason. Map "ready to publish" and "not shown after grace" to design states, or say they are new states added within this slice.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed in readiness-006 on the SLICE-001 packet. SLICE-001 is parked unchanged and is not in this candidate. |
| F-002 | 001 | fixed | As F-001. No measuring item is in this candidate (DEC-014, DEC-015). |
| F-003 | 001 | fixed | As F-001 (Q-127, Q-160). |
| F-004 | 001 | fixed | As F-001 (Q-128). |
| F-005 | 001 | fixed | As F-001 (Q-129). |
| F-006 | 001 | fixed | As F-001 (Q-130). |
| F-007 | 001 | fixed | As F-001. |
| F-008 | 001 | fixed | Clean-tree-policy cites Q-125 with its receipt. |
| F-009 | 001 | fixed | The shallow clone and refs are stated, and confirmed in the clone at 691d7e8. |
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
| F-025 | 006 | fixed | R-A answered (Q-161). The same pattern holds for R-B, R-C, R-D and R-E. |
| F-026 | 006 | fixed | Trial paths are pinned byte-for-byte to Base-sha (TASK-010 AC7, TASK-013 AC7). |
| F-027 | 006 | fixed | Q-162 answered. |
| F-028 | 007 | fixed | Q-170 (per listing) is applied. The landlord ID check is per listing in TASK-012. |
| F-029 | 007 | fixed | Q-171 is applied, by analogy, to the landlord ID check (one decision, a reason when refusing, no state for each document, TASK-012 AC4). |
| F-030 | 007 | fixed | R-B and R-C are answered (Q-168, Q-172) and applied to the landlord check (TASK-012 AC2). |
| F-031 | 007 | fixed | Closed in readiness-008. Not reopened. |
| F-032 | 007 | fixed | Closed in readiness-008. The marker check also runs on a landlord's new ID upload (TASK-012 In-scope, AC5). |
| F-033 | 007 | fixed | The renter-role run of VER-025 stays with SLICE-004. The no-subscription check is TASK-013 AC4. |
| F-034 | 008 | fixed | Delivery v005 SLICE-014 links FR-024, NFR-008 and RISK-106, no longer marks RISK-106 not applicable, and lists VER-040 and VER-051 for the landlord check. MANIFEST.md A-002 records this. |
| F-035 | 008 | fixed | Delivery v005 SLICE-014 records that the removed-person check already runs on landlord-only sign-ups (T-031). This packet runs it again on a re-uploaded landlord ID (TASK-012 AC5). |
| F-036 | 008 | withdrawn | It concerned the TASK-009 walk-through of handoff v008, which is invalidated. SLICE-013 is done, and A-002 passed the point to its building planner. TASK-013's walk-through in this packet names its steps consistently. |
