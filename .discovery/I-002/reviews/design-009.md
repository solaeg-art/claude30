# Review - design pass 009

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: design
Pass: 009
Reviewer-role: architecture-reviewer
Fresh-context: yes
Candidate: baselines/design/v009
Candidate-hash: sha256:b0eec285cf05cdd8d7b67382d10faaba4128dc21df10d6125c19829076b95929
Inputs: .discovery/I-002/baselines/design/v009/ (MANIFEST.md; adr/ADR-016.md in full; 04-system-design.md lines 1-80, 173 (FR-009 trace row), 268-273 (contracts: answer-limits copy, wording list, alerts), 340-369 ("Deployment" startup checks), 405 (TB-9), 520-649 (flows 1 to 3, including flow 2a), 690-701 (flow 8), 995-1046 (end of the failure table, "Observability", "Capacity"), 1105-1129 ("Rollout" FR-009 paragraph) and 1380-1604 ("Delegated to implementation" end, "Questions for komy", "Notes for the lead", "Readiness"); 05-data-and-risk.md lines 1-60, 110-189 ("Lineage and quality"), 382 ("Resume refused" row), 555-649 (RISK-215, VER-201 to VER-213); searches of v009 for the finding ids, "land ask", "limits list check failed", "general line", "TB-9", "startup and daily" and the counter row); .discovery/I-002/baselines/design/v008/MANIFEST.md (to see which files changed); RISK-210 and RISK-213 headings in v008 and v009 05; the approved requirements bundle v014 (02-requirements.md FR-009 and its acceptance oracle, lines 1187-1201); .discovery/_toolkit/roles/architecture-reviewer.md; CLAUDE.md; .discovery/I-002/reviews/design-008.md in full. One read outside the charter's list, at the lead's instruction and only for the hash: .discovery/I-002/MANIFEST.md lines 1-163, from which the Candidate-hash above is copied exactly (Baselines row "design/v009 ... candidate"). Not read: the platform clone at 8c5f960 or 593bcaf, so every "designer read" statement in ADR-016 (2) and the 04 note that `git diff 8c5f960 593bcaf -- apps/planner` is empty are taken as written; the lead's statement that the planner code is unchanged from 8c5f960 agrees with that note. Every file other than 04, 05 and ADR-016 is byte-identical to v008 (same per-file hashes in both MANIFESTs) and was not re-read.
Verdict: PASS
Residual-risks: none accepted by this review. RISK-215 changed wording in v009 (its Treatment now describes the land ask) and is marked Residual: yes; no acceptance against the v009 wording is recorded in the candidate. Whether RISK-210 and RISK-213 changed text in v009 was not checked byte for byte; the carry-over question from design-008 still stands for komy.

## Summary for the lead

What changed from v008 (by the MANIFEST hashes): 04, 05 and ADR-016. Every other file is byte-identical.

What v009 does well:
- All three design-008 findings are fixed, each answered by number under "Notes for the lead", and both headers name review 008.
- F-047 (medium) is fixed exactly as suggested, inside Option B, with the engine untouched:
  - The land is judged by the engine whenever the one-answer asks accept the length and the width, whatever the other answers.
  - If the range check passes on the submitted answers, the single run decides. Otherwise one extra `rule_plan` runs with the farmer's own length, width, ground and fixed choices, and fit-set layers and budget band.
  - This is exact by ADR-016 (2): the land outcome reads no layers or band answer. Inside that extra run the range check is false by construction, so `RuleOutOfRange` can only mean the land.
  - The 3 m by 6 m examples now show both lines and count no disagreement.
  - The change reaches flow 2a, the FR-009 trace row, ADR-016 (7), 05 "Lineage and quality" and RISK-215. VER-212 (1a) adds the three combined cases (layers, raised lowest band, off-list budget), and (3a) allows the one extra run.
- F-048 (low) is fixed in all six places, and the new turned-away reason "limits list check failed" is named in every count list I read except one (see F-052).
- F-049 (low) is fixed:
  - The land grid runs once per unit and ground.
  - The probe set is bounded at 536 combinations, with a stated size (about 22,000 runs in the build, about 16,000 in production) and a 5-minute build limit.
  - It says plainly what may widen (the grid step, recorded in the build output) and what may never be dropped (any combination).
- DEC-018 Option B is still carried faithfully. No human decision is made inside the design.

