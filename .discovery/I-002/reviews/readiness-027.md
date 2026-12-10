# Review - readiness pass 027

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 027
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v030
Candidate-hash: sha256:4f502264b734df7b52ea09660b5196dda161b8d6c753fabbb55270e5eef00092
Inputs: .discovery/I-002/baselines/handoff/v030/artifacts/07-execution-handoff.md. Read: lines 380 to 509 (the rework paragraphs for v026 to v029 at 388 to 461, the last of them new in v030; Progress; sensitive profile; Packet with Prohibited-paths at 497 and Build-test-constraints at 500), 1067 to 1156 (Blocking questions, Accepted non-blocking uncertainties, Approvals and residual-risk acceptance, Change control with S1 to S10) and 1585 to 1662 (TASK-010 AC3 to AC7, TASK-015 and TASK-016 in full). Searched v030 for `v030`, `F-086` to `F-088` and `readiness-026`. Charter .discovery/_toolkit/roles/independent-challenger.md; CLAUDE.md; earlier pass reviews/readiness-026.md in full. To check what the packet cites: .discovery/I-002/MANIFEST.md rows 120 and 121 (row 121 holds this hash as the handoff/v030 candidate; row 120 shows v029 withdrawn) and the Risks rows 307 to 334 (every RISK id the packet links is there as accepted by komy). Build clone /home/user/nakuru-poultry-platform (read-only, at 593bcaf as the dispatch states; not verified, no shell), file reads only: apps/planner/apps.py; deploy/server/update.sh; deploy/server/compose.yaml; config/settings/test.py; config/settings/base.py (searched for `NAKURU_PROCESS`, `ENVIRONMENT`, `INSTALLED_APPS`, `DATABASE_ROUTERS`); config/settings/hosted_staging.py (imports); apps/core/management/commands/worker.py; apps/core/jobs.py lines 50 to 155 and its job list (searched); apps/core/alerts.py; deploy/server/setup.sh (searched for `migrate`, `up -d`, `worker`); .github/workflows/check.yml, pyproject.toml, manage.py and Dockerfile (searched for the settings module and the test command); a search of the whole clone for `ENVIRONMENT =`. Not checked, because I have no shell: the aggregate hash, `git diff` between v029 and v030 or in the clone, `git log`, CI runs and any run. The dispatch named the candidate, the format and what to check. It held no author reasoning, drafts or summary of v030's change, so there was nothing to set aside.
Verdict: NOT READY
Residual-risks: none named by this verdict. The packet links RISK-001, RISK-002, RISK-003, RISK-004, RISK-005, RISK-007, RISK-008, RISK-010, RISK-011, RISK-012, RISK-013, RISK-014, RISK-201, RISK-203, RISK-206, RISK-208 and RISK-215 (line 1117). MANIFEST rows 307 to 334 show each one accepted by komy as risk-owner. These would carry to a READY WITH ACCEPTED RISKS verdict on a fixed version. Outside the field, as before and not accepted by this review: the widened exposure with no end date (v018); the PANIC-with-statement residual (accepted at the v024 approval, no RISK id); RISK-214 in prose (Q-097).

NOT READY. v030 closes all three readiness-026 findings: F-086, F-087 and F-088 are fixed as asked. The claims the packet makes about the platform hold against the clone (see "Claims about the platform, checked"). Moving the start-up run into the worker's own start creates one new medium finding. There are also two low findings:

- **F-089 (medium).** The start-up run now sits in the worker's start, before its job loop. That loop also runs every platform job (SMS sending, ledger copy, heartbeats) on every copy, production included. The packet covers only one failure there: a failed status-record write. It does not say that any other error stops short of the loop, for example the alert's email failing or an unexpected error in the check. An error that escapes the planner's ready step ends the worker before its loop. Docker then restarts it, and the same thing happens again. Every platform job stops, with no alert, because the heartbeat job runs inside the same worker. The packet's own bound ("delaying its other jobs by at most 5 minutes") then does not hold.
- **F-090 (low).** Under the test settings, a management command run with `manage.py` meets the fallback's sign, so the ready step runs the in-process check there. AC4 says plainly that `migrate`, `makemigrations` and `sqlmigrate` do not run the check. AC7 runs those commands in the CI-settings environment.
- **F-091 (low).** The dedupe key and window are now fixed for the "limits list check failed" alert, but not for the "refusal disagreement" alert, which AC5 also limits to one per EAT day.

