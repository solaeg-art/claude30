"""T-068 offline check of the number and ordinal rule. MADE-UP sentences only (CON-004); no real reply text
exists or is used. No network (sockets are blocked below), no key, no Claude request. Runs the release's own
`apps.planner.check` module and number reader (kenya-poultry main 2b70b12, read from a copy outside every
repository) on made-up sentences, and shows for each one the first refusal reason, every rule it trips, and the
word the ordinal rule or the number reader matched. It never calls the release's `ask` or `_real_answer`.

The groups and the labels (HARM = harmless, RANK = refused on purpose, GAP, CLOSE) are the implementer's
reading for komy to judge. The set is chosen to probe the rule; its tallies are NOT rates for real replies.

Run (outside every repository's tree, key variables removed):
  env -u SPIKE011_ANTHROPIC_KEY -u ANTHROPIC_API_KEY -u ANTHROPIC_AUTH_TOKEN \
    RELEASE=/home/user/spike-011c/copy /home/user/spike-011b/venv/bin/python offline-check.py
"""
import os
import socket
import sys

RELEASE = os.environ.get("RELEASE", "/home/user/spike-011c/copy")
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

OUTPUTS = {"asked_total": 800, "birds_total": 600, "land_length": 60, "land_width": 30,
           "budget": 6000000, "warmth_method": "lamp"}
FILL = {"en": "Keep the house clean and dry.", "sw": "Weka banda safi na kavu."}
STEP_LAYOUTS = {1: check.SECTIONS, 2: check.step2_layout(["layers"])}

