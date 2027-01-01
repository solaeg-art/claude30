# Tester pass 1 — T-098 (I-002 TASK-068, SLICE-014 slice proof on a closed copy)

Role: tester. Load your role contract. Report, never fix; change no file except the "Test results" section of
/home/user/claude30/.agent-pipeline/tasks/T-098.md if your tools allow. No network requests. Keep your answer short and write
your final answer early; do not write out long reasoning.

Task record: /home/user/claude30/.agent-pipeline/tasks/T-098.md (5 ACs; Constraints; Decisions log incl. the lead's rulings on
open questions 1 to 5 and on review Pass 1; review Pass 1 PASS with findings, a fix loop after it).
Code: /home/user/kenya-poultry branch claude/lucid-curie-wz63i0 at 7487428, base af81b83 (main's push run 53178307248: 6957
passed, 7 skipped). Whole change: /home/user/claude30/.agent-pipeline/logs/T-098/whole-2.patch (new files only). Slice-wide
against c95909a: slice-names.txt, slice-stat.txt, slice-tests-existing.patch in the same folder. Evidence:
/home/user/kenya-poultry/docs/evidence/TASK-068-evidence.md (implementer full suite at 30addbc --create-db: 6960 passed,
6 skipped, 0 failed; after the fix tests/test_planner_task068.py 2 passed).
The kenya-poultry tree may not be readable to you; if not, say so and verify from the patches.
If your tools allow, run `pytest tests/test_planner_task068.py` (settings /tmp/claude-0/s/775265679879/scratchpad/ci.env;
venv /tmp/claude-0/s/775265679879/scratchpad/venv); else say not run.
For each AC: name the test (file::test) and the assertion lines, confirm they check what the AC says. AC1 (1) to (6) each
asserted with exact starts and entries, the two web processes really serve their requests, the four gates hold where AC1 (2)
says; AC2 page against ledger at every step, non-zero condition, warning absent at 2 and present at 3, within limits, RISK-226
kept plan, no plan/token/address on the page; the money-row compare after the fix (every column, the one allowed change);
AC3 every inventory item mapped and collected; AC4 allowed paths only, the changed-test inventory matches
slice-tests-existing.patch hunk for hunk with receipts, the marker/address search over both databases, logs and alerts;
AC5 evidence contents and no address, host, login, key, setting value, plan id, token or farmer text. Routed to you from
review: the byte-identity of protected modules and "added entries only" in the wording files (check slice-stat.txt and the
patches you can read).
Made-up data only. Mark CI at the task head as the lead's item.
End with exactly one line `VERDICT: PASS` or `VERDICT: FAIL`, then per-AC met / not met / not verifiable with evidence.
