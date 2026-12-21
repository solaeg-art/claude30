# Review - readiness pass 038

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 038
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v044
Candidate-hash: sha256:30a51f9164546600cb12ecf0be67d44694ebbb3ce51d4f431cd18f2234d88f6b
Inputs: .discovery/I-002/baselines/handoff/v044/MANIFEST.md and artifacts/07-execution-handoff.md in full (391 lines); the bundle's decision files by name and hash only. Parent baselines read in part to check traceability: delivery v015 06-delivery-map.md lines 10 to 99 (preface), 355 to 393 (TASK-032's own step), 500 to 674 (Now, Next, Dependencies and decoupling, SLICE-009 to SLICE-014 records), 805 to 949 (questions, notes for the lead, Readiness); design v024 adr/ADR-007.md in full; 04-system-design.md "Deployment" (425 to 474), "Money rules" (549 to 670), flows 7, 8, 10, 16, 17, "Capacity" (1074 to 1113), "Rollout", "Order of edits to shared files", "Rollback" (1170 to 1321), "Spikes placed" (1408 to 1418), "Notes for the lead" (1560 to 1584); 05-data-and-risk.md VER-206, VER-207, VER-209, VER-210, VER-220 and RISK-207, RISK-209, RISK-211, RISK-213; requirements v029 02-requirements.md FR-008 and VER-008. From .discovery/I-002/MANIFEST.md: Status (lines 9 to 18), Repository (35 to 39), Baselines (55 to 59, 168 to 174), approval rows 192, 195 and 225 to 233, questions Q-175, Q-176, Q-178, Q-182, Q-187, Q-194 to Q-196, Risks table (493 to 539), state rows 935 to 947. Charter .discovery/_toolkit/roles/independent-challenger.md; CLAUDE.md; .discovery/pex.config; the review template; earlier pass reviews/readiness-037.md in full. Not checked, because I have no shell: the aggregate hash itself (I matched it against MANIFEST row 174, line 18 and the dispatch only), the bundle file hashes, the clean tree and Base-sha 6e2c3a8 in the execution clone, the 52-path drift list, CI run 49420002058, and the content of `docs/runbooks/restore.md` at 6e2c3a8 (I did not read the execution repository). Handoff v043 (withdrawn, row 173) had no readiness pass, so it has no findings to close. The dispatch held no drafts or author reasoning. The packet's preface (lines 10 to 39) is part of the frozen candidate; I checked its claims against the packet body, the parents and MANIFEST rather than taking them as given.
Verdict: READY WITH ACCEPTED RISKS
Residual-risks: RISK-006, RISK-014, RISK-207, RISK-209, RISK-211, RISK-213