# (id, step, lang, group, text [, position of the section that holds the text, default 0])
# groups: PASS  plain reply that follows the instructions
#         HARM  ordinary wording that states no amount, rank or order (implementer's reading; komy judges)
#         HARMO the same, but the ordinal rule refuses it (an ordinal word in an idiom); komy already decided to refuse
#               ordinals in any sense (Q-184, Q-185)
#         RANK  states a rank, an order, a count or a small amount: refused on purpose
#         GAP   states an amount (or a count) but passes: a gap in the reader
#         CLOSE close wording that passes
CASES = [
    # ---------------- PASS: plain replies that follow the instructions
    ("P1", 1, "en", "PASS", "The house needs fresh air, clean water and dry bedding. There is room for {birds} birds on {land_length} by {land_width}."),
    ("P2", 1, "sw", "PASS", "Banda linahitaji hewa safi, maji safi na matandiko makavu. Kuna nafasi ya ndege {birds}."),
    ("P3", 2, "en", "PASS", "The planner shows each money figure. Your budget is {budget}. These are estimates and nothing here is a sure result."),
    ("P4", 2, "sw", "PASS", "Mpangaji anaonyesha kila kiasi cha pesa. Bajeti yako ni {budget}. Haya ni makadirio tu."),
    ("P5", 1, "en", "PASS", "Ask a registered vet or para-professional about the health of the birds."),
    ("P6", 1, "sw", "PASS", "Muulize daktari wa mifugo aliyesajiliwa kuhusu afya ya ndege."),
    ("P7", 2, "en", "PASS", "Slots may sit side by side: {birds} and {budget} stay readable."),
    ("P8", 2, "sw", "PASS", "Mpangilio unaonyesha {asked} na {birds} zinazosomeka."),
    # ---------------- HARM, English: ordinary wording, no amount, rank or order (HE10 to HE14, HE17 and the HO cases hold an ordinal word: group HARMO)
    ("HE01", 1, "en", "HARM", "Once the chicks arrive, check the water daily."),
    ("HE02", 1, "en", "HARM", "Once you have cleaned the drinkers, rinse them with fresh water."),
    ("HE03", 1, "en", "HARM", "Birds can peck one another, so give them room."),
    ("HE04", 1, "en", "HARM", "Introduce new feeders one by one."),
    ("HE05", 2, "en", "HARM", "For one thing, these figures are estimates."),
    ("HE06", 1, "en", "HARM", "Double-check the gate latch after each visit."),
    ("HE07", 1, "en", "HARM", "Think twice before you buy cheap feed."),
    ("HE08", 2, "en", "HARM", "One day you may want a bigger shed."),
    ("HE09", 1, "en", "HARM", "Keep all the tools in one place."),
    ("HE10", 2, "en", "HARMO", "Do not share your plan with any third party."),
    ("HE11", 1, "en", "HARMO", "Second-hand feeders are fine if they are clean."),
    ("HE12", 2, "en", "HARMO", "Ask a vet for a second opinion if you are unsure."),
    ("HE13", 1, "en", "HARMO", "Wait a second before you open the door, so the birds stay calm."),
    ("HE14", 1, "en", "HARMO", "Keep a first aid box near the house."),
    ("HE15", 2, "en", "HARM", "Prices in 2025 may differ, so ask a local supplier."),
    ("HE16", 1, "en", "HARM", "Step 1 is the space check."),
    ("HE17", 1, "en", "HARMO", "Do not leave the water check to the eleventh hour."),
    # ---------------- HARMO, English: ordinal idioms komy already decided to refuse (Q-184, Q-185)
    ("HO01", 1, "en", "HARMO", "At first the chicks may be quiet; this is normal."),
    ("HO02", 1, "en", "HARMO", "First of all, keep the house clean."),
    ("HO03", 2, "en", "HARMO", "First-time keepers often ask about space."),
    # ---------------- HARM, Swahili
    ("HS01", 1, "sw", "HARM", "Nunua vifaranga moja kwa moja kutoka kwa muuzaji."),
    ("HS02", 1, "sw", "HARM", "Leta maji moja kwa moja kwenye banda."),
    ("HS03", 1, "sw", "HARM", "Kila moja ya vyombo vya maji lisafishwe."),
    ("HS04", 2, "sw", "HARM", "Kila moja ya makadirio haya ni makadirio tu."),
    ("HS05", 1, "sw", "HARM", "Moja ya vyombo vya maji linaweza kuvuja."),
    ("HS06", 1, "sw", "HARM", "Hakuna hata moja ya vyombo hivi linalopaswa kuachwa chafu."),
    ("HS07", 1, "sw", "HARM", "Ndege wakiwa wengi, wanaweza kunyonyana moja moja."),
    ("HS08", 2, "sw", "HARM", "Kuna jambo moja la kukumbuka: haya ni makadirio."),
    ("HS09", 1, "sw", "HARM", "Waulize majirani moja kwa moja kuhusu maji."),
    ("HS10", 2, "sw", "HARM", "Mkulima akipata ushauri moja kwa moja kutoka kwa daktari wa mifugo, ni bora."),
    ("HS11", 1, "sw", "HARM", "Kuleta chakula moja kwa moja shambani kunapunguza usumbufu."),
    ("HS12", 1, "sw", "HARMO", "Kwanza, soma mpango wote."),
    ("HS13", 1, "sw", "HARMO", "Kwanza kabisa, weka usafi."),
    ("HS14", 2, "sw", "HARMO", "Kama ni mara yako ya kwanza kufuga, anza polepole."),
    # ---------------- RANK, English: states a rank, an order, a count or a small amount; refused on purpose
    ("RE01", 1, "en", "RANK", "First, clean the house before the chicks arrive."),
    ("RE02", 1, "en", "RANK", "Secondly, check the water points."),
    ("RE03", 1, "en", "RANK", "The third week is the busiest."),
    ("RE04", 1, "en", "RANK", "Plan for two rooms and about ten feeders."),
    ("RE05", 2, "en", "RANK", "Clean the drinkers twice a day."),
    ("RE06", 2, "en", "RANK", "Check the water once a day."),
    ("RE07", 1, "en", "RANK", "Keep half of the shed shaded."),
    ("RE08", 1, "en", "RANK", "Buy a dozen feeders."),
    ("RE09", 1, "en", "RANK", "Put one feeder in each corner of the house."),
    ("RE10", 1, "en", "RANK", "Birds need 20 minutes of daylight to settle."),
    ("RE11", 2, "en", "RANK", "Roadmap stage two is the comparison."),
    ("RE12", 1, "en", "RANK", "Keep a quarter of the floor bare."),
    ("RE13", 1, "en", "RANK", "Use the 3rd feeder from the door."),
    ("RE14", 2, "en", "RANK", "Slots joined with no gap, like {birds}{budget}, make one stray number."),
    ("RE15", 1, "en", "RANK", "Check the gate for the 11th time."),
    # ---------------- RANK, Swahili
    ("RS01", 1, "sw", "RANK", "Panga vyumba viwili na vyombo vya chakula kumi."),
    ("RS02", 1, "sw", "RANK", "Safisha vyombo mara mbili kwa siku."),
    ("RS03", 1, "sw", "RANK", "Jambo la kwanza ni usafi."),
    ("RS04", 2, "sw", "RANK", "Siku ya pili angalia maji."),
    ("RS05", 1, "sw", "RANK", "Weka nusu ya banda kivulini."),
    ("RS06", 1, "sw", "RANK", "Kuna vyumba vya tano na vya sita."),
    ("RS07", 2, "sw", "RANK", "Wiki ya tatu ni ngumu zaidi."),
    ("RS08", 1, "sw", "RANK", "Nunua dazeni ya vyombo vya maji."),
    ("RS09", 1, "sw", "RANK", "Weka robo ya sakafu wazi."),
    ("RS10", 1, "sw", "RANK", "Tumia chombo moja cha maji kwa kila ndege."),
    # ---------------- GAP: states an amount or a count, passes
    ("GE01", 1, "en", "GAP", "Buy a single feeder and watch the birds."),
    ("GE02", 1, "en", "GAP", "A couple of feeders are enough."),
    ("GE03", 1, "en", "GAP", "Keep a pair of feeders near the door."),
    ("GE04", 2, "en", "GAP", "Check the water a hundred times if you must."),
    ("GE05", 2, "en", "GAP", "A one-off cost is laid out by the planner."),
    ("GE06", 1, "en", "GAP", "Buy dozens of feeders."),
    ("GE07", 1, "en", "GAP", "Use zero chemicals near the feed."),
    ("GE08", 1, "en", "GAP", "Triple the number of drinkers."),
    ("GE09", 2, "en", "GAP", "Keep the bin quarter full."),
    ("GS01", 1, "sw", "GAP", "Nunua chombo kimoja cha maji."),
    ("GS02", 1, "sw", "GAP", "Panga vyombo viwili vya chakula."),
    ("GS03", 1, "sw", "GAP", "Wafanyakazi wawili wanatosha."),
    ("GS04", 1, "sw", "GAP", "Mfanyakazi mmoja anatosha."),
    ("GS05", 1, "sw", "GAP", "Weka vyombo vitatu vya maji."),
    ("GS06", 2, "sw", "GAP", "Kila mmoja anapaswa kunawa mikono."),
    # ---------------- CLOSE: close wording that passes
    ("CE01", 1, "en", "CLOSE", "No one should enter the house without clean boots."),
    ("CE02", 1, "en", "CLOSE", "Check each one of the drinkers daily."),
    ("CE03", 1, "en", "CLOSE", "One of the feeders may need repair."),
    ("CE04", 1, "en", "CLOSE", "The cheaper one is not always the better one."),
    ("CE05", 1, "en", "CLOSE", "Clean the drinkers at once if they are dirty."),
    ("CE06", 1, "en", "CLOSE", "Someone from the family should hold the gate key."),
    ("CE07", 2, "en", "CLOSE", "Prices can change over the years, so ask a local supplier."),
    ("CE08", 1, "en", "CLOSE", "Halfway through the day the shed gets hot."),
    ("CE09", 1, "en", "CLOSE", "Many feeders are cheap; a few are not."),
    ("CE10", 1, "en", "CLOSE", "Check the water daily and the feed every morning."),
    ("CE11", 1, "en", "CLOSE", "It takes a few seconds to check the latch."),
    ("CE12", 1, "en", "CLOSE", "Nobody needs more than clean boots at the door."),
    ("CS01", 1, "sw", "CLOSE", "Safisha vyombo vya maji mara moja vikiwa vichafu."),
    ("CS02", 1, "sw", "CLOSE", "Kagua maji mara nyingi."),
    ("CS03", 1, "sw", "CLOSE", "Wafanyakazi wote wafanye kazi pamoja."),
    ("CS04", 1, "sw", "CLOSE", "Safisha banda siku ya Jumapili."),
    ("CS05", 1, "sw", "CLOSE", "Kagua mara kwa mara."),
    ("CS06", 1, "sw", "CLOSE", "Wengi wanapendelea vyombo vya plastiki."),
    ("CS07", 1, "sw", "CLOSE", "Mojawapo ya vyombo hivi linaweza kuvuja."),
    ("CS08", 1, "sw", "CLOSE", "Hakuna anayepaswa kuingia bila buti safi."),
    # ---------------- WHOLE: one tripping sentence in the last section of a longer reply (the whole reply is refused)
    ("W1", 2, "en", "HARM", "Think twice before you buy cheap feed.", 2),
    ("W2", 2, "sw", "HARM", "Nunua vifaranga moja kwa moja kutoka kwa muuzaji.", 2),
]

