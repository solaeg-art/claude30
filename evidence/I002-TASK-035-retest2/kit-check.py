"""T-065 offline checks of the kit changes (AC1 b, c). No key, no network (sockets blocked by the kit's own
offline setup), fake library call only. Run from /home/user/spike-011b:
  env -u SPIKE011_ANTHROPIC_KEY -u ANTHROPIC_API_KEY -u ANTHROPIC_AUTH_TOKEN venv/bin/python kit-check.py
Writes only under a scratch folder (/home/user/spike-011b/kc)."""
import json
import shutil
import sys
from argparse import Namespace
from pathlib import Path

sys.path.insert(0, "/home/user/spike-011b")
import run_spike as rs  # noqa: E402

SCRATCH = Path("/home/user/spike-011b/kc")
shutil.rmtree(SCRATCH, ignore_errors=True)
SCRATCH.mkdir(parents=True)
failures = []


def check(label, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + label + (f"  [{detail}]" if detail else ""))
    if not ok:
        failures.append(label)


# the script of fake variants, consumed one per call in call order (sent one at a time)
cases = [
    # (fixture, step, variant, expect)
    ("layers-only", 2, "ok", dict(outcome="shown", sub="none", cls="ok", budget=["money_meaning"])),
    ("mix", 2, "ok", dict(outcome="shown", sub="none", cls="ok", budget=["money_meaning"])),
    ("layers-only", 2, "budget_comparison", dict(outcome="shown", sub="none", cls="ok", budget=["comparison"])),
    ("layers-only", 2, "text_before", dict(outcome="refused_by_check", sub="text before the first marker", cls="layout:layout", before=1)),
    ("layers-only", 2, "extra_roadmap", dict(outcome="refused_by_check", sub="section name", cls="layout:layout",
                                              road_extra=["roadmap_broilers"])),
    ("layers-only", 2, "missing_roadmap", dict(outcome="refused_by_check", sub="sections", cls="layout:layout",
                                                road_missing=["roadmap_layers"])),
    ("layers-only", 2, "unknown_slot", dict(outcome="refused_by_check", sub="slot name", cls="layout:unlisted_slot",
                                             outside=["asked_total", "birds_total"])),
    ("layers-only", 2, "format_slot", dict(outcome="refused_by_check", sub="slot name", cls="layout:unlisted_slot",
                                            outside=["birds:format"])),
    ("layers-only", 2, "number_outside", dict(outcome="refused_by_check", sub="number", cls="content:number")),
    ("layers-only", 1, "ok", dict(outcome="shown", sub="none", cls="ok")),
    ("far-too-small", 1, "ok", dict(outcome="shown", sub="none", cls="ok")),
]
meter = rs.setup(True, {"mode": "script", "script": [c[2] for c in cases], "delay": 0})
rows = []
print("== AC1 (c): recorded max_tokens, a literal reply, and broken replies, fake library call, sockets blocked")
for n, (fixture, step, variant, exp) in enumerate(cases, 1):
    item = {"id": f"s{step}-{n:03d}", "step": step, "fixture": fixture, "lang": "en"}  # plan-shaped ids, so the report reads them
    prep = rs.prepare(item)
    row = rs.send_one(meter, item, prep)
    row["tag"] = f"kitcheck:{variant}"
    rows.append(row)
    obs = row["observed"]
    ok = (row["outcome"] == exp["outcome"] and row["sub_reason"] == exp["sub"] and row["class"] == exp["cls"]
          and row["max_tokens"] == (5000 if step == 2 else 2500) and row["request_ok"] is True)
    if "budget" in exp:
        ok = ok and obs["budget_sections"] == exp["budget"] and obs["budget_uses"] >= 1
    if "before" in exp:
        ok = ok and obs["text_lines_before_first_marker"] == exp["before"]
    if "road_extra" in exp:
        ok = ok and obs["roadmap_extra"] == exp["road_extra"] and not obs["section_set_equals_layout"]
    if "road_missing" in exp:
        ok = ok and obs["roadmap_missing"] == exp["road_missing"] and not obs["section_set_equals_layout"]
    if "outside" in exp:
        ok = ok and obs["slots_outside_five"] == exp["outside"]
    if exp["outcome"] == "shown":
        ok = ok and obs["section_set_equals_layout"] and obs["section_order_equals_layout"] and not obs["slots_outside_five"]
    check(f"{item['id']} step {step} {fixture} {variant}", ok,
          f"outcome={row['outcome']} class={row['class']} sub={row['sub_reason']} max_tokens={row['max_tokens']} "
          f"slots={obs['slots']} budget_in={obs['budget_sections']} markers={obs['markers']}")
check("reply text is not kept in any row", all("reply" not in r and "text" not in r for r in rows))
check("rows hold numbers/names only (no 'Here is your plan' or 'Look after the birds')",
      "Here is your plan" not in json.dumps(rows) and "Look after" not in json.dumps(rows))

print("\n== AC1 (b): report text from these fake rows")
out = SCRATCH / "out"
out.mkdir()
state = SCRATCH / "state"
state.mkdir()
(out / "requests.jsonl").write_text("".join(json.dumps(r, sort_keys=True) + "\n" for r in rows))
rs.cmd_report(Namespace(out=str(out), state=str(state)))
text = (out / "report.md").read_text()
check("report names b991c23", "b991c23" in text)
for bad in ("3fe19b6", "e08a873", "1024"):
    check(f"report has no {bad}", bad not in text)
check("caps read from the release: step 1 2500, step 2 5000", "step 1 2500, step 2 5000" in text)
check("report prints counts per outcome, class and sub-reason",
      "Count per outcome, class and sub-reason" in text and "layout:unlisted_slot / slot name: 2" in text
      and "layout:layout / text before the first marker: 1" in text)
check("report prints the watch points and the slot-name wall", all(k in text for k in (
    "Watch point 1", "Watch point 2", "Watch point 3", "Slot-name wall")))
sk = SCRATCH / "empty"
sk.mkdir()
rs.cmd_report(Namespace(out=str(sk), state=str(state)))
skel = (sk / "report.md").read_text()
check("skeleton report (no rows) names b991c23 and no old commit", "b991c23" in skel and "3fe19b6" not in skel and "no run yet" in skel)
(SCRATCH / "report-from-fake-rows.md").write_text(text)
print("\nreport lines for the watch points (fake rows):")
for line in text.splitlines():
    if line.startswith(("**Watch", "**Slot", "- Layout:", "- Slot names", "- Distinct", "### Step")):
        print("  " + line)
print("\nRESULT:", "ALL PASS" if not failures else f"FAILED {failures}")
sys.exit(1 if failures else 0)
