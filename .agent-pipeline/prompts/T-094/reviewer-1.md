# Reviewer pass 1 — T-094 (I-002 TASK-064, komy's finding, the finding step and the "figure since corrected" notices)

Role: reviewer, read-only. Load your role contract. Task record: /home/user/claude30/.agent-pipeline/tasks/T-094.md (6 ACs,
Constraints, Files in scope, Decisions log incl. the lead's rulings on open questions 1 to 3). Class: sensitive.
Patch: /home/user/claude30/.agent-pipeline/logs/T-094/senior-dev-1.patch (against kenya-poultry main ba1735e). Working tree:
/home/user/kenya-poultry (changed: apps/planner/backoffice.py, claude_money.py, jobs.py, models.py, picture_money.py, plans.py,
routers.py, views.py, wording.json, templates/planner/plan.html, step2.html; new apps/planner/findings.py,
apps/planner/migrations/0024_harmfinding_alter_resultmark_kind.py, tests/test_planner_task064.py,
docs/evidence/TASK-064-evidence.md).
Packet: /home/user/claude30/.discovery/I-002/baselines/handoff/v055/artifacts/07-execution-handoff.md section TASK-064.
Time is limited: keep your analysis short and write the final review early. Do not write out long reasoning.
Check: each AC is met with a test that would fail without the change; a finding with no pause open is refused and records
nothing; findings and komy's page name no plan or farmer; a noticed step 1 shows no Confirm and a posted Confirm keeps nothing,
writes no entry and makes no request; the finding step is idempotent and safe to stop between the two databases and retry
hourly; a farmer withdrawn in pause 1 is not marked again in pause 2 and keeps his date; a let-through Confirm outside any pause
whose step 2 failed is not withdrawn; a made step 2 is out of scope; a held step 2 counts as made; a running step 2 attempt
keeps the step unfinished; the finding action needs the form token, komy's role and the second factor; every pot's recorded
cost plus open amounts stays within its limit when entries move to held/withdrawn; wording.json takes added entries only;
the migration is additive (one new table plus a choices change); no shipped table file changes; no existing test line changes;
no prohibited path changes; no run of 32 or more hex characters on komy's page; no farmer free text recorded.
Implementer notes to judge (say for each: acceptable, or a defect with severity):
1. A withdrawn pair carries both the existing "held" mark and a new "withdrawn" mark; the resume clears "held", "withdrawn"
   stays; the plan row drops outputs["confirm"] and gains outputs["withdrawn"]; kept_at is left as it is.
2. For TASK-066: a remade step 1 confirmed again should clear the "withdrawn" mark and row key (carried, not built here).
3. A paused press creating a new set-aside whose plan-row write is not yet committed when the finding is recorded is missed by
   that run; the next hourly run takes it; komy's page reads the state live (a named limit in the evidence).
4. A Confirm posted on a noticed step 1 shows the plan and counts as a visit.
5. The finding form shows only while a pause is in force and offers every loaded table version plus those recorded on plans.
6. Step progress is not stored; "finished" is worked out each time from the ledger marks and the plan rows.
7. "L1" is a made-up version the tests write onto plans' tables_used, not a real table file.
Numbered findings with severity. End with exactly one line: `VERDICT: PASS` or `VERDICT: CHANGES_REQUESTED`.
