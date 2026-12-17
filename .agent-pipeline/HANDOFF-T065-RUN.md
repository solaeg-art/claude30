# Handoff — T-065 real run (for the next cloud session)

Written by the lead on 2026-12-17. Read this first, then `.agent-pipeline/tasks/T-065.md`.

## Where things stand

- T-065 = real test 2 of the layout fix (kenya-poultry b991c23, T-064 instructions). Spec approved by komy
  2026-12-17: class sensitive; early stop = pause and ask after the first 8 step 2 replies if all 8 are refused
  for the same reason (same class AND sub-reason); same six farms; Claude Sonnet 5.5; key limit USD 15; script
  stop USD 13.
- Done offline, nothing spent: senior-dev-1/2 built the kit (`evidence/I002-TASK-035-retest2/`); reviewer-2 PASS;
  tester-1 pre-run PASS (AC1, AC2, old evidence unchanged, 0 key-form hits). AC3-AC7 not yet due.
- komy said "Key added" (2026-12-17) in the previous session, but the variable was not visible there (a running
  session keeps its start-up settings). The new session must check it.
- Known key-form hit: `.agent-pipeline/logs/T-065/reviewer-2.jsonl` holds 1 match of the made-up test literal
  (contains `MADEUP`, from `run-offline-checks.sh:38`, reviewer finding 11). Not a real key.

## Steps for the lead in the new session (in order)

1. Branch `claude/bold-mayer-4o3hf1`; pull it. Attach `solaeg-art/kenya-poultry` (read) and make sure a clone is at
   `/home/user/solaeg-art/kenya-poultry` with commit b991c23 present (`git fetch origin main`).
2. Check `SPIKE011_ANTHROPIC_KEY` is present **by name only** (`[ -n "${SPIKE011_ANTHROPIC_KEY+x}" ]`). Never print,
   log or write its value. Never set `ANTHROPIC_API_KEY`. If absent, tell komy plainly and stop.
3. **Restart the OpenCode server without the key variable** before any OpenCode worker runs (T-062 lesson: the
   reviewer/tester allow-lists include `cat *`). Stop the server the session hook started, start it again with
   `env -u SPIKE011_ANTHROPIC_KEY`, then confirm by name that `/proc/<server pid>/environ` has 0 lines
   starting `SPIKE011_ANTHROPIC_KEY=`.
4. Rebuild the spike copy as in `evidence/I002-TASK-035-retest2/spike-kit/README.md` ("Rebuild in a fresh
   session"). Check the copy's `apps/planner/{check,client,plans}.py` hashes equal
   `.agent-pipeline/logs/T-065/release-b991c23/SOURCE.txt`.
5. Ask komy for **"go"** (the per-run approval for the key and the spend). Nothing paid before it.
6. After "go", from `/home/user/spike-011b`: `venv/bin/python run_spike.py probe`, then
   `run --budget-seconds 420` repeated until "0 of 160 not yet done". Exit 4 = PAUSE (early stop): tell komy, and
   continue with `--continue-after-early-stop` only on komy's word. Exit 5 = WAIT-TIMEOUT (not the same-reason
   stop): rerun. Exit 3 = stopped (cap / 3 service refusals / error): report.
   Careful when watching output: do not match "403" inside other numbers (T-062 false stop).
7. `report`, then `scan /home/user/claude30/evidence/I002-TASK-035-retest2 /home/user/spike-011b/state`.
   Commit and push after each step.
8. Tester-2 (OpenCode `opencode-go/deepseek-v4.1-flash`; the T-065 tester session id is in the task record) on the
   run evidence (AC3-AC6), then komy's after-run steps (delete key, remove variable, check the hosted test copy by
   name, record times, read the report). If AC3 is NO, S13: take it to komy.
