"""T-069 offline check of the approved allow-list entries and the guard texts. MADE-UP sentences only (CON-004);
no real reply text exists or is used. No network (sockets are blocked), no key, no Claude request. Runs the
release's own `apps.planner.check` on a copy outside every repository; run it once on the old release copy
(2b70b12) and once on the changed branch copy. It never calls `ask` or `_real_answer`.

Run (outside every repository's tree, key variables removed):
  env -u SPIKE011_ANTHROPIC_KEY -u ANTHROPIC_API_KEY -u ANTHROPIC_AUTH_TOKEN \
    RELEASE=<copy> /home/user/spike-011b/venv/bin/python new-cases.py
Groups: FREED  made-up good case an approved entry should free
        GUARD  entry written next to a real count or dose: must stay refused
        STILL  must stay refused with or without the entries (bare count words, ordinals, struck row E5)
        OLD    the two old entries and close wording: must pass
        BREAK  (pass 2) an entry's words split by a line break (written \\n below): the entry must not match, so the
               count word is read and the text stays refused; this also changes "at once" and "mara moja" split by
               a line break (they passed before, they are refused now)
"""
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


def _blocked(*args, **kwargs):
    raise RuntimeError("network blocked: this script makes no request")


socket.socket = _blocked
socket.create_connection = _blocked
socket.getaddrinfo = _blocked

OUTPUTS = {"warmth_method": "lamp"}
FILL = {"en": "Keep the house clean and dry.", "sw": "Weka banda safi na kavu."}

CASES = [
    # (id, lang, group, text)
    ("E1", "en", "FREED", "Once the chicks arrive, check the water daily."),
    ("E2", "en", "FREED", "Once you have cleaned the drinkers, rinse them with fresh water."),
    ("E3", "en", "FREED", "Once they settle, lower the lamp."),
    ("E4", "en", "FREED", "Once your birds are settled, relax."),
    ("E6", "en", "FREED", "Introduce new feeders one by one."),
    ("E7", "en", "FREED", "For one thing, these figures are estimates."),
    ("E8", "en", "FREED", "Double-check the gate latch after each visit."),
    ("E9", "en", "FREED", "Double-checked feeders are safe."),
    ("E10", "en", "FREED", "Double-checking the latch takes a moment."),
    ("E11", "en", "FREED", "Think twice before you buy cheap feed."),
    ("E12", "sw", "FREED", "Nunua vifaranga moja kwa moja kutoka kwa muuzaji."),
    ("E13", "sw", "FREED", "Kila moja ya vyombo vya maji lisafishwe."),
    ("E14", "sw", "FREED", "Ndege wakiwa wengi, wanaweza kunyonyana moja moja."),
    ("G1a", "en", "GUARD", "Once the chicks arrive, feed them twice a day."),
    ("G1b", "en", "GUARD", "Once the chicks arrive, feed them once."),
    ("G2", "en", "GUARD", "Once you have cleaned the drinkers, rinse them once a day."),
    ("G3", "en", "GUARD", "Once they settle, check them once."),
    ("G4", "en", "GUARD", "Once your birds are settled, feed them once a day."),
    ("G6", "en", "GUARD", "Introduce the feeders one by one, two each day."),
    ("G7", "en", "GUARD", "For one thing, buy one feeder."),
    ("G8", "en", "GUARD", "Double-check the gate, then double the feed."),
    ("G9", "en", "GUARD", "The feeders were double-checked and double the feed was given."),
    ("G10", "en", "GUARD", "Double-checking twice a day is too much."),
    ("G11", "en", "GUARD", "Think twice, then clean twice a day."),
    ("G12", "sw", "GUARD", "Nunua vifaranga moja kwa moja kumi."),
    ("G13", "sw", "GUARD", "Kila moja ya vyombo viwe kumi."),
    ("G14", "sw", "GUARD", "Weka moja moja, kisha safisha mara mbili kwa siku."),
    ("G15", "en", "GUARD", "Report it at once, in 3 days."),
    ("G16", "en", "GUARD", "Once the chicks arrive, buy 3 feeders."),
    ("S01", "en", "STILL", "Birds can peck one another, so give them room."),
    ("S02", "en", "STILL", "Add one another feeder."),
    ("S03", "en", "STILL", "Birds can peck one another, and one feeder is not enough."),
    ("S04", "en", "STILL", "Once the chicks arrive, do the first check."),
    ("S05", "en", "STILL", "Once you settle the birds, the second step is water."),
    ("S06", "en", "STILL", "Think twice about the third party."),
    ("S07", "en", "STILL", "Double-check the 3rd feeder."),
    ("S08", "en", "STILL", "For one thing, first aid is useful."),
    ("S09", "sw", "STILL", "Kwanza, kila moja ya vyombo lisafishwe."),
    ("S10", "sw", "STILL", "Weka moja moja, siku ya pili."),
    ("S11", "en", "STILL", "Check the water once a day."),
    ("S12", "en", "STILL", "Clean the drinkers twice a day."),
    ("S13", "sw", "STILL", "Safisha vyombo mara moja kwa siku."),
    ("S14", "en", "STILL", "Clean once."),
    ("S15", "en", "STILL", "Check the water once."),
    ("S16", "en", "STILL", "Double check the gate."),
    ("S17", "en", "STILL", "Double the feed."),
    ("S18", "sw", "STILL", "Nunua vifaranga moja kwa moja mara mbili."),
    ("O01", "en", "OLD", "Clean the drinkers at once if they are dirty."),
    ("B01", "en", "BREAK", "Feed them once\\nthe chicks arrive."),
    ("B02", "en", "BREAK", "Rinse them once\\nyou have cleaned the drinkers."),
    ("B03", "en", "BREAK", "Check them once\\nthey settle."),
    ("B04", "en", "BREAK", "Feed them once\\nyour birds are settled."),
    ("B05", "en", "BREAK", "Think\\ntwice before you buy cheap feed."),
    ("B06", "en", "BREAK", "Buy one\\nby one feeder."),
    ("B07", "en", "BREAK", "Do it for\\none thing only."),
    ("B08", "en", "BREAK", "Report it at\\nonce."),
    ("B09", "sw", "BREAK", "Nunua vifaranga moja kwa\\nmoja."),
    ("B10", "sw", "BREAK", "Kila\\nmoja ya vyombo lisafishwe."),
    ("B11", "sw", "BREAK", "Weka moja\\nmoja."),
    ("B12", "sw", "BREAK", "Ripoti mara\\nmoja."),
    ("O02", "sw", "OLD", "Safisha vyombo vya maji mara moja vikiwa vichafu."),
]


def main():
    print(f"release check module: {check.__file__}")
    print("network: blocked in this script; sockets raise on use")
    for name in ("SPIKE011_ANTHROPIC_KEY", "ANTHROPIC_API_KEY", "ANTHROPIC_AUTH_TOKEN"):
        print(f"env {name}: {'SET (stop)' if os.environ.get(name) else 'not set'}")
    print(f"allow-list fingerprint: {check.ALLOW_LIST_FINGERPRINT}")
    for case_id, lang, group, text in CASES:
        shown_text = text
        text = text.replace("\\n", "\n")
        reply = f"[space]\n{text}\n[money]\n{FILL[lang]}"
        first = check.refusal_reason(reply, {}, OUTPUTS, lang)
        rules = check.violations(text, {}, OUTPUTS)
        verdict = "PASS" if first is None else f"REFUSED({first})"
        print(f"[{case_id}] {lang} group={group} result: {verdict} rules: {rules if rules else 'none'} text: {shown_text}")


main()