**No new medium or high problem.** Three low items, all wording or test-spec precision that the slicer or builder would otherwise hit:
- F-050: VER-212 (1) says the validator's list "is empty exactly when the unchanged engine makes a plan". That fails on its own off-list budget cases: the validator does not judge the budget choice, so its list is empty while the engine refuses.
- F-051: the production drift check (about 16,000 engine runs) has no stated home, duration limit or startup behaviour. There are 2 web processes with a 120-second worker timeout.
- F-052: two leftover sentences:
  - ADR-016 (7)(iv) claims a table gap "cannot occur while submits are open". The narrower 536-combination probe no longer backs that for tables keyed on two non-decision answers.
  - The F-037 row in "Notes for the lead" still describes v008's probe set.
  - Separately, flow 8's count list does not name the new turned-away reason.

**Items for the lead, not design defects:**
- komy's confirmation of reading (2) is still open: when only the validator refuses and the engine would plan, the plan goes ahead (except for an off-list budget).
- RISK-215 needs acceptance by komy as risk-owner against the v009 wording. Its Treatment ("The farmer is told exactly those answers") is now true on the ordinary path, which was the precondition design-008 set.
- Whether the 2026-12-01 acceptances of RISK-210 and RISK-213 carry over to the reworded text is for komy, as the design itself notes.
- F-050 to F-052 are low. They can be fixed in a v010 or carried in writing to slicing, as F-015 to F-018 were at the v002 approval. That choice is the lead's and komy's.
- This review accepts no risk and approves nothing.

## Findings

### F-050 - [low] VER-212 (1)'s "list is empty exactly when the engine makes a plan" fails on its own off-list budget cases
- Where: 05 VER-212 (1) ("the 16 combinations of unit, ground and budget value (the two offered bands, with the removed band and one other off-list value added as extra budget values)" and "the list is empty exactly when the unchanged engine makes a plan"); ADR-016 (4) ("The off-list budget check is not the validator's") and (7)(ii).
- Problem:
  - By ADR-016 (4) the validator never lists an off-list budget value. The form-list check in (7)(ii) refuses it.
  - Take "under KES 200,000" or the other off-list value with every other answer at fit values. The validator's list is empty, yet the engine refuses: the band is before `lowest_budget_band` or not in the order list. So "empty exactly when the engine makes a plan" is false on every such submit in VER-212 (1)'s own grid.
  - The count "16 combinations" also no longer matches once two extra budget values are added (2 units x 4 grounds x 4 budget values = 32).
- Why it matters: The tester writes the check as stated and it fails on a correct build. Or the builder "fixes" it by making the validator judge the budget choice, which ADR-016 (4) deliberately keeps out of the validator (F-039).
- Requested change: In VER-212 (1), add the condition that the budget value is one of the offered bands to the "empty exactly when" clause. For off-list budget values, expect the budget-choice line plus exactly the engine-refused answers. State the combination count with the extra budget values (32), and adjust "about 4,000 submits" if needed.

### F-051 - [low] The production drift check's home, duration and startup behaviour are not stated
- Where: ADR-016 (8) ("in production at startup and once a day"; "Production runs the same 536 combinations without the grid, about 16,000 runs, at startup and daily"; the 5-minute bound applies to the build only); 04 "Deployment" startup checks, "Rollout" FR-009 paragraph, "Capacity" (2 web processes, 2 workers with 8 threads each, worker timeout 120 seconds).
- Problem: About 16,000 engine runs is not trivial on a small host. The design does not say:
  - which process runs the production check (each web worker at boot, a release step, or the hourly or daily job);
  - what a submit gets while the startup run is still going (the busy message, or the previous result);
  - how the daily run avoids a request thread under the 120-second timeout;
  - any production time limit.
  The build has a 5-minute limit; production has none.
- Why it matters: If the check runs per worker at boot, startup is slowed in both processes. If it runs inside a request it may be killed by the timeout, and a killed check has no defined outcome (open or closed). This touches operability and the "closes new submits only" contract that F-040 established.
- Requested change: In ADR-016 (8), say where the production check runs and that new submits get the busy message until its first run passes. Give a production time limit, and state the outcome if the check is interrupted (submits stay closed and komy is alerted, consistent with (7)(i)). Exactly how it is scheduled can stay delegated to the build.

