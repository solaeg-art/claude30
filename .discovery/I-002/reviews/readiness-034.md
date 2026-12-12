# Review - readiness pass 034

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 034
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v038
Candidate-hash: sha256:2896e10b361b0ebf3feda382da62edbc63afa2d459314e9c41d80a443c1803aa
Inputs: .discovery/I-002/baselines/handoff/v038/MANIFEST.md and artifacts/07-execution-handoff.md in full (447 lines); the bundle's decision files by name and hash only. The parent baselines the packet cites, read in part to check traceability: requirements v029 02-requirements.md (FR-005, FR-016, VER-027, RISK-012, RISK-013, the roadmap rows, the "Kinds of number" table rows 1641 and 1657); design v017 ADR-004 and ADR-011 in full, 05-data-and-risk.md VER-214 (7), and the decision file titles; delivery v010 06-delivery-map.md lines 112 to 309 (Done, Now, the dependency table, SLICE-009 and SLICE-010 records). From .discovery/I-002/MANIFEST.md: baseline rows 140 to 156, approval rows 158 to 204, the Q-090 and Q-178 to Q-190 rows, the Risks table, and state rows 830 to 853. Requirements review requirements-028.md (F-090, F-091), because the v029 approval leaves them open. To check the packet's drift claim about T-044: .agent-pipeline/tasks/T-044.md and evidence/T-044-colours/sitting.md; the "1935 passed, 6 skipped" figure in .agent-pipeline/tasks/T-042.md; and, in the read-only clone, `.git/HEAD`, `refs/heads/main`, `refs/remotes/origin/main` (both 4aedfda162c7060d8fceaf153cb6adaf61380595) and apps/planner/models.py (counters live in `apps/planner`). Charter .discovery/_toolkit/roles/independent-challenger.md; CLAUDE.md; .discovery/pex.config; earlier pass reviews/readiness-033.md in full, for the closure table and the format. Not checked, because I have no shell: the aggregate hash, any `git diff` or `git log`, the clean tree, and CI run 49035867757. That run id appears nowhere outside the packet. Its "1935 passed, 6 skipped" equals T-042's CI on 02cb269, which is plausible, since T-044 added no test. A search result listed `.discovery/I-002/drafts/07-execution-handoff.md`. I did not open it. I did not read I-001's records.
Verdict: NOT READY
Residual-risks: none (verdict is NOT READY). For the record, the packet's list at line 81 matches delivery v010's SLICE-010 links: RISK-001, RISK-002, RISK-003, RISK-004, RISK-005, RISK-007, RISK-008, RISK-010, RISK-011, RISK-012, RISK-016, RISK-019, RISK-201, RISK-203, RISK-208, RISK-219, RISK-220, RISK-223, RISK-224. komy accepted each as risk-owner (MANIFEST "Risks"; RISK-208 in its v017 wording). See F-108 on RISK-013.

NOT READY. v038 is a new packet for SLICE-010 (TASK-025 to TASK-032) on a new base, 4aedfda. Most of it is sound:
- the parents, approvals and base;
- the T-044 drift assessment;
- the hosted-copy hold and the stops;
- the test-change list and the sponsor's allowance;
- the spike gate.

One medium gap blocks it. Step 2's roadmap is where FR-016 says the farmer's experience answer changes the wording and learning steps, and where the tables' brooding, warmth and timing rows reach the roadmap. Neither the packet nor delivery v010 carries FR-016, VER-027 or RISK-013 for step 2 (F-108). A planner reading only the packet would build a roadmap that ignores those answers. There is also one low finding (F-109). This review approves nothing and accepts no risk. The decision on v038 is komy's.

## What was checked and holds

- **Candidate, parents and order.** MANIFEST row 156 lists handoff/v038 as the candidate with this hash. Rows 152, 154 and 155 show requirements v029, design v017 and delivery v010 approved, and their hashes match the bundle MANIFEST and packet lines 20 to 22. The approval rows (202 to 204) match packet lines 76 to 78: who approved, in which capacities, at what time, and with which receipts. State rows 834 to 853 show the order: v037 invalidated, Gate 2, 3, 4 and 5 rework, then v038 frozen at 23:28:18Z. The bundle carries the decision files the slice's fixed decisions name: DEC-002, 003, 007, 008, 011, 012, 014, 016, 022, 024, 025, 031, 033 and 037. The ones it does not carry concern pictures, the money pot, daily limits and VER-039. Those are later slices.
- **Base and drift.** Clone `main` and `origin/main` are both 4aedfda, as the packet says. T-044's record bears out the packet's account:
  - CSS only, inside the four planner pages' `<style>` blocks, +66/-0;
  - no shared partial, Python, migration or test changed;
  - komy's direct approval;
  - the sitting record: no migration, no setting changed, update end 23:14:36Z, I-001's day 0 moved after it.

  The "packet-only" assessment (lines 37 to 49) holds. Delivery v010 asks for drift since 5407f99 to be assessed before approval (its SLICE-010 Packet-watch), and this assessment does that. The three effects carried forward are reasonable: weights measured at this base, the print check in TASK-029, and the colour rules as a delegated style choice. The base CI run itself I could not check.
