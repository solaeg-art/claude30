# Lead handoff: SPIKE-011 re-test (after T-061)

Written 2026-12-16 by the lead. Records are on branch `claude/great-dijkstra-pr5fja` (not yet in poultry-main).

State:
- T-060 (first real-cost trial) done: 160 of 160 replies cut at max_tokens 1024; 95-of-100 NO; komy chose
  "Fix the cap, re-test" (no design fallback chosen). Old key deleted, variable removed, hosted copy checked.
- T-061 (reply cap 2500 step 1 / 5000 step 2) done and merged: kenya-poultry PR #53, merge 3fe19b6.
  Review finding 1 (assert REPLY_CAPS and INSTRUCTIONS share keys) and 2-5 (low) carried to a later task.
- komy said "Later" to the re-test on 2026-12-16.

When komy is ready:
1. komy creates a new spike key (USD 15 limit) and adds it as the cloud variable `SPIKE011_ANTHROPIC_KEY`,
   then starts a new session. Never see, print or write the value.
2. New task (planner) for the re-test, reusing evidence/I002-TASK-035/spike-kit, with the copy built from
   kenya-poultry main at 3fe19b6 (not e08a873); new evidence folder so T-060's report is kept.
3. After the run: komy deletes the key and removes the variable; record times; komy reads the report.
4. Bring this branch's records into poultry-main by PR when komy agrees.
