# Tester pass 1 — T-099 (I-002 TASK-069, SLICE-015 leftovers and komy's page guards)

Role: tester. Load your role contract. Report, never fix; change no file except the "Test results" section of
/home/user/claude30/.agent-pipeline/tasks/T-099.md if your tools allow. No network requests. Keep your answer short and write
your final answer early; do not write out long reasoning.

Task record: /home/user/claude30/.agent-pipeline/tasks/T-099.md (6 ACs; Constraints; K2 items 1 to 5; Decisions log incl. the
lead's rulings and the fix-loop dispositions; review Pass 1 CHANGES_REQUESTED, Pass 2 PASS).
Code: /home/user/kenya-poultry branch claude/lucid-curie-wz63i0 at 4a5f9b2, base ec2f71a (main's push run 53206839494: 6959
passed, 7 skipped). Whole change: /home/user/claude30/.agent-pipeline/logs/T-099/senior-dev-2-full.patch; fix only:
senior-dev-2.patch; every change to an existing test file: existing-tests-2.patch; files: diff-stat.txt (same folder).
Evidence: /home/user/kenya-poultry/docs/evidence/TASK-069-evidence.md.
Lead's runs (not your evidence): at 8b61a77 task069+061+059+client+067+068+056 108 passed; at 4a5f9b2 task069, 059, 061,
062 to 068 252 passed, 0 failed. CI at the head is the lead's item.
The kenya-poultry tree may not be readable to you; if not, say so and verify from the patches. If your tools allow, run
`pytest tests/test_planner_task069.py` (settings /tmp/claude-0/s/775265679879/scratchpad/ci.env; venv
/tmp/claude-0/s/775265679879/scratchpad/venv); else say not run.
For each AC: name the test (file::test) and the assertion lines, confirm they check what the AC says. AC1 the held-port run
and the port check still failing with a listener, the port-chooser cases; AC2 the slowed stand-in, blocked_network == [],
silent's short budget; AC3 the helper's over-limit and unexpected-line cases, the docstring, the keyed control made with the
copy's settings; AC4 the page at 0023_result_mark; AC5 the two approved lines verbatim, the press and finish refused with the
pause on (incl. a file breaking between two reads); AC6 allowed paths and lines only (existing-tests-2.patch hunk for hunk
against K2 items 1 to 5 and the task056 line 140 receipt), evidence contents and no address, host, login, key, setting value,
plan id, token or farmer text.
Routed to you from review: (1) the implementer's repeated-run counts are self-reported; (2) no test asserts the hourly job's
"resume is refused" warning, only the pause state; (3) AC2's silent bound is `< 10` seconds against a 0.3 s budget and the
slow-down applies to every mode. Say for each whether it leaves an AC not met.
Made-up data only.
End with exactly one line `VERDICT: PASS` or `VERDICT: FAIL`, then per-AC met / not met / not verifiable with evidence.
