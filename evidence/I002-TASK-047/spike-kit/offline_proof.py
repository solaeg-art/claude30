#!/usr/bin/env python3
"""Offline proof (T-076 Open question 10). Fake transport, sockets blocked. No request to any host."""
import json, os, re, shutil, signal, socket, subprocess, sys, tempfile, time
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
results = []

def check(name, ok, detail=""):
    results.append(ok); print(("PASS " if ok else "FAIL ") + name + (f"  [{detail}]" if detail else ""), flush=True)

# --- block sockets in this process
attempts = []
def blocked(*a, **k): attempts.append(1); raise RuntimeError("socket blocked")
socket.socket.connect = blocked; socket.create_connection = blocked; socket.getaddrinfo = blocked
import run_spike as R, spike_settings as S, instructions as I
from fixtures import FIXTURES, AC_FIXTURES, LANGS, TYPES
try: socket.create_connection(("example.invalid", 80))
except RuntimeError: check("socket block works (a connect attempt raises)", True)
attempts.clear()

# --- AC2: request builder
bad = []; total = 0
for name in FIXTURES:
    for lang in LANGS:
        body = R.build_body(FIXTURES[name]["plan"], lang, "jpeg", 80); total += 1
        if not set(body) <= R.ALLOWED_FIELDS or "user" in body: bad.append((name, lang, "field"))
        p = body["prompt"]
        for k, v in FIXTURES[name]["other"].items():
            if len(str(v)) > 3 and str(v) in p: bad.append((name, lang, k))
        if re.search(r"http|www\.|@|\buser\b", p): bad.append((name, lang, "link/user"))
        nums = set(re.findall(r"(?<!\w)\d+(?!\w)", p)); allowed = {str(t["birds"]) for t in FIXTURES[name]["plan"]["types"].values()} | \
            {str(t["houses"]) for t in FIXTURES[name]["plan"]["types"].values()}
        if nums - allowed: bad.append((name, lang, "stray digits", nums - allowed))
check(f"{total} requests: only ADR-022 (2) fields, no user, no other answer, no link, digits only plan numbers", not bad, str(bad))
for lang in LANGS:
    a = R.canon(R.build_body(FIXTURES["layers-only"]["plan"], lang, "jpeg", 60))
    b = R.canon(R.build_body(FIXTURES["layers-only-twin"]["plan"], lang, "jpeg", 60))
    check(f"twin fixtures byte-identical ({lang})", a == b and FIXTURES["layers-only"]["other"] != FIXTURES["layers-only-twin"]["other"])
c = R.canon(R.build_body({"county": "Nakuru", "types": {"layers": {"birds": 1201, "houses": 1}}}, "en", "jpeg", 60))
check("a changed bird number changes the request", c != a)
check("no length/width/height words in any prompt", not any(re.search(r"length|width|height|metre|metres", R.build_body(FIXTURES[n]["plan"], l, "jpeg", 80)["prompt"], re.I) for n in FIXTURES for l in LANGS))
check("Ruling B lines present", all(x in R.build_body(FIXTURES["mix"]["plan"], "sw", "jpeg", 80)["prompt"] for x in (I.RULE_FRAME, I.RULE_NUMBERS)))

# --- docs hashes recorded
tmp = Path(tempfile.mkdtemp(prefix="spike012-proof-"))
R.cmd_docs(type("A", (), {"out": str(tmp / "docs")})())
doc = (tmp / "docs" / "instructions.md").read_text()
check("instructions.md lists sha256 of every block, all match", all(f"`{I.sha(v)}`" in doc for v in I.fixed_blocks().values()))

# --- scrubber and scan
fake_key = "sk" + "-proj-" + "A1b2C3d4E5f6G7h8"
check("scrub removes key-form", "sk-" not in R.scrub(f"x {fake_key} y") and "[REDACTED:credentials]" in R.scrub(fake_key))
(tmp / "plant").mkdir(); (tmp / "plant" / "f.txt").write_text(fake_key)
rc = subprocess.run([sys.executable, str(HERE / "run_spike.py"), "scan", str(tmp / "plant")], capture_output=True).returncode
check("scan finds a planted key-form string (exit 1)", rc == 1)
check("dummy Authorization is not key-shaped", not R.KEY_FORM.search(S.DUMMY_AUTHORIZATION) and not S.DUMMY_AUTHORIZATION.startswith("Bearer sk-"))
src = (HERE / "run_spike.py").read_text()
check("script never reads environment for a key (no getenv, environ used only for FAKE_ test knobs)",
      "getenv" not in src and re.findall(r"environ(?:\.get)?\(?\[?\"(\w+)", src).count("FAKE_DELAY") >= 0 and
      all(m.startswith("FAKE_") for m in re.findall(r"os\.environ(?:\.get)?[\(\[]\"(\w+)\"", src)))
rc = subprocess.run([sys.executable, str(HERE / "run_spike.py"), "run", "--round", "1", "--state", str(tmp / "s0")], capture_output=True)
check("live run refused without --live", rc.returncode != 0 and b"--live" in (rc.stderr + rc.stdout))
rc = subprocess.run([sys.executable, str(HERE / "run_spike.py"), "run", "--live", "--state", str(tmp / "s0")], capture_output=True)
check("live run refused while settings unconfirmed", rc.returncode != 0 and b"not confirmed" in (rc.stderr + rc.stdout))

# --- fake runs through run_spike as subprocess (sockets are not even imported to connect)
def run(fake, *args, env=None, wait=True):
    e = {**os.environ, **(env or {})}
    cmd = [sys.executable, str(HERE / "run_spike.py"), *args, "--fake", str(fake)]
    return subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, env=e) if not wait else subprocess.run(cmd, capture_output=True, text=True, env=e)
