# Review - readiness pass 031

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 031
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v035
Candidate-hash: sha256:9bf52e5a03043d22b1b80258d8889a65c337416276050b8fb5e1fe911c200deb
Inputs: .discovery/I-002/baselines/handoff/v035/MANIFEST.md and artifacts/07-execution-handoff.md in full (456 lines); the decision files in the bundle by name only. Charter .discovery/_toolkit/roles/independent-challenger.md; CLAUDE.md; earlier pass reviews/readiness-030.md in full (for the closure table and the format). To check what the packet cites: .discovery/I-002/MANIFEST.md by search (rows 18, 142 to 146, the Risks table rows 428 to 470, the reopen row 499 and the state rows 780 to 789); design v015 04-system-design.md header (lines 1 to 12) and the "Planner tests at the base" row (line 1070), 05-data-and-risk.md VER-219 (lines 739 to 744), adr/ADR-018.md in full; delivery v008 06-delivery-map.md SLICE-009 and SLICE-010 (lines 185 to 206); requirements v026 02-requirements.md VER-017 and VER-020 headings and VER-020's method (line 2803). Build clone /home/user/nakuru-poultry-platform, read-only, file reads and searches only: tests/test_planner_link.py in full; tests/test_planner_logs.py lines 70 to 79 and 140 to 300; tests/test_planner_cookieless.py (by search); a search of every kept planner test file for `case_by_name`, `VALUES[...]`, `"county"`, `"layers"` and `wording.text(` keys; a search of tests/ for `svg`; tests/test_planner_rules.py lines 425 to 504; tests/test_planner_plan.py lines 195 to 220; tests/planner_plan_fixtures.py (by search). Not checked, because I have no shell: the aggregate hash, any `git` command in the clone (so "at base 1756d3c" means the clone's working files, which pass 030 recorded as HEAD 1756d3c with a clean tree), any CI run, any test run. The dispatch's one-line description of design v015 is the lead's summary; I used it only to know where to look and checked every point against the frozen files. The packet's pointer to building records `.agent-pipeline/tasks/T-012.md` to `T-034.md` (line 28) is outside the frozen candidate; I did not read it.
Verdict: READY WITH ACCEPTED RISKS
Residual-risks: RISK-001, RISK-002, RISK-003, RISK-004, RISK-005, RISK-007, RISK-010, RISK-011, RISK-012, RISK-013, RISK-014, RISK-016, RISK-019, RISK-201, RISK-203, RISK-208, RISK-219, RISK-220, RISK-223, RISK-224

The residual risks above are those the packet lists at line 82. MANIFEST rows 428 to 469 show each one accepted by komy as risk-owner, and RISK-223 was accepted again in its design v015 wording (row 468). This review names them only; it accepts nothing.

READY WITH ACCEPTED RISKS. v035 closes all seven findings of readiness-030, and this pass raises no new finding. F-097 is settled where it had to be, at the owning gate: komy reopened Gate 4 (MANIFEST row 499), and design v015 names the one allowed change in VER-219, ADR-018 and the design's shared-files table. The packet carries that exception word for word, bounds it to one line with a diff criterion (TASK-019 AC5), and keeps every other kept test byte-identical. I checked the clone: line 200 of `tests/test_planner_link.py` is the only `svg` assertion in any kept test that needs a drawing, and the field-name and wording-key constraints the packet states match what the kept tests read. Three observations for the building team's planner follow; none needs a planning decision. Two things stay with komy at approval, and the packet says so (line 80, line 59): the sponsor's allowance for the test list, including the one assertion, and confirmation that the v018 "planner stays on" decision still holds. This review approves nothing and accepts no risk.

## What was checked and holds

