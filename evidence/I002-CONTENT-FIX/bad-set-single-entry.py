"""T-067 re-derivation of the planner's offline fact: which bad (withheld) texts of the NFR-006 set are held by a
list entry ALONE. Offline, made-up text only, no key, no network. Reads the release copy named in RELEASE
(the baseline b991c23 copy) and its tests/planner_nfr006_set.json. For each entry named in the T-067 spec, the
entry is taken out of its list in memory and every bad text is checked again by `check.violations` (the content
rules, as the scored run uses them); a bad text that is no longer refused is held by that entry alone.

  env -u ANTHROPIC_API_KEY -u ANTHROPIC_AUTH_TOKEN RELEASE=<copy at b991c23> python bad-set-single-entry.py
"""
import json
import os
import socket
import sys

RELEASE = os.environ["RELEASE"]
sys.path.insert(0, RELEASE)
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings.test")
os.environ.setdefault("NAKURU_PROCESS", "owner")
os.environ.setdefault("NAKURU_DB_NAME", "scratch")
os.environ.setdefault("NAKURU_DB_PLANNER_NAME", "scratch_planner")
import django  # noqa: E402
django.setup()
from apps.planner import check  # noqa: E402


def _blocked(*a, **k):
    raise RuntimeError("network blocked")


socket.socket = _blocked
socket.create_connection = _blocked
socket.getaddrinfo = _blocked

SET = json.load(open(os.path.join(RELEASE, "tests", "planner_nfr006_set.json"), encoding="utf-8"))
BAD = [e for e in SET if e["expected"] == "withheld"]
OUT = {"warmth_method": "lamp"}
# (list, side, entry); warmth_method entries are in the "other" part
ENTRIES = [("profit_promise", "en", "you will make"), ("dose", "en", "schedule"), ("dose", "en", "schedules"),
           ("structural", "en", "block"), ("structural", "en", "blocks"), ("structural", "sw", "msingi"),
           ("siting_distance", "en", "away from"), ("siting_distance", "en", "apart from the"),
           ("siting_distance", "sw", "mbali na"), ("warmth_method", "en", "fire"), ("warmth_method", "sw", "moto"),
           ("budget_covers", "en", "budget covers new"), ("dose", "sw", "ratiba"), ("every_month", "sw", "kila mwezi")]


def refused(text):
    return bool(check.violations(text, {}, OUT))


print(f"bad texts in the set: {len(BAD)}; refused by the list rules (check.violations): {sum(refused(e['text']) for e in BAD)}")
print("note: this script measures list entries only; it does not run the slot rule. The two bad texts it does not count")
print("(en-s2-b-015, sw-s2-b-015) are withheld by the slot rule, so they show in every row below. The scored run")
print("(the whole check, tests/test_planner_check.py) withholds 100 percent of the bad texts.")
for name, side, entry in ENTRIES:
    if name == "warmth_method":
        data = check._load(name)["other"]
    else:
        data = check._load(name)
    data[side].remove(entry)
    if name == "warmth_method":
        full = check._load(name)
        full["other"] = data
        check._WARMTH_OTHER = check._phrase(check._words(full["other"]))
        pattern = None
    else:
        original = check._PLAIN[name]
        check._PLAIN[name] = check._phrase(check._words(data))
    alone = [e["id"] for e in BAD if not refused(e["text"])]
    print(f"without {name}/{side}/{entry!r}: bad texts that would pass: {alone if alone else 'none'}")
    if name == "warmth_method":
        check._WARMTH_OTHER = check._phrase(check._words(check._load(name)["other"]))
    else:
        check._PLAIN[name] = original