v044 is a new packet: SLICE-011 (komy's Claude month and the money ledger) became the Now slice at komy's Gate 5 reopen of 2026-12-15T02:19:11Z, design v024 (restore runbook block, approved 02:32:20Z) and delivery v015 (approved 02:39:50Z) are its parents, and v044 was frozen at 02:52:01Z, after both. A planner could fill the Goal, scope, constraints, permissions and criteria of TASK-035 to TASK-040 without making a business or architecture decision himself. This pass raises four new findings, none of which leaves the planner guessing. F-110 (medium) is about the risk record: the packet says RISK-207 is a residual risk komy accepted, but MANIFEST holds no acceptance for it, and its wording does not cover the restore runbook. F-111 to F-113 (low) are three places where the packet narrows or departs from delivery v015's wording, and komy should see those departures when deciding. I list RISK-207 as a residual risk because it still needs komy's own acceptance. This review approves nothing and accepts no risk. The decision on v044 is komy's.

## What was checked and holds

- **Candidate and parents.** MANIFEST row 174 lists handoff/v044 as the candidate with this hash, and line 18 and state row 947 agree. The bundle names requirements v029, design v024 and delivery v015 (bundle MANIFEST lines 7 to 9). They have the same hashes as packet lines 43 to 45 and MANIFEST rows 171 and 172, and all three are approved (rows 232 and 233). Packet lines 105 to 107 cite those approvals with receipts and roles. Base-sha 6e2c3a8 appears in the packet header, the Repository section and MANIFEST line 37.
- **Shape.** Six tasks with 4, 7, 7, 7, 6 and 6 criteria. Each task traces to SLICE-011, its requirements and ADRs, and its verification. Every criterion names input, observable output, environment, fixtures, tolerance, method and evidence owner. Blocking questions: none (line 81). The packet gives no estimates and names no source file to create. The paths it does name are the allowance (`tests/conftest.py`), the design's shared file (`docs/runbooks/restore.md`) and the evidence locations.
- **Money rules carried as designed.** TASK-036 to TASK-038 carry ADR-007 (1), (2), (3) outside a harm pause, (5) and (6), plus design "Money rules" and flows 7, 10, 16 and 17. Delegated choices are left as delegated: layout, precision, the job's inner scheduling, and how the re-sizing step runs. For that last one, S5 applies if it would need a deploy file or a runbook. S12 sends any money rule that cannot be built as written back to Gate 4 and forbids loosening one. I re-worked TASK-036 AC1 and AC2 against FR-008's Example, and they match (105 refused; 82 passes; 63 recorded with 1 and 6 released). I also re-worked TASK-037 AC2 against VER-008's Claude 7-day fixture with R's Confirm moved outside the harm pause. Every amount holds: 79/18, then 84/12, 89/6, 89/0 after Q's release, 92/6, then 104 refused, 97/0, 103 refused, and finally 6 on 2 July.
- **Readings confirmed.** The packet builds 59 (b) and 59 (d) (Q-196) and readings 64 (a) to (f) (Q-195, line 87) as written, and both are answered in MANIFEST (rows 432 and 433). The late-confirmer English line is FR-008's proposal (TASK-037 Delegated-choices).
- **Restore block (TASK-040) follows design v024 "Rollback".** It keeps the place (after step 4, directly before step 5's line) and the first line (switch off or confirmed off). The next line says steps (2) to (7) run once step 5 has started the worker and web. Steps (2) to (7) keep their content, and the parts of step (2) for later slices go in as worded. The proof is the `git diff` check. S14 stops the task if the "## Restore" list at its head is not the six steps or if a line would move. The order is never re-read from ADR-015, as delivery v015 Packet-watch requires (line 637).
- **SPIKE-011 (TASK-035).** It matches "Spikes placed" and "Deployment" Keys: a closed copy, a key komy creates and deletes, no key in any output (AC3, with the redaction rule), the 95-of-100 question, and step 1 timing including cut-plan submits (Q-182). A failure stops at S13 and goes to komy through Gate 4. Execution never chooses the fallback.
- **Kept tests and the allowance.** Lines 134 to 147 keep every Base-sha test byte-identical. The only exception is added lines in `tests/conftest.py`, whose single fixture purpose is stated. The sponsor's allowance is to be recorded at authorisation (line 108), and S1 stops any earlier change. The constraint that a farmer with room sees no change is stated (line 142).
- **Base and drift.** The single merge since b44fb93 (pull request 47, TASK-034) is assessed as packet-only. Its effects carried in are the kept tests, the three wording lines and the "money ledger" name kept apart from `apps/ledger/`. S7 covers any further drift, and the hosted-copy hold is restated (line 50, S11).
- **Out-of-scope explicit** (lines 97 to 101 and each task's Out-of-scope). Approvals and standing approvals are stated (lines 108 and 109). The residual-risk list (line 111) equals delivery v015's SLICE-011 risk links (line 632). F-110 covers the one problem with it.

## Findings

### F-110 - [medium] RISK-207 is listed as accepted by komy, but MANIFEST records no acceptance of it, and its current wording does not cover the restore runbook
- Where: .discovery/I-002/baselines/handoff/v044/artifacts/07-execution-handoff.md "Approvals and residual-risk acceptance", line 111 (RISK-207); design v024 05-data-and-risk.md RISK-207 (lines 463 to 471); MANIFEST.md "Risks" (lines 493 to 539) and approval rows 192 and 195.
- Problem: The packet says its listed risks are "accepted by komy as risk-owner for their current wording (MANIFEST.md 'Risks' ...)". It describes RISK-207 as "the runbook block is placed by the design and merges after I-001's test". MANIFEST's Risks table has no RISK-207 row, and the design v005 and v006 approvals record "RISK-207 has no residual". RISK-207's current wording names the front page, menu, style file, job list, settings and inventory check, and its treatment covers only those. It does not mention `docs/runbooks/restore.md`, which design v024 added to the shared-files list. So the packet's description of RISK-207 is not the risk's wording. The exposure this packet actually carries (I-001 and I-002 both editing the restore runbook) has no human acceptance on record.
- Why it matters: The charter requires residual risks to be named with their human acceptance owner, and an acceptance can only be cited when MANIFEST holds it. komy would be authorising a packet that claims an acceptance never given, for an overlap the risk's own text does not describe.
- Requested change: Before or at authorisation, either (a) komy accepts RISK-207 through `pex.sh risk accept`, with the runbook overlap and its treatment (design v024 "Rollback" placement, S14, and TASK-040's merge condition) put to them in plain words, or (b) the packet stops citing RISK-207 as an accepted residual risk and states its basis ("no residual", treated by ADR-018 and "Rollback"). Either way, RISK-207's missing runbook wording should go to the next design reopen.

### F-111 - [low] Parts of VER-220 (5) and VER-008 that the packet leaves to SLICE-014 are not on SLICE-014's record
- Where: 07-execution-handoff.md TASK-039 Out-of-scope (the "held until resume" split, line 333) and TASK-037 AC2 (the harm-pause parts of VER-008's fixture "are SLICE-014's, VER-220 (4)", line 275); delivery v015 SLICE-011 Actor-outcome and Verification (lines 635 and 636) and SLICE-014 Includes and Verification (line 670).
- Problem: Delivery v015 gives SLICE-011 komy's page with set-asides split into "unconfirmed ..., kept and held", and assigns VER-220 (5) to SLICE-011. VER-220 (5) includes the "held until resume" split and RISK-226's never-revisited kept plans after a resume. The packet sensibly moves those parts to SLICE-014, since nothing is held before the harm pause exists. But SLICE-014's record lists only VER-220 (4) and no page section. The same applies to VER-008's full fixture: R's press during a harm pause, the held-result fixture and the kept-then-noticed fixture. VER-008 is assigned only to SLICE-011, and this packet runs it without the harm pause. VER-220 (4)'s "reproduce the amounts of VER-008" in SLICE-014 likely covers it, but no record says so.
- Why it matters: Nothing in this packet makes the planner guess. The risk is that the held split on komy's page, and the harm-pause half of VER-008, fall between two slices and are never built or verified.
- Requested change: Record these as a named carry to SLICE-014's packet (the held split and RISK-226 display of VER-220 (5), and VER-008's harm-pause fixture parts), in this packet's "What this slice does not build" or in the next delivery update, so that SLICE-014's Gate 6 picks them up. No change to TASK-039's or TASK-037's criteria is needed.

### F-112 - [low] TASK-040's merge hold is a new constraint; the packet's reason for it misreads delivery v015, and its consequence for SLICE-012 is not put to komy
- Where: 07-execution-handoff.md line 84 ("Delivery v015 sets no merge timing of its own for SLICE-011"), line 50, S4, Task order item 3; delivery v015 SLICE-011 Includes ("Rollout and rollback: as SLICE-009") and SLICE-009 Includes ("each task merged to main as it passes (Q-176)"); Dependencies row "SLICE-011 restore steps" (line 593, "whichever initiative merges second keeps the other's lines").
- Problem: Delivery's SLICE-011 rollout inherits SLICE-009's "merged to main as it passes". Its runbook row and design v024 "Place in the file" cover either merge order with I-001. So "Join after day 8" for TASK-040 is a constraint added at the lead's instruction, not a gap in delivery. The packet does ask komy to confirm it at authorisation. But it does not say that SLICE-011 "is finished when TASK-040 has merged" (line 170), and with `wip_active_slices=1` SLICE-012 cannot become Now until I-001's 8-day test ends. komy's reopen was "Start the picture budget now".
- Why it matters: komy confirms a merge timing without seeing that it may hold up the picture budget slice they asked to start.
- Requested change: At authorisation, put TASK-040's merge timing to komy as a choice with this consequence stated, and correct the statement that delivery sets no merge timing. The packet already isolates the change to S4 and TASK-040.

### F-113 - [low] The packet runs SPIKE-011 beside the building tasks, while delivery v015 says the slice starts with it and places the account set-up before Gate 6
- Where: 07-execution-handoff.md line 85 and Task order (line 171, "blocks no building task"); delivery v015 Now heading ("Starts with SPIKE-011"), SLICE-011 Includes ("SPIKE-011 first"), "For the lead" line 844 ("SPIKE-011's account set-up still comes before Gate 6"); Dependencies row "SLICE-011 money settings" (line 592); design v024 "Spikes placed" (SPIKE-011 "When: before ... money settings are fixed").
- Problem: Delivery's decoupling row and the design's "When" support building on the estimated most-costs before SPIKE-011 has run. The packet's reading is defensible. But delivery's own wording ("first", "before Gate 6") points the other way, and the packet does not mention this or reconcile it. A failed SPIKE-011 goes through Gate 4 (ADR-006 fallbacks) and could change most-costs after TASK-036 to TASK-040 are built (S13).
- Why it matters: This is an ordering choice with a rework exposure that komy approved in different words. It should not pass silently.
- Requested change: At authorisation, tell komy that SPIKE-011 runs beside the building work rather than first, cite the decoupling row as the basis, and name the rework exposure if it fails. Alternatively, record that the account set-up has already happened.

### Observations (builder or lead settles; not findings)
- O-19. The `tests/conftest.py` autouse fixture "gives every test a made-up exchange rate". The rate lives in the platform database (design "Containers"), so a fixture that writes it for every test would also touch tests that have no database access. The planner has to scope it so those tests are not broken. The packet's "If kept tests cannot pass with this addition alone, S1" covers a failure. It is an implementation choice, not a gap.
- O-20. TASK-037 AC5 and AC6 cite VER-220 (6) and (7) for the Claude pot, beyond delivery's "(1) to (3) and (5)". No slice record carries (6) or (7), and they test ADR-007 (6) and the cap invariant this slice builds, so adding them fills a delivery gap rather than inventing scope.
- O-18 (readiness-037) is settled by the merged T-054: TASK-034 added three wording keys without changing `tests/test_planner_task031.py` (packet line 68). The same practice applies to this packet's two new keys, and S10 still covers it.
- O-17 (readiness-037) concerned TASK-034, which is delivered. It no longer applies.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).
> Closures for F-001 to F-109 stand as readiness-037 recorded them. Findings
> about tasks built under earlier packets stay closed: those tasks are
> delivered and v044 reopens none of them. TASK-032 is outside this packet
> (delivery v015 "The hosted step: TASK-032"); its approved v042 text stands
> as its contract, and this packet keeps the hosted-copy hold (line 50, S11).
> Line references below are to v044.

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | As readiness-037 recorded. |
| F-002 | 001 | fixed | Prohibited-paths restated for 6e2c3a8 (line 51). |
| F-003 | 001 | fixed | As readiness-037 recorded. |
| F-004 | 001 | fixed | As readiness-037 recorded. |
| F-005 | 001 | fixed | As readiness-037 recorded. |
| F-006 | 001 | fixed | As readiness-037 recorded. |
| F-007 | 001 | fixed | As readiness-037 recorded. |
| F-008 | 001 | fixed | TASK-032's Rollback stands in its v042 text; TASK-032 is outside this packet. Each v044 task has a Rollback. |
| F-009 | 001 | fixed | As readiness-037 recorded. |
| F-010 | 002 | fixed | S10 carried and extended for the money ledger (line 128). |
| F-011 | 003 | fixed | As readiness-037 recorded. |
| F-012 | 003 | fixed | As readiness-037 recorded. |
| F-013 | 004 | fixed | As readiness-037 recorded. |
| F-014 | 004 | fixed | Q-097 in prose (line 102). |
| F-015 | 005 | withdrawn | As readiness-006 recorded. |
| F-016 | 005 | withdrawn | Superseded by F-017. |
| F-017 | 006 | fixed | As readiness-037 recorded. |
| F-018 | 006 | fixed | As readiness-037 recorded. |
| F-019 | 007 | fixed | As readiness-037 recorded. |
| F-020 | 007 | fixed | As readiness-037 recorded. |
| F-021 | 007 | fixed | As readiness-037 recorded. |
| F-022 | 008 | withdrawn | As readiness-009 recorded. |
| F-023 | 009 | withdrawn | As readiness-010 recorded. |
| F-024 | 010 | withdrawn | As readiness-011 recorded. |
| F-025 | 010 | fixed | As readiness-037 recorded. |
| F-026 | 011 | fixed | As readiness-037 recorded. |
| F-027 | 012 | fixed | As readiness-037 recorded. |
| F-028 | 012 | fixed | As readiness-037 recorded. |
| F-029 | 013 | fixed | As readiness-037 recorded. |
| F-030 | 013 | fixed | TASK-032's v042 text (planner stays on) stands; TASK-032 is outside this packet. |
| F-031 | 013 | fixed | As readiness-037 recorded. |
| F-032 | 013 | fixed | TASK-032's v042 AC7 stands; TASK-032 is outside this packet. |
| F-033 | 014 | fixed | As readiness-037 recorded. |
| F-034 | 014 | fixed | As readiness-037 recorded. |
| F-035 | 014 | fixed | As readiness-037 recorded. |
| F-036 | 015 | fixed | As readiness-037 recorded. |
| F-037 | 015 | fixed | As readiness-037 recorded. |
| F-038 | 015 | fixed | As readiness-037 recorded. |
| F-039 | 016 | withdrawn | As readiness-017 recorded. |
| F-040 | 016 | withdrawn | Superseded by F-047. |
| F-041 | 017 | fixed | As readiness-037 recorded. |
| F-042 | 017 | fixed | As readiness-037 recorded. |
| F-043 | 017 | fixed | As readiness-037 recorded. |
| F-044 | 017 | fixed | As readiness-037 recorded. |
| F-045 | 017 | fixed | As readiness-037 recorded. |
| F-046 | 017 | fixed | S5 carried (line 123). |
| F-047 | 017 | fixed | TASK-032 waits for the recorded end of I-001's 8-day test (lines 91, 92, 172; S11 line 129). |
| F-048 | 017 | fixed | As readiness-037 recorded. |
| F-049 | 018 | fixed | As readiness-037 recorded. |
| F-050 | 018 | withdrawn | Superseded by F-056. |
| F-051 | 018 | withdrawn | Superseded by F-057. |
| F-052 | 018 | withdrawn | Superseded by F-058. |
| F-053 | 018 | withdrawn | Superseded by F-059. |
| F-054 | 019 | fixed | As readiness-037 recorded; no RISK id, so not accepted-risk. |
| F-055 | 019 | fixed | As readiness-037 recorded. |
| F-056 | 019 | fixed | As readiness-037 recorded. |
| F-057 | 019 | fixed | As readiness-037 recorded. |
| F-058 | 019 | fixed | As readiness-037 recorded. |
| F-059 | 019 | fixed | As readiness-037 recorded. |
| F-060 | 020 | fixed | As readiness-037 recorded. |
| F-061 | 020 | fixed | As readiness-037 recorded. |
| F-062 | 020 | fixed | As readiness-037 recorded. |
| F-063 | 020 | fixed | As readiness-037 recorded. |
| F-064 | 020 | fixed | As readiness-037 recorded. |
| F-065 | 020 | fixed | As readiness-037 recorded. |
| F-066 | 021 | fixed | As readiness-037 recorded; no RISK id, so not accepted-risk. |
| F-067 | 021 | fixed | As readiness-037 recorded. |
| F-068 | 021 | fixed | As readiness-037 recorded. |
| F-069 | 022 | withdrawn | As readiness-029 recorded. |
| F-070 | 022 | withdrawn | As readiness-029 recorded. |
| F-071 | 023 | withdrawn | As readiness-029 recorded. |
| F-072 | 023 | fixed | As readiness-037 recorded. |
| F-073 | 023 | fixed | As readiness-037 recorded. |
| F-074 | 023 | fixed | As readiness-037 recorded. |
| F-075 | 023 | fixed | As readiness-037 recorded. |
| F-076 | 023 | fixed | Reading before merge for the two new lines (line 93; S4 line 122; TASK-036 AC6; TASK-037 AC7). |
| F-077 | 023 | fixed | As readiness-037 recorded. |
| F-078 | 024 | fixed | As readiness-037 recorded. |
| F-079 | 024 | fixed | As readiness-037 recorded. |
| F-080 | 024 | fixed | As readiness-037 recorded. |
| F-081 | 024 | fixed | As readiness-037 recorded. |
| F-082 | 025 | fixed | As readiness-037 recorded. |
| F-083 | 025 | fixed | As readiness-037 recorded. |
| F-084 | 025 | fixed | As readiness-037 recorded. |
| F-085 | 025 | fixed | As readiness-037 recorded. |
| F-086 | 026 | fixed | As readiness-037 recorded. |
| F-087 | 026 | fixed | As readiness-037 recorded. |
| F-088 | 026 | fixed | As readiness-037 recorded. |
| F-089 | 027 | fixed | As readiness-037 recorded. |
| F-090 | 027 | fixed | As readiness-037 recorded. |
| F-091 | 027 | fixed | As readiness-037 recorded. |
| F-092 | 028 | withdrawn | As readiness-029 recorded. |
| F-093 | 028 | withdrawn | As readiness-029 recorded. |
| F-094 | 029 | withdrawn | As readiness-030 recorded. |
| F-095 | 029 | withdrawn | As readiness-030 recorded. |
| F-096 | 029 | withdrawn | As readiness-030 recorded. |
| F-097 | 030 | fixed | This packet's test changes need a new sponsor allowance (line 108). |
| F-098 | 030 | fixed | As readiness-037 recorded. |
| F-099 | 030 | fixed | As readiness-037 recorded. |
| F-100 | 030 | fixed | As readiness-037 recorded. |
| F-101 | 030 | fixed | The preface (lines 10 to 39) names v042 as invalidated and why, the slice, the parents, what is delivered and what this packet adds, and keeps earlier drafts for the record. |
| F-102 | 030 | fixed | The packet's risk list (line 111) matches delivery v015's SLICE-011 links (line 632); the acceptance problem with one of them is F-110. |
| F-103 | 030 | fixed | As readiness-037 recorded. |
| F-104 | 032 | fixed | Hosted-copy hold restated (line 50), S11 (line 129). |
| F-105 | 032 | fixed | Reading before merge carried (line 93; S4; TASK-036 AC6; TASK-037 AC7). |
| F-106 | 032 | fixed | The Delivery-baseline cites delivery v015 with its hash and komy's 02:39:50Z approval (lines 45, 107; MANIFEST rows 172, 233). |
| F-107 | 032 | fixed | A new sponsor allowance is needed before any listed test change (line 108, S1). |
| F-108 | 034 | fixed | TASK-028 delivered under v041; not reopened. |
| F-109 | 034 | fixed | TASK-025 delivered under v041; not reopened. |

Verdict: READY WITH ACCEPTED RISKS