Every fix is to the packet only, with no design or requirements change and no new file allowance. This review approves nothing and accepts no risk.

## What v030 changed, checked

- **Candidate and scope of change.**
  - MANIFEST row 121 lists handoff/v030 as the candidate with this hash. Row 120 shows v029 withdrawn.
  - The v030 paragraph (lines 449 to 461) lists the changes "and only these". Base-sha 593bcaf and the baselines are unchanged (Packet, lines 488 to 495).
  - TASK-015 and TASK-016 start 14 lines later than in v029 (1591 against 1577), which matches the added paragraph. I could not diff the two versions. In the sections I read, I found no change that the paragraph does not list.
- **F-086, where the start-up run happens.** TASK-015 Constraints (ii) (line 1608) now puts the run in the planner app's ready step (apps/planner/apps.py, an I-002 file). It runs synchronously, and only when both signs are present: `NAKURU_PROCESS` is `worker` and the command is `worker`. It runs before the job loop and is limited to 5 minutes, "so it never overlaps the daily run". worker.py and jobs.py stay byte-identical. The words "not inside Django's app ready step" are gone, and (ix) still holds because the run comes before the loop, not beside it. TASK-016 In-scope (line 1641) counts the 6 minutes from the worker's start: 5 minutes for the run plus 1 for the container start and the record write. AC4 (line 1623) tests both signs together, and the cases with `web`, `owner` or another command. Fixed. Error handling at that point is F-089, a new matter.
- **F-087, the test fallback.** Constraints (vii): the fallback applies only when `settings.ENVIRONMENT == "test"`. Only config/settings/test.py sets that value (checked: the other settings files set `base`, `local`, `staging` or `production`, and hosted_staging.py imports staging.py). The packet gives the reason the process marker cannot serve, and it is correct (base.py line 93 reads an unset marker as `web`, and test.py line 15 sets `owner`). The tests of "no record", "worker not run", a fail and recovery turn the fallback off. AC4 has "with `ENVIRONMENT` set to anything but 'test' the fallback never opens submits", with a tolerance of "zero fallback opens outside the test settings". Fixed. The fallback under management commands with test settings is F-090.
- **F-088, the two statements about the platform.** Constraints (vi): a stopped worker raises no alert, and the packet gives the right reasons (the heartbeat job is one of the worker's own jobs, jobs.py line 46; the uptime check covers only the web's health address). komy's page shows the record's age and "stale" after 26 hours ((vi), (x), AC4). Constraints (iii): the worker passes a dedupe key of alert kind plus EAT date with a 24-hour window. Against alerts.py lines 21 to 24, which match on kind, key and time, that gives at most one such alert per EAT day. The packet also says that a second release failing on the same day is not alerted again but shows on komy's page, which answers whether a fail at a release's start always alerts. Fixed. The same gap for the other alert is F-091.

## Claims about the platform, checked

- update.sh line 19 runs `migrate` with `NAKURU_PROCESS=owner` before line 20 starts web and worker. setup.sh does the same (migrate at line 117, start at line 123). So the status table exists before the worker's ready step on both routes, as (ii) says.
- compose.yaml sets `NAKURU_PROCESS: web` (line 53) and `worker` (line 61), and the worker command is `["python", "manage.py", "worker"]` (line 62). With that argv, `command_name` (apps.py lines 23 to 29) returns `worker`. In the web process (gunicorn) and in the owner migrate run, the two signs are not both present.
- `PlannerConfig.ready()` (apps.py lines 90 to 101) today installs log controls and the T-026 migration hook. The planner is the last entry in `INSTALLED_APPS` (base.py line 42), so every model is loaded when its ready step runs, as (ii) says.
- worker.py `handle` loops `jobs.run_due()`. `run_due` (jobs.py lines 63 to 85) catches and logs each job's errors (`log.exception`), so a failing job never ends the worker. Code in the ready step has no such guard; see F-089.
- CI runs only `python -m pytest --create-db` (check.yml line 40), with `DJANGO_SETTINGS_MODULE = "config.settings.test"` from pyproject.toml line 7. The Docker image defaults to production settings (Dockerfile line 5). manage.py defaults to local settings.

## Findings

