# Review - readiness pass 025

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 025
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v028
Candidate-hash: sha256:c2423d2e8146104e28d5cbd0d868d671e26e696653575322a0bf4c608d8d02c8
Inputs: .discovery/I-002/baselines/handoff/v028/artifacts/07-execution-handoff.md. Read: lines 385 to 474 (the v026 and new v027 rework paragraphs at 388 to 428, Progress, Packet with Prohibited-paths at 464 and Build-test-constraints at 467) and 1540 to 1629 (the end of TASK-010, TASK-015 and TASK-016 in full). Searched v028 for `v028`, `F-078` to `F-081` and `readiness-024`. Charter .discovery/_toolkit/roles/independent-challenger.md; CLAUDE.md; earlier pass reviews/readiness-024.md in full. To check what the packet cites: .discovery/I-002/MANIFEST.md rows 117 to 119 (row 119 holds this hash as the handoff/v028 candidate) and 312 to 332 (risk acceptances); design v009 adr/ADR-016.md in full, and 04-system-design.md lines 340 to 378 plus a search for ADR-016, (8) and startup. Build clone /home/user/nakuru-poultry-platform (read-only), file reads only: apps/planner/apps.py; deploy/server/update.sh; deploy/server/compose.yaml; deploy/server/initdb/01-roles.sh; apps/core/alerts.py lines 1 to 35; apps/planner/jobs.py; apps/planner/views.py lines 40 to 79 (`public_on`); searches for `DEFAULT PRIVILEGES` and `planner_sweep`. Not checked, because I have no shell: the aggregate hash, `git diff` between v027 and v028 or in the clone, `git log`, CI runs and any run. What gunicorn does at worker boot (the arbiter kills a worker that has not reported within `timeout`, and loading the app counts toward that) comes from my knowledge of gunicorn, not a run. The dispatch named the candidate, the format and what to check. It also said that the lead accepted the daily failure record as consistent with ADR-016. That is the lead's reasoning, so I did not rely on it; I checked ADR-016 myself (see "What v028 changed, checked").
Verdict: NOT READY
Residual-risks: none named by this verdict. The packet links RISK-001, RISK-002, RISK-003, RISK-004, RISK-005, RISK-007, RISK-008, RISK-010, RISK-011, RISK-012, RISK-013, RISK-014, RISK-201, RISK-203, RISK-206, RISK-208 and RISK-215 (accepted 2026-12-10, MANIFEST row 332). These would carry to a READY WITH ACCEPTED RISKS verdict on a fixed version. Outside the field, as before and not accepted by this review: the widened exposure with no end date (v018); the PANIC-with-statement residual (accepted at the v024 approval, no RISK id); RISK-214 in prose (Q-097).

