# Review - readiness pass 028

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 028
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v031
Candidate-hash: sha256:649f7bff13ee37b459e8c2724c55de0ed105eb2d19ee8209eb8acaab92f8569d
Inputs: .discovery/I-002/baselines/handoff/v031/artifacts/07-execution-handoff.md. Read: lines 440 to 519 (the rework paragraphs for v029 and v030, the v030 one new in v031 at 463 to 474; Progress; sensitive profile; Packet with Prohibited-paths at 510 and Build-test-constraints at 513), 1080 to 1168 (Blocking questions, Accepted non-blocking uncertainties, Approvals and residual-risk acceptance, Change control with S1 to S10) and 1595 to 1675 (TASK-010 AC1 to AC7, TASK-015 and TASK-016 in full). Searched v031 for `v031`, `F-089` to `F-091` and `readiness-027`. Charter .discovery/_toolkit/roles/independent-challenger.md; CLAUDE.md; earlier pass reviews/readiness-027.md in full. To check what the packet cites: .discovery/I-002/MANIFEST.md rows 121 and 122 (row 122 holds this hash as the handoff/v031 candidate; row 121 shows v030 withdrawn) and the Risks rows 308 to 335 (every RISK id the packet links is there as accepted by komy). Build clone /home/user/nakuru-poultry-platform (read-only, at 593bcaf as the dispatch states; not verified, no shell), file reads only: apps/planner/apps.py; apps/planner/jobs.py; apps/planner/logs.py; apps/core/jobs.py; apps/core/management/commands/worker.py; apps/core/alerts.py; a search of apps/planner for `logging`, `getLogger` and `log.`; a search of config/settings for `LOGGING`. Not checked, because I have no shell: the aggregate hash, `git diff` between v030 and v031 or in the clone, `git log`, CI runs and any run. The dispatch named the candidate, the format and what to check. It held no author reasoning, drafts or summary of v031's change, so there was nothing to set aside.
Verdict: READY WITH ACCEPTED RISKS
Residual-risks: RISK-001, RISK-002, RISK-003, RISK-004, RISK-005, RISK-007, RISK-008, RISK-010, RISK-011, RISK-012, RISK-013, RISK-014, RISK-201, RISK-203, RISK-206, RISK-208, RISK-215

The residual risks above are those the packet links (line 1130). MANIFEST rows 308 to 335 show each one accepted by komy as risk-owner. This verdict only names them; it accepts nothing. Outside the field, as before and not accepted by this review: the widened exposure with no end date (v018, lines 1134 to 1146); the PANIC-with-statement residual (accepted at the v024 approval, no RISK id, line 1148); RISK-214 in prose (Q-097, line 1150).

READY WITH ACCEPTED RISKS. v031 fixes all three readiness-027 findings (F-089, F-090 and F-091) as asked. What the packet now says about the platform matches the clone. There are two new low findings. Neither one makes the planner invent a business or architecture decision, so neither blocks komy's decision. They can be fixed in the packet now or carried into the build as notes:

- **F-092 (low).** When the start-up check itself errors (as opposed to the alert), the error path writes "fail: error", logs one line and returns. The packet does not say whether komy's alert is still attempted in that case. Read together, the Outcome and Constraints (iii) say yes, but AC4 does not test it.
- **F-093 (low).** The one log line goes "through the planner's existing logger", but the planner has no logger today. Fixed-decisions also say "nothing new logged" and Out-of-scope excludes "any change to logging, loggers". The packet should state that this one line is the allowed exception.

Every fix is to the packet only, with no design or requirements change and no new file allowance. This review approves nothing and accepts no risk.

## What v031 changed, checked

- **Candidate and scope of change.**
  - MANIFEST row 122 lists handoff/v031 as the candidate with this hash. Row 121 shows v030 withdrawn.
  - The v031 paragraph (lines 463 to 474) lists the changes "and only these". Base-sha 593bcaf and the baselines are unchanged (Packet, lines 501 to 508).
  - Every line I compared sits 13 lines later than in v030, which matches the added paragraph. For example, Prohibited-paths moved from 497 to 510, TASK-015 AC4 from 1623 to 1636, and TASK-016 In-scope from 1641 to 1654. I could not diff the two versions. In the sections I read, I found no change that the paragraph does not list. The changed text sits in Constraints (ii) and (vii), In-scope, and AC4 and AC5 of TASK-015.
