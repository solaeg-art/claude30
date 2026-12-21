# Review - design pass 008

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: design
Pass: 008
Reviewer-role: architecture-reviewer
Fresh-context: yes
Candidate: baselines/design/v008
Candidate-hash: sha256:b8ba16ec7521988d6cc93f09a8f1afb67224eea3b01c2cafc7c456468689597d
Inputs: .discovery/I-002/baselines/design/v008/ (MANIFEST.md; adr/ADR-016.md, adr/ADR-014.md and adr/ADR-003.md in full; 04-system-design.md lines 1-409, 488-635, 840-1009, 1140-1159 and 1200-1586, which hold the header, "In plain words", the answers and trace tables, context, containers, contracts, deployment, trust boundaries, the tidy-up, flows 1 to 3, the sequence and state diagrams, the failure table, observability, the shared-style sources register, operational ownership to the end; 05-data-and-risk.md lines 1-200, 370-409 and 490-643, which hold the header, "In plain words", data concepts, classification, retention, "Lineage and quality", backup, the failure-mode rows, requirement risks after design, RISK-209 to RISK-215 and VER-201 to VER-213; searches of v008 for "building team", "copy", "general", "Tidy-up" and the finding ids); .discovery/I-002/baselines/design/v007/MANIFEST.md (to see which files changed); the approved requirements bundle v014 (02-requirements.md FR-009, lines 1187-1201, and VER-009, lines 1686-1690); .discovery/_toolkit/roles/architecture-reviewer.md; .discovery/_toolkit/templates/initiative/REVIEW.md; CLAUDE.md; .discovery/I-002/reviews/design-007.md in full. One read outside the charter's list, at the lead's instruction and only for the hash: .discovery/I-002/MANIFEST.md lines 95-116 (the end of the Baselines table), from which the Candidate-hash above is copied exactly (row "design/v008 ... candidate"). Not read: the platform clone at 8c5f960, so every "designer read at 8c5f960" statement in ADR-016 (2) is taken as written. DEC-018 and every file other than 04, 05, ADR-003, ADR-014 and ADR-016 are byte-identical to v007 (same per-file hashes in both MANIFESTs) and were not re-read.
Verdict: CHANGES_REQUESTED
Residual-risks: none accepted by this review. RISK-210, RISK-213 and RISK-215 changed wording in v008 and are marked Residual: yes; no acceptance against the v008 wording is recorded in the candidate.

## Summary for the lead

What changed from v007 (by the MANIFEST hashes): 04, 05, ADR-003, ADR-014 and ADR-016. Every other file is byte-identical.

What v008 does well:
- DEC-018 Option B is still carried faithfully. The engine, its loader, its tables and the three-band order list stay untouched, and VER-212 (0) still checks it. No human decision is made inside the design. The Option A recommendation and komy's choice are both recorded.
- All ten design-007 findings are answered by number under "Notes for the lead", and both headers now name reviews 005 to 007. This is the first pass in three where the carried low findings (F-042 to F-046) are actually fixed rather than re-raised.
- F-037 is answered well:
  - ADR-016 (2) states what the engine's range and land outcomes depend on.
  - Drift check (8)(i) fails on any new key column or key value.
  - The build probes the full product of fixed-choice answers.
  - The land is probed at its limits with the other side large, in both label orders, and on a 0.5 m grid.
  - The remaining in-between assumption is stated in RISK-215 (3).
- F-038 is answered with the reviewer's suggestion:
  - The unchanged engine is asked one answer at a time.
  - Every shown range is confirmed by the engine just before it is shown.
  - The general lines are gone.
  - The only FR-009 exception (the "no range" line) is stated in the trace row, in ADR-016 and in RISK-215.
- F-040 is answered with the optional relief. A table change that alters no copy number needs no second file. A failed copy check closes new submits only, and ADR-014 excludes it from the switch checks.

**The new problem (F-047, medium).** The one-answer-at-a-time engine ask decides "land refused" only when `inputs_out_of_range` is false on the *submitted* answers. If layers or the budget band is also refused, the land is never judged by the engine, so its line is dropped.

Example on the made-up tables: 3 m by 6 m on flat ground, with 150.5 layers. FR-009 requires a layers line and a land line. v008 shows only the layers line.

This is on the ordinary path, not only on drift:
- The same happens to an old form that sends "under KES 200,000" with land that is too small. FR-009 says that message carries "a line for each other answer that does not fit".
- Each such submit also counts as a "validator and engine disagree" case, because the validator lists the land. So komy gets a false "refusal disagreement" alert on normal traffic, which weakens the one signal RISK-215 relies on.
- VER-009's fixtures do not cover this combination. VER-212 (1) as written ("the validator's list equals the set of answers the engine asks refuse") would fail on its own grid, so the design contradicts its own check.

