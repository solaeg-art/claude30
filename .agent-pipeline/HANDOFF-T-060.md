# Lead handoff: T-060 (I-002 TASK-035, SPIKE-011 real-cost trial)

For the lead of the next cloud session. Written 2026-12-16 by the previous lead.

komy added the trial key as the cloud environment variable `SPIKE011_ANTHROPIC_KEY`
at about 2026-12-16 16:52Z. The earlier session could not see it, so the trial runs here.

1. Check it is visible without printing it:
   `[ -n "${SPIKE011_ANTHROPIC_KEY:-}" ] && echo visible || echo missing`.
   Never echo, log, write or paste the value. Never set ANTHROPIC_API_KEY.
2. Rebuild the spike copy from `evidence/I002-TASK-035/spike-kit/README.md`
   (git archive of kenya-poultry e08a873, the kit's .py files, a venv from requirements-spike.txt).
3. Read `.agent-pipeline/tasks/T-060.md` (spec approved; komy chose USD 15 and Claude Sonnet 5.5).
4. Probe: `/home/user/spike-011/venv/bin/python /home/user/spike-011/run_spike.py probe`.
   If the class shows 401, 403 or Authentication, stop (S8), tell komy, do not run on.
5. Run `... run_spike.py run --budget-seconds 420`, repeating until "0 of 160 not yet done".
   Then `report`, then `scan /home/user/claude30/evidence/I002-TASK-035 /home/user/spike-011/state`
   with the variable still set. Fill key-record.md (times only).
6. Then the tester (T-060 tester prompt, test files are the report and run data, no full suite),
   then tell komy the result in plain words (95 of 100 within 90 s? highest step 2 and step 1 cost),
   and ask them to: delete the key in the Anthropic console, remove the `SPIKE011_ANTHROPIC_KEY`
   line from the claude30 cloud setup, and read the report (AC4). Record each time komy gives.
   If 95 of 100 is "no", S13 applies: the lead takes the result to komy, no fallback chosen.

Other state: TASK-040 (T-059) is done except the merge; draft PR #52 merges only after the I-001
lead records the end of I-001's 8-day test (around 21 December), then tick AC6 and mark T-059 done.
Rules: plain language with komy (they/them), commit and push after each step, tester never runs the
full suite, the lead runs it alone.