- **F-089, errors in the start-up run.** Constraints (ii) (line 1621) now says "no error ever stops the worker". The whole start-up step is wrapped (the check, the 5-minute stop, the record write and the alert). The examples listed include an unreadable file, an engine error, the stop itself, a missing status table and the mail or SMS step of `alerts.send`. After an error the step writes a "fail: error" record if it can (a record already written stays). If it cannot, it leaves no record, so submits stay closed. It then logs one line with only the step name and the exception class, and returns, and the job loop starts. The daily run is wrapped inside `planner_sweep` in the same way, under `run_due`'s guard, so it never stops the sweep's deletion and clearing. AC4 (line 1636) adds tests that force each error, plus "zero worker stops from a start-up error". This answers each of F-089's four requests. Fixed. Whether the alert is attempted after a check error is F-092. The logger wording is F-093.
- **F-090, management commands under the test settings.** Constraints (vii) now runs `command_name` first, so `makemigrations`, `migrate` and `sqlmigrate` never run the check under any settings. The fallback then needs two signs together: `ENVIRONMENT == "test"`, and a pytest session that is not a management command (`"pytest" in sys.modules`, and `sys.argv[0]` not manage.py or django-admin). So AC7's `manage.py` commands with the test settings do not run it. AC4 now says the same, "under any settings, the test settings included", with a tolerance of "zero fallback opens outside the test settings or outside a pytest session". The constraint and the criterion now agree. Fixed.
- **F-091, the dedupe for "refusal disagreement".** In-scope (line 1617) gives both alerts the same key (alert kind plus EAT date) and a 24-hour window, and AC5 (line 1637) repeats it for "refusal disagreement". Fixed.

## Claims about the platform, checked

