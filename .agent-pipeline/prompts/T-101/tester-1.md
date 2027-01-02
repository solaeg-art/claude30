# Tester pass 1 — T-101 (I-002 TASK-071, mail time limit and the request-path alert hold, ADR-025)

Role: tester. Load your role contract. Report, never fix; change no file except the "Test results" section of
/home/user/claude30/.agent-pipeline/tasks/T-101.md if your tools allow. No network requests. Keep your answer short and write
your final answer early; do not write out long reasoning.

Task record: /home/user/claude30/.agent-pipeline/tasks/T-101.md (7 ACs; Constraints; Decisions log incl. lead rulings 1-4,
komy's K4 and K3 receipts; review Pass 1 and Pass 2 PASS with findings).
Code: /home/user/kenya-poultry branch claude/lucid-curie-wz63i0 at d34c1e2, base 0f63a72 (main's push run 53261410328: 7029
passed, 7 skipped). Whole change: /home/user/claude30/.agent-pipeline/logs/T-101/whole-2.patch; files: diff-stat-2.txt;
fix pass only: fix-2.patch. Evidence: /home/user/kenya-poultry/docs/evidence/TASK-071-evidence.md.
Lead's runs (not your evidence): at a3aae43 with NAKURU_PLANNER_ALERT_RUNS=1, task071+058+061+048_inventory+log_limits_deploy
142 passed, 1 skipped (no logrotate), AC5/AC6 figures as in the evidence's lead-run note. CI at the head is the lead's item.
The kenya-poultry tree may not be readable to you; if not, say so and verify from the patches.
For each AC1-AC7: name the test (file::test) and assertion lines, confirm they check what the AC says (AC1 settings line only,
production value 10 and SMTP sender; AC2 silent server raises within 15 s, no SMS, job ends and next job runs at its slot;
AC3 each kind: same page, no record, no address or farmer text or traceback in log, recovery after 15 min sends once, dedupe
as today; AC4 one at a time, 15-minute hold of kind and time only, other kinds still tried, new process empty, job alerts
neither held nor wrapped; AC5/AC6 the server cases' assertions; AC7 scope, no existing test line changed except komy's K3
lines, protected files untouched, evidence contents with no address, host, login, key or setting value).
Routed to you from review: (6) confirm from the code, if readable, that `claude_money.fast_verdict` is only reached inside a
farmer's request (not from a job or command); (5) whether the evidence's inference that main's 7th skip is the Playwright
browser test in tests/test_planner_house_view.py is plausible from that file; (10) whether tests/test_planner_task057.py's
log-line assertions could be affected by the fix pass's log-line change. Say for each whether it leaves an AC not met.
Made-up data only.
End with exactly one line `VERDICT: PASS` or `VERDICT: FAIL`, then per-AC met / not met / not verifiable with evidence.