- **Q-178 and the hosted copy.** Merges happen task by task (Clean-tree-policy, S4, Task order). The hosted-copy hold runs from TASK-025 to TASK-032's sitting, names T-044-like owner requests, and has its own stop (S11). TASK-032 waits for the I-001 lead's record that the 8-day test has ended, or komy's written window (TASK-032 Constraints and AC1). This matches delivery v010's dependency rows 272 and 273, and is stricter than "an open I-001 window".
- **The spike.** TASK-025 runs first. Nothing else starts until komy says yes. The fallback and the return to Gate 3 (S12, AC4) match delivery v010 and ADR-011 (6). The drawing inputs and named parts match ADR-011 (1) and (3).
- **v029 and v017 carried to step 1 (TASK-026).** The packet carries:
  - the ordinal rule with Q-184's and Q-185's examples (AC1);
  - the allow-list review with "once" and "at once" (AC2, ADR-004 (3a));
  - the refusal reason in ADR-004's fixed order (AC1);
  - the rebuilt NFR-006 set and its sizes (Constraints, AC2);
  - the label fixtures, word for word as VER-214 (7) (AC3);
  - the step 1 flag placement with Q-190 (AC4);
  - Q-179 confined to the two Swahili entries (AC5, DEC-031).

  requirements-028 F-091 (open, low) is answered by design v017. ADR-004 (4) puts word-list refusals under "a listed word or phrase". VER-039 is SLICE-015 (line 58).
- **Tests and the sponsor.** The kept, changed and removable test lists (lines 102 to 121) agree with S1 and S10 and with delivery v010's carry-overs. The new allowance is required before any listed change (line 79, S1). Counters live in `apps/planner`, so the step 2 count needs no prohibited path.
- **Shape.** Each task has 6 or 7 criteria and traces to SLICE-010, to requirements and to verification. Each criterion names an environment, fixtures, a tolerance, a method and an evidence owner. Blocking questions: none. Every Q-178 to Q-190 answer has a MANIFEST row, and Q-187 is open and non-blocking with the risk-owner. The packet names no source files and gives no estimates.

## Findings

### F-108 - [medium] Step 2's roadmap does not carry FR-016 (experience, brooding and warmth) or RISK-013, so the planner would build it without them
- Where: artifacts/07-execution-handoff.md TASK-028 (In-scope, Fixed-decisions, AC2, AC3), TASK-027 (Links), the residual-risk list at line 81. The parent gap is delivery v010 06-delivery-map.md line 123 ("SLICE-009 … is the only slice that links … FR-016 … RISK-013") and the SLICE-010 record (line 301), whose Links and Not-applicable both leave out FR-016, VER-027 and RISK-013.
- Problem:
  - Requirements v029 FR-005 says step 2 "reflects the four extra answers (FR-016)".
  - FR-016 says experience "changes only the roadmap's wording and learning steps, never a number". It also says that for day-old chicks, or young birds with power "none", the brooding corner, the warmth method and how long it lasts come only from the tables.
  - The roadmap exists only on step 2 (FR-002 line 1868; FR-005 (e)). The tables row at requirements line 1641 puts "brooding corner, warmth period, roadmap timings" in the fixed tables.
  - The experience clause can therefore be met and checked only in SLICE-010. No slice or task carries it:
    - TASK-028 lays out the roadmap "per bird type" with planner-written step numbers (In-scope, AC2), but never says that the experience answer, the flock start or power "none" shapes it;
    - no task lists FR-016 or VER-027 (fixtures over every choice of the four answers, experience changing no number, no warmth method the tables do not name);
    - TASK-028 AC3's list of bad kinds leaves out the warmth-method word list that ADR-004 (4) names;
    - RISK-013 (warmth for young chicks causes fire, fumes or chilled birds; high impact), linked to ADR-004 and SLICE-009, is not linked to SLICE-010 or marked not applicable. It drops out of the residual-risk list, though v037 carried it.