### F-052 - [low] One claim is no longer backed after the narrower probe set, and two sentences are stale
- Where:
  - ADR-016 (7)(iv): "The drift checks require a plan for every fixed-choice value with the fit set (8)(iii), so a gap cannot occur while submits are open". The same claim appears in 04 flow 2a (iv) ("impossible while the drift checks pass") and in the F-047 notes row.
  - 04 "Notes for the lead", F-037 row: "the full product of all fixed-choice answers except county in the build test, and in production each answer's every value in turn for every ground and unit, plus every county once". This is v008's probe set.
  - 04 flow 8 (komy's planner page): "turned away by each limit and pause". It omits "limits list check failed", which "Observability" and the 05 daily counter row name.
- Problem:
  - Since F-049, (8)(iii) varies each non-decision answer (water source, power, flock start, warmth, experience, county) one at a time with the rest at their first value. v008's build test probed their full product. Check (8)(i) fixes the key columns of only the ranges table, `sketch_sizes`, `placement` and `house`, which settle range and land outcomes. `RuleTableGap` comes from other tables, such as `budget_birds`, whose keys (8)(i) does not check.
  - A table keyed on two non-decision answers with a missing combination row would pass the drift checks. It would then raise a gap on a farmer's combination, including in the new land ask. That farmer gets the neutral, uncounted message in place of his refusal lines.
  - The F-037 row tells a reader the build still probes the full product, which v009 dropped.
- Why it matters: The slicer and builder copy these sentences. "Cannot occur" may lead the builder to treat a land-ask gap as unreachable and leave it untested. The F-037 row contradicts ADR-016 (8)(iii) on the size of the build test.
- Requested change:
  - Either base the "no gap" claim on a check that covers it, for example ADR-003's build gap rule, if that rule covers every combination of answers a table is keyed on, and say so. Or soften the claim to "not expected while the drift checks pass" and keep the stated outcome (neutral message, no plan row).
  - Update the F-037 notes row to point to ADR-016 (8)(iii) as now written.
  - Add "limits list check failed" to flow 8's count list.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed in pass 002. v009 changes 04 and 05 only for F-047 to F-049; flow 16 and the failure rows are not touched. |
| F-002 | 001 | fixed | Closed in pass 002. The one locked step (flow 2e, read) is unchanged. |
| F-003 | 001 | fixed | Closed in pass 002. Not touched by v009. |
| F-004 | 001 | fixed | Closed in pass 002. Not touched by v009; FR-009 refusal pages are still 200. |
| F-005 | 001 | fixed | Closed in pass 002. Not touched by v009. |
| F-006 | 001 | fixed | Closed in pass 002. Not touched by v009. |
| F-007 | 001 | fixed | Closed in pass 002. Flow 2b (read) is unchanged; refusals and the land ask still happen before the claim. |
| F-008 | 001 | fixed | Closed in pass 002. ADR-013 is byte-identical; VER-203 (read) is unchanged. |
| F-009 | 001 | fixed | Closed in pass 002. Not touched by v009; VER-209 (read) is unchanged. |
| F-010 | 001 | fixed | Closed in pass 002. Not touched by v009. |
| F-011 | 001 | fixed | Closed in pass 002. Not touched by v009. |
| F-012 | 001 | fixed | Closed in pass 002. Not touched by v009. |
| F-013 | 001 | fixed | Closed in pass 002. ADR-015 is byte-identical to v008. |
| F-014 | 001 | fixed | Closed in pass 002. "Operational ownership" still carries H-CONSOLE (F-042). |
| F-015 | 002 | withdrawn | Superseded by F-023 (pass 003), which is fixed. |
| F-016 | 002 | withdrawn | Superseded by F-024 (pass 003), which is fixed. |
| F-017 | 002 | withdrawn | Superseded by F-025 (pass 003), which is fixed. |
| F-018 | 002 | withdrawn | Superseded by F-026 (pass 003), which is fixed. |
| F-019 | 003 | fixed | Closed in pass 004. Not touched by v009. |
| F-020 | 003 | fixed | Closed in pass 004. Not touched by v009. |
| F-021 | 003 | fixed | Closed in pass 004. Not touched by v009. |
| F-022 | 003 | fixed | Closed in pass 004. "Readiness" now names pass 009. |
| F-023 | 003 | fixed | Closed in pass 004. Not touched by v009; VER-201 (read) is unchanged. |
| F-024 | 003 | fixed | Closed in pass 004. Not touched by v009. |
| F-025 | 003 | fixed | Closed in pass 004. Not touched by v009. |
| F-026 | 003 | fixed | Closed in pass 004. Not touched by v009. |
| F-027 | 004 | fixed | Closed in pass 005. Not touched by v009. |
| F-028 | 004 | fixed | Closed in pass 005. Not touched by v009. |
| F-029 | 005 | withdrawn | Superseded by F-032 (pass 006), withdrawn in turn for F-042, which is fixed. |
| F-030 | 005 | withdrawn | Superseded by F-033 (pass 006), withdrawn in turn for F-043, which is fixed. |
| F-031 | 005 | withdrawn | Superseded by F-034 (pass 006), withdrawn in turn for F-044, which is fixed. |
| F-032 | 006 | withdrawn | Superseded by F-042, which is fixed. |
| F-033 | 006 | withdrawn | Superseded by F-043, which is fixed. |
| F-034 | 006 | withdrawn | Superseded by F-044, which is fixed. |
| F-035 | 006 | withdrawn | Superseded by F-045, which is fixed. |
| F-036 | 006 | withdrawn | Superseded by F-046, which is fixed. |
| F-037 | 007 | fixed | Closed in pass 008. In v009 the build probe set is narrowed to 536 combinations. For range and land outcomes, (8)(i)'s key-column check plus the unchanged engine make that sufficient. The stale notes row and the gap claim are raised separately as F-052. |
| F-038 | 007 | fixed | Closed in pass 008. The land gap it left is fixed under F-047 below. |
| F-039 | 007 | fixed | Closed in pass 008. ADR-016 (7)(ii) is unchanged; the land ask now also uses the fit band in place of an off-list one. |
| F-040 | 007 | fixed | Closed in pass 008. The contract row and TB-9 now agree with ADR-016 (3) and (8) (F-048). |
| F-041 | 007 | fixed | Closed in pass 008. The single engine run is still before the claim. VER-212 (3a) now allows at most one extra land-ask run before the claim. |
| F-042 | 007 | fixed | Closed in pass 008. Not touched by v009. |
| F-043 | 007 | fixed | Closed in pass 008. The 05 "Resume refused" row now follows the same pattern (F-048). |
| F-044 | 007 | fixed | Closed in pass 008. Not touched by v009. |
| F-045 | 007 | fixed | Closed in pass 008. Not touched by v009. |
| F-046 | 007 | fixed | Closed in pass 008. Both headers now name review 008. "Readiness" names pass 009. |
| F-047 | 008 | fixed | ADR-016 (7)(iv), flow 2a (iv), the FR-009 trace row, 05 "Lineage and quality" and RISK-215 Treatment now judge the land whenever the one-answer asks accept the length and the width. This is either the single run (when the range check passes on the submitted answers) or one extra `rule_plan` with fit-set layers and band. The extra run is exact by ADR-016 (2), and its range check is false by construction, so `RuleOutOfRange` there can only mean the land. The gap outcome is stated. VER-212 (1a) adds the layers, raised-lowest-band and off-list-budget cases with both lines and no disagreement, and (1) varies layers with each land size. The worked examples now agree with FR-009 ("Every answer that does not fit gets its line"; "a line for each other answer that does not fit"). |
| F-048 | 008 | fixed | Contract-row versioning follows ADR-016 (3). "Questions for komy" names the five "no range" lines. TB-9 says the planner starts and only new submits close. The 05 "Resume refused" row has a building-team session prepare and komy put live. Drift-closed submits count under "limits list check failed" in ADR-016 (7)(i), flow 2a, "Deployment", the failure table, "Observability" and the 05 counter row. ADR-016 (2) states that `placement.side` is for drawing only. One count list missed (flow 8) is raised under F-052. |
| F-049 | 008 | fixed | The grid runs once per unit and ground (8 runs), in the build only. The probe set is 536 combinations in both build and production. The size is stated (about 22,000 and about 16,000 runs), with a 5-minute build limit. Only the grid step may widen, and that is recorded; no combination may be dropped. VER-212 (2) records the run count and time. The production side's time limit and home are raised separately as F-051. |
