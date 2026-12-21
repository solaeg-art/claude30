# Review - readiness pass 026

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 026
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v029
Candidate-hash: sha256:45eb988f1e0b484901ffa185a3cd8674e07e236137b8c82d2475474dc7b0fad1
Inputs: .discovery/I-002/baselines/handoff/v029/artifacts/07-execution-handoff.md. Read: lines 385 to 489 (the rework paragraphs for v026, v027 and v028 at 388 to 447, the last of them new in v029; Progress; sensitive profile; Packet with Prohibited-paths at 483 and Build-test-constraints at 486), 1053 to 1127 (Blocking questions, Accepted non-blocking uncertainties, Approvals and residual-risk acceptance, Change control) and 1577 to 1649 (TASK-015 and TASK-016 in full). Searched v029 for `v029`, `F-082` to `F-085`, `readiness-025`, `at startup`, `worker start` and `not a design change`. Charter .discovery/_toolkit/roles/independent-challenger.md; CLAUDE.md; earlier pass reviews/readiness-025.md in full. To check what the packet cites: .discovery/I-002/MANIFEST.md rows 119 and 120 (row 120 holds this hash as the handoff/v029 candidate; row 119 shows v028 withdrawn); design v009 adr/ADR-016.md in full and 04-system-design.md lines 340 to 384. Build clone /home/user/nakuru-poultry-platform (read-only, at 593bcaf as the dispatch states; not verified, no shell), file reads only: apps/core/management/commands/worker.py; apps/core/jobs.py; apps/core/models.py lines 104 to 118 (`JobRun` and its `one_run_per_slot` constraint); apps/planner/apps.py; apps/planner/jobs.py; apps/core/alerts.py; deploy/server/compose.yaml lines 45 to 74; deploy/server/update.sh; docs/runbooks/outage.md; searches for `heartbeat`, `JobRun`, `nakuru_app`, `nakuru_worker` and `DEFAULT PRIVILEGES` in deploy/server/initdb/ and apps/core/migrations/0002. Not checked, because I have no shell: the aggregate hash, `git diff` between v028 and v029 or in the clone, `git log`, CI runs and any run. The dispatch named the candidate, the format and what to check, and summarised v029's change ("the drift check now runs only in the background worker and writes a status record that web processes read"). I used that only as a pointer and checked the packet text myself. It held no author reasoning or drafts.
Verdict: NOT READY
Residual-risks: none named by this verdict. The packet links RISK-001, RISK-002, RISK-003, RISK-004, RISK-005, RISK-007, RISK-008, RISK-010, RISK-011, RISK-012, RISK-013, RISK-014, RISK-201, RISK-203, RISK-206, RISK-208 and RISK-215 (accepted 2026-12-10, as readiness-025 recorded; not re-read here). These would carry to a READY WITH ACCEPTED RISKS verdict on a fixed version. Outside the field, as before and not accepted by this review: the widened exposure with no end date (v018); the PANIC-with-statement residual (accepted at the v024 approval, no RISK id); RISK-214 in prose (Q-097).

NOT READY. v029 closes all four readiness-025 findings: F-082, F-083, F-084 and F-085 are fixed as asked. Moving the check into the background worker is the right fix, and the packet's reading of ADR-016 (8) holds (see "Reading of ADR-016 (8), checked"). But the new design has one high finding and one medium finding, and there is one low finding:

- **F-086 (high).** There is no allowed place in the code to start the worker's "start-up" run. The worker runs I-002 code in only two places: the planner app's ready step, which v029 rules out, and the hourly `planner_sweep` job. That job runs once per clock hour, and the worker it replaces has almost always run it already for the current hour. So after a release, the first run would normally come at the next full hour, up to about 60 minutes later. TASK-016 expects a pass within 6 minutes and stops at S9 if there is none, so it would stop on nearly every deploy. The Blast-radius that komy approves says "at most about 5 minutes". The worker command and the job list are files the packet does not let TASK-015 change.
- **F-087 (medium).** The test runner's fallback ("the session result stands whenever no status record exists") contradicts the rule that no record means submits stay closed. The AC4 cases "no record" and "worker not run after a release" cannot both be true in the test environment where AC4 is measured. The packet also does not make sure the fallback can never apply in a web process.
- **F-088 (low).** Two statements about existing platform behaviour are wrong. The job heartbeat runs inside the worker itself, so it cannot report that the worker has stopped. The existing alert function has no once-a-day limit of its own.