- Why it matters:
  - A planner filling Goal, scope and criteria from this packet would build a roadmap that ignores experience and the warmth answers. Or he would have to decide on his own how much of FR-016 step 2 must reflect. That is a business decision the packet is meant to settle.
  - Warmth advice in the roadmap is the RISK-013 hazard. Its treatment relies on the tables-only rule and the check, and no step 2 criterion checks either.
- Requested change: Carry FR-016's step 2 part into the packet, or record that it is deferred, decided by the right owner:
  - (a) Add FR-016, VER-027 (step 2 part) and RISK-013 to the roadmap task. Add a criterion with fixtures over the experience choices, day-old chicks with power "none", and a "not sure" case. It checks that the roadmap's wording and learning steps change with experience and no number does, that every brooding, warmth and timing value equals the tables, that no warmth method the tables do not name appears, and that a step 2 reply naming a warmth method is withheld. Delivery v010 must agree: either the slicer amends it at Gate 5, or the lead confirms the delivery map need not change. komy accepts RISK-013 for this slice as risk-owner (it is already accepted in MANIFEST).
  - (b) Or the lead takes it to komy as product-owner, and the packet then records in writing that the roadmap's FR-016 behaviour belongs to a named later slice. This also changes the delivery map.

### F-109 - [low] TASK-025 adds Swahili part labels but has no reading criterion or reading evidence
- Where: artifacts/07-execution-handoff.md TASK-025 (Verification, Constraints, Documentation, criteria AC1 to AC6).
- Problem:
  - TASK-025 puts Swahili part labels into the wording list (In-scope, AC1). Its Constraints say these "follow the reading rule before merge", and S4 holds the merge until the reading is recorded.
  - But VER-017 is not in its Verification list. No criterion records the reading, and its Documentation leaves out the reading table that TASK-026 to TASK-030 all keep. AC4's Swahili viewing judges whether the drawing appeals. It does not record that each line "reads naturally and says the same".
  - Every other task that adds lines has a VER-017 criterion. TASK-025 has room: 6 of 7.
- Why it matters: TASK-025 is the first merge. The tester and the lead check the ledger, and nothing there shows that the reading S4 requires has happened. It also leaves the standing-approval route (line 61) with nothing to record in this task.
- Requested change: Give TASK-025 the same VER-017 reading criterion and evidence as the other tasks. Or state that AC4's sitting also records the Q-090 reading for the part labels.