- **Candidate and parents.** MANIFEST row 146 lists handoff/v035 as the candidate with this hash. Row 143 shows v034 withdrawn. Rows 144 and 145 show design v015 and delivery v008 approved. The bundle MANIFEST's parent hashes match packet lines 32 to 34 and the approvals at lines 77 to 79. The state rows 781 to 789 show the order: readiness-030 NOT READY, the Gate 4 reopen, design v015 frozen and approved, delivery v008 re-frozen with the same slices and approved, and v035 frozen. I could not recompute the hash.
- **The F-097 exception is approved and carried exactly.**
  - Design v015 VER-219 (05-data-and-risk.md line 742) allows "one named exception": only `"<svg" in opened` at line 200 of `tests/test_planner_link.py` may change. The packet must name what it checked, the new step 1 assertion and the SLICE-010 test that covers the drawing. ADR-018 line 6 and 04-system-design.md line 1070 say the same.
  - The packet states all three parts (lines 52 to 56 and 114). TASK-019 AC5 checks them by diff, with "exactly 1 changed line in kept files", and an architect inspection. TASK-020 AC5, TASK-021 AC6, TASK-022 AC6 and TASK-023 AC1 hold the same bound at each later head. S10 (line 99) makes any other change a stop.
  - In the clone, line 200 is `assert wording.text("warning", lang) in opened and "<svg" in opened`. The successor ("the warning is shown, no drawing") fits on that same line. The other `svg` checks in kept files do not conflict. Line 183 already asserts no `svg` on the link page. The other matches are in `test_planner_plan.py` and `test_planner_rules.py`, both on the "changed" list, and in `test_content_learn_links.py`, outside the planner.
  - The exception stays valid when SLICE-010 arrives. A plan that is never confirmed still reopens at step 1 (delivery v008 SLICE-010 Actor-outcome), and the test never presses Confirm.
- **F-103 constraints match the kept tests.**
  - `case_by_name("fr002_example")` is used by the link, logs, concurrency, threads, switch, job and rights tests, as line 116 says.
  - `tests/test_planner_logs.py` reads `VALUES['county']` and `VALUES['layers']` (lines 149 and 173). It posts `"layers": "9999999"` as a refused input (line 277). Its `_answers_in` (lines 70 to 79) iterates every key of `VALUES`, so any new keys the helper adds are covered automatically.
  - The wording keys the kept tests read are exactly the twelve at line 119.
  - The link test's `_counts()` (line 191) reads requested, withheld, not made and turned away, which matches line 120 and TASK-022's delegated choice.
  - The cookieless test posts an old-shape inline set (with `budget_band`) and asserts only status 200 and no cookies. So the note at line 121 is right.
- **F-098 to F-102 fixes are present.** TASK-019 AC6, TASK-020 AC5, TASK-021 AC6, TASK-022 AC6 and TASK-023 AC2 each require the full suite green, the kept tests passing, and only allowed test files changed at their heads. The table-gap path has its own criterion (TASK-022 AC1). The form's coverage statement, warning, money warning and notice are checked in both languages before submit (TASK-019 AC3). See the closure table for the rest.
- **Coverage against delivery v008 SLICE-009.** Every verification the slice lists is cited by a criterion: VER-001, 002, 003, 004, 007, 009, 010, 011, 012, 013, 014, 022, 023, 025, 026, 027, 031, 032, 201, 205, 211, 214, 215 and 219. Partial citations say which part they check (VER-017, VER-027, VER-029, VER-031, VER-032, VER-002). The slice's links are carried, CON-006 included (line 43, line 143, TASK-019 Constraints, TASK-023 Links). Splitting the work into TASK-017 to TASK-024 changes no slice content.
- **Packet shape.** Each task has 5 to 7 criteria. Each criterion names its input, observable output, environment, fixtures, tolerance, method and evidence owner. Repository, target branch and Base-sha are present. Out-of-scope is explicit per task and slice-wide (lines 64 to 72). Nothing prescribes source files or estimates; the test file names are the base files the packet must name under ADR-018.
- **Unchanged since pass 030 and still sound.** The I-001 freeze and the join after day 8 (lines 39, 51, S4, TASK-024 AC1). The permissions, prohibited paths and data rules. Stop conditions S1 to S10. The cited DEC, Q and RISK ids. The money arithmetic in TASK-018 AC3. The blocking list is empty. The accepted uncertainties are non-blocking or tied to the approval decision.

## Findings

No new findings. Three observations for the building team's planner follow. Each can be settled inside the packet's delegated choices or its evidence duties; none is a finding.

