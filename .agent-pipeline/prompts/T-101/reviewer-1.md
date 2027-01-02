# Reviewer pass 1 — T-101 (I-002 TASK-071, mail time limit and the request-path alert hold, ADR-025)

Role: reviewer, read-only. Load your role contract. Task record: /home/user/claude30/.agent-pipeline/tasks/T-101.md (7 ACs,
Constraints, Files in scope, Decisions log incl. the lead's rulings on open questions 1 to 4, komy's K4 receipt for the one
settings line and K3 receipt for one added line in each of three existing tests, and the implementer's rows). Class: sensitive.
Patch: /home/user/claude30/.agent-pipeline/logs/T-101/whole-1.patch (against kenya-poultry main 0f63a72); files: diff-stat.txt.
Packet: /home/user/claude30/.discovery/I-002/baselines/handoff/v056/artifacts/07-execution-handoff.md section TASK-071 and
"Slice-wide fixed decisions" (ADR-025). The kenya-poultry tree may not be readable to you; work from the patch.
Time is limited: keep your analysis short and write the final review early. Do not write out long reasoning.
Check: `config/settings/base.py` only adds one comment line and `EMAIL_TIMEOUT = 10` as its last line; `apps/core/alerts.py`,
`apps/core/jobs.py`, `apps/planner/logs.py`, other `config/` files and `deploy/` untouched; the three K3 lines are each exactly
one added line that moves the test clock 16 minutes before the retry and nothing else in those tests changes; the hold is
per process, holds only kind and time, skips at once while a send of that kind runs, holds 15 minutes after a failed send,
and `address_limit.reset()` empties it; job alerts (a), (b) and the picture job's settings alert are neither held nor wrapped;
a failed request-path send leaves no alert record and no address or farmer text in logs; a successful send keeps today's
de-duplication; log lines name kind and class only (no traceback, no mail error text) on the request path; made-up data,
loopback only, no key; evidence holds no address, host, login, key or setting value.
Implementer notes to judge (say for each: acceptable, or a defect with severity):
1. AC6 as run: the 20 further submits go 8 at once then 12 over 24 s (not over 2 minutes as in AC5), so all arrive while the
   4 requests are held for 60 s; the refusal case sends no further submits; for "address missing" the 4 held requests carry
   a forwarded address so the further submits meet the alert. Judge against AC6's words ("the same 20 submits").
2. Job-path money-settings alert left as today: a failed send there still leaves a record (which also holds the request-path
   send of that kind back 24 hours) and still logs a traceback. The packet keeps job alerts as they are.
3. `apps/core/policy.py` refused-access alert is a platform alert, not gated.
4. AC5/AC6 server cases are opt-in by NAKURU_PLANNER_ALERT_RUNS (lead ruling 3); the lead runs them and records output.
5. Builder's local full suite: 7043 passed, 12 skipped (main 7029 passed, 7 skipped at 0f63a72; 6 new opt-in skips). CI pending.
Numbered findings with severity. End with exactly one line: `VERDICT: PASS` or `VERDICT: CHANGES_REQUESTED`.