Every fix is to the packet only, with no design or requirements change. The one exception is F-086: if komy chooses to let TASK-015 change the worker command or the job list, he must decide that as an exception to Prohibited-paths. This review approves nothing and accepts no risk.

## What v029 changed, checked

- **Candidate and scope of change.**
  - MANIFEST row 120 lists handoff/v029 as the candidate with this hash. Row 119 shows v028 withdrawn.
  - The v029 paragraph (lines 430 to 447) lists the changes "and only these". Base-sha 593bcaf and the baselines are unchanged. The Packet (lines 474 to 481) still gives requirements v014, design v009, delivery v006 and 593bcaf.
  - TASK-015 and TASK-016 sit 19 lines later than in v028, which matches the added paragraph. I could not diff the two versions. In the sections I read, I found no change that the paragraph does not list.
- **F-082, start-up run off the request path.** TASK-015 Constraints (ii) and (iv) (line 1594): only the background worker runs the check. Web processes compute the fingerprint and read the latest status record when they serve the form page or receive a submit. Every other page, plan reading and the jobs are unaffected. Blast-radius (line 1589) now says the check runs "in every switch state". It also says no other page is affected and that production runs the check with the switch off. (viii) withdraws the separate web limit. TASK-016 In-scope (line 1627) has a stop route that names rollback to 8c5f960. Documentation (line 1637) records the wait from restart to the pass. Each part of the requested change is present. Whether the worker can actually run the check at its start is F-086, a new matter.
- **F-083, the start-up alert.** Constraints (iii): only the worker sends the "limits list check failed" alert, after the check. The "no database" rule now covers only the check itself, and one alert goes out, not one per process. AC4 (line 1609) tests "one alert per fail, not one per process". Fixed. The statement about the function's "own once-a-day limit" is F-088.
- **F-084, recovery.** Constraints (v): the latest record for the current fingerprint wins. A passing start-up or daily run reopens submits on the next request, with no web restart. "No record" and "fail" both close submits. AC4 has the release-fix case and the case where a later pass has the same fingerprint. Fixed. How soon the worker's start-up run happens is F-086.
- **F-085.** TASK-016 Migration (line 1633) and Rollback (line 1635) now name the status record table. Constraints (iv) and AC4 make the form page read the record too. Fixed.
- **Rights.** The worker writes the new platform-database table and the web reads it. Both logins are in nakuru_app (01-roles.sh lines 15 and 16), and apps/core/migrations/0002 line 32 grants nakuru_app default rights on new tables. No new right is needed, which matches "Permissions-and-dependencies: none".

## Reading of ADR-016 (8), checked

- What ADR-016 (8) says: the drift checks run "in production at startup and once a day". A failure "closes only new submits (7)(i)", and plan links, the other pages, komy's page and the jobs keep working. komy is alerted "at startup and at most once a day while it lasts". Design 04 (lines 357 to 365) says the same: "the planner still starts and only new submits are closed".
- Neither text says which process runs the check. Design review 009 F-051 was carried to slicing with komy's design v009 approval (line 1058, "where the production drift check runs, busy until its first run passes ... never inside a farmer's request"), so the packet may decide where the check runs.
- The packet reads "at startup" as the start of the release's background worker, with web processes acting on the record it writes. That reading is within what F-051 handed to slicing. It keeps "only new submits are closed" true. It also matches the platform's existing pattern of web processes reading a fingerprint record from the platform database (design 04 lines 340 to 347). "No record means closed" is F-051's "busy until its first run passes". I do not count it as a design change.
- The reading holds only if the worker really runs the check when it starts. As the packet stands, the run would normally come at the next full hour, and that is not "at startup". This is F-086.