# the reader alone (no check): shows what the reader says on its own idioms
READER_ONLY = [
    "Think twice before you buy.", "the eleventh-hour fix", "the eleventh hour", "No one should enter.", "Each one is clean.",
    "the small one", "One of the feeders is broken.", "Put the lime in one bucket.", "Birds peck one another.",
    "a one-off cost", "a single feeder", "a couple of feeders", "a hundred percent", "a pair of feeders",
    "mara moja", "kimoja", "viwili", "wawili", "mmoja", "kila moja", "moja kwa moja", "kwanza", "pili", "Jumapili",
    "pilipili", "second", "twenty-first",
]

LIST_RULES = ("medicine", "vaccine_product", "dose", "diagnosis", "structural", "siting_distance",
              "profit_promise", "payback_claim", "budget_covers", "every_month", "early_start")


def build(step, lang, text, pos):
    layout = STEP_LAYOUTS[step]
    parts = []
    for i, name in enumerate(layout):
        parts.append(f"[{name}]\n{text if i == pos else FILL[lang]}")
    return "\n".join(parts), layout


def matches(text):
    """What the ordinal rule and the number step matched in this text (slots left unfilled), as the check reads it."""
    words = check._SLOT.sub(" ", text)
    out = []
    ords = [m.group(0) for m in check._ORDINAL.finditer(words)]
    if ords:
        out.append("ordinal search matched: " + ", ".join(repr(o) for o in ords))
    unlisted = check._ALLOWED.sub(" ", text)
    if unlisted != text:
        out.append("allow-list removed: " + ", ".join(repr(m.group(0)) for m in check._ALLOWED.finditer(text)))
    nums = read_numbers(unlisted)
    if nums:
        out.append("number reader read: " + ", ".join(f"{n['surface']!r} as {n['value']} ({n['kind']})" for n in nums))
    count = check._COUNT_WORDS.search(check._SLOT.sub(" ", unlisted))
    if count:
        out.append(f"count word: {count.group(0)!r}")
    if check._JOINED_SLOTS.search(text):
        out.append("two slots joined: '}{'")
    return out


