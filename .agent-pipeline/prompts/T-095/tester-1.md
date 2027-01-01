# Tester pass 1 — T-095 (I-002 TASK-065, the resume after a harm pause)

Role: tester. Load your role contract. Report, never fix; change no file except the "Test results" section of
/home/user/claude30/.agent-pipeline/tasks/T-095.md if your tools allow. No network requests. Keep your answer short and write
your final answer early; do not write out long reasoning.

Task record: /home/user/claude30/.agent-pipeline/tasks/T-095.md (7 ACs; Constraints; Decisions log incl. the lead's rulings on
open questions 1 to 8; review Pass 1 CHANGES_REQUESTED, Pass 2 PASS with 4 findings).
Code: /home/user/kenya-poultry working tree on branch claude/lucid-curie-wz63i0, uncommitted, base 63dba8c (main's push run
53048993881: 6833 passed, 7 skipped). Reviewed patch: /home/user/claude30/.agent-pipeline/logs/T-095/senior-dev-2.patch.
Evidence: /home/user/kenya-poultry/docs/evidence/TASK-065-evidence.md (implementer full suite --create-db after the fix loop:
6894 passed, 6 skipped, 0 failed; the skip difference is the 360 px browser check). The kenya-poultry tree may not be readable
to you; if not, say so and verify from the patch and earlier evidence patches under /home/user/claude30/evidence/.
If your tools allow, run `pytest tests/test_planner_task065.py` (settings /tmp/claude-0/s/775265679879/scratchpad/ci.env;
venv /tmp/claude-0/s/775265679879/scratchpad/venv); else say not run.
For each AC: name the test (file::test) and the assertion lines, confirm they check what the AC says. Also: AC1, a refused
resume (including the race between the two checks) changes nothing and the pause stays open; AC2, removed results are shown by
no route and the re-check judges the unfilled reply in both languages with 0 AI requests; AC3, a failed step 2 (database lost,
process killed) is completed by "Finish resume" and the hourly run and a re-run changes nothing; AC4, dates set only in the
ending transaction, a second pause does not move them, release within 1 hour; AC5, kept Confirm from kept amounts with no room
check, withdrawn Confirm no request, VER-024 figures exact; AC6, token, role and second factor each refuse with 0 records and
no step run; AC7, no existing test line, fixture or prohibited path changed, migration additive, no new column on Plan,
ClaudeEntry, ClaudeEvent or HarmPause. Review pass 2 routed to you: the kill window between settle and the reply drop
(finding 1) and the picture dated branch writing no event (finding 4): say whether tested, and if not, not verifiable.
Made-up data only. Mark CI at the task head as the lead's item.
End with exactly one line `VERDICT: PASS` or `VERDICT: FAIL`, then per-AC met / not met / not verifiable with evidence.