## Findings

### F-086 - [high] There is no allowed place to start the worker's start-up run, so in practice it would come at the next full hour, not within 5 minutes
- Where:
  - TASK-015 Constraints (ii) (line 1594): the worker runs the check "once at its own start (after the worker process is up, not inside Django's app ready step) and once per EAT day inside the existing hourly `planner_sweep` job ... (apps/core/jobs.py is not I-002's file and stays byte-identical, so no new job entry)".
  - Constraints (ix): "the worker runs its jobs one after another, so a run holds the loop for its length, at most 5 minutes at worker start".
  - Constraints (v): a fixing release's worker "start-up run writes a pass".
  - Blast-radius (line 1589), "until the worker's first pass for the new fingerprint". TASK-016 Blast-radius (line 1626): "(at most about 5 minutes)".
  - TASK-016 In-scope (line 1627): if "no pass appears within 6 minutes after the deploy's restart", the tester stops under S9.
  - Prohibited-paths (line 483): TASK-015 may change only I-002's own files (apps/planner/** and the others named) and add new files. "All other existing application code" stays byte-identical.
- Checked against the clone at 593bcaf:
  - apps/core/management/commands/worker.py: `handle` only loops `jobs.run_due()` every 20 seconds. It has no start hook.
  - apps/core/jobs.py `run_due` (lines 63 to 85) claims a run by inserting a `JobRun` row for (job, current slot). The insert is protected by the `one_run_per_slot` unique constraint (models.py line 117), and if the row already exists the job is skipped. `planner_sweep` is `(HOUR, 0, ...)`, so its slot is the current EAT hour, and a missed slot is never caught up.
  - apps/planner/apps.py: `PlannerConfig.ready()` is the only other I-002 code the worker process runs.
  - update.sh line 20 restarts the worker at any minute of the hour. The old worker claimed the current hour's `planner_sweep` slot within about 20 seconds of the hour starting.
- Problem: the packet asks for a run "at its own start", but within the allowed files there are only three routes, and each one breaks something the packet says:
  - **(a) Started from the ready step.** For example, `ready()` starts a background thread when the command is `worker`. This goes against "not inside Django's app ready step" and against (ix)'s "holds the loop", because a thread runs alongside the jobs and not one after another. A thread could also overlap with the daily run inside `planner_sweep`, and the packet says nothing about that.
  - **(b) Inside the first `planner_sweep` after start.** Because the old worker already claimed the current hour, that first sweep normally comes at the next full hour, up to about 60 minutes after the restart. That breaks the Blast-radius's "at most about 5 minutes". TASK-016's 6-minute stop route would fire on nearly every deploy. It also stops being "at startup" in the ADR-016 (8) reading above.
  - **(c) Changing worker.py or jobs.py.** Prohibited-paths does not allow it.
  - The builder must therefore pick one of these routes, and each one needs a decision the packet has not made. On production every release would also close new submits for up to an hour, which is not in the exposure komy is asked to approve.
- Why it matters:
  - TASK-016 would most likely stop under S9 at its own deploy, through no defect in TASK-015.
  - Or the builder chooses a thread or a changed shared file without anyone deciding it.
  - Either way, the time new submits stay closed after each release, on every copy, is not the time the packet states.
- Requested change:
  - Name the mechanism for the start-up run within the files TASK-015 may change. One option is a thread started from the ready step only in the worker process. If so, replace "not inside Django's app ready step" with exactly what is allowed there. Also restate (ix) and say how a start-up run and a daily run are kept from running at the same time.
  - Or accept that the first run comes at the next `planner_sweep`. In that case, state that the wait after each release can be up to about 60 minutes plus 5, in both Blast-radius fields and in TASK-016's wait and stop bound. Also state how that delay meets the "at startup" reading.
  - Or ask komy for a named Prohibited-paths exception for the worker command or the job list, recorded as for TASK-013 and TASK-014.

