# Review - readiness pass 023

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 023
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v026
Candidate-hash: sha256:7ea10f9a2a3d2d5965dfe91f2e36d3bc167003fa5e487d9902b208fc0fcfa7d8
Inputs: .discovery/I-002/baselines/handoff/v026/artifacts/07-execution-handoff.md. Read: lines 1 to 1148 (header with the new v026 paragraph at 334 to 380, Progress, Packet, Prohibited-paths at 416, Build-test-constraints, Repository and base with the new "Drift assessment 8c5f960 to 593bcaf" at 686 to 697, both defect subsections, Blocking questions, Accepted non-blocking uncertainties, Approvals, Change control S1 to S10, Existing tests, Finished tasks at the final head, Owner's standing rules, Slice-wide decisions, Task order, TASK-004) and 1438 to 1581 (TASK-014, TASK-010, TASK-015, TASK-016). Searched v026 for `F-069`, `F-070`, `readiness-022` and `not re-run`. Charter .discovery/_toolkit/roles/independent-challenger.md; CLAUDE.md; earlier pass reviews/readiness-022.md in full. To check what the packet cites: .discovery/I-002/MANIFEST.md rows 18, 110 to 117 (row 117 holds this hash as the handoff/v026 candidate), 146 to 151 (approvals of handoff v022, v024, v025, requirements v014, design v009, delivery v006), 310 to 330 (risk acceptances, RISK-215 included), 352, 353, 541, 554, 559 and 564; design v009 adr/ADR-016.md in full, 05-data-and-risk.md VER-212 (lines 640 to 645), 04-system-design.md lines 340 to 371 and 1105 to 1120; reviews/design-009.md in full (F-050 to F-052); requirements v014 02-requirements.md FR-002 (1075 to 1086), FR-009 (1187 to 1201) and VER-009 (1686 to 1690); delivery v006 06-delivery-map.md lines 405 to 422; evidence/I002-TASK-010/sitting.md lines 50 to 62; evidence/I001-TASK-014/sitting.md in full (34 lines); .agent-pipeline/tasks/T-030.md "Test results". Build clone /home/user/nakuru-poultry-platform (read-only), file reads only: .git/HEAD (refs/heads/main), .git/refs/heads/main and .git/refs/remotes/origin/main (both 593bcaf411c929747cc6ef7e25a1b01a51fd59ff); apps/core/jobs.py and apps/core/alerts.py `send`; config/settings/production.py and the ENVIRONMENT lines of every settings module; apps/planner/engine.py imports and band lines, fields.py, models.py count models, routers.py, plans.py `_SLOTS`, ranges/houses.csv, the list of apps/planner/migrations/; apps/farmers/migrations/0006_notice_platform_wording.py; tests/test_planner_rules.py lines 15 to 130 and searches of tests/ for `under_200k`, `budget_band` and the engine tests' imports. Not checked, because I have no shell: the aggregate hash, `git diff`, `git log`, `git ls-remote`, CI runs (48548381982 included) and any local run. The dispatch included the lead's summary of what v026 brings and what to check. I used it only as a list of places to look and took every fact from the files above.
Verdict: NOT READY
Residual-risks: none named by this verdict. The packet links RISK-001, RISK-002, RISK-003, RISK-004, RISK-005, RISK-007, RISK-008, RISK-010, RISK-011, RISK-012, RISK-013, RISK-014, RISK-201, RISK-203, RISK-206, RISK-208 and RISK-215 (accepted 2026-12-10, MANIFEST row 330). These would carry to a READY WITH ACCEPTED RISKS verdict on a fixed version. Outside the field, as before and not accepted by this review: the widened exposure with no end date (v018); the PANIC-with-statement residual (accepted at the v024 approval, no RISK id); RISK-214 in prose (Q-097).

NOT READY. v026 is a real step forward. TASK-015 carries ADR-016 (1) to (8) faithfully. The design-009 findings F-050, F-051 and F-052 are written into its Constraints. Its seven criteria map onto VER-001, VER-009 and VER-212 (0) to (8) without gaps I could find. The engine, its loader, its tables, `BUDGET_BANDS` and the engine's two merged test files are named byte-identical, and AC3 checks this with `git diff`. TASK-016 keeps app.env, .env, compose and the database settings unchanged, leaves visitors' plans alone, and hands the deploy's end time to I-001.

But four medium findings would make the building team stop, false-fail or guess:
- **F-071.** TASK-016's migrate expectations are wrong for the commit it deploys. The deploy also carries pull request 28's farmers migration. Any planner migration TASK-015 adds for its counts is also recorded on the planner database. So a correct deploy on the live copy, with the planner on, stops under S9 halfway through.
- **F-072.** TASK-016 AC3's "plan count unchanged" and "stand-in records no request" cannot hold reliably on a copy whose planner is public. The last sitting met a visitor's plan.
- **F-073.** An unchanged engine test requires every wording entry to format with the plan's slot names. The new per-answer lines need slots of their own, and the packet does not say how to add them without breaking that test.
- **F-074.** "Production settings" for the drift check cannot be started as written: production.py refuses the stand-ins. The only places the daily run can live are fixed by a closed apps/core/jobs.py. One slice-wide line says production startup checks and sign-off records are not built in this slice.

Each one needs a packet-only fix; none needs a design or requirements change. This review approves nothing and accepts no risk.

## What v026 changed, checked

- **Baselines and approvals.**
  - Packet lines 408 to 410 give requirements v014, design v009 and delivery v006, with the hashes in MANIFEST rows 112, 115 and 116.
  - Approval rows 149 to 151 match "Approvals and residual-risk acceptance" (lines 1031 to 1033).
  - RISK-215 is accepted (row 330, receipt user-turn:2026-12-10-accept-risk-215-210-213) and is linked at line 1036. RISK-210 and RISK-213 are correctly not linked to the remaining tasks.
- **Drift, 8c5f960 to 593bcaf.**
  - The clone's HEAD is refs/heads/main, and local main and origin/main are 593bcaf411c929747cc6ef7e25a1b01a51fd59ff, the Base-sha at line 414.
  - The drift table (lines 689 to 695) names one merge, pull request 28 (T-032). I could not run `git diff`.
  - The path list is consistent with what I read: apps/farmers/migrations/0006_notice_platform_wording.py exists, and nothing under apps/planner/ is newer than 0005.
  - "Packet-only, outside I-002" holds for TASK-015. For TASK-016 it misses that this merge goes live with TASK-016's deploy (F-071, F-075).
- **TASK-015 against ADR-016 and design-009.**
  - In-scope and Fixed-decisions follow ADR-016 (1) to (8): the separate offered list, `step` "any", the copy outside the loader's folder, validator clauses (a) to (d) and the band part of (e), 0.3048, rounding, line order, submit order (i) to (v), the engine as judge, the two counts and alerts, and both drift checks.
  - The existing `alerts.send` (apps/core/alerts.py line 15) does exist and sends email and an SMS-outbox message to komy, as CON-002 needs.
  - F-050 is in Constraints and AC3: 32 combinations, "empty exactly when" only for an offered band, the budget-choice line for off-list values.
  - F-051 is in Constraints and AC4, but as an evidence duty only. The home and time limit are delegated with no bound (F-074).
  - F-052 is in Constraints and AC5: "not expected", gaps tested in the single run and the land ask, 536 probes, the count on komy's page.
  - VER-212 (2)'s "confirm, a final design, a remake and Delete my plan now" are rightly left out of AC4, since they are not built in this slice.
  - AC1 to AC7 each give input, output, environment, fixtures, tolerance, method and owner. Seven criteria.
- **Prohibited-paths and the engine.**
  - At 593bcaf, apps/planner/engine.py imports only `fields` and `tables`, and reads `fields.BUDGET_BANDS` (line 41 of fields.py, `["under_200k", "k200k_to_500k", "over_500k"]`). That list currently also feeds the form's choices (fields.py line 48). So the packet's rule, "BUDGET_BANDS exactly as at Base-sha, a separate offered list may be added", is the right cut and is checkable.
  - tests/test_planner_plan.py and tests/test_planner_rules.py use no `under_200k`, so they need not change for v014.
  - Two couplings the packet does not name are F-073.
  - deploy/, config/, .github/workflows/, templates/web/ and every non-I-002 test stay byte-identical. S5 has no exception for TASK-015 or TASK-016.
- **TASK-016 safety on the live copy.**
  - Out-of-scope forbids any change to app.env, .env, Caddy, compose, setup.sh, update.sh, host/ and the database settings, and any switch-off for the sitting.
  - The db service is not recreated, since compose is unchanged since 8c5f960.
  - S6 is read correctly for after TASK-010 (relay record line 59 shows TASK-010 passed).
  - The wording reading by komy or a trusted Swahili speaker is a precondition before the deploy, as delivery question 9 was answered (evidence/I001-TASK-014/sitting.md line 33).
  - AC5 rechecks the three database settings and searches every journal and /var/log.
  - The I-001 hand-off gives the deploy's end time as the point after which I-001's new day 0 falls. This is consistent with komy's "Add as soon as ready" (I001-TASK-014 sitting line 25) and the delivery v006 approval's delivery-rep consequence (MANIFEST row 151).
  - Rollback names 8c5f960.
  - Problems are F-071, F-072, F-075 and F-076.
- **Traceability and format.** Both new tasks carry Owning-gate, Links, Verification and every field the template asks for. Neither prescribes a source file, except the ones ADR-016 makes contractual. TASK-015 has 7 criteria and TASK-016 has 6. "Task order" and "Finished tasks at the final head" name TASK-015 then TASK-016 and the triggers for TASK-015's head. The S7 refresh between the two tasks is stated.

## Findings

### F-071 - [medium] TASK-016's migrate expectations do not match the commit it deploys, so a correct deploy stops under S9 on the live copy
- Where:
  - TASK-016 In-scope (line 1560): "its `migrate` on the default database applying only what TASK-015 adds, if anything, and `migrate --database planner` as the owner expected to print 'No migrations to apply' (anything else, or an error, is stopped and reported under S9 ...)". TASK-016 Migration (line 1566): "on the planner database nothing expected".
  - TASK-015 Migration (line 1529): "at most additive platform-database migrations for the two new counts, none dropping, renaming or altering a table or column".
  - Against:
    - the copy runs 8c5f960 (TASK-016 Problem; I001-TASK-014 sitting line 4);
    - pull request 28 added apps/farmers/migrations/0006_notice_platform_wording.py (packet line 695; the file at 593bcaf publishes notice v2.0 as current);
    - apps/planner/routers.py at 593bcaf, which sends a planner model to the platform database only if its name is in `PLATFORM_MODELS`;
    - the packet's own facts that `migrate --database planner` records every planner migration in the planner database's migration record and prints "Applying ... OK" there even when it runs nothing (lines 555 to 559, 657 to 662; TASK-010 Migration, line 1492, for 0005).
- Problem:
  - The deploy to the refreshed Base-sha runs `migrate` on the default database. That applies farmers.0006 from pull request 28 as well as anything TASK-015 adds. "Only what TASK-015 adds" is therefore false.
  - The two new counts have no column or table at 593bcaf: OutcomeCount has only `requested`, `withheld`, `not_made` and `turned_away`. So TASK-015 will almost certainly add a planner migration. Then `migrate --database planner` prints "Applying planner.0006_... OK", not "No migrations to apply", even though it creates nothing there.
  - Both are stop conditions under TASK-016's own wording. Both happen after update.sh has already put the new code live with the planner on.
  - Also, TASK-015's "none ... altering a table" leaves open whether adding a field to OutcomeCount (ALTER TABLE ADD COLUMN) is allowed, while TASK-016 assumes "additive count tables".
  - No TASK-015 criterion checks that a new count model is added to `PLATFORM_MODELS`. Without that, the router puts the new table in the planner database, against ADR-002's "counts in the platform database".
- Why it matters: The building team either stops a correct deploy halfway on the internet-reachable copy, or ignores a stated stop rule.
- Requested change:
  - In TASK-016 In-scope and Migration, state the expected migrate output for the actual move from 8c5f960:
    - on the default database, farmers.0006 plus TASK-015's migrations (named from its evidence);
    - on the planner database, the same planner migrations recorded with "Applying ... OK" and no table created, checked with a read-only table listing as TASK-010 did.
    Then stop only on anything else.
  - In TASK-015, say plainly whether the counts may be new columns or must be new tables. Add to AC7 a check, for example `sqlmigrate` on both databases as TASK-012's evidence did, that the new count storage is created on the platform database only.

### F-072 - [medium] TASK-016 AC3 and AC4 use whole-copy counts that visitors on the public planner can move
- Where:
  - TASK-016 AC3 (line 1578): "the plan count is unchanged and the stand-in records no request (komy's page: requested unchanged, invalid inputs up by the number of refusals)", tolerance "zero plans; zero stand-in requests".
  - AC4 (line 1579): both new counts "0 for the day".
  - Against:
    - TASK-016 Problem and S6 (the planner is public with no end date, visitors' plans are not touched);
    - relay record evidence/I002-TASK-010/sitting.md line 59: during TASK-010's second resume a plan "not made by the tester" was created at 07:12:52 UTC.
- Problem: The counts and the plan table are copy-wide and hold nothing about who submitted. A visitor's valid submit during AC3 adds a plan, a stand-in request and a "requested" count. A visitor's refusal adds an invalid input. The criterion then fails on a correct build, or the tester has to decide on the spot how to attribute counts. TASK-010 AC6 solved the same problem with creation times against the run records. TASK-016 AC6 does so for the end state, but AC3 and AC4 do not.
- Why it matters: A false fail on the live copy sends the work back for nothing. A tester who quietly explains differences away weakens the evidence.
- Requested change:
  - Base AC3's "no plan, no AI request" on what one client can observe for its own submits: the response page, and no plan link in it.
  - Base the copy-wide readings on a before and after window. Differences that plan creation times or count timing show do not match the tester's submits are recorded and attributed to visitors, not failed. A difference that matches a tester's refusal is a fail.
  - State the same tolerance for AC4's "for the day" counts, or read them as before-and-after differences over the sitting.

### F-073 - [medium] An unchanged engine test constrains the new wording entries' slots, and the engine tests depend on files TASK-015 may change
- Where:
  - Prohibited-paths (line 416) and AC7 (line 1545): tests/test_planner_plan.py and tests/test_planner_rules.py unchanged and passing; TASK-015 may change "I-002's tests and fixtures".
  - TASK-015 AC6: "each wording entry uses only the slots its line supplies".
  - Against, at 593bcaf: tests/test_planner_rules.py lines 24 to 30 and 85 to 90, `test_every_wording_entry_formats_with_the_plan_slots`, which calls `entry[lang].format(**FULL_SLOTS)` for every entry in `wording.ENTRIES`. `FULL_SLOTS` is apps/planner/plans.py `_SLOTS` plus `warmth_method`, `reason`, `day` and `action`.
  - Also: tests/test_planner_rules.py line 19 imports `BASE` from tests/planner_plan_fixtures.py, and line 80 imports `Q057` from tests/test_planner_form.py.
- Problem:
  - The new per-answer lines need slots such as a smallest value, a largest value, the land's two sides and a band. If they go into `wording.ENTRIES` under names that are not in `_SLOTS`, `.format` raises KeyError and an engine test the packet forbids changing fails.
  - The ways out are real choices, and the packet names none: put the refusal entries somewhere other than `wording.ENTRIES`; reuse existing slot names; or extend `plans._SLOTS`. Extending `_SLOTS` is a plan-code change, which fires TASK-006's re-inspection trigger (line 1079).
  - Separately, the engine's tests are "unchanged", but their fixture module and `Q057` live in files TASK-015 may change. Those files can change what the engine tests check without the test files changing.
- Why it matters: VER-212 (0) and S3 rest on these two test files staying meaningful. A builder who hits the KeyError either stops under S3 or picks a route that triggers a komy re-inspection nobody planned.
- Requested change:
  - Name this test's constraint in TASK-015 Constraints, and either name the allowed route or delegate it explicitly. If `_SLOTS` may grow, say whether that fires TASK-006's re-inspection.
  - Add tests/planner_plan_fixtures.py, and the `Q057` text in tests/test_planner_form.py, to what stays as at Base-sha, or allow additions only. That way the engine's merged tests keep their meaning.

### F-074 - [medium] The production drift check cannot be run with production settings as written, its home is fixed by a closed file, and one slice-wide line forbids it
- Where:
  - TASK-015 Outcome, Constraints (F-051 carried), Delegated-choices ("where and how the production drift check is scheduled") and AC4 (environment "test copy with production settings for the drift check").
  - Slice-wide "Not built in this slice, and not to be built ahead of it" (line 1102): "... sign-off records and production startup checks ...".
  - TASK-016 AC4 ("limits list check failed" 0 for the day).
  - Against, at 593bcaf:
    - config/settings/production.py lines 21 to 25 raise RuntimeError when the SMS or ledger adapter is a stand-in, and no real adapter exists (CON-002);
    - config/ is byte-identical, and the local-only settings allowance is for TASK-008 AC5 only;
    - `ENVIRONMENT` is "staging" for hosted_staging.py and "production" only in production.py;
    - apps/core/jobs.py, which is not I-002's file and so is byte-identical, registers only the hourly `planner_sweep` for the planner (line 44), and `run_due` runs every job one after another in one loop (lines 63 to 85).
- Problem:
  - "Production settings" cannot be started on any copy this packet allows. The test can only override a setting such as `ENVIRONMENT`. That also decides which copies run the startup and daily check: the CI test copy, the hosted copy (staging) or production only. The packet does not say.
  - A daily run cannot get its own job entry. It can only ride inside the hourly `planner_sweep` or run at process start. In the worker's sequential loop, about 16,000 engine runs hold up every minute job (sms_send, ledger_probe) for as long as they take. The packet asks the builder to "state" a time limit but sets no bound, which is the open part of design-009 F-051.
  - Line 1102 still says sign-off records and production startup checks are not to be built in this slice. TASK-015 builds a made-up sign-off record and a check that runs "at startup" in production.
  - For TASK-016, whether the hosted copy runs the check changes what AC4's "0" means and whether submits are briefly closed right after the deploy.
- Why it matters: The planner would have to decide an architecture point: which settings mean "production" without touching config/, and whether a long check may sit in the shared job loop. It would also have to override a stated scope rule.
- Requested change:
  - State how "production settings" is met in tests, for example a test that overrides `ENVIRONMENT` to "production" on the CI settings. State which copies run the startup and daily check, and what TASK-016 then expects right after the deploy.
  - State that the daily run uses the existing `planner_sweep` entry or another I-002 hook, since apps/core/jobs.py is closed. Give a bound on how long it may hold the worker's loop, or require it to yield, so that minute jobs are not delayed beyond a stated time.
  - Amend line 1102 so that the answer-limits copy's made-up sign-off record and its drift check are out of that exclusion.

### F-075 - [low] TASK-016 puts pull request 28 (T-032) on the live copy without saying so or checking it, though komy's delivery approval mentions it
- Where:
  - TASK-016 Problem, Outcome, Blast-radius, Rollback (lines 1551 to 1568).
  - Drift assessment 8c5f960 to 593bcaf (line 697: "the two changed platform tests are existing files at Base-sha that TASK-015 and TASK-016 do not change").
  - Against: MANIFEST row 151 (delivery v006 approval, product-owner consequence: "TASK-016 (hosted deploy and check with the T-032 wording)"); apps/farmers/migrations/0006_notice_platform_wording.py (publishes notice v2.0 as current; its reverse leaves v2.0 in place once any acceptance points to it).
- Problem:
  - The copy moves from 8c5f960, so T-032's farmer-facing wording, the new notice version and the changed landing.html text go live with this deploy. TASK-016 does not mention this in Blast-radius and has no check of it, though komy approved delivery v006 on the understanding that it is "with the T-032 wording".
  - Rollback to 8c5f960 does not say that notice v2.0 stays current in the platform database.
- Why it matters: komy's approved expectation is not traced to a criterion. And the rollback statement "refusals stored nothing; added count tables stay harmless" is incomplete.
- Requested change: Name T-032's changes in TASK-016's Blast-radius and Rollback, including the notice row. Either add a light check (for example one T-032 page answering with its new text), or state that T-032's own record covers it and that the approval's "with the T-032 wording" means only that it rides along.

### F-076 - [low] The route for a wording line found wrong before TASK-016 is not one the packet allows
- Where: TASK-016 Constraints (line 1564): "a line found wrong goes back to the building team as a TASK-015 follow-up through the lead, and the deploy waits". Against: S7 (line 1070), which allows only TASK-015's own pull request, and then only the refresh, before TASK-016; "Task order" (line 1110) names no follow-up task.
- Problem: After TASK-015 is merged, a follow-up pull request is drift. There is no task for it to be planned under. The reading also happens only after the merge, although TASK-015 AC6 already lists every entry before the merge.
- Why it matters: A wrong Swahili line found at the precondition leaves the building team with no task to plan, and the lead with an unplanned packet change.
- Requested change: Either hold the reading at TASK-015's merge approval, so that a wrong line is fixed inside TASK-015 (this still meets "Before the test copy"), or state the follow-up route: reject to readiness rework, a new task id, and the refresh it needs.

### F-077 - [low] F-069's record issue is unchanged in v026
- Where: header lines 330 to 332 (v025 paragraph: "TASK-004 to TASK-014's criteria ... word for word as in v024"); TASK-014 AC3 (line 1469) as reworded in v025; TASK-014 Outcome (line 1444), which still gives "(corrected acceptance at the v024 approval, 'Yes, accept (Recommended)', relay record line 48)" twice.
- Problem: As readiness-022 F-069 said, TASK-014 was built against v024's AC3, and the history paragraph claims no change. komy accepted F-069 with the v025 approval (MANIFEST rows 148 and 541) without a RISK id, so it cannot be closed as accepted-risk. The text was not corrected.
- Why it matters: This is trace only. TASK-014 is done and its criteria are not re-run, because compose does not change (line 1079).
- Requested change: In the next packet version, correct the v025 paragraph's claim and the duplicate parenthetical. Or the lead records the acceptance with `pex.sh risk accept` so that it can be closed as accepted-risk.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | SLICE-001 matter, recorded in handoff v006, not carried. |
| F-002 | 001 | fixed | Thread values still come only through the environment. TASK-016 changes no compose or app.env line. |
| F-003 | 001 | fixed | Closed by TASK-004 (merged). The rest stays within RISK-003. |
| F-004 | 001 | fixed | TASK-010 is done (relay record "Second resume"). Not repeated. |
| F-005 | 001 | fixed | The waiting address does not come back. |
| F-006 | 001 | fixed | TASK-009 AC5 (done). |
| F-007 | 001 | fixed | SLICE-001 matter, not carried. |
| F-008 | 001 | fixed | TASK-016 Rollback names 8c5f960 by the existing route. The missing notice-row point is F-075. |
| F-009 | 001 | fixed | TASK-004 AC6 is re-checked under "Finished tasks at the final head" for TASK-015's head. |
| F-010 | 002 | fixed | S10 unchanged. |
| F-011 | 003 | fixed | SLICE-001 matter, not carried. |
| F-012 | 003 | fixed | SLICE-001 matter, not carried. |
| F-013 | 004 | fixed | S3 still says no re-run rule applies. |
| F-014 | 004 | fixed | RISK-214 named in prose, citing Q-097 (line 1056). |
| F-015 | 005 | withdrawn | Moot, as readiness-006 recorded. |
| F-016 | 005 | withdrawn | Superseded by F-017, as readiness-006 recorded. |
| F-017 | 006 | fixed | Header still cites the 2026-12-04T18:36:23Z transition row. |
| F-018 | 006 | fixed | Only TASK-015 and then TASK-016 are to be run (lines 394, 1110). |
| F-019 | 007 | fixed | Unchanged. Line 136 is untouched by pull request 28 (line 697). |
| F-020 | 007 | fixed | Unchanged. |
| F-021 | 007 | fixed | TASK-008 AC5 is rerun once at TASK-015's head ("Finished tasks at the final head"). |
| F-022 | 008 | withdrawn | As readiness-009 recorded. |
| F-023 | 009 | withdrawn | As readiness-010 recorded. |
| F-024 | 010 | withdrawn | As readiness-011 recorded. |
| F-025 | 010 | fixed | "Finished tasks at the final head" now covers TASK-004 to TASK-014 at TASK-015's head against 593bcaf, with each trigger read. |
| F-026 | 011 | fixed | The inspection criteria are still listed with their triggers. |
| F-027 | 012 | fixed | As readiness-013 recorded; unchanged. |
| F-028 | 012 | fixed | As readiness-013 recorded; unchanged. |
| F-029 | 013 | fixed | As readiness-014 recorded. TASK-015 AC7 keeps both makemigrations checks. |
| F-030 | 013 | fixed | As readiness-016 recorded; no switch-off is planned. |
| F-031 | 013 | fixed | "What komy accepted, in full" unchanged. |
| F-032 | 013 | fixed | TASK-010 is done with one end state; TASK-016 leaves the switch on. |
| F-033 | 014 | fixed | As readiness-015 recorded. |
| F-034 | 014 | fixed | As readiness-015 recorded. MANIFEST row 518 and the packet record success on 8c5f960; 593bcaf's run is recorded as success (not verified here). |
| F-035 | 014 | fixed | As readiness-015 recorded; unchanged. |
| F-036 | 015 | fixed | As readiness-016 recorded. |
| F-037 | 015 | fixed | Closed for TASK-012; unchanged. |
| F-038 | 015 | fixed | As readiness-016 recorded; unchanged. |
| F-039 | 016 | withdrawn | As readiness-017 recorded. |
| F-040 | 016 | withdrawn | Superseded by F-047. |
| F-041 | 017 | fixed | As readiness-018 recorded. TASK-015 needs no Docker copy. |
| F-042 | 017 | fixed | As readiness-018 recorded. |
| F-043 | 017 | fixed | Applied in TASK-010, which is done. |
| F-044 | 017 | fixed | Applied in TASK-010, which is done. |
| F-045 | 017 | fixed | As readiness-018 recorded; unchanged. |
| F-046 | 017 | fixed | As readiness-018 recorded. TASK-015 and TASK-016 have no compose exception (S5). |
| F-047 | 017 | fixed | TASK-016's hand-off note to I-001 names the deploy's end time and the unchanged db log content. |
| F-048 | 017 | fixed | As readiness-018 recorded. The 2026-12-10 decisions are cited by relay record line or MANIFEST receipt. |
| F-049 | 018 | fixed | As readiness-019 recorded. |
| F-050 | 018 | withdrawn | Superseded by F-056, as readiness-019 recorded. |
| F-051 | 018 | withdrawn | Superseded by F-057, as readiness-019 recorded. |
| F-052 | 018 | withdrawn | Superseded by F-058, as readiness-019 recorded. |
| F-053 | 018 | withdrawn | Superseded by F-059, as readiness-019 recorded. |
| F-054 | 019 | fixed | As readiness-020 recorded; carried unchanged. komy's acceptance has no RISK id, so this is not closed as accepted-risk. |
| F-055 | 019 | fixed | As readiness-020 recorded; carried unchanged. |
| F-056 | 019 | fixed | As readiness-020 recorded; carried unchanged. |
| F-057 | 019 | fixed | As readiness-020 recorded; carried unchanged. |
| F-058 | 019 | fixed | As readiness-020 recorded; carried unchanged. |
| F-059 | 019 | fixed | As readiness-020 recorded; unchanged. |
| F-060 | 020 | fixed | As readiness-021 recorded. TASK-016 AC5 rechecks `log_min_messages` at `log`. |
| F-061 | 020 | fixed | As readiness-021 recorded; the acceptance record was F-066. |
| F-062 | 020 | fixed | As readiness-021 recorded; unchanged. |
| F-063 | 020 | fixed | As readiness-021 recorded; unchanged. |
| F-064 | 020 | fixed | As readiness-021 recorded. TASK-016's hand-off note restates the db log content. |
| F-065 | 020 | fixed | As readiness-021 recorded; applied in TASK-010 (relay record line 56). |
| F-066 | 021 | fixed | As readiness-022 recorded. The PANIC paragraph (line 1054) is unchanged. It has no RISK id, so this is not closed as accepted-risk. |
| F-067 | 021 | fixed | As readiness-022 recorded. |
| F-068 | 021 | fixed | As readiness-022 recorded. |
| F-069 | 022 | withdrawn | Superseded by F-077. komy accepted it with the v025 approval (MANIFEST rows 148, 541) without a RISK id. The text is unchanged in v026, so it is carried as F-077. |
| F-070 | 022 | withdrawn | Superseded by events: TASK-010 AC7 passed on the copy with all three settings for both logins on both databases (relay record line 55), which is the first independent check F-070 asked the packet to name. T-030's "Test results" now holds Run 1. Nothing is left for a packet sentence to warn about. |

Verdict: NOT READY
