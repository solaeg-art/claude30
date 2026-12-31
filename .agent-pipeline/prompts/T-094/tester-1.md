# Tester pass 1 — T-094 (I-002 TASK-064, komy's finding, the finding step and the "figure since corrected" notices)

Role: tester. Load your role contract. Report, never fix; change no file except the "Test results" section of
/home/user/claude30/.agent-pipeline/tasks/T-094.md if your tools allow. No network requests. Keep your answer short and write
your final answer early; do not write out long reasoning.

Task record: /home/user/claude30/.agent-pipeline/tasks/T-094.md (6 ACs; Constraints; Decisions log incl. the lead's rulings on
open questions 1 to 3 and komy's K1 reading; review Pass 1 PASS with 7 findings).
Code: /home/user/kenya-poultry working tree on branch claude/lucid-curie-wz63i0, uncommitted, base ba1735e (main's push run
53003440692: 6809 passed, 7 skipped). Reviewed patch: /home/user/claude30/.agent-pipeline/logs/T-094/senior-dev-1.patch.
Evidence: /home/user/kenya-poultry/docs/evidence/TASK-064-evidence.md (implementer full suite --create-db: 6834 passed,
6 skipped, 0 failed; the skip difference is the 360 px browser check).
If your tools allow, run `pytest tests/test_planner_task064.py tests/test_planner_task063.py` (settings
/tmp/claude-0/s/775265679879/scratchpad/ci.env; venv /tmp/claude-0/s/775265679879/scratchpad/venv); else say not run and
verify by reading the patch and earlier evidence patches under /home/user/claude30/evidence/.
For each AC: name the test (file::test) and the assertion lines, confirm they check what the AC says. Also: AC2, a Confirm on a
noticed step 1 keeps nothing, writes no entry and makes no request; AC3, the stop between the two databases and the hourly
retry give the same result and a re-run changes nothing; AC4, the pause-1 withdrawn pair keeps its date at pause 2; AC5, token,
role and second factor each refuse with 0 records and no step run; AC6, no existing test line, fixture or prohibited path
changed, migration additive, wording.json one added entry only, no shipped table file changed.
Made-up data only. Mark CI at the task head as the lead's item.
End with exactly one line `VERDICT: PASS` or `VERDICT: FAIL`, then per-AC met / not met / not verifiable with evidence.
