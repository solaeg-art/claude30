"""I-002 TASK-024 (T-043) lead's scripted web checks.

Made-up data only. Run from the cloud session, outside the hosted copy:

    python3 -I /tmp/i002_t024_lead.py before
    python3 -I /tmp/i002_t024_lead.py after
    python3 -I /tmp/i002_t024_lead.py run

before: while the copy still runs 1756d3c, makes one made-up plan in the OLD
        answer shape and records that its private link is alive.
after:  after the deploy, the old link answers the "expired" page and both
        forms are the new form.
run:    the AC3 marker run: refused submits, opened, mistyped and deleted
        links, and one made-up valid submit with its own link opened.

It prints status codes, true/false checks, and sha256-12 prefixes of the
made-up tokens and markers. It never prints a secret, a session, a sending
address, a submitted value or a page body.
"""
import hashlib
import html
import re
import sys
import time
import urllib.parse
import urllib.request
from datetime import datetime, timezone

BASE = "https://139-59-189-18.sslip.io"
TIMEOUT = 120

# Made-up tokens: the sha256 of a fixed label (64 hex characters).
OLD_TOKEN = hashlib.sha256(b"I002-T024-old-link").hexdigest()
VALID_TOKEN = hashlib.sha256(b"I002-T024-valid-en").hexdigest()

# Made-up markers: 20 random letters and digits, never a short digit run.
M1 = "cr4pqwhhrijfgh16pxzv"   # length, refused, English
M2 = "p4dvmdoh8gu1coa2c66j"   # budget, refused, Swahili
M3 = "gkybfgl70z0p4aq6f6mz"   # county, refused, English
M4 = "tld1s1exp3i4o8b9q5i5"   # water source, refused, English
M5 = "zf8xlwaawg1amdpizt82"   # mistyped link, English
M6 = "0ufe5h6imdvtk0t3cx3f"   # mistyped link, Swahili
M7 = "jvzztoh0og8kbs5y2lb0"   # a path under /planner/ that matches nothing
M8 = "8oeux5e5ledj2yo08i86"   # open, token not a plan
M9 = "gb1an8a8sccyl3wjio3r"   # help, token not a plan
MARKERS = (M1, M2, M3, M4, M5, M6, M7, M8, M9)

# The made-up valid submit's distinctive answers (they must never reach a log).
ANSWER_TERMS = ("10.739162", "6.418257", "483271.649")

OLD_VALID = {
    "length": "10", "width": "6", "unit": "metres", "county": "Nakuru",
    "budget_band": "k200k_to_500k", "layers": "300",
    "water_source": "borehole", "power": "solar",
    "flock_start": "ready_to_lay", "warmth": "warm",
    "ground": "flat_dry", "experience": "first_time",
}
NEW_VALID = {
    "unit": "metres", "length": "10.739162", "width": "6.418257",
    "budget": "483271.649", "county": "Nakuru",
    "type_layers": "on", "layers": "100",
    "flock_start_layers": "ready_to_lay",
    "water_source": "borehole", "power": "solar", "warmth": "warm",
    "ground": "flat_dry", "experience": "first_time",
}

PLAN_TITLE = "Your preliminary plan (draft)"
EXPIRED = {"en": "This link has expired", "sw": "Kiungo hiki kimeisha muda"}
OPEN_BUTTON = "Open my plan"
HEADING = {
    "en": "Some answers are missing or cannot be read, so the planner makes no plan:",
    "sw": "Baadhi ya majibu hayapo au hayasomeki, hivyo mpangaji hautoi mpango:",
}
UNREADABLE = {
    "en": "{name}: this cannot be read as a number. Type digits only, for example 12.5.",
    "sw": "{name}: hii haisomeki kama namba. Andika tarakimu tu, kwa mfano 12.5.",
}
CHOICE = {
    "en": "{name}: choose one of the listed choices.",
    "sw": "{name}: chagua moja ya machaguo yaliyoorodheshwa.",
}
NAME = {
    "en": {"length": "Length", "budget": "Budget", "county": "County",
           "water_source": "Water source"},
    "sw": {"length": "Urefu", "budget": "Bajeti", "county": "Kaunti",
           "water_source": "Chanzo cha maji"},
}


def stamp():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def h12(text):
    return hashlib.sha256(text.encode("ascii")).hexdigest()[:12]


def get(path):
    with urllib.request.urlopen(BASE + path, timeout=TIMEOUT) as response:
        return response.status, response.read().decode("utf-8", "replace")


def post(path, values):
    data = urllib.parse.urlencode(values).encode("ascii")
    request = urllib.request.Request(BASE + path, data=data, method="POST")
    with urllib.request.urlopen(request, timeout=TIMEOUT) as response:
        return response.status, response.read().decode("utf-8", "replace")


def paragraphs(body):
    return [html.unescape(item).strip()
            for item in re.findall(r"<p>(.*?)</p>", body, re.S)]


def expired_page(body):
    return EXPIRED["en"] in body and EXPIRED["sw"] in body


def say(label, good):
    print("%s %s" % (label, "PASS" if good else "FAIL"))
    return good