### F-087 - [medium] The test-runner fallback contradicts "no record means closed", and the packet does not keep the fallback out of web processes
- Where:
  - TASK-015 Constraints (vii) (line 1594): under the test runner, the session's in-process result "stands as the status whenever no status record exists for the fingerprint". Tests of "closed until a pass" "write and remove status records themselves".
  - Constraints (iv): "if it is a fail or there is none, the form page shows the busy message".
  - AC4 (line 1609), whose environment is the "test copy with the test settings": "with a fail or no record the form and the submit show the busy message"; "with the worker not run after a release, submits stay closed and komy's page shows 'no current pass'".
- Problem:
  - In the environment where AC4 is measured, "no record" means the session result stands. That result is a pass on the made-up tables, so submits are open. So the AC4 cases "no record" and "worker not run" cannot be shown by the code path that runs. Removing records, which is what (vii) tells the tests to do, reaches the fallback and opens submits. The builder must invent a way for tests to switch the fallback off, and the packet does not say how.
  - The fallback is also the one branch that opens submits with no pass from the worker. The packet ties it to "the command detection T-026 already put in apps/planner/apps.py". `command_name(sys.argv)` returns the first argument that does not start with "-". Under `python -m pytest --create-db` that is None. Under gunicorn it is `config.wsgi` only because of the current argument order (compose.yaml line 54).
  - The packet does not require a positive sign of the test runner, and no criterion shows that a web or worker process never takes the fallback. compose.yaml sets `NAKURU_PROCESS` to `web` or `worker` on every Docker copy (lines 53 and 61), so such a sign exists.
- Why it matters: the rule that makes a missing worker pass close submits could be quietly bypassed on a copy if the fallback applies there. And AC4's own cases cannot be met as written.
- Requested change:
  - State that the fallback applies only when a positive test-runner signal is present, and never in a process marked web or worker.
  - State how the "no record" and "worker not run" tests turn the fallback off, so that they exercise the same branch a web process takes.
  - Add to AC4 a case where a process marked as web, with no record, shows the busy message.

### F-088 - [low] Two statements about the existing platform are wrong
- Where: TASK-015 Constraints (vi) (line 1594): "if the worker stops later ... the existing job heartbeat alerts komy after 3 hours without a completed `planner_sweep`". Constraints (iii): the alert goes "through the existing alert function, whose own once-a-day limit applies". AC5 and AC4 lean on these with "at most one alert per EAT day" and "one alert per fail".
- Problem:
  - The `heartbeats` job is one of the worker's own jobs (jobs.py lines 46 and 141 to 154). When the worker process is down, nothing runs it, so nothing alerts. The uptime monitor checks only `/health/`, which the web process answers (docs/runbooks/outage.md line 7). A worker that stops, or never starts after a release, therefore leaves submits closed with no alert to komy. His planner page shows "no current pass", but only if he looks.
  - `alerts.send` (alerts.py lines 15 to 24) has no limit of its own. It skips an alert only when the caller passes `dedupe_key` and `dedupe_hours`, and then over a rolling window, not per EAT day. The packet does not say whether a fail at a new release's start alerts komy when a fail alert already went out within that window. ADR-016 (8) says komy is alerted "at startup and at most once a day".
- Why it matters: komy's understanding of what tells him the worker is down would be wrong. And the builder must choose the dedupe key and window that the tests then check.
- Requested change:
  - Correct (vi): say that a stopped or missing worker raises no alert, and name what does tell komy. That could be his planner page's "no current pass" and, on the hosted copy, TASK-016's wait.
  - State the dedupe key and window the worker passes, per EAT day or 24 hours.
  - Say whether a fail at a release's start always alerts.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | SLICE-001 matter, recorded in handoff v006, not carried. |