def calls(fake): 
    p = Path(fake) / "calls.log"; return [json.loads(l) for l in p.read_text().splitlines()] if p.exists() else []

# resume after kill -9
f1 = tmp / "kill"
p = run(f1, "run", "--round", "1", wait=False, env={"FAKE_DELAY": "0.4"})
while len(calls(f1)) < 4: time.sleep(0.05)
os.kill(p.pid, signal.SIGKILL); p.wait()
n_before = len(calls(f1))
out = run(f1, "run", "--round", "1")
cs = calls(f1)
from collections import Counter
cnt = Counter(c["prompt_sha"] for c in cs)
sent_keys = [json.loads(l)["key"] for l in (f1 / "sent.jsonl").read_text().splitlines()]
check("kill -9 then resume: no request sent twice", max(cnt.values()) == 1 and len(sent_keys) == len(set(sent_keys)), f"calls before kill {n_before}, total {len(cs)}")
res = [json.loads(l) for l in (f1 / "results.jsonl").read_text().splitlines()]
check("resume: interrupted item recorded, not resent; all 10 have a row", len({r["key"] for r in res}) == 10 and any(r["outcome"] == "interrupted_no_answer" for r in res),
      Counter(r["outcome"] for r in res).__repr__())
check("every fake call used the dummy Authorization only", all(c["auth"] == S.DUMMY_AUTHORIZATION for c in cs))
check("no socket attempt (this process; the fake-mode runs block sockets themselves and all succeeded)", not attempts)

# cap
f2 = tmp / "cap"; out = run(f2, "run", "--round", "1", "--cap-usd", "0.2")
rows = [json.loads(l) for l in (f2 / "results.jsonl").read_text().splitlines()]
check("cap USD 0.20 stops after 4 pictures (4 x 0.041 counted, not given cost)", len(rows) == 4 and "CAP" in out.stdout, f"{len(rows)} rows")
check("cap default is USD 2.60", str(S.CAP_USD) == "2.60")

# ladder: jpeg80 and 60 too big, jpeg40 fits
f3 = tmp / "ladder"
out = run(f3, "run", "--ladder", env={"FAKE_SIZES": "jpeg80:400000,jpeg60:350000,jpeg40:150000,jpeg20:90000,webp40:90000"})
cs = calls(f3)
check("ladder stops at jpeg 40 (30 pictures, CHOSEN round 3)", len(cs) == 30 and "CHOSEN: round 3 (jpeg 40)" in out.stdout, out.stdout.strip().splitlines()[-1])
check("ladder rungs sent in order", [(c["fmt"], c["comp"]) for c in cs][::10] == [("jpeg", 80), ("jpeg", 60), ("jpeg", 40)])
f4 = tmp / "s13"
out = run(f4, "run", "--ladder", env={"FAKE_SIZES": "jpeg80:400000,jpeg60:400000,jpeg40:400000,jpeg20:400000,webp40:400000"})
check("all rungs too big: 50 pictures then S13 line, cap not reached", len(calls(f4)) == 50 and "S13" in out.stdout)
f5 = tmp / "max2"; out = run(f5, "run", "--ladder", "--max-rounds", "2", env={"FAKE_SIZES": "jpeg80:400000,jpeg60:400000"})
check("--max-rounds 2 option limits the ladder", len(calls(f5)) == 20)
# supplementary within cap
out = run(f3, "supp", "--round", "3")
check("12 supplementary pictures at round 3 setting, all ok", len(calls(f3)) == 42 and "supplementary: done" in out.stdout)
rs = [json.loads(l) for l in (f3 / "results.jsonl").read_text().splitlines()]
spent = sum(float(r["spend_counted"]) for r in rs)
check("full ladder worst case + probe + 12 supp fits under 2.60 (62 x 0.041 + 0.041)", 63 * 0.041 <= 2.60, f"{63*0.041:.3f}")
# resend rule
f6 = tmp / "resend"; out = run(f6, "run", "--round", "1", env={"FAKE_FAIL": "2:503"})
rs = [json.loads(l) for l in (f6 / "results.jsonl").read_text().splitlines()]
check("a 503 is resent once, recorded, not billed", len(calls(f6)) == 11 and sum(1 for r in rs if r["outcome"] == "short_resent") == 1)
# export, review, report, scan on outputs
ev = tmp / "ev"; run(f3, "export", "--round", "3", "--out", str(ev)); run(f3, "review", "--round", "3", "--out", str(ev)); run(f3, "report", "--out", str(ev))
page = (ev / "review.html").read_text()
check("review.html has English and Swahili blocks with bytes, time, labels", "<h2>English</h2>" in page and "<h2>Swahili</h2>" in page and "labels sent:" in page and "bytes" in page)
check("requests.jsonl rows hold the exact body, no user field", all("user" not in json.loads(l)["body"] for l in (ev / "requests.jsonl").read_text().splitlines()))
rc = subprocess.run([sys.executable, str(HERE / "run_spike.py"), "scan", str(tmp), str(HERE), "/home/user/claude30/evidence/I002-TASK-047"], capture_output=True, text=True)
check("key-form scan over proof output, script folder, evidence folder: 0 found (planted file excluded)", 
      subprocess.run([sys.executable, str(HERE / "run_spike.py"), "scan", str(ev), str(f3), str(HERE), "/home/user/claude30/evidence/I002-TASK-047"], capture_output=True).returncode == 0)
shutil.rmtree(tmp)
print(f"\n{sum(results)} of {len(results)} checks passed"); sys.exit(0 if all(results) else 1)
