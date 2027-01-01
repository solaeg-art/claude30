# Reviewer pass 1 — T-098 (I-002 TASK-068, SLICE-014 slice proof on a closed copy)

Role: reviewer, read-only. Load your role contract. Task record: /home/user/claude30/.agent-pipeline/tasks/T-098.md (5 ACs,
Constraints, Files in scope, Decisions log incl. the lead's rulings on open questions 1 to 5). Class: sensitive.
Patch: /home/user/claude30/.agent-pipeline/logs/T-098/senior-dev-1.patch (against kenya-poultry main af81b83; all new files:
tests/test_planner_task068.py, tests/planner_task068_copy.py, tests/planner_task068_settings.py,
docs/evidence/TASK-068-evidence.md; no production change).
Slice-wide (AC4), against Base-sha c95909a: /home/user/claude30/.agent-pipeline/logs/T-098/slice-names.txt,
slice-stat.txt, and slice-tests-existing.patch (every change to a test file that exists at c95909a).
Packet: /home/user/claude30/.discovery/I-002/baselines/handoff/v055/artifacts/07-execution-handoff.md section TASK-068.
Earlier task records T-091 to T-097 in /home/user/claude30/.agent-pipeline/tasks/ list komy's K2/K3 receipts.
Time is limited: keep your analysis short and write the final review early. Do not write out long reasoning.
Check: each AC1 (1)-(6) and AC2 item is actually asserted by the run (not only logged), with exact starts, entries and pot
amounts; the page-against-ledger compare cannot pass on zeros (non-zero condition) and covers the warning at 2 and 3 days;
the AC3 inventory maps every FR-014 (1)-(11), VER-024, VER-208 (1)-(6) and VER-220 (4) item to a named test; the AC4
changed-test inventory accounts for every hunk in slice-tests-existing.patch with a receipt; the test-only module reads
made-up table versions without changing any shipped file or production hook; no network, no AI key, made-up data only;
the evidence holds no address, host, login, key, setting value, plan id, token or farmer text; the four named limits are listed.
Implementer notes to judge (say for each: acceptable, or a defect with severity):
1. A second short in-process test was added for a VER-220 (4) case (kept in one pause, noticed in the next, opened daily)
   that had no existing test of the daily opening.
2. AC1 (5): either the submit or the remade pictures may win the last picture room; the test requires exactly one.
3. AC3 item "a picture rest that cannot cover a hold" maps to two TASK-051 tests, not a slice test.
4. Local full suite 6960 passed, 6 skipped (CI skips 7, as in TASK-065 to TASK-067); CI at the head is pending.
Numbered findings with severity. End with exactly one line: `VERDICT: PASS` or `VERDICT: CHANGES_REQUESTED`.
