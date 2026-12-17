# Review - readiness pass 030

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 030
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v034
Candidate-hash: sha256:f3b481dc5501f9ecaad5dd086b4f8a9d32c42a683766abaf1777b1098186a578
Inputs: .discovery/I-002/baselines/handoff/v034/MANIFEST.md and artifacts/07-execution-handoff.md in full (333 lines); the decision files in the bundle by name only. Charter .discovery/_toolkit/roles/independent-challenger.md; CLAUDE.md; earlier pass reviews/readiness-029.md in full (for the closure table and the format). To check what the packet cites: .discovery/I-002/MANIFEST.md rows 142 and 143 (v033 withdrawn, v034 candidate with this hash), Q-025, Q-164 to Q-166 and Q-175 (rows 213, 352 to 354, 363), decision rows 379 to 418, the Risks table (rows 420 to 465); delivery v007 06-delivery-map.md in full; requirements v026 02-requirements.md lines 2700 to 2889 (VER-004 to VER-034); design v014 04-system-design.md lines 528 to 567 (runtime flows 1 and 2) and the failure-table row at line 860; design v014 05-data-and-risk.md RISK-207 (lines 426 to 435), VER-219 (lines 739 to 744) and the retirement notes at lines 7 and 18. Build clone /home/user/nakuru-poultry-platform, read-only, file reads and searches only: the kept test files named in the packet (imports, `case_by_name` use, wording keys, `<svg` assertions), tests/test_planner_link.py lines 186 to 207, tests/test_planner_logs.py lines 140 to 179 and 264 to 293, tests/test_planner_concurrency.py lines 140 to 174, tests/test_planner_job.py lines 214 to 233, tests/test_planner_switch.py lines 160 to 264, tests/test_planner_migration_check.py in full, tests/planner_plan_fixtures.py (by search), apps/planner/limits.py (by search), apps/planner/standin.py (by search), apps/planner/check.py lines 60 to 89, apps/planner/views.py lines 234 to 269, templates/planner/ (by search for `svg`), and where komy's planner page lives (by search). Not checked, because I have no shell: the aggregate hash, any `git` command in the clone, any CI run, any test run. The packet's "see the slicer's reply" (line 39) points to author material outside the frozen candidate; I did not read or use it.
Verdict: NOT READY
Residual-risks: RISK-001, RISK-002, RISK-003, RISK-004, RISK-005, RISK-007, RISK-010, RISK-011, RISK-012, RISK-013, RISK-014, RISK-016, RISK-019, RISK-201, RISK-203, RISK-208, RISK-219, RISK-220, RISK-223, RISK-224

The residual risks above are those the packet links (line 54), less RISK-207 (F-102). MANIFEST rows 423 to 464 show each one accepted by komy as risk-owner. This review names them only; it accepts nothing.

NOT READY. v034 is a careful packet. It respects I-001's freeze and the "join after day 8" answer, its stop conditions are sound, and its permissions and data rules hold. One finding blocks it:

- **F-097 (high).** A kept test that must stay byte-identical, `tests/test_planner_link.py`, checks that an opened plan page contains `<svg`. But the step 1 page this slice builds must show no drawing (TASK-019 AC3; design flow 2 (i); ADR-011 is in SLICE-010). So TASK-019 will hit S10 every time, not just by bad luck. The packet does not see this coming. Only a human owner can settle it, at the gate that owns VER-219. A builder could otherwise make the test pass only by guessing, for example by adding an SVG element to the page.

There are also two medium findings. F-098: TASK-019 and TASK-020 have no criterion that the full suite and the kept tests pass at their heads. F-099: the table-gap path and the form's fixed texts and notice are missing from the criteria. There are four low findings (F-100 to F-103). All 96 findings from earlier passes are closed below. Passes 001 to 029 reviewed packets that are now invalidated or withdrawn. This review approves nothing and accepts no risk.

## What was checked and holds

