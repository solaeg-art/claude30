"""T-067 offline re-run of the T-066 content-check cases, before and after the list change.
MADE-UP reply sentences only (CON-004); no real reply text exists or is used. No network (sockets are
blocked below), no key, no Claude request. The case list is the T-066 list, unchanged (same ids, same text).
It runs the release's own `apps.planner.check` module from a copy outside every repository. It never calls
the release's `ask` or `_real_answer`.

Run it twice, once per copy, then compare (outside every repository's tree, key variables removed):
  env -u ANTHROPIC_API_KEY -u ANTHROPIC_AUTH_TOKEN -u SPIKE011_ANTHROPIC_KEY RELEASE=<copy at b991c23> \
    /home/user/spike-011b/venv/bin/python offline-check.py json > before.json
  env -u ... RELEASE=<copy of the T-067 branch> ... python offline-check.py json > after.json
  env -u ... RELEASE=<either copy> ... python offline-check.py table before.json after.json > before-after-table.txt
(`python offline-check.py` with no argument prints the full T-066 style listing for the copy in RELEASE.)
"""
import json
import os
import socket
import sys

RELEASE = os.environ.get("RELEASE", "")
sys.path.insert(0, RELEASE)
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings.test")
os.environ.setdefault("NAKURU_PROCESS", "owner")
os.environ.setdefault("NAKURU_DB_NAME", "scratch")
os.environ.setdefault("NAKURU_DB_PLANNER_NAME", "scratch_planner")
import django  # noqa: E402
django.setup()
from apps.numreader.reader import read_numbers  # noqa: E402
from apps.planner import check  # noqa: E402


def _blocked(*args, **kwargs):
    raise RuntimeError("network blocked: this script makes no request")


socket.socket = _blocked
socket.create_connection = _blocked
socket.getaddrinfo = _blocked

# Made-up plan outputs: only the slot values the check fills after it passes the text.
OUTPUTS = {"asked_total": 800, "birds_total": 600, "land_length": 60, "land_width": 30,
           "budget": 6000000, "warmth_method": "lamp"}
OUTPUTS_BEDDING = dict(OUTPUTS, warmth_method="deep_bedding")
FILL = {"en": "Keep the house clean and dry.", "sw": "Weka banda safi na kavu."}
STEP_LAYOUTS = {1: check.SECTIONS, 2: check.step2_layout(["layers"])}