NOT READY. v028 closes all four readiness-024 findings: F-078, F-079, F-080 and F-081 are fixed as asked. But the start-up mechanism that v028 now fixes (the check runs inside each process's start-up, and its result is held in memory) brings in three medium findings. Each would make the building team or the deploy tester guess, or stop a correct release:

- **F-082.** Each web worker now runs about 16,000 engine runs before it serves anything at all, not only before it accepts submits. That covers every platform page, on the hosted copy and on production, even with the planner switched off. The 60-second bound is measured only in the test environment. It says nothing about the hosted server, where two web workers and the background worker start at the same moment. Past gunicorn's 120 seconds the workers are killed and restarted in a loop, and the whole site is down. TASK-016's stop route offers komy only "switch the planner off" or "leave it on", and neither fixes that. The packet's 5-minute limit on a start-up run can never be reached in a web worker.
- **F-083.** The start-up check "touches no database", yet a failed start-up run must "alert komy". The existing alert function writes two database rows and sends an email. Where and when the start-up alert is sent is left for the builder to invent.
- **F-084.** A failed start-up run in a web process is never tried again until that process restarts. The daily run happens in the background worker and cannot reopen it, but the packet says it can. In the other direction, an open daily failure record is cleared only by the next day's passing daily run. So after a release that fixes the copy, new submits can stay closed for up to a day.

There is also one low finding (F-085) about two small mismatches. Every fix is to the packet only, with no design or requirements change, unless the fix for F-082 chosen is to move the start-up run out of the web workers. This review approves nothing and accepts no risk.

## What v028 changed, checked

- **Candidate and scope of change.**
  - MANIFEST row 119 lists handoff/v028 as the candidate with this hash. Row 118 shows v027 withdrawn.
  - The v028 paragraph (lines 412 to 428) lists the changes "and only these". It keeps Base-sha 593bcaf and the baselines, and the Packet (lines 456 to 462) still gives requirements v014, design v009, delivery v006 and 593bcaf.
  - TASK-015 and TASK-016 sit 18 lines later than in v027, which matches the added paragraph. I could not diff the two versions. I found no unlisted change in the sections I read.
- **F-078, planner-database migrate.**
  - TASK-016 In-scope (line 1608) now expects one "Applying ... OK" line for every migration new to the planner database since 8c5f960, of any app, and names farmers.0006 and TASK-015's planner migrations. Migration (line 1614) says the same.
  - The real check is the read-only table listing (planner_plan and Django's migration record only). S9 covers an extra table or an error.
  - This matches apps/core/routers.py and apps/planner/routers.py as readiness-024 read them.
- **F-079, start-up mechanism.**
  - TASK-015 Constraints (ii) (line 1575): the check runs at the planner app's ready step, only in the web server, the worker command and the test runner, and is skipped in every other management command.
  - At 593bcaf, apps/planner/apps.py has `command_name(argv)` and calls it in `ready()`. update.sh line 19 runs `manage.py migrate` through `compose run`, so `command_name` returns `migrate` and the check is skipped there.
  - The worker is `python manage.py worker` (compose.yaml line 62), so the rule is an allow-list with `worker` as the one management command that is included. That is how I read "every other management command". Under `python -m pytest`, `command_name` returns None or a test path, and under gunicorn it returns `config.wsgi`. The builder can tell these apart, and the choice is delegated.
  - The result is held in memory, so it is not rolled back between tests. It runs once per test session, and AC4 (line 1590) requires the unchanged conftest.py and engine tests to pass with no extra setup.
- **F-080, `sqlmigrate`.** AC7 (line 1593) states the expected output by kind on both databases: ADD COLUMN or CREATE TABLE with its own indexes and constraints, the DROP DEFAULT that follows an added default, and only the wrapper and comment or no-op lines on the planner database.
- **F-081, seeing the start-up result.**
  - TASK-015 Constraints (vi) and In-scope put the result, its time and the process id on komy's planner page. TASK-016 In-scope reloads that page until it has seen every worker's process id, with the form GET as a second sign. There is a 5-minute plus 1-minute stop route with the alert recorded, and Documentation (line 1618) records it per process.
  - Problems that remain are in F-082.
- **The daily failure record (new), against ADR-016.**
  - ADR-016 (8) says a production failure "closes only new submits (7)(i)" and that the other pages and the jobs keep working. It does not say where the failed state is kept, and ADR-002 puts counts and records like this in the platform database.
  - One small platform-database table holding a reason and a time, written by the worker and read by the web processes, is therefore not against ADR-016. The Migration field (line 1577) and the router's list (In-scope, line 1571) cover it.
  - The web role can read it: apps/core/migrations/0002 sets default rights on new tables for nakuru_app.
  - How the record is cleared is F-084. Two places that leave it out are F-085.
- **The 60-second start-up limit (new).** At 593bcaf gunicorn starts without `--preload` (compose.yaml line 54), so each worker loads the app, and so runs `ready()`, after it is forked. That time counts toward gunicorn's worker timeout. So the packet is right that start-up must end within the 120-second timeout. What the bound does not cover is F-082.
- **The start-up status on komy's page (new).** This is a read of each process's memory and of the record, with no change to logging. It is consistent with Out-of-scope. Because the start-up run blocks the process before it serves anything, every page a process serves already shows a finished result. TASK-016's per-process polling is workable. With gunicorn's 2-second keep-alive, reloads more than a few seconds apart reach both workers.

## Findings

### F-082 - [medium] The start-up run blocks every page on each web worker, and its 60-second bound is measured where it does not protect the hosted copy or production
- Where:
  - TASK-015 Constraints (ii), (iii-a) and (iv) (line 1575): the check runs "when the planner app is ready ... before the process serves any request" in each web process; "if the measured start-up length on the made-up tables is above 60 seconds, the builder stops"; "each run, start-up or daily, stops after at most 5 minutes".
  - Outcome (line 1564): the check runs on every copy "(the hosted test copy and production included)". Blast-radius (line 1570) says only that production gets the release "with the switch off (every planner address answers the not-available page, unchanged)".
  - AC4 (line 1590): the environment for measuring start-up length is the "test copy with the test settings".
  - TASK-016 Blast-radius (line 1607): "new submits get the busy message until the start-up drift check's first run passes". In-scope (line 1608) gives the stop route: komy chooses either to switch the planner off or to leave it on with submits closed.
  - Checked against:
    - ADR-016 (8)(iii): production runs "about 16,000" engine runs at start-up, and the build test's 22,000 runs are allowed 5 minutes.
    - ADR-016 (8): plan links, "Open my plan", komy's page and the jobs "keep working".
    - compose.yaml at 593bcaf: two gunicorn workers without `--preload`, and the worker service starting at the same `compose up` (update.sh line 20).
    - apps/planner/views.py `public_on()`: the switch is read per request, so nothing stops the check from running with the switch off.
- Problem:
  - Because the check runs inside the app's ready step, a web worker serves nothing until it ends: not the front page, not sign-in, not plan links. This is longer than "only new submits" for the whole run, on every copy, production included. The packet does not say whether the check runs when the switch is off, and production's switch is off.
  - The 60-second bound is measured in the test environment, one process at a time. On the hosted server, three processes run the check at once on hardware the packet does not describe. The build test's own limit allows up to about 13 ms for each engine run, which would put 16,000 runs at about 220 seconds. So a run that measures under 60 seconds in the test environment can still pass 120 seconds on the hosted copy.
  - At 120 seconds gunicorn kills the worker and starts a new one, which runs the check again. The site gives errors on every page, in a loop. The run never reaches (iv)'s 5-minute limit, never records a reason and never alerts.
  - TASK-016 does not list this outcome. Its stop route's two choices do not end it, because switching the planner off does not stop the check. Rollback to 8c5f960 is the only route that does, and the stop route does not name it.
- Why it matters: The deploy tester could face a whole-site outage on the internet-reachable copy with no stated action. Production's start-up and outage exposure is not in the Blast-radius komy is asked to approve. The builder would have to decide alone whether the check runs with the switch off.
- Requested change:
  - State whether the start-up check runs when the planner switch is off, and put its effect on production in TASK-015's Blast-radius: how long every platform page waits at each web worker start.
  - Give the start-up run in a web process its own limit well under gunicorn's 120 seconds. When it reaches that limit it ends as a failure (submits closed, reason recorded, alert), not as a killed worker. Or move the start-up run off the request-serving path. That second route needs ADR-016 (8)'s "plan links ... keep working" to hold while the run is going, and is a design reading for komy.
  - In TASK-016, have the tester record the measured start-up length on the hosted copy. Name the "web worker timeout" or "site not answering" case as an S9 stop whose route is the existing rollback to 8c5f960.

### F-083 - [medium] "Touches no database" contradicts the start-up alert to komy
- Where: TASK-015 Constraints (ii) (line 1575): the start-up check "reads only the made-up tables and the copy files and touches no database". Constraints (iv): a start-up run that fails or reaches the limit "records the reason and alerts komy ('limits list check failed')". ADR-016 (8): komy is alerted "at startup and at most once a day". CON-002 in the same field: alerts only through the existing alert function.
- Problem:
  - At 593bcaf, `apps.core.alerts.send` (lines 15 to 33) reads and writes the Alert table, queues an SMS in the outbox table and sends an email. Its once-a-day limit is a database query.
  - Calling it from the ready step touches the database before the process serves anything. Django warns against that. In the test runner it happens before pytest-django has set up the test database and allowed access, and in a web worker it adds an email send to the boot time F-082 bounds.
  - If it is not called there, the packet does not say when or by which process the start-up alert is sent.
  - With two web workers and the background worker, each failing at start-up, the packet also does not say that one alert is sent, not three. It may hold through the function's own once-a-day check, but that check is the database access that is ruled out.
- Why it matters: The builder must invent where the start-up alert is sent, or break the "no database" rule that F-079's fix rests on. A test of "a failed start-up alerts komy" cannot be written as both rules stand.
- Requested change: State where the start-up failure alert is sent. Examples: the background worker's start-up run alone sends it after the process is up; or each process sends it after start-up, outside the ready step. State that the "no database" rule covers the check itself, not the alert, and that the alert's once-a-day limit applies across processes.

### F-084 - [medium] Recovery after a failure is not what (iv) says, and a fixed release can leave submits closed for up to a day
- Where: TASK-015 Constraints (ii), (iii) and (iv) (line 1575): the start-up result is held "in the process's own memory"; the daily run is "in the worker" and "updates the worker's own in-memory state" and the record, which "a later passing daily run clears"; and "the next daily run or process start tries again". AC4 (line 1590): "a daily failure record closes new submits in a web process and a passing daily run clears it". Design 04 lines 366 to 377: a corrected release reopens submits ("Even if the copy is late or wrong, only new submits stay closed").
- Problem:
  - A web process whose start-up run failed (on a short-lived slow start, for example, once F-082's limit exists) stays closed until it restarts. The daily run in the background worker cannot change web processes' memory, so "the next daily run ... tries again" is not true for them.
  - In the other direction, a release that fixes the copy restarts every process. The web and worker start-up runs pass, but nothing clears the open daily record. New submits stay closed until the first sweep of the next EAT day, which can be up to about 24 hours.
  - The packet does not say which result wins when a process's start-up passed but a record is open, or the reverse. The two rules above suggest that either one closes submits.
- Why it matters: The builder must decide recovery rules that affect how long farmers on a copy are turned away. TASK-016's tester cannot tell expected behaviour from a defect after a fix.
- Requested change:
  - State the rule: new submits are closed while this process's start-up run has failed or a daily record is open.
  - Say what clears the record (for example, a passing start-up run in the background worker, as well as the next passing daily run).
  - Correct (iv): a failed web start-up run is tried again only at that process's next start, and the daily run does not reopen it.
  - Add the case "fixed release clears an open record" to AC4.

### F-085 - [low] Two small mismatches about the new record
- Where:
  - TASK-016 Migration (line 1614): on the default database "TASK-015's count migrations (added columns with a default of 0, or a new count table)". Rollback (line 1616): "added count columns or tables stay harmless". Both leave out the daily drift-failure record's table, which TASK-015 Migration (line 1577) adds, though In-scope (line 1608) says "each migration TASK-015 added".
  - TASK-015 Constraints (iii): web processes read the record "when a submit arrives". AC4 and design 04 line 359 say that "the form and the submit address show the busy message" while closed.
- Problem: A tester comparing the deploy output with the Migration field would see one migration it does not list. The builder must choose whether the form GET reads the record too.
- Requested change: Add the record's table to TASK-016 Migration and Rollback. Say that the form GET reads the record as well, the same way, so the form shows the busy message during a daily failure.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | SLICE-001 matter, recorded in handoff v006, not carried. |
| F-002 | 001 | fixed | Thread values still come only through the environment. TASK-016 changes no compose, app.env or .env line (lines 1609, 1612). |
| F-003 | 001 | fixed | Closed by TASK-004 (merged). The rest stays within RISK-003. |
| F-004 | 001 | fixed | TASK-010 is done (relay record "Second resume"). Not repeated. |
| F-005 | 001 | fixed | The waiting address does not come back. |
| F-006 | 001 | fixed | TASK-009 AC5 (done). |
| F-007 | 001 | fixed | SLICE-001 matter, not carried. |
| F-008 | 001 | fixed | TASK-016 Rollback names 8c5f960 by the existing route, with the notice row (line 1616). |
| F-009 | 001 | fixed | As readiness-024 recorded; unchanged. |
| F-010 | 002 | fixed | S10 unchanged. |
| F-011 | 003 | fixed | SLICE-001 matter, not carried. |
| F-012 | 003 | fixed | SLICE-001 matter, not carried. |
| F-013 | 004 | fixed | As readiness-024 recorded; unchanged. |
| F-014 | 004 | fixed | RISK-214 is still named in prose, citing Q-097 (line 449). |
| F-015 | 005 | withdrawn | Moot, as readiness-006 recorded. |
| F-016 | 005 | withdrawn | Superseded by F-017, as readiness-006 recorded. |
| F-017 | 006 | fixed | The 2026-12-04T18:36:23Z transition row is still cited (line 447). |
| F-018 | 006 | fixed | Only TASK-015 and then TASK-016 are to be run (lines 442, 443). |
| F-019 | 007 | fixed | As readiness-024 recorded; unchanged. |
| F-020 | 007 | fixed | Unchanged. |
| F-021 | 007 | fixed | As readiness-024 recorded; unchanged. |
| F-022 | 008 | withdrawn | As readiness-009 recorded. |
| F-023 | 009 | withdrawn | As readiness-010 recorded. |
| F-024 | 010 | withdrawn | As readiness-011 recorded. |
| F-025 | 010 | fixed | As readiness-024 recorded; AC7 still requires "Finished tasks at the final head" (line 1593). |
| F-026 | 011 | fixed | As readiness-024 recorded; unchanged. |
| F-027 | 012 | fixed | As readiness-013 recorded; unchanged. |
| F-028 | 012 | fixed | As readiness-013 recorded; unchanged. |
| F-029 | 013 | fixed | As readiness-014 recorded. AC7 keeps both makemigrations checks (line 1593). |
| F-030 | 013 | fixed | As readiness-016 recorded; no switch-off is planned. |
| F-031 | 013 | fixed | As readiness-024 recorded; unchanged. |
| F-032 | 013 | fixed | TASK-010 is done with one end state; TASK-016 leaves the switch on (AC6, line 1629). |
| F-033 | 014 | fixed | As readiness-015 recorded. |
| F-034 | 014 | fixed | As readiness-015 recorded; not verified here. |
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
| F-046 | 017 | fixed | As readiness-018 recorded. TASK-015 and TASK-016 have no compose exception (line 1609). |
| F-047 | 017 | fixed | TASK-016's hand-off note to I-001 names the deploy's end time and the unchanged db log content (line 1612). |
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
| F-060 | 020 | fixed | As readiness-021 recorded. TASK-016 AC5 rechecks `log_min_messages` at `log` (line 1628). |
| F-061 | 020 | fixed | As readiness-021 recorded; the acceptance record was F-066. |
| F-062 | 020 | fixed | As readiness-021 recorded; unchanged. |
| F-063 | 020 | fixed | As readiness-021 recorded; unchanged. |
| F-064 | 020 | fixed | As readiness-021 recorded. TASK-016's hand-off note restates the db log content. |
| F-065 | 020 | fixed | As readiness-021 recorded; applied in TASK-010. |
| F-066 | 021 | fixed | As readiness-022 recorded. It has no RISK id, so this is not closed as accepted-risk. |
| F-067 | 021 | fixed | As readiness-022 recorded. |
| F-068 | 021 | fixed | As readiness-022 recorded. |
| F-069 | 022 | withdrawn | Superseded by F-077, as readiness-023 recorded. F-077 is fixed. |
| F-070 | 022 | withdrawn | Superseded by events, as readiness-023 recorded: TASK-010 AC7 passed on the copy with all three settings. |
| F-071 | 023 | withdrawn | Superseded by F-078, as readiness-024 recorded. F-078 is now fixed. |
| F-072 | 023 | fixed | As readiness-024 recorded; TASK-016 AC3 and AC4 unchanged in substance (lines 1626, 1627). |
| F-073 | 023 | fixed | As readiness-024 recorded; unchanged (lines 464, 1575, 1593). |
| F-074 | 023 | fixed | As readiness-024 recorded. The mechanism v028 adds for F-079 is checked under F-079 and gives rise to F-082 to F-084, which are new matters. |
| F-075 | 023 | fixed | As readiness-024 recorded; unchanged (lines 1607, 1616, 1625). |
| F-076 | 023 | fixed | As readiness-024 recorded; unchanged (lines 1592, 1612). |
| F-077 | 023 | fixed | As readiness-024 recorded; unchanged. |
| F-078 | 024 | fixed | TASK-016 now expects every migration new to the planner database since 8c5f960, of any app, with farmers.0006 and TASK-015's planner migrations named, recorded only. The read-only table listing is the check, with S9 for an extra table or an error (lines 1608, 1614). |
| F-079 | 024 | fixed | TASK-015 Constraints (ii) fixes the mechanism: the app's ready step; only the web server, the worker command and the test runner; skipped in `migrate`, `makemigrations`, `sqlmigrate` and other commands by `command_name` (present in apps/planner/apps.py at 593bcaf); result in memory; once per test session with the unchanged tests passing. AC4 checks this (lines 1575, 1590). The new matters the mechanism raises are F-082 to F-084. |
| F-080 | 024 | fixed | AC7 states `sqlmigrate` output by kind on both databases, with DROP DEFAULT and the no-op wrapper (line 1593). |
| F-081 | 024 | fixed | komy's planner page shows each serving process's result, time and id, and any open record. TASK-016 polls the page per process with the form GET, and has a 5-minute plus 1-minute stop route with the alert recorded (lines 1571, 1575, 1608, 1618). That this stop route does not cover a worker-timeout loop is part of F-082. |

Verdict: NOT READY
