# Reviewer pass 1 — T-095 (I-002 TASK-065, the resume after a harm pause)

Role: reviewer, read-only. Load your role contract. Task record: /home/user/claude30/.agent-pipeline/tasks/T-095.md (7 ACs,
Constraints incl. traps, Files in scope, Decisions log incl. the lead's rulings on open questions 1 to 8). Class: sensitive.
Patch: /home/user/claude30/.agent-pipeline/logs/T-095/senior-dev-1.patch (against kenya-poultry main 63dba8c). Working tree:
/home/user/kenya-poultry (changed under apps/planner/: backoffice.py, claude_money.py, findings.py, harm.py, jobs.py, models.py,
picture_money.py, plans.py, routers.py, views.py; new apps/planner/resume.py, apps/planner/migrations/0025_resume_run.py,
tests/test_planner_task065.py, docs/evidence/TASK-065-evidence.md).
Packet: /home/user/claude30/.discovery/I-002/baselines/handoff/v055/artifacts/07-execution-handoff.md section TASK-065.
Time is limited: keep your analysis short and write the final review early. Do not write out long reasoning.
Check: each AC is met with a test that would fail without the change; a refused resume changes nothing; the three steps are
idempotent and "Finish resume" and the hourly retry complete a failed step; step 3 does not end the pause when a loaded
version changed, and never dates a held result step 2 has not judged; ending the pause and dating marks is one platform
transaction under the month-row lock and no date is set earlier; removed results are never shown by any route (help opening,
link preview, figures); the re-check judges the unfilled reply and fails closed; both reconciles neither re-hold a dated pair
nor release it early after the resume; a kept Confirm's step 2 is made from kept amounts with no room check; a withdrawn
Confirm makes no request; "withdrawn" survives the resume; the finding step and finish-resume never stop the hourly money
steps (T-094 finding 2); the resume makes no AI request; komy's actions need the form token, komy's role and the second
factor; komy's page names no plan and adds no link, no "/planner/" in <main>, no 32+ hex run; a platform DB without the new
table is tolerated on farmer pages; no new column on Plan, ClaudeEntry, ClaudeEvent, HarmPause; migration additive; no
prohibited or byte-identical path changes; no existing test line changes; no AI key or outbound request.
Implementer notes to judge (say for each: acceptable, or a defect with severity):
1. "Remake due" is stored on the plan row (outputs["remake_due"]), not in a platform record as Files in scope suggests.
2. Swap in place: if L2 replaces L1's file, L1 is no longer loaded and the resume is allowed even if L2 is unapproved
   (read against AC1's "refused while a loaded L2's approval record does not name L2's fingerprint" and open question 1).
3. The AI's unfilled reply is now stored on rows saved during a pause; a held or unsettled result with no stored reply is removed.
4. The resume writes the date to the plan row before the platform transaction; both reconciles honour it only when the ledger
   no longer shows the pair as held.
5. A kept Confirm that fails at a visit (no answer, withheld, no slot): "Open my plan" shows busy and retries each visit;
   only "Open for help" shows step 1 meanwhile.
6. No room check for a kept Confirm also applies if the step 2 most-cost rose meanwhile, so the cap could be exceeded by the
   difference.
7. The removed-result page has no "Delete my plan now" button (the held page has none either).
8. A removed step 2: its step 1 page still shows Confirm, which answers busy until TASK-066; its stored pictures stay in
   place and are not shown while the plan is step 1.
9. Only a Confirm first kept during a pause runs automatically; one let through before the pause (step 2 never made) and
   pressed again during it does not.
10. Later pause: a kept held step 2 resumed but not yet opened is not judged again; a later finding gives it the notice only.
11. The checker re-check record shape (made up for tests): an extra row in the approval record whose status starts "re-check".
Numbered findings with severity. End with exactly one line: `VERDICT: PASS` or `VERDICT: CHANGES_REQUESTED`.