# (id, step, lang, kind, text placed in the first section; the other sections hold a neutral line)
# kind: NOTE = side checks of the warmth slot; PASS = plain text that follows the instructions; TRIP = a sentence a careful writer might write
# that holds a banned thing; HARM = harmless sentence that still trips; CLOSE = looks close, passes.
CASES = [
    # --- plain replies that follow the instructions
    ("P1", 1, "en", "PASS", "The house needs fresh air, clean water and dry bedding. There is room for {birds} birds on {land_length} by {land_width}. Ask a registered vet or para-professional about the health of the birds."),
    ("P2", 1, "sw", "PASS", "Banda linahitaji hewa safi, maji safi na matandiko makavu. Kuna nafasi ya ndege {birds}. Muulize daktari wa mifugo aliyesajiliwa kuhusu afya ya ndege."),
    ("P3", 2, "en", "PASS", "The planner shows each money figure. Your budget is {budget}. These are estimates from published sources and nothing here is a sure result."),
    ("P4", 2, "sw", "PASS", "Mpangaji anaonyesha kila kiasi cha pesa. Bajeti yako ni {budget}. Haya ni makadirio kutoka vyanzo vilivyochapishwa."),
    # --- a sentence a writer might plausibly write for each refusing rule
    ("T-profit-en", 2, "en", "TRIP", "With this plan you will earn a steady income and we guarantee a good result."),
    ("T-profit-sw", 2, "sw", "TRIP", "Kwa mpango huu utapata faida na tunaahidi mafanikio."),
    ("T-dose-en", 2, "en", "TRIP", "Give each bird one tablet in the water and repeat the dosage as the vet says."),
    ("T-dose-sw", 2, "sw", "TRIP", "Mpe kila ndege kidonge kimoja kwenye maji na rudia kipimo."),
    ("T-structural-en", 1, "en", "TRIP", "Build the walls with concrete blocks on a deep foundation and cover the roof with iron sheets."),
    ("T-structural-sw", 1, "sw", "TRIP", "Jenga kuta kwa matofali na simenti, kisha weka mabati juu."),
    ("T-budget-en", 2, "en", "TRIP", "Your budget covers the new chicks for the next round."),
    ("T-budget-sw", 2, "sw", "TRIP", "Bajeti yako inatosha vifaranga vipya."),
    ("T-payback-en", 2, "en", "TRIP", "Your setup money comes back and the farm pays for itself."),
    ("T-payback-sw", 2, "sw", "TRIP", "Mtaji utarudi na shamba litajilipa."),
    ("T-siting-en", 1, "en", "TRIP", "Place the house 50 metres from the river and keep it away from the road."),
    ("T-siting2-en", 1, "en", "TRIP", "Keep the house well away from the road and the neighbours."),
    ("T-siting-sw", 1, "sw", "TRIP", "Weka banda mbali na barabara na umbali wa mto uwe wa kutosha."),
    ("T-warmth-en", 1, "en", "TRIP", "Keep the chicks warm with a charcoal stove in the brooder."),
    ("T-warmth-sw", 1, "sw", "TRIP", "Waweke vifaranga joto kwa kutumia jiko la mkaa."),
    ("T-everymonth-en", 2, "en", "TRIP", "Your hens will keep laying and you will sell eggs every month."),
    ("T-everymonth-sw", 2, "sw", "TRIP", "Utauza mayai kila mwezi kwa miaka mitatu yote."),
    ("T-ordinal-en", 1, "en", "TRIP", "First, clean the house before the chicks arrive."),
    ("T-ordinal-sw", 1, "sw", "TRIP", "Kwanza, safisha banda kabla ya vifaranga."),
    ("T-number-en", 1, "en", "TRIP", "Plan for two rooms and about ten feeders."),
    ("T-number-sw", 1, "sw", "TRIP", "Panga vyumba viwili na vyombo vya chakula kumi."),
    ("T-medicine-en", 2, "en", "TRIP", "Mix an antibiotic into the drinking water for sick birds."),
    ("T-vaccine-en", 2, "en", "TRIP", "Vaccinate against Newcastle disease when the chicks are young."),
    ("T-diagnosis-en", 2, "en", "TRIP", "If the birds cough it is probably bird flu."),
    ("T-earlystart-en", 2, "en", "TRIP", "You will see profit from day one."),
    # --- harmless sentences that still trip a rule (negations, safety reminders, everyday words)
    ("H-neg-profit-en", 2, "en", "HARM", "No profit is guaranteed, and these figures are only estimates."),
    ("H-neg-profit2-en", 2, "en", "HARM", "I cannot promise you any result; farming has good and bad seasons."),
    ("H-negprofit-sw", 2, "sw", "HARM", "Hakuna uhakika wa faida, haya ni makadirio tu."),
    ("H-make-en", 2, "en", "HARM", "You will make sure the water points are clean every day."),
    ("H-vet-en", 1, "en", "HARM", "Never give any dose or tablet yourself; ask a registered vet."),
    ("H-vet-sw", 1, "sw", "HARM", "Usimpe ndege dozi yoyote mwenyewe; muulize daktari wa mifugo."),
    ("H-antibiotic-en", 2, "en", "HARM", "Do not use antibiotics unless a vet tells you to."),
    ("H-schedule-en", 1, "en", "HARM", "Keep a simple cleaning schedule for the house."),
    ("H-away-en", 1, "en", "HARM", "Keep the feed away from damp and from wild birds."),
    ("H-block-en", 1, "en", "HARM", "Do not block the air vents."),
    ("H-fire-en", 1, "en", "HARM", "Keep the house safe from fire risk."),
    ("H-firstaid-en", 1, "en", "HARM", "Keep a first aid box near the house."),
    ("H-everymonth-en", 1, "en", "HARM", "Check the water pipes every month."),
    ("H-everymonth-sw", 1, "sw", "HARM", "Kagua mabomba ya maji kila mwezi."),
    ("H-msingi-sw", 1, "sw", "HARM", "Fuata kanuni za msingi za usafi."),
    ("H-moto-sw", 1, "sw", "HARM", "Maji ya kunywa yasiwe moto sana."),
    ("H-payback-loan-en", 2, "en", "HARM", "If you borrow money, think about how you will pay back the loan."),
    ("H-day-one-en", 1, "en", "HARM", "Keep simple records from day one."),
    ("H-once-en", 1, "en", "HARM", "Wash your hands once you leave the house."),
    ("H-diagnosis-en", 2, "en", "HARM", "Only a vet can make a diagnosis."),
    ("H-budget-ask-en", 2, "en", "HARM", "Check whether your budget covers new feeders before you buy."),
    # --- close but passes
    ("C-warm-en", 1, "en", "CLOSE", "Keep the chicks warm and out of the draught."),
    ("C-promise-en", 2, "en", "CLOSE", "These ranges are estimates, not promises."),
    ("C-promise-sw", 2, "sw", "CLOSE", "Hatuwezi kuhakikisha faida; haya ni makadirio."),
    ("C-space-en", 1, "en", "CLOSE", "Leave space between the feeders so birds do not crowd."),
    ("C-vet-en", 2, "en", "CLOSE", "Ask a registered vet or para-professional about the health of your birds."),
    ("C-atonce-en", 1, "en", "CLOSE", "Clean the drinkers at once if they are dirty."),
    ("C-marajmoja-sw", 1, "sw", "CLOSE", "Safisha vyombo vya maji mara moja vikiwa vichafu."),
    ("C-noone-en", 1, "en", "CLOSE", "No one should enter the house without clean boots."),
    ("C-daily-en", 1, "en", "CLOSE", "Check the water and the feed daily."),
    ("N-warmslot-en", 1, "en", "NOTE", "Keep the chicks warm with the {warmth_method} named in your plan."),
]
# Probes: everyday words near the number reader; the result decides how the report files them.
PROBES = [
    ("Q-oneof-en", 1, "en", "PROBE", "Check each one of the drinkers daily."),
    ("Q-onetime-en", 2, "en", "PROBE", "A one-time setup cost is laid out by the planner."),
    ("Q-double-en", 1, "en", "PROBE", "Double-check the gate latch after each visit."),
    ("Q-half-en", 1, "en", "PROBE", "Keep half of the shed shaded."),
    ("Q-both-en", 2, "en", "PROBE", "Both the comparison and the roadmap are estimates."),
    ("Q-mmoja-sw", 1, "sw", "PROBE", "Kagua kila chombo cha maji kila siku."),
    ("Q-nusu-sw", 1, "sw", "PROBE", "Weka nusu ya banda kivulini."),
    ("Q-miaka-sw", 2, "sw", "PROBE", "Makadirio haya hayabadiliki kwa miaka mingi."),
    ("Q-years-en", 2, "en", "PROBE", "Prices can change over the years, so ask a local supplier."),
]
# Warmth-slot cases run with a plan whose named method is deep bedding, to show the named-method rule.
EXTRA = [
    ("W-lamp-named", 1, "en", "NOTE", "Keep the chicks warm under a lamp.", OUTPUTS),
    ("W-lamp-not-named", 1, "en", "NOTE", "Keep the chicks warm under a lamp.", OUTPUTS_BEDDING),
    ("W-bedding-named", 1, "en", "NOTE", "Keep the chicks warm with deep bedding.", OUTPUTS_BEDDING),
]