### F-089 - [medium] The packet does not make sure that an error in the start-up run can never stop the worker before its job loop
- Where:
  - TASK-015 Constraints (ii) (line 1608): the start-up run happens "in the planner app's ready step ... synchronously ... it delays the worker's own job loop by at most the 5-minute limit before the loop's first pass". The only failure case it covers is "if the write still fails ... the worker logs nothing new, does not stop, leaves no record ... and the next daily run tries again".
  - Constraints (iii): after a fail, the worker sends komy's alert through `alerts.send`.
  - Constraints (ix) and Blast-radius (line 1603): the run delays "its other jobs by that much", "in every switch state", on every copy. Production gets the release with the switch off "while the worker still runs the check".
- Checked against the clone:
  - `alerts.send` (alerts.py lines 25 to 32) writes an `Alert` row, then calls `send_mail` and queues an SMS, and it catches nothing. An unreachable mail server raises an error inside the call.
  - Inside the job loop, `run_due` catches and logs any error a job raises (jobs.py lines 79 to 81). The ready step runs during Django's setup, before `handle`, and nothing there catches an error.
  - The worker service has `restart: unless-stopped` (compose.yaml line 15, through `x-app`). The heartbeat job that would notice stopped jobs runs inside that same worker (jobs.py lines 46, 141 to 154).
- Problem: the packet sets one rule for one failure (the record write) and is silent on the rest. Examples: the alert's email or SMS step raises on a fail; the check meets an error it did not expect, such as an unreadable copy file or an engine error on a probe; or the 5-minute stop itself raises. Then the worker process exits before its loop and Docker restarts it into the same start-up run, again and again. On that copy the SMS outbox, the ledger copy, the deadline jobs and the heartbeats all stop, and nothing alerts anyone. On production this happens with the planner switched off, so the cause would be invisible to farmers and to komy's planner page. The packet's own bound, at most 5 minutes of delay to other jobs, would not hold. The builder must decide, without guidance, which errors are caught, whether a fail record is still written when the alert cannot be sent, and whether anything is logged.
- Why it matters: v030 makes every copy's whole worker depend on an I-002 step that runs before the platform's own error guard. No criterion shows the loop starting after such an error. Unlike the 5-minute delay, this exposure is platform-wide and has no bound.
- Requested change:
  - State that no error from the start-up run, whether in the check, the record write or the alert, ever ends the worker, and that the job loop always starts after at most the 5-minute limit.
  - State what is recorded when the check errors (for example, a fail record with a reason and no submitted value), and whether the record is still written when the alert cannot be sent.
  - Say whether such an error writes one value-free log line, as failed jobs do today, or deliberately writes none. Give the reason, since "logs nothing new" differs from the platform's job pattern.
  - Add an AC4 case: with the alert function made to raise, and with the check made to raise, the worker still enters its loop and runs a due job.

### F-090 - [low] Under the test settings, a management command meets the fallback sign, which contradicts AC4's "migrate, makemigrations and sqlmigrate do not run the check"
- Where:
  - Constraints (vii) (line 1608): with the sign `ENVIRONMENT == "test"`, "the planner app's ready step runs the check once per session in-process". It also says "management commands such as `makemigrations`, `migrate` and `sqlmigrate` under non-test settings never run the check".
  - AC4 (line 1623) says, with no qualification: "`migrate`, `makemigrations` and `sqlmigrate` do not run the check (shown by a test or a recorded run ...)".
  - AC7 (line 1626) runs `sqlmigrate ... --database default/planner` and both `makemigrations --check --dry-run` in the "test environment (CI settings ...)".
- Problem: the ready step sees only the settings and the argv. A `manage.py makemigrations` run with config.settings.test has the sign, so by (vii) it runs the in-process check (up to 5 minutes, files only, no database, no alert). By AC4 it must not. The builder must choose whether the fallback also checks the command (for example, no management command, as under pytest, where `command_name` returns None), and AC4's "recorded run" could truthfully show either result.
- Why it matters: the harm is small, since the check there touches no database and sends nothing. But a criterion and a constraint disagree, and each AC7 command could take up to 5 minutes longer.
- Requested change: say whether the test fallback is limited to runs that are not management commands (and how that is detected), or qualify AC4's statement to non-test settings, as (vii) already does.

