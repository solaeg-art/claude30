"""T-068 counts for the number and ordinal rule, from the T-065 result rows (numbers only; no reply text
exists in them). Reads only evidence/I002-TASK-035-retest2/requests.jsonl. No network, no key.

Run:  python3 count-number-share.py
"""
import collections
import json
from pathlib import Path

ROWS = Path(__file__).resolve().parent.parent / "I002-TASK-035-retest2" / "requests.jsonl"
rows = [json.loads(line) for line in ROWS.read_text(encoding="utf-8").splitlines() if line.strip()]
print(f"rows read: {len(rows)} from evidence/I002-TASK-035-retest2/requests.jsonl")


def upper_median(values):
    """The same median the T-066 script used: sorted(values)[len // 2] (the upper middle when the count is even)."""
    ordered = sorted(values)
    return ordered[len(ordered) // 2] if ordered else None


def first_reason(row):
    """The check's own first reason (class, read over every section): 'ok' for shown, else the word after 'content:' or 'layout'."""
    klass = row["class"]
    return "ok" if row["outcome"] == "shown" else klass.split(":", 1)[-1]


# the T-066 per-rule counts (evidence/I002-CONTENT-DIAGNOSIS/count-by-rule-output.txt), for the cross-check
T066 = {1: {"number": 15, "ordinal": 11, "listed_word_or_phrase": 29},
        2: {"number": 60, "ordinal": 6, "listed_word_or_phrase": 29}}

for step in (1, 2):
    sel = [r for r in rows if r["step"] == step]
    shown = [r for r in sel if r["outcome"] == "shown"]
    refused = [r for r in sel if r["outcome"] == "refused_by_check"]
    print(f"\n=== STEP {step}: planned {len(sel)}, shown {len(shown)}, refused by the check {len(refused)}, other {len(sel) - len(shown) - len(refused)}")
    first = collections.Counter(first_reason(r) for r in refused)
    print("first reason (class, all sections), all languages:")
    for k, n in first.most_common():
        print(f"  {k:<24} {n}")
    t066_ok = all(first.get(k, 0) == v for k, v in T066[step].items())
    print(f"cross-check with the T-066 counts {T066[step]}: {'equal' if t066_ok else 'DIFFERENT'}")
    print("by language (planned / shown / first reason number / first reason ordinal / other first reasons):")
    for lang in ("en", "sw"):
        ls = [r for r in sel if r["lang"] == lang]
        lr = [r for r in ls if r["outcome"] == "refused_by_check"]
        fc = collections.Counter(first_reason(r) for r in lr)
        other = sum(n for k, n in fc.items() if k not in ("number", "ordinal"))
        print(f"  {lang}: planned {len(ls)}, shown {len(ls) - len(lr)}, number {fc['number']}, ordinal {fc['ordinal']}, other {other}")
    num_ord = first["number"] + first["ordinal"]
    print(f"upper bound if every number or ordinal first refusal vanished: {len(shown)} + {num_ord} = {len(shown) + num_ord} of {len(sel)}"
          " (the other rules would still count on those replies; an upper bound, not a forecast)")
    for lang in ("en", "sw"):
        ls = [r for r in sel if r["lang"] == lang]
        sh = sum(1 for r in ls if r["outcome"] == "shown")
        no = sum(1 for r in ls if first_reason(r) in ("number", "ordinal"))
        print(f"  by language: {lang}: {sh} + {no} = {sh + no} of {len(ls)}")
    print("median word-pieces out (upper median):")
    print(f"  all replies of the step: {upper_median([r['tokens_out'] for r in sel])}")
    for lang in ("en", "sw"):
        print(f"  language {lang}: {upper_median([r['tokens_out'] for r in sel if r['lang'] == lang])}")
    for k in ("number", "ordinal", "listed_word_or_phrase", "ok"):
        group = [r['tokens_out'] for r in sel if first_reason(r) == k]
        print(f"  first reason {k:<22} n={len(group):<3} median {upper_median(group)}")
    # the caution: sub_reason names the first failing section only
    hidden = sum(1 for r in refused if first_reason(r) in ("number", "ordinal")
                 and first_reason(r) not in r["sub_reason"].split(","))
    named = sum(1 for r in refused if "number" in r["sub_reason"].split(",") or "ordinal" in r["sub_reason"].split(","))
    print(f"counting caution: replies whose sub_reason names number or ordinal (first failing section only): {named};"
          f" replies whose first reason is number or ordinal but whose sub_reason does not name it: {hidden}")

print("\n=== both steps, first reason by step and language (refused only)")
for step in (1, 2):
    for lang in ("en", "sw"):
        sel = [r for r in rows if r["step"] == step and r["lang"] == lang and r["outcome"] == "refused_by_check"]
        c = collections.Counter(first_reason(r) for r in sel)
        print(f"  step {step} {lang}: refused {len(sel)} -> " + ", ".join(f"{k} {n}" for k, n in c.most_common()))