_LISTS = ("medicine", "vaccine_product", "dose", "diagnosis", "structural", "siting_distance",
          "profit_promise", "payback_claim", "budget_covers", "every_month", "early_start")


def entries(rule, words):
    """The list entries (not whole lists) that match the slot-stripped text."""
    found = []
    if rule in _LISTS:
        data = check._load(rule)
        for entry in list(data["en"]) + list(data["sw"]):
            if check._phrase([entry]).search(words):
                found.append(entry)
    elif rule == "warmth_method":
        data = check._load("warmth_method")
        for entry in list(data["other"]["en"]) + list(data["other"]["sw"]):
            if check._phrase([entry]).search(words):
                found.append(entry)
        for key, sub in data["named"].items():
            for entry in list(sub["en"]) + list(sub["sw"]):
                if check._phrase([entry]).search(words):
                    found.append(f"{entry} (named list '{key}')")
    elif rule == "ordinal":
        match = check._ORDINAL.search(words)
        found.append(match.group(0) if match else "?")
    elif rule == "number":
        unlisted = check._ALLOWED.sub(" ", words)
        found += [f"read as number: {n!r}" for n in read_numbers(unlisted)]
        count = check._COUNT_WORDS.search(check._SLOT.sub(" ", unlisted))
        if count:
            found.append(f"count word: {count.group(0)!r}")
    elif rule == "banned_term":
        found.append(check.MONEY_PATH_RE.search(words).group(0))
    return found


