# SPIKE-011 kit (T-065 re-test 2 of TASK-035, on kenya-poultry b991c23)

Saved copy of the run script, so a new cloud session can rebuild the closed spike copy.
No key is held here; the script reads it only from the environment variable
`SPIKE011_ANTHROPIC_KEY` (added and removed by komy) and never writes it.
Copy of the T-062 kit (`evidence/I002-TASK-035-retest/spike-kit/`, left unchanged) with five changes:
new output folder, b991c23 report text, new run directory, per-reason (sub-reason) counts, watch-point
observations; plus komy's early stop (pause after the first 8 step 2 replies if all 8 are refused for one reason).

Rebuild in a fresh session (new directory; the old /home/user/spike-011 is not used):

    mkdir -p /home/user/spike-011b/copy
    git -C /home/user/solaeg-art/kenya-poultry archive b991c23 | tar -x -C /home/user/spike-011b/copy
    cp /home/user/claude30/evidence/I002-TASK-035-retest2/spike-kit/*.py /home/user/spike-011b/
    python3 -m venv /home/user/spike-011b/venv
    /home/user/spike-011b/venv/bin/pip install -r /home/user/claude30/evidence/I002-TASK-035-retest2/spike-kit/requirements-spike.txt

Then, with the variable set, from `/home/user/spike-011b`: `venv/bin/python run_spike.py probe`,
`run --budget-seconds 420` (repeat until "0 of 160 not yet done"), `report`,
`scan /home/user/claude30/evidence/I002-TASK-035-retest2 /home/user/spike-011b/state`.

Early stop: if the first 8 step 2 replies are all refused by the check for one reason, `run` prints
"PAUSE (early stop)" and exits with code 4; nothing more is sent and the state stays resumable. The lead tells
komy; only if komy says to keep running, rerun with `--continue-after-early-stop`.

The pause only fires when the 8 refusals share the same class AND the same sub-reason; 8 refused for different
sub-reasons do not pause. Exit codes of `run`: 0 finished or batch done, 3 stopped (cap, 3 service refusals, error),
4 PAUSE (early stop, same reason), 5 WAIT-TIMEOUT (a step 2 request after the 8th waited 150 s, `--gate-wait`, and the first 8
were still not all recorded; the early-stop check could not be made; nothing more is sent). Exit 2 = refused to start.

The default run state is the absolute path `/home/user/spike-011b/state`; the script refuses any `--state` inside a
repository (a folder with `.git` above it).

Run state (`/home/user/spike-011b/state`) is not saved here; a rebuilt copy starts the run afresh.
The script refuses to write into `/home/user/spike-011/` or the T-060 / T-062 evidence folders.
