# Tester pass 1 — T-100 (I-002 TASK-070, ADR-014's three new startup refusals)

Role: tester. Load your role contract. Report, never fix; change no file except the "Test results" section of
/home/user/claude30/.agent-pipeline/tasks/T-100.md if your tools allow. No network requests. Keep your answer short and write
your final answer early; do not write out long reasoning.

Task record: /home/user/claude30/.agent-pipeline/tasks/T-100.md (4 ACs; Constraints; Decisions log incl. the lead's rulings 2
and 3, komy's K1 receipt for the three page lines; review Pass 1 PASS with findings).
Code: /home/user/kenya-poultry branch claude/lucid-curie-wz63i0 at 6cec3d7, base bd7d908 (main's push run 53248226493: 6995
passed, 7 skipped). Whole change: /home/user/claude30/.agent-pipeline/logs/T-100/whole-1.patch; files: diff-stat.txt.
Evidence: /home/user/kenya-poultry/docs/evidence/TASK-070-evidence.md.
Lead's run (not your evidence): at 6cec3d7, task070, client, task069 and task066 tests 137 passed, 0 failed. CI at the head
is the lead's item.
The kenya-poultry tree may not be readable to you; if not, say so and verify from the patch. If your tools allow, run
`pytest tests/test_planner_task070.py` (settings /tmp/claude-0/s/775265679879/scratchpad/ci.env; venv
/tmp/claude-0/s/775265679879/scratchpad/venv); else say not run.
For each AC: name the test (file::test) and the assertion lines, confirm they check what the AC says. AC1 each of the three
settings unset, empty and spaces only, with the switch on and off: planner closed, refusal and setting named on komy's page
with komy's three lines verbatim, rest of the platform unchanged, deletion and sweeps running; AC2 no made-up marker and no
4-character run of a value on the page or in a log; AC3 all three set: switch on serves the form, no refusal shown; new web
process clears a front-door refusal; test copies unaffected; AC4 allowed paths only (no settings file, no existing test
line, no Swahili line), PLANNER_MODEL in no settings module, evidence contents and no address, host, login, key or setting
value.
Routed to you from review: (3) local 7030 passed / 6 skipped does not reconcile exactly with main's 6995 / 7 plus 34 new
tests; (7) the made-up host and address in the new-process test; (8) no test asserts the heartbeat keeps running. Say for
each whether it leaves an AC not met.
Made-up data only.
End with exactly one line `VERDICT: PASS` or `VERDICT: FAIL`, then per-AC met / not met / not verifiable with evidence.