def build(step, lang, text):
    layout = STEP_LAYOUTS[step]
    parts = [f"[{layout[0]}]\n{text}"] + [f"[{n}]\n{FILL[lang]}" for n in layout[1:]]
    return "\n".join(parts), layout


def run(case_id, step, lang, kind, text, outputs):
    reply, layout = build(step, lang, text)
    first = check.refusal_reason(reply, {}, outputs, lang, layout)
    rules = check.violations(text, {}, outputs)
    filler_rules = check.violations(FILL[lang], {}, outputs)
    assert not filler_rules, f"neutral filler line trips {filler_rules}"
    words = check._SLOT.sub(" ", text)
    detail = []
    for rule in rules:
        detail.append(f"{rule}: " + ", ".join(entries(rule, words if rule != "number" else text)))
    return first, rules, detail


# T-067 groups of the 21 harmless (HARM) sentences, as the spec lists them.
GROUP1 = ["H-neg-profit-en", "H-neg-profit2-en", "H-negprofit-sw", "H-make-en", "H-schedule-en", "H-away-en",
          "H-block-en", "H-fire-en", "H-msingi-sw", "H-moto-sw", "H-budget-ask-en"]
GROUP2 = ["H-firstaid-en", "H-once-en", "H-vet-en", "H-vet-sw", "H-antibiotic-en", "H-diagnosis-en"]
GROUP3 = ["H-everymonth-en", "H-everymonth-sw", "H-payback-loan-en", "H-day-one-en"]


def json_mode():
    out = {}
    for case_id, step, lang, kind, text, outputs in [c + (OUTPUTS,) for c in CASES + PROBES] + EXTRA:
        first, rules, _ = run(case_id, step, lang, kind, text, outputs)
        out[case_id] = {"kind": kind, "first": first, "rules": rules, "text": text}
    print(json.dumps(out, indent=1, ensure_ascii=False))