- **Candidate.** MANIFEST row 143 lists handoff/v034 as the candidate with this hash, and row 142 shows v033 withdrawn. The bundle MANIFEST names the three parents, and their hashes match the packet lines 19 to 21 and the approvals at lines 49 to 51. I could not recompute the hash.
- **I-001 freeze and the join to main (Q-175).**
  - Clean-tree-policy (line 26), the uncertainty at line 38, Task order (line 111), S4 (line 65) and each task's Rollout all say no merge to main before the lead records I-001's day-8 sitting. After that, TASK-017 to TASK-021 merge one by one, each with CI green at its own head. TASK-022 waits for the last merge and for a record that no other I-001 window is open.
  - TASK-017 to TASK-021 name only build, CI or local environments. TASK-022 is the only hosted step, and its AC1 checks the precondition record and check-drift first.
  - This matches MANIFEST row 363 ("Joining code: Join after day 8") and the delivery map's standing rule (lines 53 to 58).
  - S7 correctly treats any other move of main, including one of I-001's own merges, as a reason to reject to rework rather than switch to a different SHA.
- **Permissions, data handling, stop conditions.**
  - Every task says "Permissions-and-dependencies: none". TASK-022 uses only komy's existing console access.
  - Prohibited-paths (line 27) shields `templates/web/`, `config/`, `apps/core/`, `apps/ops/`, `deploy/`, runbooks, dependencies and CI. komy's planner page is built in `apps/planner/backoffice.py`, and its address is already in `config/urls.py`, so TASK-020 AC7 needs no prohibited path.
  - Made-up data only (S6, CON-004). No key, no outbound call (VER-205, TASK-020 AC5, TASK-022 AC2). Visitors' plans are excepted under komy's v018 decision.
  - A platform backup comes before the hosted migrations. Old-shape plans are deleted under ADR-018, which TASK-021 AC3 proves on an upgraded local copy.
  - S1 to S10 cover the cases a builder could otherwise work around.
- **Cited ids.**
  - Every DEC the packet cites (DEC-002, 003, 007, 008, 012, 016, 022, 025, 031, 033, 037) is "decided" in MANIFEST rows 379 to 414.
  - Q-025 is open and non-blocking. Q-164 to Q-166 and Q-175 are answered as the packet says.
  - No superseded DEC is cited, and nothing cites the retired separate-validator risk or check, RISK-214 or RISK-225.
  - Every RISK the packet links has an accepted row, apart from RISK-207 (F-102).
- **Kept privacy tests.**
  - The kept list (line 76) matches VER-219's method: deletion, log redaction, the link, cookies, identity, the router and grants, and the four-call limit.
  - The kept tests import `apps.planner.limits`, which is the four-call limit (`MAX_CALLS = 4`, the four outcome kinds) and not the retired limits gate. They also import the models `Arrangement`, `InvalidInputCount`, `OutcomeCount`, `PlanTimeBucket` and `Plan`, none of which the packet retires.
  - `test_planner_migration_check.py` asserts that the planner database holds only the plan table and the migration record, which agrees with TASK-021 AC3.
  - The concurrency test's `bad_text` reply uses the base section names. At the base, an unparsed reply is counted as withheld (views.py line 265), so new section names do not by themselves change that outcome.
  - The cookieless note (line 86) is correct: that test accepts either the refusal page or the plan.
  - The exceptions are F-097 and F-103.
- **Blocking questions and uncertainties.** The blocking list is empty. Two items are left for komy's confirmation at approval: the VER-219 reading of the shared helper (line 39) and the sponsor's allowance for the test list (line 52). Both are explicit, and both are tied to the approval decision rather than left to execution. That is acceptable. F-097 shows that this reading of VER-219 is not enough by itself.
- **Money arithmetic in TASK-018 AC3.**
  - (a) Bad end 2,600 against a budget of 2,000 gives 600, and the good end gives 300.
  - (b) 1,992.33 against 1,900 gives 92.33, and the good end gives 0.
  - (c) Each end equals (a) plus (b).
- **Packet shape.** Each task has 6 or 7 criteria. Each criterion names its input, observable output, environment, fixtures, tolerance, method and evidence owner. Repository, target branch and Base-sha are present. Out-of-scope is explicit per task and slice-wide (line 45). Nothing prescribes source files or estimates.

## Findings

### F-097 - [high] The kept, byte-identical link test needs `<svg` on the opened plan page, but step 1 must show no drawing
- Where:
  - handoff v034 "Planner tests at the base" (line 76): `tests/test_planner_link.py` is kept byte-identical and must pass at every task head.
  - TASK-019 Outcome (line 192) and AC3 (line 217): "No drawing, picture or Confirm appears".
  - The uncertainty at line 39 proposes that only the shared helper changes.