- **O-1. Drawing tests in `tests/test_planner_rules.py`.** That file, which is on the "changed" list, has a "drawing's looks" block at its base lines 436 to 504. The block checks the svg class and style rules, phone fit (no fixed size) and label overlap, all through the old engine, the old sketch and old helper fixture names. The packet describes this file's allowed change as "the old layers-only engine and tables" (line 134). When the builder changes or removes these drawing tests, the evidence should name them test by test. Their property goes with the drawing to SLICE-010 (ADR-011; ADR-018 lists the sketch as "rewritten, extended into the drawing"). The builder should not quietly drop them. The packet's evidence duty (line 102) already requires this naming.
- **O-2. The kept link test's page rules apply to the new step 1.** `tests/test_planner_link.py` lines 439 to 448 require the reopened plan page to be at most 100 KB, with no `http`, no `//` outside styles, no `<img>`, `<script>` or `<link>`, and every address under `/planner/`. So no new fixed line on step 1 (county note, structure note, notice wording) may hold an internet address. That falls under S10 and TASK-019 AC6, but a builder writing wording entries should know it in advance.
- **O-3. Two timing and tracing notes.**
  - TASK-020 AC4 (komy's Swahili reading) must be recorded before TASK-019 merges. This is consistent, because all seven tasks are built before any merge (line 164). The lead should still not merge TASK-019 until TASK-020's reading record exists.
  - TASK-019 AC3 cites VER-020's automated part, which delivery v008 does not list for SLICE-009. It is the right method for the notice that the slice's Includes require, so this is traceability only.
  - VER-219's successor test is described as "SLICE-010's drawing test under VER-034" because it does not exist yet. SLICE-010's packet must name it (line 55).

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).
> Passes 001 to 029 reviewed SLICE-001 and SLICE-002 packets, now invalidated
> or done (v035 lines 25 to 28). Closures from readiness-030 stand unless noted.

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | As readiness-030 recorded; SLICE-001 matter. |
| F-002 | 001 | fixed | As readiness-030 recorded. v035 changes no compose, environment or settings file (Prohibited-paths, line 40). |
| F-003 | 001 | fixed | As readiness-030 recorded. |
| F-004 | 001 | fixed | As readiness-030 recorded; TASK-010 done. |
| F-005 | 001 | fixed | As readiness-030 recorded. |
| F-006 | 001 | fixed | As readiness-030 recorded. |
| F-007 | 001 | fixed | As readiness-030 recorded; SLICE-001 matter. |
| F-008 | 001 | fixed | As readiness-030 recorded. v035's TASK-024 Rollback names the switch off and 1756d3c (line 441). |
| F-009 | 001 | fixed | As readiness-030 recorded. |
| F-010 | 002 | fixed | S10 is carried in v035 (line 99). |
| F-011 | 003 | fixed | As readiness-030 recorded; SLICE-001 matter. |
| F-012 | 003 | fixed | As readiness-030 recorded; SLICE-001 matter. |
| F-013 | 004 | fixed | As readiness-030 recorded. |
| F-014 | 004 | fixed | As readiness-030 recorded. v035 records komy's Q-097 acceptance in prose (line 73). |
| F-015 | 005 | withdrawn | As readiness-006 recorded. |
| F-016 | 005 | withdrawn | Superseded by F-017. |
| F-017 | 006 | fixed | As readiness-030 recorded. |
| F-018 | 006 | fixed | As readiness-030 recorded; TASK-016 done. |
| F-019 | 007 | fixed | As readiness-030 recorded. |
| F-020 | 007 | fixed | As readiness-030 recorded. |
| F-021 | 007 | fixed | As readiness-030 recorded. |
| F-022 | 008 | withdrawn | As readiness-009 recorded. |
| F-023 | 009 | withdrawn | As readiness-010 recorded. |
| F-024 | 010 | withdrawn | As readiness-011 recorded. |
| F-025 | 010 | fixed | As readiness-030 recorded. |
| F-026 | 011 | fixed | As readiness-030 recorded. |
| F-027 | 012 | fixed | As readiness-030 recorded. |
| F-028 | 012 | fixed | As readiness-030 recorded. |
| F-029 | 013 | fixed | As readiness-030 recorded. |
| F-030 | 013 | fixed | As readiness-030 recorded. v035 leaves the planner on after TASK-024 under komy's v018 decision, to be confirmed at approval (lines 59, 440). |
| F-031 | 013 | fixed | As readiness-030 recorded. |
| F-032 | 013 | fixed | As readiness-030 recorded. TASK-024 AC7 checks one end state. |
| F-033 | 014 | fixed | As readiness-030 recorded. |
| F-034 | 014 | fixed | As readiness-030 recorded. |
| F-035 | 014 | fixed | As readiness-030 recorded. |
| F-036 | 015 | fixed | As readiness-030 recorded. |
| F-037 | 015 | fixed | As readiness-030 recorded. |
| F-038 | 015 | fixed | As readiness-030 recorded. |
| F-039 | 016 | withdrawn | As readiness-017 recorded. |
| F-040 | 016 | withdrawn | Superseded by F-047. |
| F-041 | 017 | fixed | As readiness-030 recorded. |
| F-042 | 017 | fixed | As readiness-030 recorded. |
| F-043 | 017 | fixed | As readiness-030 recorded. |
| F-044 | 017 | fixed | As readiness-030 recorded. |
| F-045 | 017 | fixed | As readiness-030 recorded. |
| F-046 | 017 | fixed | As readiness-030 recorded. v035 allows no compose change (S5). |
| F-047 | 017 | fixed | As readiness-030 recorded. I-001's window is protected by not deploying before day 8 (S4). |
| F-048 | 017 | fixed | As readiness-030 recorded. |
| F-049 | 018 | fixed | As readiness-030 recorded. |
| F-050 | 018 | withdrawn | Superseded by F-056. |
| F-051 | 018 | withdrawn | Superseded by F-057. |
| F-052 | 018 | withdrawn | Superseded by F-058. |
| F-053 | 018 | withdrawn | Superseded by F-059. |
| F-054 | 019 | fixed | As readiness-030 recorded; no RISK id, so not accepted-risk. |
| F-055 | 019 | fixed | As readiness-030 recorded. |
| F-056 | 019 | fixed | As readiness-030 recorded. |
| F-057 | 019 | fixed | As readiness-030 recorded. |
| F-058 | 019 | fixed | As readiness-030 recorded. |
| F-059 | 019 | fixed | As readiness-030 recorded. |
| F-060 | 020 | fixed | As readiness-030 recorded. |
| F-061 | 020 | fixed | As readiness-030 recorded. |
| F-062 | 020 | fixed | As readiness-030 recorded. |
| F-063 | 020 | fixed | As readiness-030 recorded. |
| F-064 | 020 | fixed | As readiness-030 recorded. |
| F-065 | 020 | fixed | As readiness-030 recorded. |
| F-066 | 021 | fixed | As readiness-030 recorded; no RISK id, so not accepted-risk. |
| F-067 | 021 | fixed | As readiness-030 recorded. |
| F-068 | 021 | fixed | As readiness-030 recorded. |
| F-069 | 022 | withdrawn | As readiness-029 recorded. |
| F-070 | 022 | withdrawn | As readiness-029 recorded. |
| F-071 | 023 | withdrawn | As readiness-029 recorded. |
| F-072 | 023 | fixed | As readiness-030 recorded. |
| F-073 | 023 | fixed | As readiness-030 recorded. The old bands and engine are retired by TASK-019 and TASK-023 under ADR-016 (5) and ADR-018. |
| F-074 | 023 | fixed | As readiness-030 recorded. |
| F-075 | 023 | fixed | As readiness-030 recorded. |
| F-076 | 023 | fixed | As readiness-030 recorded. The Q-090 reading is carried for new Swahili lines (TASK-020 AC4). |
| F-077 | 023 | fixed | As readiness-030 recorded. |
| F-078 | 024 | fixed | As readiness-030 recorded. |
| F-079 | 024 | fixed | As readiness-030 recorded. The limits gate it concerned is retired by TASK-023. |
| F-080 | 024 | fixed | As readiness-030 recorded. |
| F-081 | 024 | fixed | As readiness-030 recorded. |
| F-082 | 025 | fixed | As readiness-030 recorded. |
| F-083 | 025 | fixed | As readiness-030 recorded. |
| F-084 | 025 | fixed | As readiness-030 recorded. |
| F-085 | 025 | fixed | As readiness-030 recorded. |
| F-086 | 026 | fixed | As readiness-030 recorded. |
| F-087 | 026 | fixed | As readiness-030 recorded. |
| F-088 | 026 | fixed | As readiness-030 recorded. |
| F-089 | 027 | fixed | As readiness-030 recorded. |
| F-090 | 027 | fixed | As readiness-030 recorded. |
| F-091 | 027 | fixed | As readiness-030 recorded. |
| F-092 | 028 | withdrawn | As readiness-029 recorded. |
| F-093 | 028 | withdrawn | As readiness-029 recorded. |
| F-094 | 029 | withdrawn | As readiness-030 recorded (moot: TASK-016 done; the limits-gate display it concerned is retired by TASK-023). |
| F-095 | 029 | withdrawn | As readiness-030 recorded (moot for the same reason). |
| F-096 | 029 | withdrawn | As readiness-030 recorded (moot: the citations were in v032's TASK-016). |
| F-097 | 030 | fixed | komy reopened Gate 4 (MANIFEST row 499). Design v015 (approved, row 785) names the single exception in VER-219, ADR-018 and the shared-files table (line 1070). v035 lines 52 to 56 and 114 state the old property (a drawing on the reopened plan page), its successor on the same line (the warning is shown, no drawing), and the drawing's cover (SLICE-010's VER-034 test). TASK-019 AC5 bounds the change by diff to that one line, and S10 stops any other. The clone shows line 200 is the only kept assertion that needs a drawing. The sponsor's allowance under CON-001 is asked for at approval (line 80). Every other kept file was declared read for old-page assumptions (line 57). I confirmed that for the field keys, wording keys and counts; see O-2 for the page rules. |
| F-098 | 030 | fixed | TASK-019 AC6, TASK-020 AC5, TASK-021 AC6, TASK-022 AC6 and TASK-023 AC2 each require: full suite green at the head, kept tests passing, kept files byte-identical except the one assertion, and only allowed test files changed. TASK-017 AC7 and TASK-018 AC7 allow no test change. To stay within 7 criteria, v034's TASK-019 and TASK-020 were split (TASK-017 to TASK-024). |
| F-099 | 030 | fixed | Table gap: TASK-022 AC1 checks the neutral "not planned" message in the page's language, no plan row, no AI request, one table-error count and one alert holding counts only (design flow 2 (b) and the failure table). Form texts: TASK-019 AC3 checks the coverage statement, the warning, the money warning and the notice, word for word from the wording list in both languages before submit. The notice must name the new answers and no budget band. |
| F-100 | 030 | fixed | CON-006 is named (lines 43, 143; TASK-019 Constraints; TASK-023 Links and Constraints). VER-004 and VER-012 are traced to the kept link test (line 105) and to TASK-022 AC4 and AC5. VER-029 is cited as "versions-on-output part only" (TASK-017 AC4). VER-027 is split into an automated part (AC2) and komy's inspection part (AC6). VER-017 is cited as the "made-up test-copy reading part only" (TASK-020 AC4). |
| F-101 | 030 | fixed | The preface (lines 10 to 22) names the predecessor and why it was withdrawn, and lists what changed, finding by finding. It says "the next handoff freeze after v034" rather than "v035", but the bundle MANIFEST (Version v035, Previous v034) makes that unambiguous. |
| F-102 | 030 | fixed | Line 82 lists RISK-207 apart from the residual risks: linked by TASK-023, "Residual: no", no acceptance row, none claimed. |
| F-103 | 030 | fixed | Lines 115 to 122 state the fixture name, the `county` and `layers` keys, the refused `9999999`, the twelve wording keys, the four outcome kinds, the cookieless inline set and the migration-check expectation. TASK-019 Delegated-choices excludes `county` and `layers` from the free field names, and TASK-019 AC2 refuses `9999999`. Each was confirmed in the clone. |

Verdict: READY WITH ACCEPTED RISKS
