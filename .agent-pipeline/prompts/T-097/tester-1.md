# Tester pass 1 — T-097 (I-002 TASK-067, restore step, reconcile of kept and held states, carried PR 79 fixes)

Role: tester. Load your role contract. Report, never fix; change no file except the "Test results" section of
/home/user/claude30/.agent-pipeline/tasks/T-097.md if your tools allow. No network requests. Keep your answer short and write
your final answer early; do not write out long reasoning.

Task record: /home/user/claude30/.agent-pipeline/tasks/T-097.md (7 ACs; Constraints; Decisions log incl. the lead's rulings on
open questions 3 to 7, the lead's ratification of the AC2 reading, komy's K1 answers and money receipt; review Pass 1
CHANGES_REQUESTED, Pass 2 PASS).
Code: /home/user/kenya-poultry branch claude/lucid-curie-wz63i0 at 83816f9, base c1da516 (main's push run 53125283553: 6938
passed, 7 skipped). Whole change: /home/user/claude30/.agent-pipeline/logs/T-097/whole-2.patch. Evidence:
/home/user/kenya-poultry/docs/evidence/TASK-067-evidence.md (implementer full suite --create-db: 6958 passed, 6 skipped, 0 failed;
lead's targeted task062-067 plus migration check at 619dbea: 208 passed, 0 failed; docs/runbooks diff against c1da516 empty).
The kenya-poultry tree may not be readable to you; if not, say so and verify from the patches.
If your tools allow, run `pytest tests/test_planner_task067.py` (settings /tmp/claude-0/s/775265679879/scratchpad/ci.env;
venv /tmp/claude-0/s/775265679879/scratchpad/venv); else say not run.
For each AC: name the test (file::test) and the assertion lines, confirm they check what the AC says. Also: AC1, 23 to 60,
prints only day and counts, second run 60/60, works with the switch off, other days refused with nothing changed, only one
value of one table changes; AC2, runbook steps (1) to (7) in order, step (4) by the exact line, report and finding re-recorded,
neither pot passes its cap, no harm record changed, the AC2 reading the lead ratified; AC3, kept, kept during a pause, step 1
held, step 2 held and withdrawn all given back from the plan row, second run changes nothing; AC4, en to sw and sw to en, new
rows in the press language, unchanged details leave old rows and request nothing; AC5, "picture replaced" with the plan still
there, "plan deleted" when the plan is gone, own reason kept; AC6, step 1 and step 2 remakes, no table-error count or alert, one
fixed-words log line, no request, no money, same page, other failures still counted; AC7, no existing test line changed, no
migration, runbooks unchanged, only in-scope paths. Routed to you: the restore stand-in pattern (review info).
Made-up data only. Mark CI at the task head as the lead's item.
End with exactly one line `VERDICT: PASS` or `VERDICT: FAIL`, then per-AC met / not met / not verifiable with evidence.