- Checked in the clone:
  - `tests/test_planner_link.py` line 200, in `test_open_my_plan_shows_the_plan_and_open_for_help_shows_what_the_farmer_sees`, asserts `wording.text("warning", lang) in opened and "<svg" in opened`. `opened` is the page shown by "Open my plan" for a plan made from `case_by_name("fr002_example")`.
  - At the base, that `<svg` is the old planner's site drawing (`templates/planner/plan.html` lines 12 to 22 style `svg.site`).
  - Design v014 flow 2 (i) says step 1 has "No drawing or picture". The delivery map's SLICE-009 Not-applicable says "ADR-011 - step 1 has no drawing, the drawing is SLICE-010".
  - VER-219 (design v014, line 742) requires "the tests of ... the link ... are byte-identical and pass".
- Problem: once TASK-019 puts the new step 1 behind "Open my plan", that kept test cannot pass. The builder is left with three choices:
  - change a kept test, which VER-219 and S10 forbid;
  - add some SVG element to step 1 so the string matches, which is an unapproved design choice and hollows out the test's purpose;
  - stop under S10.

  The packet treats S10 as a contingency, and its only note about kept tests that hold old assumptions is the cookieless one (line 86). This stop is certain, and it lands in the middle of the slice, after TASK-017 and TASK-018 are built.
- Why it matters: TASK-019 cannot be done as packaged without guessing, and no later task can be done either. The way out changes an approved verification (VER-219) or the approved design (no drawing on step 1), and only the owning gate can do that. It cannot be settled by the packet's own reading or by the builder.
- Requested change: before this packet is approved, the lead takes the contradiction to the owning gate. That means komy as architect for VER-219 and ADR-018, and as sponsor for the test change under CON-001. One of two outcomes should come back, and the packet then states it:
  - (a) `tests/test_planner_link.py` moves to "changed", with only the `<svg` part of that one assertion allowed to change. The property it checked ("the opened plan shows the plan with its drawing") is named, with its successor (step 1 shows the plan and the warning; the drawing's check is SLICE-010's).
  - (b) Another approved resolution.

  The packet should also say that every other kept test file was checked for assumptions about the old page.

### F-098 - [medium] TASK-019 and TASK-020 have no criterion that the full suite and the kept tests pass at their heads
- Where: TASK-019 criteria (lines 215 to 221) and TASK-020 criteria (lines 252 to 258). Compare TASK-017 AC6, TASK-018 AC7 and TASK-021 AC1 and AC2. Also line 76 ("must pass at every task head") and Clean-tree-policy (line 26: "each with CI green at its own head").
- Problem: TASK-019 is the task that rewrites the shared helper, removes and changes planner tests ("as this change requires", line 199) and changes the form and page under the kept tests. Yet no TASK-019 criterion checks that the kept files are byte-identical and pass. None checks either that the only tests changed at its head are those the list allows. TASK-020 changes the counts that the kept concurrency and link tests assert. The rule exists only as packet policy and as stop conditions S1 and S10, so a tester working from the criteria would not record evidence for it. Both tasks already have 7 criteria.
- Why it matters: the kept privacy tests are the slice's main protection (RISK-223). Proof that they hold should come at every merge, not only in TASK-021.
- Requested change: give TASK-019 and TASK-020 a VER-013 and VER-219 criterion: full suite green at the task head; kept files byte-identical; the changed and removed files a subset of the allowed list. Split a task, or move a criterion, to stay within 7.

### F-099 - [medium] Two pieces of SLICE-009 have no criterion: the table-gap path, and the form's fixed texts and notice
- Where:
  - Table gap: design v014 flow 2 (b) (line 549: "a gap keeps the neutral 'not planned' message with no plan row") and the failure-table row (line 860: "counted and alerted as a table error").
  - Delivery v007 SLICE-009 Actor-outcome ("the neutral 'not planned' message on a table gap") and Carries ("The table gap and case-order paths (ADR-017 (10), RISK-220) are tested with made-up tables built to fail").
  - The packet covers only the case-order failure (TASK-020 AC6), and no criterion mentions a gap.
  - Form texts: design flow 1 (line 533 to 535: the statement that the form covers layers, broilers and improved kienyeji on deep litter only, the warning, the money warning and the notice above submit).
  - SLICE-009 Actor-outcome ("reads that it covers layers, broilers and improved kienyeji on deep litter only") and Includes ("Notice: the existing notice block stays, with its wording entries brought to the new answer set").
  - TASK-019 AC1 checks only the fields. The words "notice" and "not planned" do not appear in the packet.