### F-091 - [low] The dedupe key and window for the "refusal disagreement" alert are not stated
- Where: TASK-015 In-scope (line 1604): "the two alerts through the existing alert function at most once a day". AC5 (line 1624): "at most one 'refusal disagreement' alert per EAT day". Constraints (iii) gives the key and window only for "limits list check failed".
- Problem: as readiness-026 F-088 found, `alerts.send` limits repeats only when it is given a key and a window. The packet now states these for one alert and not for the other. By analogy the answer is obvious (kind plus EAT date, 24 hours), but it is the same decision F-088 asked to have written down.
- Why it matters: the tests check this limit, and it decides how often komy is messaged.
- Requested change: state the same key and window, or another, for the "refusal disagreement" alert.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | SLICE-001 matter, recorded in handoff v006, not carried. |
| F-002 | 001 | fixed | Thread values still come only through the environment. TASK-016 changes no compose, app.env or .env line (lines 1642, 1645). |
| F-003 | 001 | fixed | Closed by TASK-004 (merged). The rest stays within RISK-003. |
| F-004 | 001 | fixed | TASK-010 is done (relay record "Second resume"). Not repeated. |
| F-005 | 001 | fixed | The waiting address does not come back (line 1106). |
| F-006 | 001 | fixed | TASK-009 AC5 (done). |
| F-007 | 001 | fixed | SLICE-001 matter, not carried. |
| F-008 | 001 | fixed | TASK-016 Rollback names 8c5f960 by the existing route, with the notice row (line 1649). |
| F-009 | 001 | fixed | As readiness-025 recorded; unchanged. |
| F-010 | 002 | fixed | S10 unchanged (line 1154). |
| F-011 | 003 | fixed | SLICE-001 matter, not carried. |
| F-012 | 003 | fixed | SLICE-001 matter, not carried. |
| F-013 | 004 | fixed | As readiness-025 recorded; unchanged. |
| F-014 | 004 | fixed | RISK-214 is still named in prose, citing Q-097 (lines 482, 1137). |
| F-015 | 005 | withdrawn | Moot, as readiness-006 recorded. |
| F-016 | 005 | withdrawn | Superseded by F-017, as readiness-006 recorded. |
| F-017 | 006 | fixed | The 2026-12-04T18:36:23Z transition row is still cited (line 480). |
| F-018 | 006 | fixed | Only TASK-015 and then TASK-016 are to be run (lines 475, 476). |
| F-019 | 007 | fixed | As readiness-025 recorded; Q-104 unchanged (line 1091). |
| F-020 | 007 | fixed | Unchanged (line 1092). |
| F-021 | 007 | fixed | As readiness-025 recorded; unchanged. |
| F-022 | 008 | withdrawn | As readiness-009 recorded. |
| F-023 | 009 | withdrawn | As readiness-010 recorded. |
| F-024 | 010 | withdrawn | As readiness-011 recorded. |
| F-025 | 010 | fixed | As readiness-025 recorded; AC7 still requires "Finished tasks at the final head" (line 1626). |
| F-026 | 011 | fixed | As readiness-025 recorded; unchanged. |
| F-027 | 012 | fixed | As readiness-013 recorded; unchanged. |
| F-028 | 012 | fixed | As readiness-013 recorded; unchanged. |
| F-029 | 013 | fixed | As readiness-014 recorded. AC7 keeps both makemigrations checks (line 1626). |
| F-030 | 013 | fixed | As readiness-016 recorded; no switch-off is planned (line 1133). |
| F-031 | 013 | fixed | As readiness-025 recorded; unchanged (lines 1125 to 1131). |
| F-032 | 013 | fixed | TASK-010 is done with one end state; TASK-016 leaves the switch on (AC6, line 1662). |
| F-033 | 014 | fixed | As readiness-015 recorded. |
| F-034 | 014 | fixed | As readiness-015 recorded; not verified here. |
| F-035 | 014 | fixed | As readiness-015 recorded; unchanged. |
| F-036 | 015 | fixed | As readiness-016 recorded. |
| F-037 | 015 | fixed | Closed for TASK-012; unchanged (line 1077). |
| F-038 | 015 | fixed | As readiness-016 recorded; unchanged. |
| F-039 | 016 | withdrawn | As readiness-017 recorded. |
| F-040 | 016 | withdrawn | Superseded by F-047. |
| F-041 | 017 | fixed | As readiness-018 recorded. TASK-015 needs no Docker copy. |
| F-042 | 017 | fixed | As readiness-018 recorded. |
| F-043 | 017 | fixed | Applied in TASK-010, which is done. |
| F-044 | 017 | fixed | Applied in TASK-010, which is done. |
| F-045 | 017 | fixed | As readiness-018 recorded; unchanged. |
| F-046 | 017 | fixed | As readiness-018 recorded. TASK-015 and TASK-016 have no compose exception (lines 1149, 1642). |
| F-047 | 017 | fixed | TASK-016's hand-off note to I-001 names the deploy's end time and the unchanged db log content (line 1645). |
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
| F-060 | 020 | fixed | As readiness-021 recorded. TASK-016 AC5 rechecks `log_min_messages` at `log` (line 1661). |
| F-061 | 020 | fixed | As readiness-021 recorded; the acceptance record was F-066. |
| F-062 | 020 | fixed | As readiness-021 recorded; unchanged. |
| F-063 | 020 | fixed | As readiness-021 recorded; unchanged. |
| F-064 | 020 | fixed | As readiness-021 recorded. TASK-016's hand-off note restates the db log content (line 1645). |
| F-065 | 020 | fixed | As readiness-021 recorded; applied in TASK-010. |
| F-066 | 021 | fixed | As readiness-022 recorded. It has no RISK id, so this is not closed as accepted-risk. |
| F-067 | 021 | fixed | As readiness-022 recorded. |
| F-068 | 021 | fixed | As readiness-022 recorded. |
| F-069 | 022 | withdrawn | Superseded by F-077, as readiness-023 recorded. F-077 is fixed. |
| F-070 | 022 | withdrawn | Superseded by events, as readiness-023 recorded: TASK-010 AC7 passed on the copy with all three settings. |
| F-071 | 023 | withdrawn | Superseded by F-078, as readiness-024 recorded. F-078 is fixed. |
| F-072 | 023 | fixed | As readiness-024 recorded; TASK-016 AC3 and AC4 unchanged in substance (lines 1659, 1660). |
| F-073 | 023 | fixed | As readiness-024 recorded; unchanged (lines 497, 1608, 1626). |
| F-074 | 023 | fixed | As readiness-024 recorded. The mechanism v030 uses is checked under F-086 to F-088 above. Its new matters are F-089 to F-091. |
| F-075 | 023 | fixed | As readiness-024 recorded; unchanged (lines 1640, 1649, 1658). |
| F-076 | 023 | fixed | As readiness-024 recorded; unchanged (lines 1625, 1645). |
| F-077 | 023 | fixed | As readiness-024 recorded; unchanged. |
| F-078 | 024 | fixed | As readiness-025 recorded; unchanged (lines 1641, 1647). |
| F-079 | 024 | fixed | The packet fixes the mechanism: the worker alone runs the check, at its start in the ready step on two signs and daily in `planner_sweep`. The result goes in a platform-database record. Migration commands under non-test settings never run it (Constraints (ii) to (x), AC4). The open points are F-089 and F-090. |
| F-080 | 024 | fixed | AC7's `sqlmigrate` expectations by kind are unchanged (line 1626). |
| F-081 | 024 | fixed | komy's planner page shows the latest status record, with its age and "stale", or "no current pass" (Constraints (x)). TASK-016 waits for the pass and stops 6 minutes after the worker's start (line 1641). |
| F-082 | 025 | fixed | As readiness-026 recorded; unchanged (lines 1603, 1608, 1623, 1640, 1641). |
| F-083 | 025 | fixed | As readiness-026 recorded. The dedupe now follows F-088's fix (Constraints (iii)). |
| F-084 | 025 | fixed | As readiness-026 recorded; unchanged (Constraints (iv), (v); AC4 line 1623). |
| F-085 | 025 | fixed | As readiness-026 recorded; unchanged (lines 1647, 1649). |
| F-086 | 026 | fixed | The start-up run is placed in the planner app's ready step, synchronously, only with `NAKURU_PROCESS` `worker` and the `worker` command, before the job loop, so it does not overlap the daily run. No change is made to worker.py or jobs.py. TASK-016's 6-minute bound counts from the worker's start (Constraints (ii), (ix); AC4; line 1641). Checked against compose.yaml, update.sh, setup.sh and apps.py. Error handling at that point is new: F-089. |
| F-087 | 026 | fixed | The fallback applies only when `ENVIRONMENT == "test"`, which only test.py sets (checked across config/settings/). It is turned off in the "no record", "worker not run", fail and recovery tests. AC4 has "zero fallback opens outside the test settings" (Constraints (vii), line 1623). The management-command edge under test settings is new: F-090. |
| F-088 | 026 | fixed | (vi) now says a stopped worker raises no alert, and komy's page shows the record's age and "stale" after 26 hours. (iii) sets the key as kind plus EAT date with a 24-hour window, which against alerts.py lines 21 to 24 gives at most one alert per EAT day, and says a second same-day release fail is not alerted. The same gap for the other alert is F-091. |

Verdict: NOT READY
