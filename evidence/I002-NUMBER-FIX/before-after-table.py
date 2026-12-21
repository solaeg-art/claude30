"""T-069: build the before/after table of the 104 T-068 cases from the two recorded outputs of the unchanged
T-068 script (offline-check-output-before.txt on the old release 2b70b12, offline-check-output-after.txt on the
changed branch copy), and check it against the acceptance criterion AC5. Reads text files only; no network.
Run: python3 before-after-table.py > before-after-table.txt"""
import re

FREED = {"HE01", "HE02", "HE04", "HE05", "HE06", "HE07", "HS01", "HS02", "HS03", "HS04", "HS07", "HS09", "HS10",
         "HS11", "W1", "W2"}                      # covered by an approved entry (E3 'one another' struck: HE03 not here)
STAY_HARM = {"HE03", "HE08", "HE09", "HE15", "HE16", "HS05", "HS06", "HS08"}


def read(path):
    out = {}
    cur = None
    for line in open(path, encoding="utf-8"):
        m = re.match(r"\[(\w+)\] step (\d) (\w+) group=(\w+)", line)
        if m:
            cur = m.group(1)
            out[cur] = {"group": m.group(4), "text": "", "result": ""}
        elif cur and line.startswith("   text: "):
            out[cur]["text"] = line[9:].strip()
        elif cur and line.startswith("   result: "):
            out[cur]["result"] = re.match(r"   result: (\S+)", line).group(1)
    return out


before = read("offline-check-output-before.txt")
after = read("offline-check-output-after.txt")
assert len(before) == len(after) == 104 and before.keys() == after.keys()
changed = sorted(k for k in before if before[k]["result"] != after[k]["result"])
print("Before (old release 2b70b12) and after (changed branch) for the 104 T-068 cases. Made-up text only.")
print("id | group | before | after | text")
for k in before:
    flag = "  <-- changed" if k in changed else ""
    print(f"{k} | {before[k]['group']} | {before[k]['result']} | {after[k]['result']} | {before[k]['text']}{flag}")
print()
print(f"Cases that changed outcome: {len(changed)}: {changed}")
problems = []
if set(changed) != FREED:
    problems.append(f"changed set differs from the approved-entry set: {sorted(set(changed) ^ FREED)}")
for k in FREED:
    if not (before[k]["result"].startswith("REFUSED") and after[k]["result"] == "PASS"):
        problems.append(f"{k} not REFUSED -> PASS")
for k in STAY_HARM:
    if after[k]["result"] != before[k]["result"] or not after[k]["result"].startswith("REFUSED"):
        problems.append(f"{k} should stay refused")
for g in ("HARMO", "RANK"):
    for k in (c for c in before if before[c]["group"] == g):
        if after[k]["result"] != before[k]["result"]:
            problems.append(f"{k} ({g}) changed")
        if g == "HARMO" and after[k]["result"] != "REFUSED(ordinal)":
            problems.append(f"{k} HARMO first reason is not ordinal")
for g in ("CLOSE", "PASS", "GAP"):
    for k in (c for c in before if before[c]["group"] == g):
        if after[k] != before[k]:
            problems.append(f"{k} ({g}) changed")
print("Group counts: " + ", ".join(
    f"{g}={sum(1 for c in before if before[c]['group'] == g)}" for g in ("PASS", "HARM", "HARMO", "RANK", "GAP", "CLOSE")))
harm = [c for c in before if before[c]["group"] == "HARM" and not c.startswith("W")]
print(f"HARM set (without W1, W2): {len(harm)} cases; refused before: {sum(before[c]['result'].startswith('REFUSED') for c in harm)}; "
      f"refused after: {sum(after[c]['result'].startswith('REFUSED') for c in harm)}; "
      f"still refused after: {sorted(c for c in harm if after[c]['result'].startswith('REFUSED'))}")
print("AC5 check: " + ("all conditions hold" if not problems else "PROBLEMS " + str(problems)))