The fix stays inside Option B (see F-047).

**Smaller items:**
- F-048 (low): several sentences in v008 contradict ADR-016 as it now stands. The copy's contract row still says every table version needs a new copy. "Questions for komy" still mentions "the two general lines". TB-9 says startup "refuses" a wrong copy. One 05 failure row still has the building team releasing. The counter for drift-closed submits is not named. `placement.side` is required by the structure check but its role is not stated.
- F-049 (low): the build test's size is not bounded. The 0.5 m grid may run for each of the 9,216 combinations.

**Items for the lead, not design defects:**
- komy's confirmation of reading (2): when only the validator refuses and the engine would plan, the plan goes ahead (except for an off-list budget).
- RISK-215 acceptance by komy as risk-owner, after F-047 is fixed. Its text must not promise "every answer that does not fit" while the land can be dropped.
- RISK-210 and RISK-213 changed wording again in v008 (the copy's re-check, H-CONSOLE and VER-213). Whether the acceptances of 2026-12-01 carry over is for komy, as the design itself notes.
- This review accepts no risk and approves nothing.

## Findings

### F-047 - [medium] The engine is never asked about the land when another answer is refused, so FR-009's land line is dropped on ordinary submits and a false disagreement is counted and alerted
- Where: ADR-016 Decision (7)(ii) ("the other answers are still judged as below"), (7)(iv) ("The land counts as refused when `inputs_out_of_range` is false on the submitted answers and `rule_plan` raised `RuleOutOfRange`") and (7)(v) ("never an answer only the validator listed"; "Any difference ... adds one"); 04 flow 2a (ii) ("so each other wrong answer gets its line too"), (iv) and (v); 04 "Requirement trace" FR-009 row; 05 "Lineage and quality"; RISK-215 Treatment ("The farmer is told exactly those answers"); VER-212 (1) and (3). Requirement: FR-009 ("Every answer that does not fit gets its line, not only the first"; clause (d) is gated only on length and width fitting; the off-list budget message carries "a line for each other answer that does not fit").
- Problem:
  - The land is judged only when `inputs_out_of_range` is false on the submitted answers. When layers (unreadable, not whole or out of range), an offered band below the lowest, or an off-list budget makes `inputs_out_of_range` true, `rule_plan` never reaches the land check. The land is then never "refused by the engine", and (7)(v) drops the validator's land line.
  - On the made-up tables, 3 m by 6 m on flat and dry ground with 150.5 layers shows the layers line only. "under KES 200,000" with 3 m by 6 m shows the budget-choice line only. FR-009 requires the land line in both cases. The approved exception (a farmer may next see the land line) covers only correcting the length or width.
  - In both cases the validator lists the land and the engine asks do not. (7)(v) therefore counts a disagreement and alerts komy on submits with no drift at all.
  - VER-009's fixtures (17) and (19) pair layers with the length and with the budget, not with the land, so the approved check does not catch this. VER-212 (1) requires the validator's list to equal the engine-ask set over a grid that includes such combinations, so it contradicts flow 2a as written.
- Why it matters:
  - A "must" requirement fails on an ordinary path, not only on drift the checks missed. The farmer is refused twice, which FR-009's "not only the first" exists to prevent.
  - The false alerts would teach komy to ignore "refusal disagreement", which RISK-215's treatment relies on.
  - komy would be asked to accept RISK-215 on "The farmer is told exactly those answers", which is not true here.
- Requested change:
  - Judge the land by the engine whenever the engine asks accept the length and the width, whatever the other answers. One way, within Option B and with the engine untouched: run `rule_plan` with the submitted unit, length, width, ground and other fixed-choice answers, and with fit-set values for layers and the budget band (an offered fit band in place of an off-list one). Count the land as refused when that run raises `RuleOutOfRange`. ADR-016 (2) already states that the land outcome reads no layers or band answer, so this is exact. Say how a `RuleTableGap` in that run is treated.
  - Update flow 2a (iv), ADR-016 (7)(iv), 05 "Lineage and quality" and RISK-215 to match.
  - Add to VER-212 (3) (or (1)) explicit cases where layers is wrong and the land is too small, an offered band below the lowest with the land too small, and an off-list budget with the land too small. Each must show both lines and count no disagreement with the matching copy.

### F-048 - [low] Several sentences contradict ADR-016 as it now stands, and two run-time details are not named
- Where:
  - 04 "Integrations and public contracts", row "Answer-limits copy", Versioning column ("A new version with every new version of the ranges table, `sketch_sizes`, `placement` or `house`"), against ADR-016 (3), which keeps the copy when no copy number changes.
  - 04 "Questions for komy" ("including the 'form could not be read' message and the two general lines"), against ADR-016 Consequences and the wording-list row, which remove the general lines.
  - 04 TB-9 ("Startup check refuses ... the answer-limits copy ... and refuses a copy that disagrees"), against ADR-016 (8), ADR-003 and ADR-014 (a failed copy check closes new submits only and the planner starts).
  - 05 "Failure modes", row "Resume refused" ("Building team releases the re-checked table; komy resumes"). This is one more location of the F-043 pattern that was not in its list.
  - 04 flow 2a (i), "Deployment" and the failure table count drift-closed submits "as turned away". The "Observability" counts list turned-away reasons (each limit, concurrency, harm pause, monthly cap) but name no counter for this one.
  - ADR-016 (8)(i) requires `placement` to have a `side` column, but (2) does not say what `side` does in the land arithmetic, or that it changes nothing (the definitions of L(g) and S(g) use only `row`).
- Problem: The builder and the slicer copy the contract table, TB-9 and the failure rows. Three of them now say something ADR-016 does not.
- Why it matters:
  - A builder following the contract row would force a new copy version on every table change, which is the extra work F-040 removed.
  - A builder following TB-9 might stop the whole planner on a copy mismatch.
  - An unnamed turned-away reason mixes a drift closure into the capacity counts komy reads.
- Requested change:
  - Align the four sentences with ADR-016 (3) and (8) and with Q-082.
  - Name the counter a drift-closed submit adds to (its own turned-away reason, for example).
  - State in ADR-016 (2), as read at 8c5f960, the role of `placement.side` (or that the engine's land outcome does not read it).

### F-049 - [low] The build drift test's size is not bounded, and the scope of the 0.5 m land grid is ambiguous
- Where: ADR-016 (8)(iii) ("Build test: for every combination ... 9,216 combinations" followed by "In the build test only, every land on a 0.5 m grid from the shown smallest land up to the ranges' largest values makes a plan"); VER-212 (1) and (2); 05 "Lineage and quality".
- Problem:
  - It is not stated whether the grid runs once per unit and ground or once per combination. ADR-016 (2) says the land outcome reads only the unit, length, width and ground.
  - On the made-up tables, per-combination use would be about 765 lands per ground, times 9,216 combinations, plus VER-212 (1)'s length, width and layers grid for each combination. That is millions of engine runs per build, with no stated time limit.
- Why it matters: A build test that is too slow invites the builder to cut it ad hoc, which would weaken exactly the coverage F-037 asked for.
- Requested change:
  - State the grid's scope. Per unit and ground is enough, given ADR-016 (2) and check (8)(i).
  - State a time bound for the build drift test, or say which parts may be sampled and which must be exhaustive.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed in pass 002. Flow 16 and the failure rows are unchanged in v008. |
| F-002 | 001 | fixed | Closed in pass 002. The one locked step is unchanged. |
| F-003 | 001 | fixed | Closed in pass 002. The three-step resume is unchanged. |
| F-004 | 001 | fixed | Closed in pass 002. The 200 "not available" page and catch-all route are unchanged; FR-009 refusal pages are also 200. |
| F-005 | 001 | fixed | Closed in pass 002. Flow 17 is unchanged apart from F-043's "komy retries". |
| F-006 | 001 | fixed | Closed in pass 002. "Rollback" is unchanged. |
| F-007 | 001 | fixed | Closed in pass 002. Flow 2b is unchanged; refusals still happen before the claim. |
| F-008 | 001 | fixed | Closed in pass 002. ADR-013, SPIKE-006 and VER-203 are unchanged. |
| F-009 | 001 | fixed | Closed in pass 002. TB-1, TB-4 and VER-209 are unchanged. |
| F-010 | 001 | fixed | Closed in pass 002. Unchanged. |
| F-011 | 001 | fixed | Closed in pass 002. 05 "Retention" is unchanged. |
| F-012 | 001 | fixed | Closed in pass 002. Unchanged. |
| F-013 | 001 | fixed | Closed in pass 002. ADR-015 is byte-identical to v007. |
| F-014 | 001 | fixed | Closed in pass 002. "Operational ownership" now adds H-CONSOLE (F-042). |
| F-015 | 002 | withdrawn | Superseded by F-023 (pass 003), which is fixed. |
| F-016 | 002 | withdrawn | Superseded by F-024 (pass 003), which is fixed. |
| F-017 | 002 | withdrawn | Superseded by F-025 (pass 003), which is fixed. |
| F-018 | 002 | withdrawn | Superseded by F-026 (pass 003), which is fixed. |
| F-019 | 003 | fixed | Closed in pass 004. The register now also carries E-6 and E-7 with receipts (F-045). |
| F-020 | 003 | fixed | Closed in pass 004. Unchanged. |
| F-021 | 003 | fixed | Closed in pass 004. Unchanged. |
| F-022 | 003 | fixed | Closed in pass 004. Unchanged. |
| F-023 | 003 | fixed | Closed in pass 004. Unchanged. |
| F-024 | 003 | fixed | Closed in pass 004. Unchanged. |
| F-025 | 003 | fixed | Closed in pass 004. Unchanged. |
| F-026 | 003 | fixed | Closed in pass 004. Unchanged. |
| F-027 | 004 | fixed | Closed in pass 005. Unchanged. |
| F-028 | 004 | fixed | Closed in pass 005. Unchanged. |
| F-029 | 005 | withdrawn | Superseded by F-032 (pass 006), withdrawn in turn for F-042, which is fixed in v008. |
| F-030 | 005 | withdrawn | Superseded by F-033 (pass 006), withdrawn in turn for F-043, which is fixed in v008. |
| F-031 | 005 | withdrawn | Superseded by F-034 (pass 006), withdrawn in turn for F-044, which is fixed in v008. |
| F-032 | 006 | withdrawn | Superseded by F-042, which is fixed in v008. |
| F-033 | 006 | withdrawn | Superseded by F-043, which is fixed in v008. |
| F-034 | 006 | withdrawn | Superseded by F-044, which is fixed in v008. |
| F-035 | 006 | withdrawn | Superseded by F-045, which is fixed in v008. |
| F-036 | 006 | withdrawn | Superseded by F-046, which is fixed in v008. |
| F-037 | 007 | fixed | ADR-016 (2) states the engine's inputs and the key columns of the ranges table, `sketch_sizes`, `placement` and `house` as read at 8c5f960. (8)(i) fails on any new key column or key value. (8)(iii) probes the full product of fixed-choice answers (except county) in the build, and each answer's values in production. Land is probed at its limits with the other side large, in both label orders, and on a 0.5 m grid. VER-212 (1) and (2) vary the other answers and toggle a made-up key column. The monotonicity assumption is in RISK-215 (3). "In plain words" now says what the checks prove. The grid's scope is raised separately as F-049. |
| F-038 | 007 | fixed | The engine is asked one answer at a time. Every shown range is engine-accepted (copy, then recomputed, else "no range"). The general lines are removed. The FR-009 exception is stated in the trace row, ADR-016 Consequences and RISK-215. Both refusing on different answers is counted and alerted. The "reconciles" sentence is corrected. The new mechanism's land gap is a separate, normal-path defect, raised as F-047. |
| F-039 | 007 | fixed | ADR-016 (7)(ii) and flow 2a (ii) refuse an off-list budget value by the form list whatever the copy or the engine say. VER-212 (3) adds the stricter-copy case. |
| F-040 | 007 | fixed | RISK-210, "Releasing a corrected table", the operational row, ADR-003 and ADR-014 name the copy's re-check and the "copy unaffected" path. A failed copy check closes only new submits; plan reading, confirm, final designs, remakes, delete and jobs continue. VER-212 (2) tests both. The stale contract-row and TB-9 text is raised as F-048. |
| F-041 | 007 | fixed | Flow 2a (iv) is the single engine run, before the claim. 2d uses its result. A table gap at 2a gives the neutral message with no plan row. The sequence diagram puts the engine before the claim. VER-212 (3a) checks the order and the call count. |
| F-042 | 007 | fixed | Host requirement H-CONSOLE is stated and checked at LP-1 within SPIKE-006. VER-213 rehearses komy's switch-off and recreate from the tablet. RISK-213 says the treatment is unrehearsed until VER-213 passes. |
| F-043 | 007 | fixed | Every listed location now has the building team prepare and komy put live or perform. The alert rows and the alerts contract name komy only. One unlisted 05 failure row with the same pattern is raised as F-048. |
| F-044 | 007 | fixed | The tidy-up releases no set-aside while the planner database cannot be reached. "About 3 hours" is now measured from the recreation. VER-206 (5) separates the two cases. |
| F-045 | 007 | fixed | E-6 cites its T-020.md rows, including the 421-471 correction. E-7 cites the MANIFEST Invalidations row with receipt user-turn:2026-12-07/Fix it first and komy's v006 approval receipt. |
| F-046 | 007 | fixed | Both headers name reviews 005, 006 and 007. "Notes for the lead" answers F-029 to F-046 by number. "Readiness" names pass 008. |