### Observations (builder or lead settles; not findings)
- O-8. TASK-028 AC3 calls its list "any v029 bad kind". The list also leaves out the "every month" and "for the 3 years" statements, the first-reach month as payback, profit per month dated too early, and hens laying beyond the tables' period (ADR-004 context and (4)). Siting distance is covered in AC4. The fixtures, "VER-003's bad and good step 2 replies", should carry them, so the list is best read as examples.
- O-9. TASK-026 AC1 names "a number equal to the tables" as the newly refused case. Wrong numbers were refused already, and AC1's fixtures (VER-003's v029 replies) cover both.
- O-10. The standing-approval route for the readings (line 61) lets a task merge before its reading once komy records a new standing approval. S4's "where the Q-090 practice applies" leans on that. Delivery v010 line 194 expects this. The lead should record the approval in each task file before relying on it, as line 61 says.
- O-11. TASK-025 AC1 needs eave and ridge heights, dwarf-wall height and door and footbath sizes as "stored engine outputs". If the base's plan row or tables do not yet hold them, that is S9, not a reason to change the engine (ADR-024 unchanged).
- O-1, O-2, the last two bullets of O-3 (readiness-031), and O-4 to O-7 (readiness-033) concerned SLICE-009 tasks that are now done. They lapse.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).
> Passes 001 to 033 reviewed packets for SLICE-001, SLICE-002 and SLICE-009, now
> invalidated or done (v038 lines 10 to 16; MANIFEST row 149). Closures stand as
> readiness-033 recorded unless noted. Line numbers below are v038's.

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | As readiness-033 recorded; SLICE-001 matter. |
| F-002 | 001 | fixed | As readiness-033 recorded. Prohibited-paths restated for SLICE-010 (line 28). |
| F-003 | 001 | fixed | As readiness-033 recorded. |
| F-004 | 001 | fixed | As readiness-033 recorded; TASK-010 done. |
| F-005 | 001 | fixed | As readiness-033 recorded. |
| F-006 | 001 | fixed | As readiness-033 recorded. |
| F-007 | 001 | fixed | As readiness-033 recorded; SLICE-001 matter. |
| F-008 | 001 | fixed | As readiness-033 recorded. TASK-032 Rollback states the switch-off and the redeploy of 4aedfda (line 432). |
| F-009 | 001 | fixed | As readiness-033 recorded. |
| F-010 | 002 | fixed | S10 carried (line 98). |
| F-011 | 003 | fixed | As readiness-033 recorded; SLICE-001 matter. |
| F-012 | 003 | fixed | As readiness-033 recorded; SLICE-001 matter. |
| F-013 | 004 | fixed | As readiness-033 recorded. |
| F-014 | 004 | fixed | As readiness-033 recorded. Q-097 in prose (line 73). |
| F-015 | 005 | withdrawn | As readiness-006 recorded. |
| F-016 | 005 | withdrawn | Superseded by F-017. |
| F-017 | 006 | fixed | As readiness-033 recorded. |
| F-018 | 006 | fixed | As readiness-033 recorded; TASK-016 done. |
| F-019 | 007 | fixed | As readiness-033 recorded. |
| F-020 | 007 | fixed | As readiness-033 recorded. |
| F-021 | 007 | fixed | As readiness-033 recorded. |
| F-022 | 008 | withdrawn | As readiness-009 recorded. |
| F-023 | 009 | withdrawn | As readiness-010 recorded. |
| F-024 | 010 | withdrawn | As readiness-011 recorded. |
| F-025 | 010 | fixed | As readiness-033 recorded. |
| F-026 | 011 | fixed | As readiness-033 recorded. |
| F-027 | 012 | fixed | As readiness-033 recorded. |
| F-028 | 012 | fixed | As readiness-033 recorded. |
| F-029 | 013 | fixed | As readiness-033 recorded. |
| F-030 | 013 | fixed | The planner stays on after the hosted sitting under the v018 decision (TASK-032 Fixed-decisions, Rollout, AC7). |
| F-031 | 013 | fixed | As readiness-033 recorded. |
| F-032 | 013 | fixed | TASK-032 AC7 checks one end state, "on". |
| F-033 | 014 | fixed | As readiness-033 recorded. |
| F-034 | 014 | fixed | As readiness-033 recorded. |
| F-035 | 014 | fixed | As readiness-033 recorded. |
| F-036 | 015 | fixed | As readiness-033 recorded. |
| F-037 | 015 | fixed | As readiness-033 recorded. |
| F-038 | 015 | fixed | As readiness-033 recorded. |
| F-039 | 016 | withdrawn | As readiness-017 recorded. |
| F-040 | 016 | withdrawn | Superseded by F-047. |
| F-041 | 017 | fixed | As readiness-033 recorded. |
| F-042 | 017 | fixed | As readiness-033 recorded. |
| F-043 | 017 | fixed | As readiness-033 recorded. |
| F-044 | 017 | fixed | As readiness-033 recorded. |
| F-045 | 017 | fixed | As readiness-033 recorded. |
| F-046 | 017 | fixed | As readiness-033 recorded. S5 carried (line 93). |
| F-047 | 017 | fixed | As readiness-033 recorded. TASK-032 now runs only after I-001's 8-day test has ended (lines 56, 150; S11; TASK-032 AC1), so it ends no I-001 run. |
| F-048 | 017 | fixed | As readiness-033 recorded. |
| F-049 | 018 | fixed | As readiness-033 recorded. |
| F-050 | 018 | withdrawn | Superseded by F-056. |
| F-051 | 018 | withdrawn | Superseded by F-057. |
| F-052 | 018 | withdrawn | Superseded by F-058. |
| F-053 | 018 | withdrawn | Superseded by F-059. |
| F-054 | 019 | fixed | As readiness-033 recorded; no RISK id, so not accepted-risk. |
| F-055 | 019 | fixed | As readiness-033 recorded. |
| F-056 | 019 | fixed | As readiness-033 recorded. |
| F-057 | 019 | fixed | As readiness-033 recorded. |
| F-058 | 019 | fixed | As readiness-033 recorded. |
| F-059 | 019 | fixed | As readiness-033 recorded. |
| F-060 | 020 | fixed | As readiness-033 recorded. |
| F-061 | 020 | fixed | As readiness-033 recorded. |
| F-062 | 020 | fixed | As readiness-033 recorded. |
| F-063 | 020 | fixed | As readiness-033 recorded. |
| F-064 | 020 | fixed | As readiness-033 recorded. |
| F-065 | 020 | fixed | As readiness-033 recorded. |
| F-066 | 021 | fixed | As readiness-033 recorded; no RISK id, so not accepted-risk. |
| F-067 | 021 | fixed | As readiness-033 recorded. |
| F-068 | 021 | fixed | As readiness-033 recorded. |
| F-069 | 022 | withdrawn | As readiness-029 recorded. |
| F-070 | 022 | withdrawn | As readiness-029 recorded. |
| F-071 | 023 | withdrawn | As readiness-029 recorded. |
| F-072 | 023 | fixed | As readiness-033 recorded. |
| F-073 | 023 | fixed | As readiness-033 recorded. |
| F-074 | 023 | fixed | As readiness-033 recorded. |
| F-075 | 023 | fixed | As readiness-033 recorded. |
| F-076 | 023 | fixed | The Q-090 reading is carried per task before each merge (line 61; TASK-026 to TASK-030 reading criteria; S4). TASK-025's gap is raised separately as F-109. |
| F-077 | 023 | fixed | As readiness-033 recorded. |
| F-078 | 024 | fixed | As readiness-033 recorded. |
| F-079 | 024 | fixed | As readiness-033 recorded. |
| F-080 | 024 | fixed | As readiness-033 recorded. |
| F-081 | 024 | fixed | As readiness-033 recorded. |
| F-082 | 025 | fixed | As readiness-033 recorded. |
| F-083 | 025 | fixed | As readiness-033 recorded. |
| F-084 | 025 | fixed | As readiness-033 recorded. |
| F-085 | 025 | fixed | As readiness-033 recorded. |
| F-086 | 026 | fixed | As readiness-033 recorded. |
| F-087 | 026 | fixed | As readiness-033 recorded. |
| F-088 | 026 | fixed | As readiness-033 recorded. |
| F-089 | 027 | fixed | As readiness-033 recorded. |
| F-090 | 027 | fixed | As readiness-033 recorded. |
| F-091 | 027 | fixed | As readiness-033 recorded. |
| F-092 | 028 | withdrawn | As readiness-029 recorded. |
| F-093 | 028 | withdrawn | As readiness-029 recorded. |
| F-094 | 029 | withdrawn | As readiness-030 recorded. |
| F-095 | 029 | withdrawn | As readiness-030 recorded. |
| F-096 | 029 | withdrawn | As readiness-030 recorded. |
| F-097 | 030 | fixed | As readiness-033 recorded. The svg-line exception belonged to SLICE-009. SLICE-010's test changes need a new allowance (line 79). |
| F-098 | 030 | fixed | As readiness-033 recorded. |
| F-099 | 030 | fixed | As readiness-033 recorded. |
| F-100 | 030 | fixed | As readiness-033 recorded. |
| F-101 | 030 | fixed | The preface (lines 10 to 16) names v037 as finished and invalidated, and the slice, parents and tasks of v038. |
| F-102 | 030 | fixed | RISK-207 is not linked to SLICE-010 (delivery v010 Not-applicable). The packet's list (line 81) matches the slice's links. |
| F-103 | 030 | fixed | As readiness-033 recorded. |
| F-104 | 032 | fixed | The hosted-copy hold is restated for SLICE-010: TASK-025 to TASK-032's sitting, lead-owned, with I-001, platform fixes and owner requests named (line 27). It has its own stop S11 (line 99) and the check in TASK-032 AC1 that the copy still runs 4aedfda. |
| F-105 | 032 | fixed | The reading before each merge is carried (line 61; S4; TASK-026 AC7, TASK-027 AC7, TASK-028 AC7, TASK-029 AC7, TASK-030 AC6). See F-109 for TASK-025. |
| F-106 | 032 | fixed | The Delivery-baseline line and approval now cite delivery v010 with its hash and komy's 23:17:09Z approval (lines 22, 78; MANIFEST row 204). |
| F-107 | 032 | fixed | v037's sponsor allowance is recorded (MANIFEST row 201). v038 says it covered SLICE-009 only and that a new one is needed before any listed change (line 79, S1). |

Verdict: NOT READY
