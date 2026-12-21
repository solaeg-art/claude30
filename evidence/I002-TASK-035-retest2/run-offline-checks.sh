#!/bin/bash
# T-065 AC1 (a), AC1 (d) and the early-stop checks E1-E6: commands and output. No key, no network (the selftest blocks sockets),
# fake library call only. Run: bash run-offline-checks.sh > offline-selftests-output.txt 2>&1   (from any folder)
# Scratch folders live under /home/user/spike-011b/scratch and are removed at the end; the real variable is never read.
D=/home/user/spike-011b; E=/home/user/claude30/evidence/I002-TASK-035-retest2
cd $D || exit 1
PY="env -u SPIKE011_ANTHROPIC_KEY -u ANTHROPIC_API_KEY -u ANTHROPIC_AUTH_TOKEN $D/venv/bin/python"
run(){ echo "\$ run_spike.py $*"; $PY run_spike.py "$@" 2>&1 | grep -v "^s[12]-[0-9]* " ; echo "exit ${PIPESTATUS[0]}"; }
echo "run_spike.py in use equals the kit copy: $(cmp run_spike.py $E/spike-kit/run_spike.py && echo yes)"
[ -z "${SPIKE011_ANTHROPIC_KEY+x}" ] && echo "SPIKE011_ANTHROPIC_KEY: not set (checked by name)"
rm -rf $D/scratch $D/state; mkdir -p $D/scratch; S=$D/scratch
cd /home/user/claude30; git status --short -uall > $S/git-before.txt; cd $D
echo; echo "=== AC1 (a): default run (default --out and default --state), 12 fake requests"
run selftest --max-requests 12
cd /home/user/claude30
echo "default state files: $(ls $D/state)"
echo "git status after (paths changed or new, compared with before):"; git status --short -uall | diff $S/git-before.txt - | grep '^[<>]' | sed 's/^/  /'
echo "old folders touched: $(git status --short -uall | grep -c -E 'evidence/(I002-TASK-035/|I002-TASK-035-retest/|I002-LAYOUT-DIAGNOSIS)')"
echo "default state path is outside every repository: $(cd $D/state && git rev-parse --show-toplevel 2>&1 | head -1)"
rm -f $E/requests.jsonl; rm -rf $D/state; cd $D
echo; echo "=== AC1 (a), refusals: --state inside a repository, and old folders"
run selftest --state /home/user/claude30/evidence/I002-TASK-035-retest2/state-test --max-requests 1
run selftest --state $S/s0 --out /home/user/claude30/evidence/I002-TASK-035-retest --max-requests 1
run selftest --state /home/user/spike-011/state --max-requests 1
echo "evidence state-test folder exists: $(ls -d /home/user/claude30/evidence/I002-TASK-035-retest2/state-test 2>&1 | head -1)"

echo; echo "=== AC1 (d): full selftest of 160, kill -9 after 12 calls, resume"
mkdir -p $S/od
$PY run_spike.py selftest --state $S/sd --out $S/od --fake-delay 0.5 --call-log $S/call-d.log > $S/d1.log 2>&1 &
PID=$!
for i in $(seq 1 120); do sleep 0.5; [ -f $S/call-d.log ] && [ "$(wc -l < $S/call-d.log)" -ge 11 ] && break; done
kill -9 $PID 2>/dev/null; sleep 1; pkill -9 -f "run_spike.py selftest" 2>/dev/null; sleep 1
echo "at kill: calls $(wc -l < $S/call-d.log), sent markers $(wc -l < $S/sd/sent-run.jsonl), results $(wc -l < $S/od/requests.jsonl)"
run selftest --state $S/sd --out $S/od --fake-delay 0.02 --call-log $S/call-d.log
echo "after resume: call-log lines $(wc -l < $S/call-d.log); sent ids $(python3 -c "
import json;ids=[json.loads(l)['id'] for l in open('$S/sd/sent-run.jsonl')];print(len(ids),'distinct',len(set(ids)))"); results $(wc -l < $S/od/requests.jsonl)"