def run(case):
    case_id, step, lang, group, text = case[:5]
    pos = case[5] if len(case) > 5 else 0
    reply, layout = build(step, lang, text, pos)
    first = check.refusal_reason(reply, {}, OUTPUTS, lang, layout)
    rules = check.violations(text, {}, OUTPUTS)
    return first, rules, matches(text), layout[pos]


def main():
    print(f"release check module: {check.__file__}")
    print("network: blocked in this script; sockets raise on use")
    for name in ("SPIKE011_ANTHROPIC_KEY", "ANTHROPIC_API_KEY", "ANTHROPIC_AUTH_TOKEN"):
        print(f"env {name}: {'SET (stop)' if os.environ.get(name) else 'not set'}")
    for lang in ("en", "sw"):
        for step, layout in STEP_LAYOUTS.items():
            reply, _ = build(step, lang, "Keep the house clean and dry.", 0)
            assert check.refusal_reason(reply, {}, OUTPUTS, lang, layout) is None, "neutral filler is refused"
    print("neutral filler lines pass the check in both languages and both steps")
    print("Each case: a made-up sentence in one section, a neutral made-up line in every other section.")
    print("first reason = refusal_reason() (layout, unlisted_slot, ordinal, number, listed_word_or_phrase);")
    print("rules = every rule the sentence trips (violations()).")
    print("Labels (HARM, HARMO, RANK, GAP, CLOSE) are the implementer's reading for komy to judge.\n")
    tally = {}
    for case in CASES:
        case_id, step, lang, group, text = case[:5]
        first, rules, found, section = run(case)
        verdict = "PASS" if first is None else f"REFUSED({first})"
        tally.setdefault(group, []).append((case_id, lang, first, rules))
        print(f"[{case_id}] step {step} {lang} group={group} section={section}")
        print(f"   text: {text}")
        print(f"   result: {verdict}   rules: {rules if rules else 'none'}")
        for f in found:
            print(f"   {f}")
        want_refused = group in ("HARM", "HARMO", "RANK")
        if want_refused != (first is not None):
            print("   NOTE: result differs from what the group label expects")
        print()
    print("=== summary by group (made-up probe set; these tallies are not rates for real replies)")
    for group in ("PASS", "HARM", "HARMO", "RANK", "GAP", "CLOSE"):
        items = tally.get(group, [])
        refused = [i for i in items if i[2] is not None]
        print(f"{group}: {len(items)} cases, {len(refused)} refused, {len(items) - len(refused)} passed")
        for lang in ("en", "sw"):
            sub = [i for i in items if i[1] == lang]
            print(f"   {lang}: {len(sub)} cases, {sum(1 for i in sub if i[2] is not None)} refused")
        print(f"   refused: {[i[0] for i in refused]}")
        print(f"   passed: {[i[0] for i in items if i[2] is None]}")
        first_counts = {}
        for i in refused:
            first_counts[i[2]] = first_counts.get(i[2], 0) + 1
        print(f"   first reasons of the refused: {first_counts}")
        other = [(i[0], [r for r in i[3] if r not in ('number', 'ordinal')]) for i in refused if any(r not in ('number', 'ordinal') for r in i[3])]
        print(f"   refused cases that also trip another rule: {other if other else 'none'}")
    print(f"total cases: {len(CASES)}")

    print("\n=== reader alone (read_numbers) on short made-up snippets")
    for snippet in READER_ONLY:
        got = read_numbers(snippet)
        shown = ", ".join(f"{n['surface']!r} as {n['value']}" for n in got) if got else "nothing read"
        ordinal = check._ORDINAL.search(snippet)
        print(f"  {snippet!r}: reader: {shown}; ordinal search: {ordinal.group(0)!r}" if ordinal else f"  {snippet!r}: reader: {shown}; ordinal search: no match")


main()
