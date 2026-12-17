# Review - readiness pass 024

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 024
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v027
Candidate-hash: sha256:3eb5bb515dcf17d386d98bc88d2adfcd9461567c5b4d9698216072b3298e676f
Inputs: .discovery/I-002/baselines/handoff/v027/artifacts/07-execution-handoff.md. Read: lines 320 to 459 (history paragraphs, with the corrected v025 paragraph at 332 to 338 and the new v027 paragraph at 388 to 410; Progress; Packet with Prohibited-paths at 446 and Build-test-constraints), 676 to 693, 716 to 729 (drift 8c5f960 to 593bcaf), 1016 to 1141 (Blocking questions, Accepted non-blocking uncertainties, Approvals, Change control S1 to S10, Existing tests, Finished tasks at the final head, Owner's standing rules, Slice-wide decisions at 1130 to 1137, Task order), 1468 to 1474 (TASK-014 head) and 1540 to 1611 (TASK-015 and TASK-016 in full). Searched v027 for `F-07`, `readiness-023`, `v027`, `relay record line 48`, the TASK-014 parenthetical, `Applying` and `only recorded`. Charter .discovery/_toolkit/roles/independent-challenger.md; CLAUDE.md; earlier pass reviews/readiness-023.md in full. To check what the packet cites: .discovery/I-002/MANIFEST.md rows 110, 117 and 118 (row 118 holds this hash as the handoff/v027 candidate), 326 to 331 (risk acceptances), 353 and 354; evidence/I002-TASK-010/sitting.md lines 10, 12, 23, 24 and 54 (migrate outputs on the hosted copy). Build clone /home/user/nakuru-poultry-platform (read-only), file reads only: apps/planner/routers.py; apps/core/routers.py `allow_migrate`; apps/farmers/migrations/0006_notice_platform_wording.py; deploy/server/update.sh's migrate line; apps/core/jobs.py in full; apps/planner/wording.py; apps/planner/wording.json lines 224 to 231 and its `choice_` keys; tests/test_planner_plan.py lines 26 to 105, 200 to 239 and 390 to 469; tests/test_planner_rules.py lines 20 to 149 and its imports; searches of tests/planner_plan_fixtures.py, tests/test_planner_plan.py and tests/test_planner_rules.py for `under_200k`, `budget_band`, `message_inputs_do_not_fit`, `set_override` and `.post(`; templates/web/landing.html and signin.html for AC2's T-032 strings; config/urls.py and apps/web/urls.py for the front page; the location of conftest.py (tests/conftest.py only). Not checked, because I have no shell: the aggregate hash, `git diff` between v026 and v027 or in the clone, `git log`, `git ls-remote`, CI runs and any local run; the exact text of Django 5.2's `sqlmigrate` output is from my knowledge of Django, not a run. The dispatch named the candidate, the format to follow and what to check; it held no drafts or author reasoning.
Verdict: NOT READY
Residual-risks: none named by this verdict. The packet links RISK-001, RISK-002, RISK-003, RISK-004, RISK-005, RISK-007, RISK-008, RISK-010, RISK-011, RISK-012, RISK-013, RISK-014, RISK-201, RISK-203, RISK-206, RISK-208 and RISK-215 (accepted 2026-12-10, MANIFEST row 331). These would carry to a READY WITH ACCEPTED RISKS verdict on a fixed version. Outside the field, as before and not accepted by this review: the widened exposure with no end date (v018); the PANIC-with-statement residual (accepted at the v024 approval, no RISK id); RISK-214 in prose (Q-097).

NOT READY. v027 closes six of the seven readiness-023 findings cleanly: F-072, F-073, F-074, F-075, F-076 and F-077 are fixed as asked. F-071 is fixed for the default database and for TASK-015's storage rule, but the planner-database half is still wrong.

Two medium findings would make the building team stop or guess:
- **F-078.** On the planner database, `migrate --database planner` will also print "Applying farmers.0006_notice_platform_wording... OK". The packet's own facts say the planner database records every app's migrations. TASK-016 calls any such extra line a stop under S9, so a correct deploy still stops halfway on the live copy, with the new code already running.
- **F-079.** The new start-up gate ("until its first run has passed, every new submit gets the busy message") applies to the CI test copy too. But tests/test_planner_plan.py must stay byte-identical, and so must tests/conftest.py. That file GETs the form, asserts a form token and submits, expecting a plan, with nothing that sets the check's state. The packet does not say that the gate must already be open in the plain test run. It also does not say that the check must not run, or need new tables, in update.sh's `migrate` process.

There are also two low findings (F-080, F-081) on exact expected outputs. Each fix is to the packet only; none needs a design or requirements change. This review approves nothing and accepts no risk.

## What v027 changed, checked

- **Candidate and scope of change.**
  - MANIFEST row 118 lists handoff/v027 as the candidate with this hash. Row 117 shows v026 withdrawn.
  - The v027 paragraph (lines 388 to 410) lists the changes "and only these". It keeps Base-sha 593bcaf and the baselines. Packet lines 438 to 444 still give requirements v014, design v009, delivery v006 and 593bcaf. I could not diff v026 against v027, so I checked each listed change where it lands. I found no unlisted change in the sections I read.
- **F-071, migrations.**
  - TASK-015 Migration (line 1559) now says columns with a default of 0 on the existing count table, or a new count table. It says the storage is on the platform database only and the router's platform list is extended. In-scope (line 1553) repeats the router change.
  - AC7 (line 1575) adds `sqlmigrate` on both databases. This matches apps/planner/routers.py at 593bcaf (`PLATFORM_MODELS` and `allow_migrate` by lower-cased model name).
  - TASK-016 (lines 1590, 1596) names farmers.0006 and TASK-015's migrations on the default database. That is right: update.sh line 19 runs `migrate --noinput` as the owner on the default database.
  - The planner-database expectation is incomplete (F-078).
- **F-072, live-copy counts.**
  - TASK-016 AC3 (line 1608) judges each refusal by what the client receives: the lines, no typed number, no plan link.
  - Copy-wide readings are now differences over the run's exact window, and visitor activity is recorded, never failed.
  - AC4 (line 1609) uses the same window rule for both new counts and separates the start-up period.
  - Documentation (line 1600) records the window and the visitor activity apart.
- **F-073, the engine's merged tests.**
  - TASK-015 Constraints (line 1557) names `test_every_wording_entry_formats_with_the_plan_slots` and puts the new entries outside `wording.ENTRIES`. It keeps `plans._SLOTS` unchanged and says TASK-006's trigger does not fire.
  - Prohibited-paths (line 446) and AC7 add tests/planner_plan_fixtures.py and the `Q057` constant.
  - This works at 593bcaf. apps/planner/wording.py line 20 sets `ENTRIES = DATA["entries"]`, so another top-level section of wording.json, or another file, stays outside it.
  - Neither engine test file refers to `message_inputs_do_not_fit`, `choice_under_200k` or `under_200k`. The fixtures use only `k200k_to_500k` and `over_500k`.
  - `test_every_rule_table_is_made_up_unchecked_and_fingerprinted` pins `tables.names()`. ADR-016's "outside the folder the engine's loader reads" keeps the copy out of that list.
- **F-074, the runtime drift check.**
  - (i) It runs on every copy whatever `ENVIRONMENT` is. Tests use the test settings with one `ENVIRONMENT` override. production.py is not used.
  - (iii) The daily run sits inside `planner_sweep`, and apps/core/jobs.py stays byte-identical.
  - (iv) There is a 5-minute limit, with interrupted-run behaviour.
  - (v) The effect on other jobs is stated. It matches jobs.py at 593bcaf: `run_due` runs jobs in one loop, a minute job's missed slot is not created again, and its body "processes everything due" on the next slot.
  - Slice-wide line 1132 now excepts the copy's made-up sign-off record and its drift check.
  - AC4 (line 1572) carries all of this. A new coupling the change exposes is F-079.
- **F-075, pull request 28.**
  - TASK-016 Blast-radius (line 1589) names T-032's wording and notice v2.0, and points to T-032's own record.
  - AC2 (line 1607) checks "For helpers, suppliers, pickup agrovets and the platform team." and "Contact the platform", and that "Contact komy" is absent. Both present strings are in templates/web/landing.html at 593bcaf (lines 158 and 252), and `/` renders landing.html.
  - Rollback (line 1598) states that v2.0 stays current, consistent with the migration's `unpublish`.
- **F-076, the wording reading.**
  - TASK-015 AC6 (line 1574) holds the reading before the merge, with a wrong line fixed in a further pass of TASK-015. "Accepted non-blocking uncertainties" (line 1022) says the same.
  - TASK-016's precondition (line 1594) is the record with no line left wrong, and TASK-016 does not start without it.
- **F-077, the v025 record.**
  - Lines 332 to 338 now say that TASK-014's AC3 was not word for word, and why it is not re-run.
  - The parenthetical "corrected acceptance at the v024 approval" appears once in TASK-014 (line 1474). Its other occurrence is under "Accepted non-blocking uncertainties" (line 1027).

## Findings

### F-078 - [medium] TASK-016's planner-database migrate expectation leaves out farmers.0006, so a correct deploy still stops under S9
- Where:
  - TASK-016 In-scope (line 1590): "`migrate --database planner` as the owner prints one 'Applying planner.<name>... OK' line for each of those same planner migrations ... any other migration line, a missing one or an error is stopped and reported under S9". Migration (line 1596): "on the planner database, the same planner migrations recorded only".
  - Against:
    - the packet's own "Accepted non-blocking uncertainties" (line 1028): `migrate --database planner` "went through every app's migrations", and the routers leave them "only recorded as applied in the planner database's own migration record";
    - apps/core/routers.py `allow_migrate` returns `db == "default"` for every non-planner app, and apps/planner/routers.py returns None for them;
    - apps/farmers/migrations/0006_notice_platform_wording.py is a `RunPython`. Django skips it on a database the router refuses, but still records it there and prints its "Applying ... OK" line;
    - the relay record, line 54: at 8c5f960 the planner database's `migrate --database planner` gave "No migrations to apply", so that record ends at 8c5f960 and lacks farmers.0006.
- Problem: After the move to the refreshed Base-sha, `migrate --database planner` prints "Applying farmers.0006_notice_platform_wording... OK" as well as TASK-015's planner lines. TASK-016's own rule makes that extra line an S9 stop. The stop happens after update.sh has already put the new code live with the planner on. This is the planner-database half of F-071, still unfixed.
- Why it matters: The tester either stops a correct deploy halfway on the internet-reachable copy, or ignores a stated stop rule.
- Requested change: In TASK-016 In-scope and Migration, add "Applying farmers.0006_notice_platform_wording... OK" to the expected planner-database output. Say it is recorded only, with nothing run or created there, which the read-only table listing already shows. Better still, state the rule generally: every migration new since 8c5f960, of any app, is recorded there, and only those.

### F-079 - [medium] The start-up drift gate on the CI copy collides with the byte-identical engine tests, and its process is not bounded away from update.sh's migrate
- Where:
  - TASK-015 Outcome (line 1546) and Constraints (line 1557) (i) and (ii): the check runs "on every copy where the planner runs ... the CI test copy"; "one run after each process start of the planner (never inside a farmer's request), its pass or fail shared with every web process; until its first run has passed, every new submit gets the busy message".
  - AC4 (line 1572): "form and submit show the busy message" while closed.
  - Delegated-choices (line 1556): "which process runs the start-up drift check and how its result is shared with the web processes".
  - Against, at 593bcaf:
    - tests/test_planner_plan.py, which must stay byte-identical (line 446; AC7). Its `_fresh_token` (lines 63 to 67) GETs `/planner/<lang>/` and asserts a `form_token` in the page. `_run_plan` (lines 217 to 220) then POSTs and the tests expect a plan page. Its only autouse fixtures reset the stand-in, the plans, the table overrides and the switch (lines 31 to 60). Nothing sets the drift check's state.
    - tests/conftest.py, which is an original-base file and so also byte-identical (line 446, "conftest.py").
    - deploy/server/update.sh line 19, which runs `manage.py migrate` in a fresh Django process before TASK-015's new count storage exists on the default database.
- Problem:
  - Several routes the delegation allows would break the engine's merged tests in CI. Examples: a shared pass flag in a database row, which pytest-django rolls back per test; a cache entry; or a check started in a background thread after start-up. The form GET would show the busy message, and `_fresh_token` would fail its assert. The test files and conftest.py cannot change to set the state. So the packet implicitly fixes part of the delegated choice: in the plain CI test process the gate must already be open before the first planner request, with no test setup. It does not say so.
  - Separately, "after each process start" without a bound could include update.sh's migrate process. If the check runs there and reads or writes the new count storage, or a state row that does not exist yet, the deploy fails before the migration is applied. TASK-016 would then stop on a defect the packet could have ruled out.
- Why it matters: A builder who picks the natural shared-state design meets failing tests that may not be changed (S3). The builder must then redesign mid-task or stop. VER-212 (0) and S3 rest on those tests staying meaningful and unchanged.
- Requested change: In TASK-015 Constraints, state the following:
  - In the CI test run, with the test settings and unchanged tests/conftest.py, tests/test_planner_plan.py and tests/test_planner_rules.py, the start-up check has passed before the first planner request. These tests then see the form and plans with no extra setup. The tests for "closed until first pass" set and restore that state themselves.
  - The start-up check runs only in the processes that serve or sweep the planner, such as the web and worker processes. It does not run in management commands such as `migrate`, `makemigrations` or `sqlmigrate`. It needs no table that a pending migration creates.
  - Add a matching line to AC4 or AC7.

### F-080 - [low] The expected `sqlmigrate` output is stricter than what Django prints for an allowed change
- Where: TASK-015 AC7 (line 1575): "`sqlmigrate planner <name> --database default` shows only adding columns with a default of 0 or creating a count table, and `sqlmigrate planner <name> --database planner` shows no statement"; tolerance "zero statements on the planner database".
- Problem:
  - For a field added with a Python `default=0`, Django 5.2 on PostgreSQL prints the `ADD COLUMN ... DEFAULT 0 NOT NULL` and then `ALTER COLUMN ... DROP DEFAULT`. A literal reading of "only adding columns" fails on the second statement. The Migration field forbids "constraint change of an existing column", but this is the new column.
  - On the planner database, `sqlmigrate` still prints its transaction wrapper (`BEGIN;`/`COMMIT;`) and per-operation comment lines. In Django 4.2 and later this includes a "-- (no-op)" comment, from my knowledge of Django, not run here.
  - So "no statement" needs a reading.
- Why it matters: The tester would have to judge on the spot whether a correct migration fails AC7.
- Requested change: State the expected output by kind. On default: ADD COLUMN or CREATE TABLE, with its indexes and constraints, plus the DROP DEFAULT that follows an added default, or say that `db_default` is to be used. On planner: only the transaction wrapper and comment or no-op lines, with no DDL or DML.

### F-081 - [low] TASK-016 does not say how the start-up check's pass is observed on the hosted copy, or what to do if it does not pass
- Where: TASK-016 In-scope (line 1590): "after the restart, the start-up drift check's first run passing (its pass time recorded) before AC3 starts"; Documentation (line 1600): "the start-up drift check's pass time". Against: TASK-015, which requires no place where the pass or its time can be read. komy's planner page shows counts, and TASK-015 Out-of-scope forbids changes to logging and loggers.
- Problem:
  - The tester can only infer the pass from the form no longer showing the busy message. With several web processes that inference may differ by process.
  - If the check fails, or does not pass within its 5-minute limit, on the copy's made-up tables, TASK-016 names no action. The copy then turns away every new submit with the planner on.
- Why it matters: The deploy-sitting tester would have to invent both the observation method and the stop route on the live copy.
- Requested change:
  - Either have TASK-015 make the check's last result and time visible somewhere TASK-016 may read, such as komy's planner page or a read-only command, or state in TASK-016 that the pass is observed by the form GET returning the form, polled until it does.
  - Add that a fail, or no pass within the limit plus a stated margin, is reported under S9, with komy's "limits list check failed" alert recorded.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | SLICE-001 matter, recorded in handoff v006, not carried. |
| F-002 | 001 | fixed | Thread values still come only through the environment. TASK-016 changes no compose, app.env or .env line (lines 1591, 1594). |
| F-003 | 001 | fixed | Closed by TASK-004 (merged). The rest stays within RISK-003. |
| F-004 | 001 | fixed | TASK-010 is done (relay record "Second resume"). Not repeated. |
| F-005 | 001 | fixed | The waiting address does not come back. |
| F-006 | 001 | fixed | TASK-009 AC5 (done). |
| F-007 | 001 | fixed | SLICE-001 matter, not carried. |
| F-008 | 001 | fixed | TASK-016 Rollback names 8c5f960 by the existing route, now with the notice row (line 1598). |
| F-009 | 001 | fixed | TASK-004 AC6 is re-checked under "Finished tasks at the final head" for TASK-015's head. |
| F-010 | 002 | fixed | S10 unchanged. |
| F-011 | 003 | fixed | SLICE-001 matter, not carried. |
| F-012 | 003 | fixed | SLICE-001 matter, not carried. |
| F-013 | 004 | fixed | S3 still says no re-run rule applies (line 1096). |
| F-014 | 004 | fixed | RISK-214 named in prose, citing Q-097 (line 1086). |
| F-015 | 005 | withdrawn | Moot, as readiness-006 recorded. |
| F-016 | 005 | withdrawn | Superseded by F-017, as readiness-006 recorded. |
| F-017 | 006 | fixed | Header still cites the 2026-12-04T18:36:23Z transition row (line 429). |
| F-018 | 006 | fixed | Only TASK-015 and then TASK-016 are to be run (lines 424, 1140). |
| F-019 | 007 | fixed | Unchanged. Line 136 is untouched by pull request 28 (line 727). |
| F-020 | 007 | fixed | Unchanged. |
| F-021 | 007 | fixed | TASK-008 AC5 is rerun once at TASK-015's head ("Finished tasks at the final head"). |
| F-022 | 008 | withdrawn | As readiness-009 recorded. |
| F-023 | 009 | withdrawn | As readiness-010 recorded. |
| F-024 | 010 | withdrawn | As readiness-011 recorded. |
| F-025 | 010 | fixed | "Finished tasks at the final head" covers TASK-004 to TASK-014 at TASK-015's head against 593bcaf, with each trigger read. |
| F-026 | 011 | fixed | The inspection criteria are still listed with their triggers. |
| F-027 | 012 | fixed | As readiness-013 recorded; unchanged. |
| F-028 | 012 | fixed | As readiness-013 recorded; unchanged. |
| F-029 | 013 | fixed | As readiness-014 recorded. TASK-015 AC7 keeps both makemigrations checks. |
| F-030 | 013 | fixed | As readiness-016 recorded; no switch-off is planned. |
| F-031 | 013 | fixed | "What komy accepted, in full" unchanged. |
| F-032 | 013 | fixed | TASK-010 is done with one end state; TASK-016 leaves the switch on. |
| F-033 | 014 | fixed | As readiness-015 recorded. |
| F-034 | 014 | fixed | As readiness-015 recorded. 593bcaf's main CI run is recorded as success (line 723; not verified here). |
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
| F-046 | 017 | fixed | As readiness-018 recorded. TASK-015 and TASK-016 have no compose exception (S5, line 1098). |
| F-047 | 017 | fixed | TASK-016's hand-off note to I-001 names the deploy's end time and the unchanged db log content (line 1594). |
| F-048 | 017 | fixed | As readiness-018 recorded. |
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
| F-060 | 020 | fixed | As readiness-021 recorded. TASK-016 AC5 rechecks `log_min_messages` at `log` (line 1610). |
| F-061 | 020 | fixed | As readiness-021 recorded; the acceptance record was F-066. |
| F-062 | 020 | fixed | As readiness-021 recorded; unchanged. |
| F-063 | 020 | fixed | As readiness-021 recorded; unchanged. |
| F-064 | 020 | fixed | As readiness-021 recorded. TASK-016's hand-off note restates the db log content. |
| F-065 | 020 | fixed | As readiness-021 recorded; applied in TASK-010. |
| F-066 | 021 | fixed | As readiness-022 recorded. The PANIC paragraph (line 1084) is unchanged. It has no RISK id, so this is not closed as accepted-risk. |
| F-067 | 021 | fixed | As readiness-022 recorded. |
| F-068 | 021 | fixed | As readiness-022 recorded. |
| F-069 | 022 | withdrawn | Superseded by F-077, as readiness-023 recorded. F-077 is now fixed. |
| F-070 | 022 | withdrawn | Superseded by events, as readiness-023 recorded: TASK-010 AC7 passed on the copy with all three settings. |
| F-071 | 023 | withdrawn | Superseded by F-078. v027 fixes the default-database expectation, the count storage rule, the router list and the `sqlmigrate` check (lines 1553, 1559, 1575, 1590, 1596). The planner-database expectation still leaves out farmers.0006, and that remaining part is carried as F-078. |
| F-072 | 023 | fixed | TASK-016 AC3 judges refusals by the client's own response pages. AC3 and AC4 read copy-wide counts as differences over the run's window, and visitor activity is recorded, never failed (lines 1608, 1609, 1600). |
| F-073 | 023 | fixed | The new entries are kept outside `wording.ENTRIES`, and `plans._SLOTS` is unchanged, with TASK-006's trigger stated. tests/planner_plan_fixtures.py and `Q057` are byte-identical (lines 446, 1557, 1575). Checked against wording.py line 20 and the engine tests' imports at 593bcaf. |
| F-074 | 023 | fixed | The check runs on every copy with the test settings plus an `ENVIRONMENT` override. The daily run is inside `planner_sweep`, with a 5-minute limit, interrupted-run behaviour and the effect on other jobs, and the slice-wide exclusion is amended (lines 1557, 1572, 1132). Checked against apps/core/jobs.py. The gate's new coupling with the unchanged tests is F-079, a new matter. |
| F-075 | 023 | fixed | T-032 is named in Blast-radius, checked in AC2 with strings present at 593bcaf, and notice v2.0 is in Rollback (lines 1589, 1607, 1598). |
| F-076 | 023 | fixed | The reading is held before TASK-015's merge, a wrong line is fixed in a further TASK-015 pass, and TASK-016's precondition is the record (lines 1574, 1594, 1022). |
| F-077 | 023 | fixed | The v025 paragraph is corrected (lines 332 to 338). The duplicate parenthetical is gone; it appears once in TASK-014 (line 1474). |

Verdict: NOT READY