- Problem: a builder could leave the gap path untested, or let it produce a half-plan. A builder could also leave the notice describing the old answers (a budget band, layers only), and every criterion would still pass.
- Why it matters: the gap path is one of the two RISK-220 guards that the delivery map carries into this slice. The notice is what the farmer is told before submitting.
- Requested change: add a criterion for a made-up table with a gap: the neutral message, no plan row, one table-error count and an alert holding counts only. Add a criterion that the form, in both languages, shows the coverage statement, the warning, the money warning and the notice, with wording entries brought to the new answer set, before submit.

### F-100 - [low] Some slice links and verification methods are not traced, or are cited for checks they do not describe
- Where: delivery v007 SLICE-009 Links and Verification (lines 183 and 187) against the task Links and Verification lines; TASK-017 AC2 and AC4; TASK-019 AC7.
- Problem:
  - CON-006 (no charge to farmers) is linked by the slice but by no task. CON-002 carries the no-fee checks, but CON-006 is not named.
  - VER-004 (link, visits on the new plans) and VER-012 (links cannot be guessed) are listed for the slice and cited by no task. Both are presumably covered by kept tests, but the packet does not say so.
  - TASK-017 AC4 cites VER-029, but VER-029's method is that "a changed made-up version without komy's record is never used". AC4 checks the record format, versions on the outputs and a large-flock split (which belongs to FR-019, Q-154 and VER-034). The delivery map puts VER-029's automated part in SLICE-014 and SLICE-015.
  - VER-027's product-owner inspection is replaced by an automated check (TASK-017 AC2, evidence owner tester).
  - VER-017 is the pre-launch translator and lawyer review. TASK-019 AC7 is the Q-090 reading, which the packet itself places before merge.
- Why it matters: only for traceability and for what each piece of evidence can later be claimed to prove.
- Requested change: link CON-006 where it applies. Say which kept tests carry VER-004 and VER-012. For VER-029, VER-027 and VER-017, either cite the part actually checked ("VER-029, versions-on-output part only") or cite the proper verification.

### F-101 - [low] The preface still calls this text the candidate for handoff v033
- Where: line 10, "Candidate for handoff v033 (2026-12-11)". MANIFEST row 142 shows v033 withdrawn, and row 143 shows this bundle as v034.
- Problem: the frozen text names the wrong version and does not say what changed from the withdrawn v033.
- Why it matters: anyone matching the building record to its packet could be confused. No decision depends on it.
- Requested change: name v034 and say in one line what changed from v033.

### F-102 - [low] RISK-207 is listed among the residual risks accepted in MANIFEST "Risks", but it has no row there and is not residual
- Where: line 54 lists RISK-207 among the "Residual risks accepted by komy as risk-owner (MANIFEST.md 'Risks')". TASK-021 Links.
- Checked:
  - The MANIFEST Risks table (rows 423 to 465) has no RISK-207 row.
  - Design v014 RISK-207 (05-data-and-risk.md line 435) says "Residual: no".
  - The delivery map's statement "RISK-201 to RISK-213 ... accepted" (line 32 to 34) covers it only by range.
- Problem: the packet states an acceptance that the record does not hold. Linking RISK-207 to TASK-021 is right. Listing it as an accepted residual risk is not.
- Requested change: remove RISK-207 from the residual list, or say it is linked as a non-residual risk.

### F-103 - [low] Kept tests read `county` and `layers` keys from the shared helper, which constrains the delegated field names
- Where: TASK-019 Delegated-choices (line 202: "field names"); the uncertainty at line 39 and the note at line 86.
- Checked in the clone:
  - `tests/test_planner_logs.py` lines 149 and 173 read `VALUES["county"]` and `VALUES["layers"]`. Line 277 posts `"layers": "9999999"` as the "refused input".
  - `VALUES` is `case_by_name("fr002_example")` (line 42).
