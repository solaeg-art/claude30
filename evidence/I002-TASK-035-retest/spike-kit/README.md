# SPIKE-011 kit (T-062 re-test of TASK-035)

Saved copy of the run script, so a new cloud session can rebuild the closed spike copy.
No key is held here; the script reads it only from the environment variable
`SPIKE011_ANTHROPIC_KEY` (added and removed by komy) and never writes it.

Rebuild in a fresh session:

    mkdir -p /home/user/spike-011/copy
    git -C /home/user/solaeg-art/kenya-poultry archive 3fe19b6 | tar -x -C /home/user/spike-011/copy
    cp /home/user/claude30/evidence/I002-TASK-035-retest/spike-kit/*.py /home/user/spike-011/
    python3 -m venv /home/user/spike-011/venv
    /home/user/spike-011/venv/bin/pip install -r /home/user/claude30/evidence/I002-TASK-035-retest/spike-kit/requirements-spike.txt

Then, with the variable set: `probe`, `run --budget-seconds 420` (repeat until "0 of 160 not yet done"),
`report`, `scan /home/user/claude30/evidence/I002-TASK-035-retest /home/user/spike-011/state`.
Run state (`/home/user/spike-011/state`) is not saved here; a rebuilt copy starts the run afresh.
