"""T-066 per-rule counts from the T-065 result rows (numbers only; no reply text exists).
Reads only evidence/I002-TASK-035-retest2/requests.jsonl. No network, no key.

Run:  python3 count-by-rule.py
"""
import collections
import json
from pathlib import Path

ROWS = Path(__file__).resolve().parent.parent / "I002-TASK-035-retest2" / "requests.jsonl"
rows = [json.loads(line) for line in ROWS.read_text(encoding="utf-8").splitlines() if line.strip()]
print(f"rows read: {len(rows)} from evidence/I002-TASK-035-retest2/requests.jsonl")

for step in (1, 2):
    sel = [r for r in rows if r["step"] == step]
    shown = [r for r in sel if r["outcome"] == "shown"]
    refused = [r for r in sel if r["outcome"] == "refused_by_check"]
    other = [r for r in sel if r["outcome"] not in ("shown", "refused_by_check")]
    print(f"\n=== STEP {step}: planned {len(sel)}, shown {len(shown)}, refused by the check {len(refused)}, other {len(other)}")
    layout = [r for r in refused if r["class"].startswith("layout")]
    print(f"refused for layout: {len(layout)}")
    klass = collections.Counter(r["class"].split(":", 1)[1] for r in refused if r["class"].startswith("content:"))
    print("class (the check's own first reason, refusal_reason, all sections):")
    for k, n in klass.most_common():
        print(f"  {k:<24} {n}")
    names = collections.Counter()
    alone = collections.Counter()
    for r in refused:
        parts = [p for p in r["sub_reason"].split(",") if p]
        for p in parts:
            names[p] += 1
        if len(parts) == 1:
            alone[parts[0]] += 1
    print("sub_reason names (a reply counted once per name; first failing section only) / of which the only name:")
    for k, n in names.most_common():
        print(f"  {k:<24} {n:>3}   alone {alone[k]}")
    cross = collections.Counter((r["class"].split(":", 1)[1], r["sub_reason"]) for r in refused)
    print("class versus sub_reason, exact pairs:")
    for (c, s), n in sorted(cross.items(), key=lambda kv: (-kv[1], kv[0])):
        print(f"  class {c:<22} sub_reason {s:<40} {n}")
    hidden = sum(n for (c, s), n in cross.items() if c in ("number", "ordinal") and c not in s.split(","))
    print(f"replies whose class is number or ordinal but whose sub_reason does not name it (it sat in a later section): {hidden}")
    by_lang = collections.Counter((r["lang"], r["outcome"]) for r in sel)
    print("by language:", dict(sorted(by_lang.items())))
    print(f"median word-pieces out: {sorted(r['tokens_out'] for r in sel)[len(sel)//2]}")