- Problem: if the rewritten helper, or the form, uses other names for the county or the layer number, a kept test breaks with a key error, or its refused-input step stops refusing. The packet points out only the cookieless inline answers.
- Why it matters: it is another S10 a builder can avoid if told. It is small, because a careful builder reading the kept tests would see it.
- Requested change: say that the fixture names and the keys `county` and `layers` read by kept tests stay, so the form's layer-number field keeps a name that the kept refused-input post still exercises. Alternatively, list such constraints as found while resolving F-097.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).
> Passes 001 to 029 reviewed SLICE-001 and SLICE-002 packets. Those are
> invalidated (handoff v032) or done (TASK-001 to TASK-016, line 10 to 15).
> v034 carries none of their tasks. Closures from readiness-029 stand unless
> noted. Where a subject is still relevant to SLICE-009, the note says how
> v034 holds it.

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | As readiness-029 recorded; SLICE-001 matter. |
| F-002 | 001 | fixed | As readiness-029 recorded. v034 changes no compose, environment or settings file (Prohibited-paths, line 27). |
| F-003 | 001 | fixed | As readiness-029 recorded. |
| F-004 | 001 | fixed | As readiness-029 recorded; TASK-010 done. |
| F-005 | 001 | fixed | As readiness-029 recorded. |
| F-006 | 001 | fixed | As readiness-029 recorded. |
| F-007 | 001 | fixed | As readiness-029 recorded; SLICE-001 matter. |
| F-008 | 001 | fixed | As readiness-029 recorded. v034's TASK-022 Rollback names the switch off and 1756d3c (line 318). |
| F-009 | 001 | fixed | As readiness-029 recorded. |
| F-010 | 002 | fixed | S10 is carried in v034 (line 71). |
| F-011 | 003 | fixed | As readiness-029 recorded; SLICE-001 matter. |
| F-012 | 003 | fixed | As readiness-029 recorded; SLICE-001 matter. |
| F-013 | 004 | fixed | As readiness-029 recorded. |
| F-014 | 004 | fixed | As readiness-029 recorded. Design v014 line 18 retires RISK-214 as a packet risk. v034 records komy's Q-097 acceptance in prose (line 46). |
| F-015 | 005 | withdrawn | As readiness-006 recorded. |
| F-016 | 005 | withdrawn | Superseded by F-017. |
| F-017 | 006 | fixed | As readiness-029 recorded. |
| F-018 | 006 | fixed | As readiness-029 recorded; TASK-016 done. |
| F-019 | 007 | fixed | As readiness-029 recorded. |
| F-020 | 007 | fixed | As readiness-029 recorded. |
| F-021 | 007 | fixed | As readiness-029 recorded. |
| F-022 | 008 | withdrawn | As readiness-009 recorded. |
| F-023 | 009 | withdrawn | As readiness-010 recorded. |
| F-024 | 010 | withdrawn | As readiness-011 recorded. |
| F-025 | 010 | fixed | As readiness-029 recorded. |
| F-026 | 011 | fixed | As readiness-029 recorded. |
| F-027 | 012 | fixed | As readiness-029 recorded. |
| F-028 | 012 | fixed | As readiness-029 recorded. |
| F-029 | 013 | fixed | As readiness-029 recorded. |
| F-030 | 013 | fixed | As readiness-029 recorded. v034 leaves the planner on after TASK-022 under komy's v018 decision, to be confirmed at approval (lines 40, 317). |
| F-031 | 013 | fixed | As readiness-029 recorded. |
| F-032 | 013 | fixed | As readiness-029 recorded. TASK-022 AC7 checks one end state. |
| F-033 | 014 | fixed | As readiness-029 recorded. |
| F-034 | 014 | fixed | As readiness-029 recorded. |
| F-035 | 014 | fixed | As readiness-029 recorded. |
| F-036 | 015 | fixed | As readiness-029 recorded. |
| F-037 | 015 | fixed | As readiness-029 recorded. |
| F-038 | 015 | fixed | As readiness-029 recorded. |
| F-039 | 016 | withdrawn | As readiness-017 recorded. |
| F-040 | 016 | withdrawn | Superseded by F-047. |
| F-041 | 017 | fixed | As readiness-029 recorded. |
| F-042 | 017 | fixed | As readiness-029 recorded. |
| F-043 | 017 | fixed | As readiness-029 recorded. |
| F-044 | 017 | fixed | As readiness-029 recorded. |
| F-045 | 017 | fixed | As readiness-029 recorded. |
| F-046 | 017 | fixed | As readiness-029 recorded. v034 allows no compose change (S5). |
| F-047 | 017 | fixed | As readiness-029 recorded. I-001's window is now protected by not deploying before day 8 (S4) instead of by a hand-off note. |
| F-048 | 017 | fixed | As readiness-029 recorded. |
| F-049 | 018 | fixed | As readiness-029 recorded. |
| F-050 | 018 | withdrawn | Superseded by F-056. |
| F-051 | 018 | withdrawn | Superseded by F-057. |
| F-052 | 018 | withdrawn | Superseded by F-058. |
| F-053 | 018 | withdrawn | Superseded by F-059. |
| F-054 | 019 | fixed | As readiness-029 recorded; no RISK id, so not accepted-risk. |
| F-055 | 019 | fixed | As readiness-029 recorded. |
| F-056 | 019 | fixed | As readiness-029 recorded. |
| F-057 | 019 | fixed | As readiness-029 recorded. |
| F-058 | 019 | fixed | As readiness-029 recorded. |
| F-059 | 019 | fixed | As readiness-029 recorded. |
| F-060 | 020 | fixed | As readiness-029 recorded. |
| F-061 | 020 | fixed | As readiness-029 recorded. |
| F-062 | 020 | fixed | As readiness-029 recorded. |
| F-063 | 020 | fixed | As readiness-029 recorded. |
| F-064 | 020 | fixed | As readiness-029 recorded. |
| F-065 | 020 | fixed | As readiness-029 recorded. |
| F-066 | 021 | fixed | As readiness-029 recorded; no RISK id, so not accepted-risk. |
| F-067 | 021 | fixed | As readiness-029 recorded. |
| F-068 | 021 | fixed | As readiness-029 recorded. |
| F-069 | 022 | withdrawn | As readiness-029 recorded. |
| F-070 | 022 | withdrawn | As readiness-029 recorded. |
| F-071 | 023 | withdrawn | As readiness-029 recorded. |
| F-072 | 023 | fixed | As readiness-029 recorded. |
| F-073 | 023 | fixed | As readiness-029 recorded. The old bands and engine it protected are now retired by TASK-019 and TASK-021 under ADR-016 (5) and ADR-018. |
| F-074 | 023 | fixed | As readiness-029 recorded. |
| F-075 | 023 | fixed | As readiness-029 recorded. |
| F-076 | 023 | fixed | As readiness-029 recorded. The Q-090 reading practice is carried for new Swahili lines (TASK-019 AC7). |
| F-077 | 023 | fixed | As readiness-029 recorded. |
| F-078 | 024 | fixed | As readiness-029 recorded. |
| F-079 | 024 | fixed | As readiness-029 recorded. The limits gate it concerned is retired by TASK-021. |
| F-080 | 024 | fixed | As readiness-029 recorded. |
| F-081 | 024 | fixed | As readiness-029 recorded. |
| F-082 | 025 | fixed | As readiness-029 recorded. |
| F-083 | 025 | fixed | As readiness-029 recorded. |
| F-084 | 025 | fixed | As readiness-029 recorded. |
| F-085 | 025 | fixed | As readiness-029 recorded. |
| F-086 | 026 | fixed | As readiness-029 recorded. |
| F-087 | 026 | fixed | As readiness-029 recorded. |
| F-088 | 026 | fixed | As readiness-029 recorded. |
| F-089 | 027 | fixed | As readiness-029 recorded. |
| F-090 | 027 | fixed | As readiness-029 recorded. |
| F-091 | 027 | fixed | As readiness-029 recorded. |
| F-092 | 028 | withdrawn | As readiness-029 recorded. |
| F-093 | 028 | withdrawn | As readiness-029 recorded. |
| F-094 | 029 | withdrawn | Moot: it concerned TASK-016's wording in invalidated handoff v032. TASK-016 is done (v034 line 10 to 15), and the limits-gate release display it concerned is retired by TASK-021. How the sitting handled it was not re-checked here. |
| F-095 | 029 | withdrawn | Moot for the same reason: TASK-016 is done, and the wait for the limits check's first pass no longer exists after TASK-021. |
| F-096 | 029 | withdrawn | Moot: the citations were in v032's TASK-016, which v034 does not carry. |

Verdict: NOT READY