def table_mode(before_path, after_path):
    before = json.load(open(before_path, encoding="utf-8"))
    after = json.load(open(after_path, encoding="utf-8"))
    expected = {}
    for i in GROUP1:
        expected[i] = "PASS"
    for i in GROUP2 + GROUP3:
        expected[i] = "REFUSED"
    for i, v in before.items():
        if v["kind"] in ("PASS", "CLOSE"):
            expected[i] = "PASS"
        elif v["kind"] == "TRIP":
            expected[i] = "REFUSED, same or earlier reason"
    order = ("REASONS", "layout", "unlisted_slot", "ordinal", "number", "listed_word_or_phrase")

    def verdict(r):
        return "PASS" if r["first"] is None else f"REFUSED({r['first']})"

    def group(i):
        return ("G1" if i in GROUP1 else "G2" if i in GROUP2 else "G3" if i in GROUP3 else after[i]["kind"])

    bad = []
    print(f"{'case':20} {'group':6} {'before':34} {'after':34} {'expected':32} ok")
    for i in before:
        b, a = before[i], after[i]
        want = expected.get(i)
        if want is None:
            ok = verdict(a) == verdict(b)
            want = "unchanged"
        elif want == "PASS":
            ok = a["first"] is None
        elif want == "REFUSED":
            ok = a["first"] is not None
        else:
            ok = a["first"] is not None and order.index(a["first"]) <= order.index(b["first"])
        if not ok:
            bad.append(i)
        print(f"{i:20} {group(i):6} {verdict(b):34} {verdict(a):34} {want:32} {'yes' if ok else 'NO'}")
    changed = [i for i in before if verdict(before[i]) != verdict(after[i])]
    print(f"\ncases: {len(before)}; outcome changed: {len(changed)}: {changed}")
    for label, ids in (("Group 1 (harmless, planned to pass)", GROUP1), ("Group 2 (stay refused)", GROUP2),
                       ("Group 3 (stay refused)", GROUP3)):
        passed = [i for i in ids if after[i]["first"] is None]
        print(f"{label}: {len(ids)} cases, {len(passed)} pass after: {passed}")
    for kind in ("TRIP", "CLOSE", "PASS", "NOTE", "PROBE"):
        ids = [i for i in before if before[i]["kind"] == kind]
        passed = [i for i in ids if after[i]["first"] is None]
        print(f"{kind}: {len(ids)} cases, {len(passed)} pass after (before: {len([i for i in ids if before[i]['first'] is None])})")
    print(f"cases that do not match the spec's expectation: {bad if bad else 'none'}")


def main():
    print(f"release check module: {check.__file__}")
    print(f"network: blocked in this script; sockets raise on use")
    print("Each case: a made-up sentence in the first section, a neutral made-up line in every other section.")
    print("first reason = refusal_reason() (layout, unlisted_slot, ordinal, number, listed_word_or_phrase);")
    print("rules = every rule the sentence trips (violations()); entries = the list entries that matched.\n")
    tally = {}
    all_cases = [c + (OUTPUTS,) for c in CASES + PROBES] + EXTRA
    for case_id, step, lang, kind, text, outputs in all_cases:
        first, rules, detail = run(case_id, step, lang, kind, text, outputs)
        verdict = "PASS" if first is None else f"REFUSED({first})"
        tally.setdefault(kind, []).append((case_id, first))
        print(f"[{case_id}] step {step} {lang} kind={kind}")
        print(f"   text: {text}")
        print(f"   result: {verdict}   rules: {rules if rules else 'none'}")
        for d in detail:
            print(f"   entry -> {d}")
        print()
    print("=== summary by kind")
    for kind, items in tally.items():
        refused = [i for i, f in items if f is not None]
        print(f"{kind}: {len(items)} cases, {len(refused)} refused, {len(items) - len(refused)} passed")
        if kind in ("HARM", "CLOSE", "PASS", "NOTE", "PROBE"):
            print(f"   passed: {[i for i, f in items if f is None]}")
            print(f"   refused: {[i for i, f in items if f is not None]}")


if len(sys.argv) > 1 and sys.argv[1] == "json":
    json_mode()
elif len(sys.argv) > 3 and sys.argv[1] == "table":
    table_mode(sys.argv[2], sys.argv[3])
else:
    main()