- `run_due` (apps/core/jobs.py lines 63 to 85) catches `Exception` from each job, calls `log.exception`, and saves the run with `ok=False`. So "an error is logged and recorded as a failed run" holds. Because the daily check is wrapped inside the sweep, a check error never reaches that guard, and the sweep's plan deletion and stale-attempt clearing (apps/planner/jobs.py lines 13 to 17) still run.
- `alerts.send` (alerts.py lines 25 to 32) writes the `Alert` row before `send_mail` and the SMS queue. If the mail step raises, the row already exists and suppresses a same-day repeat under the stated key and window. Because Constraints (iii) writes the status record before the alert, "a record already written stays" is consistent with this order.
- apps/planner/jobs.py, apps/planner/apps.py and the planner's other modules are I-002's own files under Prohibited-paths (apps/planner/** except the engine files). apps/core/jobs.py and worker.py stay byte-identical, as (ii) says.
- `command_name` (apps.py lines 23 to 29) returns the first non-option argument. Today `MIGRATION_COMMANDS` (line 18) holds only `makemigrations` and `migrate`. The packet's exclusion of `sqlmigrate` is a new set the builder adds next to it, and it does not change T-026's hook. With the two positive signs, the exclusion is in any case redundant for the worker path and for the fallback.
- No module in apps/planner creates a logger today. logs.py only attaches its redaction filter to the root handlers and the django handlers (lines 109 to 123). base.py line 195 sends the root logger at INFO to the console. A new planner logger's line would therefore reach the worker's journal through a filtered handler. See F-093 on wording only.

## Findings

### F-092 - [low] After an error in the check itself, the packet does not say whether komy's "limits list check failed" alert is still attempted
- Where:
  - TASK-015 Constraints (ii) (line 1621): after a caught error the step "writes a 'fail: error' status record if it can ..., logs one line ..., and returns". Sending an alert is not listed.
  - Constraints (iii) and (viii): "on a fail, or a run stopped at the time limit, the worker sends komy's 'limits list check failed' alert".
  - Outcome (line 1610): "a failure closing only new submits and alerting komy".
  - AC4 (line 1636): the forced-error tests check the record, the log line and the loop start, but no alert.
- Problem: a "fail: error" caused by the check (for example an unreadable copy file or an engine error), or by a failed record write, closes new submits until the next daily run or worker restart. The plain reading of (iii) and the Outcome is that komy is alerted. The error-path sentence lists what happens and leaves the alert out, so a builder could reasonably write it either way. The same applies to the daily run's error path ("wrapped the same way"). No criterion would catch the difference.
- Why it matters: on the hosted test copy, which is public with no end date, an unalerted error closes the form to visitors until komy happens to open his planner page or the next day's run. The planner page does show it, so the harm is limited.
- Requested change: say that after a caught error other than one raised by the alert itself, the alert is still attempted once, under the same dedupe key and window, and that an error in that attempt is caught too. Or say that it is deliberately not sent, with the reason. Add the alert to AC4's forced-error case for the check.

### F-093 - [low] The one log line goes "through the planner's existing logger", which does not exist, and the packet does not reconcile it with "nothing new logged" and the logging non-goal
- Where:
  - Constraints (ii) (line 1621): "logs one line through the planner's existing logger holding only the step's name and the exception's class ... as ADR-005 allows planner code".
  - Fixed-decisions (line 1619): "ADR-005 (... nothing new logged, redaction unchanged)".
  - Out-of-scope (line 1618): "any change to logging, loggers or the redaction filter".
- Checked against the clone: no module in apps/planner calls `getLogger` for its own use. Only logs.py touches loggers, and only to attach filters and set the AI libraries' levels.
- Problem: to follow (ii), the builder has to create a planner logger. Read strictly, that is a "change to loggers", and the new line contradicts "nothing new logged". The reviewer and tester then judge the same line against texts that disagree. The intent is clear enough (one fixed line, class name only, no configuration change), so this is wording, not a missing decision.
- Why it matters: it invites a needless review dispute or an S9 stop over a line the packet plainly wants.
- Requested change: replace "existing logger" with what is meant, for example a module logger under the planner's own name with no logging configuration change. State that this line, together with the daily run's equivalent, is the one exception to "nothing new logged", and that Out-of-scope's "loggers" means logging configuration.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | SLICE-001 matter, recorded in handoff v006, not carried. |
| F-002 | 001 | fixed | Thread values still come only through the environment. TASK-016 changes no compose, app.env or .env line (lines 1655, 1658). |
| F-003 | 001 | fixed | Closed by TASK-004 (merged). The rest stays within RISK-003. |
| F-004 | 001 | fixed | TASK-010 is done (relay record "Second resume"). Not repeated. |
| F-005 | 001 | fixed | The waiting address does not come back (line 1119). |
| F-006 | 001 | fixed | TASK-009 AC5 (done). |
| F-007 | 001 | fixed | SLICE-001 matter, not carried. |
| F-008 | 001 | fixed | TASK-016 Rollback names 8c5f960 by the existing route, with the notice row (line 1662). |
| F-009 | 001 | fixed | As readiness-025 recorded; unchanged. |
| F-010 | 002 | fixed | S10 unchanged (line 1167). |
| F-011 | 003 | fixed | SLICE-001 matter, not carried. |
| F-012 | 003 | fixed | SLICE-001 matter, not carried. |
| F-013 | 004 | fixed | As readiness-025 recorded; unchanged. |
| F-014 | 004 | fixed | RISK-214 is still named in prose, citing Q-097 (lines 495, 1150). |
| F-015 | 005 | withdrawn | Moot, as readiness-006 recorded. |
| F-016 | 005 | withdrawn | Superseded by F-017, as readiness-006 recorded. |
| F-017 | 006 | fixed | The 2026-12-04T18:36:23Z transition row is still cited (line 493). |
| F-018 | 006 | fixed | Only TASK-015 and then TASK-016 are to be run (lines 488, 489). |
| F-019 | 007 | fixed | As readiness-025 recorded; Q-104 unchanged (line 1104). |
| F-020 | 007 | fixed | Unchanged (line 1105). |
| F-021 | 007 | fixed | As readiness-025 recorded; unchanged. |
| F-022 | 008 | withdrawn | As readiness-009 recorded. |
| F-023 | 009 | withdrawn | As readiness-010 recorded. |
| F-024 | 010 | withdrawn | As readiness-011 recorded. |
| F-025 | 010 | fixed | As readiness-025 recorded; AC7 still requires "Finished tasks at the final head" (line 1639). |
| F-026 | 011 | fixed | As readiness-025 recorded; unchanged. |
| F-027 | 012 | fixed | As readiness-013 recorded; unchanged. |
| F-028 | 012 | fixed | As readiness-013 recorded; unchanged. |
| F-029 | 013 | fixed | As readiness-014 recorded. AC7 keeps both makemigrations checks (line 1639). |
| F-030 | 013 | fixed | As readiness-016 recorded; no switch-off is planned (line 1146). |
| F-031 | 013 | fixed | As readiness-025 recorded; unchanged (lines 1138 to 1144). |
| F-032 | 013 | fixed | TASK-010 is done with one end state; TASK-016 leaves the switch on (AC6, line 1675). |
| F-033 | 014 | fixed | As readiness-015 recorded. |
| F-034 | 014 | fixed | As readiness-015 recorded; not verified here. |
| F-035 | 014 | fixed | As readiness-015 recorded; unchanged. |
| F-036 | 015 | fixed | As readiness-016 recorded. |
| F-037 | 015 | fixed | Closed for TASK-012; unchanged (line 1090). |
| F-038 | 015 | fixed | As readiness-016 recorded; unchanged. |
| F-039 | 016 | withdrawn | As readiness-017 recorded. |
| F-040 | 016 | withdrawn | Superseded by F-047. |
| F-041 | 017 | fixed | As readiness-018 recorded. TASK-015 needs no Docker copy. |
| F-042 | 017 | fixed | As readiness-018 recorded. |
| F-043 | 017 | fixed | Applied in TASK-010, which is done. |
| F-044 | 017 | fixed | Applied in TASK-010, which is done. |
| F-045 | 017 | fixed | As readiness-018 recorded; unchanged. |
| F-046 | 017 | fixed | As readiness-018 recorded. TASK-015 and TASK-016 have no compose exception (lines 1162, 1655). |
| F-047 | 017 | fixed | TASK-016's hand-off note to I-001 names the deploy's end time and the unchanged db log content (line 1658). |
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
| F-060 | 020 | fixed | As readiness-021 recorded. TASK-016 AC5 rechecks `log_min_messages` at `log` (line 1674). |
| F-061 | 020 | fixed | As readiness-021 recorded; the acceptance record was F-066. |
| F-062 | 020 | fixed | As readiness-021 recorded; unchanged. |
| F-063 | 020 | fixed | As readiness-021 recorded; unchanged. |
| F-064 | 020 | fixed | As readiness-021 recorded. TASK-016's hand-off note restates the db log content (line 1658). |
| F-065 | 020 | fixed | As readiness-021 recorded; applied in TASK-010. |
| F-066 | 021 | fixed | As readiness-022 recorded. It has no RISK id, so this is not closed as accepted-risk. |
| F-067 | 021 | fixed | As readiness-022 recorded. |
| F-068 | 021 | fixed | As readiness-022 recorded. |
| F-069 | 022 | withdrawn | Superseded by F-077, as readiness-023 recorded. F-077 is fixed. |
| F-070 | 022 | withdrawn | Superseded by events, as readiness-023 recorded: TASK-010 AC7 passed on the copy with all three settings. |
| F-071 | 023 | withdrawn | Superseded by F-078, as readiness-024 recorded. F-078 is fixed. |
| F-072 | 023 | fixed | As readiness-024 recorded; TASK-016 AC3 and AC4 unchanged in substance (lines 1672, 1673). |
| F-073 | 023 | fixed | As readiness-024 recorded; unchanged (lines 510, 1621, 1639). |
| F-074 | 023 | fixed | As readiness-024 recorded. The mechanism is checked under F-089 to F-091 above. Its remaining points are F-092 and F-093, both low. |
| F-075 | 023 | fixed | As readiness-024 recorded; unchanged (lines 1653, 1662, 1671). |
| F-076 | 023 | fixed | As readiness-024 recorded; unchanged (lines 1638, 1658). |
| F-077 | 023 | fixed | As readiness-024 recorded; unchanged. |
| F-078 | 024 | fixed | As readiness-025 recorded; unchanged (lines 1654, 1660). |
| F-079 | 024 | fixed | The mechanism is fixed: the worker alone runs the check, at its start in the ready step on two signs and daily in `planner_sweep`, both wrapped. The result goes in a platform-database record. Migration commands never run it under any settings (Constraints (ii) to (x), AC4). |
| F-080 | 024 | fixed | AC7's `sqlmigrate` expectations by kind are unchanged (line 1639). |
| F-081 | 024 | fixed | komy's planner page shows the latest status record, with its age and "stale", or "no current pass" (Constraints (x)). TASK-016 waits for the pass and stops 6 minutes after the worker's start (line 1654). |
| F-082 | 025 | fixed | As readiness-026 recorded; unchanged (lines 1616, 1621, 1636, 1653, 1654). |
| F-083 | 025 | fixed | As readiness-026 recorded. Both alerts now carry the kind-and-date key with a 24-hour window (line 1617). |
| F-084 | 025 | fixed | As readiness-026 recorded; unchanged (Constraints (iv), (v); AC4 line 1636). |
| F-085 | 025 | fixed | As readiness-026 recorded; unchanged (lines 1660, 1662). |
| F-086 | 026 | fixed | As readiness-027 recorded; unchanged (Constraints (ii), (ix); AC4; line 1654). |
| F-087 | 026 | fixed | As readiness-027 recorded. The fallback now also needs a pytest session that is not a management command (Constraints (vii); AC4 line 1636). |
| F-088 | 026 | fixed | As readiness-027 recorded; unchanged (Constraints (iii), (vi), (x)). |
| F-089 | 027 | fixed | The whole start-up step (check, 5-minute stop, record write, alert) is wrapped. On an error it writes "fail: error" where it can, logs one class-only line and returns, and the loop starts. The daily run is wrapped inside `planner_sweep` under `run_due`'s guard (checked: jobs.py lines 75 to 81). AC4 forces each error, with "zero worker stops from a start-up error" (lines 1621, 1636). The open point about the alert is F-092. The logger wording is F-093. |
| F-090 | 027 | fixed | `command_name` first excludes `makemigrations`, `migrate` and `sqlmigrate` under any settings. The fallback needs `ENVIRONMENT == "test"` and a pytest session that is not a management command. AC4 now states the same (Constraints (vii), line 1636). |
| F-091 | 027 | fixed | "refusal disagreement" gets the kind-and-EAT-date key and a 24-hour window (In-scope line 1617; AC5 line 1637). |

Verdict: READY WITH ACCEPTED RISKS