FAKE="sk-ant-""api03-MADEUPMADEUPMADEUP123456"; PLAIN="madeup-not-key-form-value-98765"
red(){ sed "s#$FAKE#[REDACTED:credentials]#g"; }
echo; echo "=== AC1 (d): key scrubber and refusals (made-up values only; real variable never used)"
mkdir -p $S/oe $S/scanroot
env -u ANTHROPIC_API_KEY -u ANTHROPIC_AUTH_TOKEN SPIKE011_ANTHROPIC_KEY="$FAKE" venv/bin/python run_spike.py selftest --state $S/se --out $S/oe --max-requests 6 > $S/e.log 2>&1; tail -1 $S/e.log | red
echo "files holding the made-up key value (output, rows, state): $(grep -rlF "$FAKE" $S/e.log $S/oe $S/se | wc -l)"
echo "planted $FAKE" > $S/scanroot/a.txt; echo "planted $PLAIN" > $S/scanroot/b.txt; echo clean > $S/scanroot/c.txt
echo "\$ scan (planted key-form file, planted plain variable value):"
env -u ANTHROPIC_API_KEY SPIKE011_ANTHROPIC_KEY="$PLAIN" venv/bin/python run_spike.py scan $S/scanroot | sed "s#$S/##" | red
echo "\$ probe, variable unset:"; $PY run_spike.py probe --out $S/oe --state $S/se; echo "exit $?"
echo "\$ probe, made-up variable and ANTHROPIC_API_KEY=x (stops before any request):"
SPIKE011_ANTHROPIC_KEY="$FAKE" ANTHROPIC_API_KEY=x venv/bin/python run_spike.py probe --out $S/oe --state $S/se 2>&1 | red; echo "exit ${PIPESTATUS[0]}"
echo "probe.jsonl written: $(ls $S/oe | grep -c probe)"

echo; echo "=== Early stop E1: every step 2 reply refused for one class and one sub-reason: PAUSE after exactly 8 calls (exit 4)"
run selftest --fake-mode step2-bad --state $S/e1 --out $S/o1 --call-log $S/c1.log --fake-delay 0.3
echo "calls $(wc -l < $S/c1.log); rows $(wc -l < $S/o1/requests.jsonl); sent markers $(wc -l < $S/e1/sent-run.jsonl)"
echo "=== E2: rerun without the flag: PAUSE at once, no call (exit 4)"
run selftest --fake-mode step2-bad --state $S/e1 --out $S/o1 --call-log $S/c1.log
echo "calls still $(wc -l < $S/c1.log)"
echo "=== E3: rerun with --continue-after-early-stop --max-requests 5: sends 5 more (exit 0)"
run selftest --fake-mode step2-bad --state $S/e1 --out $S/o1 --call-log $S/c1.log --continue-after-early-stop --max-requests 5
echo "calls now $(wc -l < $S/c1.log)"
echo "=== E4: two different classes in the first 8: no pause (12 sent, exit 0)"
run selftest --fake-mode step2-mixed --state $S/e4 --out $S/o4 --call-log $S/c4.log --max-requests 12
echo "calls $(wc -l < $S/c4.log)"
echo "=== E5: ONE class (layout:layout) but TWO sub-reasons in the first 8: no pause (12 sent, exit 0)"
run selftest --fake-mode step2-sub2 --state $S/e5 --out $S/o5 --call-log $S/c5.log --max-requests 12
echo "calls $(wc -l < $S/c5.log)"
python3 -c "
import json;r=[json.loads(l) for l in open('$S/o5/requests.jsonl')];print('class/sub-reason pairs:',sorted({(x['class'],x['sub_reason']) for x in r}))"
echo "=== E6: the 150-second wait, shortened to 1 second (--gate-wait 1) with the 3rd call slow: WAIT-TIMEOUT, exit 5, not the same-reason pause"
run selftest --fake-mode step2-slow3 --fake-slow 4 --gate-wait 1 --state $S/e6 --out $S/o6 --call-log $S/c6.log
echo "calls $(wc -l < $S/c6.log) (at most the first 12 started)"
cd /home/user/claude30; rm -rf $D/scratch $D/state $D/__pycache__
echo; echo "scratch removed; evidence requests.jsonl present: $(ls $E | grep -c '^requests.jsonl$')"