def before():
    ok = True
    status, body = get("/planner/en/")
    old_form = 'name="budget_band"' in body
    print("old form en %s budget_band field: %s" % (status, old_form))
    ok &= status == 200 and old_form
    status, body = post("/planner/en/submit/", {**OLD_VALID, "form_token": OLD_TOKEN})
    shown = PLAN_TITLE in body
    print("old plan submit %s plan shown=%s token-hash12 %s" % (status, shown, h12(OLD_TOKEN)))
    ok &= status == 200 and shown
    status, body = get("/planner/en/p/%s/" % OLD_TOKEN)
    alive = OPEN_BUTTON in body and not expired_page(body)
    print("old link page %s alive=%s" % (status, alive))
    ok &= status == 200 and alive
    print("BEFORE", "PASS" if ok else "FAIL")
    return ok


def after():
    ok = True
    for path in ("/planner/en/p/%s/" % OLD_TOKEN, "/planner/sw/p/%s/" % OLD_TOKEN):
        status, body = get(path)
        gone = expired_page(body) and OPEN_BUTTON not in body
        print("old link %s %s expired page=%s token-hash12 %s" % (
            path.split("/")[2], status, gone, h12(OLD_TOKEN)))
        ok &= status == 200 and gone
    for lang in ("en", "sw"):
        status, body = get("/planner/%s/" % lang)
        form = body.count('name="form_token"') == 1
        new = ('name="budget"' in body and 'name="type_layers"' in body
               and 'name="type_broilers"' in body and 'name="type_kienyeji"' in body)
        old = 'name="budget_band"' in body
        print("form %s %s hidden token=%s new fields=%s old band field=%s" % (
            lang, status, form, new, old))
        ok &= status == 200 and form and new and not old
    print("AFTER", "PASS" if ok else "FAIL")
    return ok


def refused(label, lang, change, codes):
    values = {**NEW_VALID, **change, "form_token": hashlib.sha256(
        ("I002-T024-" + label).encode("ascii")).hexdigest()}
    status, body = post("/planner/%s/submit/" % lang, values)
    want = [HEADING[lang]]
    for code in codes:
        line = UNREADABLE if code in ("length", "budget") else CHOICE
        want.append(line[lang].format(name=NAME[lang][code]))
    got = paragraphs(body)
    good = status == 200 and got == want and ("/planner/%s/p/" % lang) not in body
    for value in change.values():
        good &= value not in body
    print("%s %s %s %s lines=%d" % (label, lang, status, "PASS" if good else "FAIL", len(got)))
    if not good:
        print("  expected: %s" % want)
        print("  got: %s" % got)
    return good


def expired_check(label, method, path, values=None):
    if method == "GET":
        status, body = get(path)
    else:
        status, body = post(path, values)
    good = status == 200 and expired_page(body)
    for marker in MARKERS:
        good &= marker not in body
    print("%s %s %s" % (label, status, "PASS" if good else "FAIL"))
    return good


def run():
    start = int(time.time())
    print("window start %s %d" % (stamp(), start))
    for index, marker in enumerate(MARKERS, 1):
        print("marker M%d hash12 %s" % (index, h12(marker)))
    print("marker old-link hash12 %s" % h12(OLD_TOKEN))
    print("marker valid-en hash12 %s" % h12(VALID_TOKEN))
    ok = True
    ok &= refused("refuse-1", "en", {"length": M1}, ["length"])
    ok &= refused("refuse-2", "sw", {"budget": M2}, ["budget"])
    ok &= refused("refuse-3", "en", {"county": M3, "water_source": M4},
                  ["county", "water_source"])
    ok &= expired_check("mistyped link en", "GET", "/planner/en/p/%s/" % M5)
    ok &= expired_check("mistyped link sw", "GET", "/planner/sw/p/%s/" % M6)
    ok &= expired_check("unmatched path", "GET", "/planner/en/%s/" % M7)
    ok &= expired_check("open, not a plan", "POST", "/planner/en/open/", {"form_token": M8})
    ok &= expired_check("help, not a plan", "POST", "/planner/sw/help/", {"form_token": M9})
    ok &= expired_check("deleted link en", "GET", "/planner/en/p/%s/" % OLD_TOKEN)
    ok &= expired_check("deleted link sw", "GET", "/planner/sw/p/%s/" % OLD_TOKEN)
    status, body = post("/planner/en/submit/", {**NEW_VALID, "form_token": VALID_TOKEN})
    shown = PLAN_TITLE in body
    good = status == 200 and shown
    print("valid en %s %s plan shown=%s" % (status, "PASS" if good else "FAIL", shown))
    ok &= good
    status, body = get("/planner/en/p/%s/" % VALID_TOKEN)
    good = status == 200 and OPEN_BUTTON in body and not expired_page(body)
    print("valid link page %s %s" % (status, "PASS" if good else "FAIL"))
    ok &= good
    status, body = post("/planner/en/open/", {"form_token": VALID_TOKEN})
    good = status == 200 and PLAN_TITLE in body
    print("valid open %s %s" % (status, "PASS" if good else "FAIL"))
    ok &= good
    status, body = post("/planner/en/help/", {"form_token": VALID_TOKEN})
    good = status == 200 and PLAN_TITLE in body
    print("valid help %s %s" % (status, "PASS" if good else "FAIL"))
    ok &= good
    end = int(time.time())
    print("window end %s %d" % (stamp(), end))
    print("summary refused=3 valid=1 passed=%s" % ("all" if ok else "not all"))
    print("RUN_WINDOW_START=%d" % start)
    print("RUN_WINDOW_END=%d" % end)
    return ok


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    if mode == "before":
        ok = before()
    elif mode == "after":
        ok = after()
    elif mode == "run":
        ok = run()
    else:
        print("usage: before | after | run")
        sys.exit(2)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
