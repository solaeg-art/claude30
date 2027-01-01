# Reviewer pass 1 — T-097 (I-002 TASK-067, restore step, reconcile of kept and held states, carried PR 79 fixes)

Role: reviewer, read-only. Load your role contract. Task record: /home/user/claude30/.agent-pipeline/tasks/T-097.md (7 ACs,
Constraints incl. traps, Files in scope, Decisions log incl. the lead's rulings on open questions 3 to 7 and komy's K1
answers 1 and 2). Class: sensitive.
Patch: /home/user/claude30/.agent-pipeline/logs/T-097/senior-dev-1.patch (against kenya-poultry main c1da516). Working tree:
/home/user/kenya-poultry (changed under apps/planner/: limits.py, claude_money.py, plans.py, pictures.py, picture_loop.py,
remake.py; new apps/planner/management/commands/set_restore_day_count.py, tests/test_planner_task067.py,
docs/evidence/TASK-067-evidence.md).
Packet: /home/user/claude30/.discovery/I-002/baselines/handoff/v055/artifacts/07-execution-handoff.md section TASK-067.
Time is limited: keep your analysis short and write the final review early. Do not write out long reasoning.
Check: each AC is met with a test that would fail without the change; the day-count command changes only today's (EAT) count
row, refuses any other day with no change, prints only the day and the two counts, and works with the planner switch off;
the rehearsal follows docs/runbooks/restore.md steps (1) to (7) as it reads at c1da516, with step (4) by the exact line in
the evidence; the reconcile gives back kept, kept-during-pause, step 1 held, step 2 held and withdrawn from the plan row
alone; no harm record is changed by the reconcile; new picture rows of a remade step 2 carry the press language; a picture
running when a remake deletes its row counts under "picture replaced" while a plan-deleted one still counts "plan deleted";
an unreadable remake adds no table-error count and no alert, writes one log line with fixed words only (no plan id, token,
answer, value or reply) and makes no request; runbooks byte-identical; no existing test line changed; no new migration; no
AI key or outbound request in tests.
Implementer notes to judge (say for each: acceptable, or a defect with severity):
1. AC2 wording: the daily-limit message and "pause in force" cannot show at once (the pause is checked first). At step (7)
   the rehearsal checks the pause message and a kept Confirm; the daily-limit message and a step-2 Confirm are checked after
   a resume.
2. Restoring only the "kept during a pause" mark does not show in the reconcile's printed counts.
3. The day-count command locks only the day's row, not the money month row; with the planner switch on the count could
   reach 61.
4. Not fixed: a late picture whose row still exists but belongs to a newer attempt is still counted "plan deleted" (named
   limit in the evidence).
5. The rehearsal's restore is a stand-in: it takes and writes back the planner's platform-table rows, not a real database
   restore.
6. The "kept in pause" text is now one named constant in plans.py.
7. Money effect: after a restore, a plan confirmed during a pause gets its full plan after the resume even when the month's
   AI limit is full (the existing rule a restore used to lose); that month can pass the limit by that plan's cost.
Numbered findings with severity. End with exactly one line: `VERDICT: PASS` or `VERDICT: CHANGES_REQUESTED`.