| F-002 | 001 | fixed | Thread values still come only through the environment. TASK-016 changes no compose, app.env or .env line (lines 1628, 1631). |
| F-003 | 001 | fixed | Closed by TASK-004 (merged). The rest stays within RISK-003. |
| F-004 | 001 | fixed | TASK-010 is done (relay record "Second resume"). Not repeated. |
| F-005 | 001 | fixed | The waiting address does not come back (line 1092). |
| F-006 | 001 | fixed | TASK-009 AC5 (done). |
| F-007 | 001 | fixed | SLICE-001 matter, not carried. |
| F-008 | 001 | fixed | TASK-016 Rollback names 8c5f960 by the existing route, with the notice row (line 1635). |
| F-009 | 001 | fixed | As readiness-025 recorded; unchanged. |
| F-010 | 002 | fixed | S10 unchanged. |
| F-011 | 003 | fixed | SLICE-001 matter, not carried. |
| F-012 | 003 | fixed | SLICE-001 matter, not carried. |
| F-013 | 004 | fixed | As readiness-025 recorded; unchanged. |
| F-014 | 004 | fixed | RISK-214 is still named in prose, citing Q-097 (lines 468, 1123). |
| F-015 | 005 | withdrawn | Moot, as readiness-006 recorded. |
| F-016 | 005 | withdrawn | Superseded by F-017, as readiness-006 recorded. |
| F-017 | 006 | fixed | The 2026-12-04T18:36:23Z transition row is still cited (line 466). |
| F-018 | 006 | fixed | Only TASK-015 and then TASK-016 are to be run (lines 461, 462). |
| F-019 | 007 | fixed | As readiness-025 recorded; Q-104 unchanged (line 1077). |
| F-020 | 007 | fixed | Unchanged (line 1078). |
| F-021 | 007 | fixed | As readiness-025 recorded; unchanged. |
| F-022 | 008 | withdrawn | As readiness-009 recorded. |
| F-023 | 009 | withdrawn | As readiness-010 recorded. |
| F-024 | 010 | withdrawn | As readiness-011 recorded. |
| F-025 | 010 | fixed | As readiness-025 recorded; AC7 still requires "Finished tasks at the final head" (line 1612). |
| F-026 | 011 | fixed | As readiness-025 recorded; unchanged. |
| F-027 | 012 | fixed | As readiness-013 recorded; unchanged. |
| F-028 | 012 | fixed | As readiness-013 recorded; unchanged. |
| F-029 | 013 | fixed | As readiness-014 recorded. AC7 keeps both makemigrations checks (line 1612). |
| F-030 | 013 | fixed | As readiness-016 recorded; no switch-off is planned (line 1119). |
| F-031 | 013 | fixed | As readiness-025 recorded; unchanged (lines 1111 to 1117). |
| F-032 | 013 | fixed | TASK-010 is done with one end state; TASK-016 leaves the switch on (AC6, line 1648). |
| F-033 | 014 | fixed | As readiness-015 recorded. |
| F-034 | 014 | fixed | As readiness-015 recorded; not verified here. |
| F-035 | 014 | fixed | As readiness-015 recorded; unchanged. |
| F-036 | 015 | fixed | As readiness-016 recorded. |
| F-037 | 015 | fixed | Closed for TASK-012; unchanged (line 1063). |
| F-038 | 015 | fixed | As readiness-016 recorded; unchanged. |
| F-039 | 016 | withdrawn | As readiness-017 recorded. |
| F-040 | 016 | withdrawn | Superseded by F-047. |
| F-041 | 017 | fixed | As readiness-018 recorded. TASK-015 needs no Docker copy. |
| F-042 | 017 | fixed | As readiness-018 recorded. |
| F-043 | 017 | fixed | Applied in TASK-010, which is done. |
| F-044 | 017 | fixed | Applied in TASK-010, which is done. |
| F-045 | 017 | fixed | As readiness-018 recorded; unchanged. |
| F-046 | 017 | fixed | As readiness-018 recorded. TASK-015 and TASK-016 have no compose exception (line 1628). |
| F-047 | 017 | fixed | TASK-016's hand-off note to I-001 names the deploy's end time and the unchanged db log content (line 1631). |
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
| F-060 | 020 | fixed | As readiness-021 recorded. TASK-016 AC5 rechecks `log_min_messages` at `log` (line 1647). |
| F-061 | 020 | fixed | As readiness-021 recorded; the acceptance record was F-066. |
| F-062 | 020 | fixed | As readiness-021 recorded; unchanged. |
| F-063 | 020 | fixed | As readiness-021 recorded; unchanged. |
| F-064 | 020 | fixed | As readiness-021 recorded. TASK-016's hand-off note restates the db log content (line 1631). |
| F-065 | 020 | fixed | As readiness-021 recorded; applied in TASK-010. |
| F-066 | 021 | fixed | As readiness-022 recorded. It has no RISK id, so this is not closed as accepted-risk. |
| F-067 | 021 | fixed | As readiness-022 recorded. |
| F-068 | 021 | fixed | As readiness-022 recorded. |
| F-069 | 022 | withdrawn | Superseded by F-077, as readiness-023 recorded. F-077 is fixed. |
| F-070 | 022 | withdrawn | Superseded by events, as readiness-023 recorded: TASK-010 AC7 passed on the copy with all three settings. |
| F-071 | 023 | withdrawn | Superseded by F-078, as readiness-024 recorded. F-078 is fixed. |
| F-072 | 023 | fixed | As readiness-024 recorded; TASK-016 AC3 and AC4 unchanged in substance (lines 1645, 1646). AC4's "after the worker's first pass" wording follows the new mechanism. |
| F-073 | 023 | fixed | As readiness-024 recorded; unchanged (lines 483, 1594, 1612). |
| F-074 | 023 | fixed | As readiness-024 recorded. The mechanism v029 now uses is checked under F-082 to F-084, and the new matters it raises are F-086 to F-088. |
| F-075 | 023 | fixed | As readiness-024 recorded; unchanged (lines 1626, 1635, 1644). |
| F-076 | 023 | fixed | As readiness-024 recorded; unchanged (lines 1611, 1631). |
| F-077 | 023 | fixed | As readiness-024 recorded; unchanged. |
| F-078 | 024 | fixed | As readiness-025 recorded; unchanged (lines 1627, 1633). |
| F-079 | 024 | fixed | The packet still fixes the mechanism, now as a different one. Constraints (ii) to (x) (line 1594) say which process runs the check (the worker only), when it runs, where its result is kept (a platform-database record), and that `migrate`, `makemigrations` and `sqlmigrate` never run it ((vii), with AC4 showing it). The in-process web run that v028 added is withdrawn. The gaps in the new mechanism are new matters: F-086 and F-087. |
| F-080 | 024 | fixed | AC7's `sqlmigrate` expectations by kind are unchanged (line 1612). |
| F-081 | 024 | fixed | komy's planner page shows the latest status record for the current fingerprint, or "no current pass" (Constraints (x)). TASK-016 waits for the pass and has a 6-minute stop route (line 1627). Whether 6 minutes can be met is F-086. |
| F-082 | 025 | fixed | The check now runs only in the background worker, in every switch state. Web processes only read the record. No page other than the form and the submit is affected. The separate web limit is withdrawn, and the stop route names rollback to 8c5f960. The wait from restart to pass is recorded (lines 1589, 1594, 1609, 1626, 1627, 1637). The timing of the worker's start-up run is new: F-086. |
| F-083 | 025 | fixed | Only the worker sends the alert, after the check. The "no database" rule now covers only the check, and one alert goes out, not one per process (Constraints (iii), AC4). The dedupe statement is F-088. |
| F-084 | 025 | fixed | The latest record for the fingerprint wins. A passing start-up or daily run reopens submits with no web restart. "Fail" and "no record" both close them. AC4 has the fixing-release case (Constraints (iv), (v); line 1609). |
| F-085 | 025 | fixed | TASK-016 Migration and Rollback name the status record table (lines 1633, 1635). The form page reads the record (Constraints (iv), AC4). |

Verdict: NOT READY
