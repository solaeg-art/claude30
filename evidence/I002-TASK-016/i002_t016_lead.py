"""I-002 TASK-016 (T-034) lead's scripted web check.

Made-up data only. Run from the cloud session, outside the hosted copy:

    python3 /tmp/i002_t016_lead.py ac2
    python3 /tmp/i002_t016_lead.py run

It prints status codes, the approved refusal lines on a mismatch, and
sha256-12 prefixes of the made-up form tokens; it never prints a secret, a
session, a sending address or a submitted value.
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
TIMEOUT = 90
LANGS = ("en", "sw")

HEADING = {
    "en": "Some answers do not fit the rules, so the planner makes no plan:",
    "sw": "Baadhi ya majibu hayafai kwa sheria, hivyo mpangaji hautoi mpango:",
}
LENGTH = {
    "en": "Length: must be from 3 to 30 metres.",
    "sw": "Urefu: lazima uwe kuanzia mita 3 hadi mita 30.",
}
LAYERS = {
    "en": "Number of layers: must be a whole number from 20 to 5000.",
    "sw": "Idadi ya tabaka: lazima iwe namba nzima kuanzia 20 hadi 5000.",
}
LAND = {
    "en": ("Land size: too small for the house and the other places the plan needs. "
           "The smallest land the planner can plan for here is about 8 by 4 metres."),
    "sw": ("Ukubwa wa eneo: ni dogo mno kwa nyumba na sehemu nyingine ambazo mpango "
           "unahitaji. Eneo dogo zaidi ambalo mpangaji anaweza kupanga hapa ni takriban "
           "mita 8 kwa 4."),
}
BUDGET = {
    "en": "Budget: choose one of the listed budgets.",
    "sw": "Bajeti: chagua moja ya bajeti zilizoorodheshwa.",
}
LINES = {"length": LENGTH, "layers": LAYERS, "land": LAND, "budget": BUDGET}

VALID = {
    "length": "10", "width": "6", "unit": "metres", "county": "Nakuru",
    "budget_band": "k200k_to_500k", "layers": "300",
    "water_source": "borehole", "power": "solar",
    "flock_start": "ready_to_lay", "warmth": "warm",
    "ground": "flat_dry", "experience": "first_time",
}

# fixture, changes, expected line keys, distinctive markers that must not echo
CASES = [
    ("f1", {"length": "2.6001"}, ["length"], ["2.6001"]),
    ("f9", {"layers": "443.57"}, ["layers"], ["443.57"]),
    ("f14", {"length": "3", "width": "6", "layers": "4471"}, ["land"], ["4471"]),
    ("f17", {"length": "2.4001", "layers": "444.53"}, ["length", "layers"],
     ["2.4001", "444.53"]),
    ("f18", {"budget_band": "under_200k"}, ["budget"], ["under_200k"]),
]


def stamp():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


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


def token(label):
    return hashlib.sha256(("I002-T016-" + label).encode("ascii")).hexdigest()


def expected(keys, lang):
    return [HEADING[lang]] + [LINES[key][lang] for key in keys]


def ac2():
    ok = True
    for lang in LANGS:
        status, body = get("/planner/%s/" % lang)
        print("form %s %s" % (lang, status))
        ok &= status == 200
        match = re.search(
            r'<select id="id_budget_band" name="budget_band">(.*?)</select>',
            body, re.S)
        block = match.group(1) if match else ""
        options = re.findall(r'<option value="([^"]+)">(.*?)</option>', block, re.S)
        values = [value for value, _ in options]
        labels = [html.unescape(text).strip() for _, text in options]
        print("budget values %s: %s" % (lang, ",".join(values)))
        print("budget labels %s: %s" % (lang, " | ".join(labels)))
        ok &= values == ["k200k_to_500k", "over_500k"]
        ok &= "under_200k" not in block
        ok &= "under kes 200,000" not in block.lower()
        if lang == "en":
            ok &= labels[0] == "KES 200,000 to 500,000"
            ok &= len(labels) > 1 and labels[1].lower() == "over kes 500,000"
        else:
            ok &= labels[0] == "KES 200,000 hadi 500,000"
            ok &= len(labels) > 1 and labels[1] == "Zaidi ya KES 500,000"
        for field in ("length", "width"):
            tag_match = re.search(r'<input[^>]*name="%s"[^>]*>' % field, body)
            tag = tag_match.group(0) if tag_match else ""
            step = re.search(r'step="([^"]+)"', tag)
            value = step.group(1) if step else "missing"
            print("%s step %s: %s" % (field, lang, value))
            ok &= value == "any"
    status, body = get("/")
    print("front %s" % status)
    ok &= status == 200
    helpers = "For helpers, suppliers, pickup agrovets and the platform team." in body
    contact = "Contact the platform" in body
    old = "Contact komy" in body
    print("front For helpers: %s" % helpers)
    print("front Contact the platform: %s" % contact)
    print("front Contact komy: %s" % old)
    ok &= helpers and contact and not old
    status, body = get("/signin/")
    print("signin %s" % status)
    ok &= status == 200
    helpers = "For helpers, suppliers, pickup agrovets and the platform team." in body
    old = "Contact komy" in body
    print("signin For helpers: %s" % helpers)
    print("signin Contact komy: %s" % old)
    ok &= helpers and not old
    print("AC2", "PASS" if ok else "FAIL")
    return ok


def run():
    start = int(time.time())
    print("window start %s %d" % (stamp(), start))
    ok = True
    total = 0
    for label, change, keys, markers in CASES:
        for lang in LANGS:
            values = {**VALID, **change}
            form_token = token("%s-%s" % (label, lang))
            prefix = hashlib.sha256(form_token.encode("ascii")).hexdigest()[:12]
            print("marker %s-%s token-hash12 %s" % (label, lang, prefix))
            status, body = post(
                "/planner/%s/submit/" % lang, {**values, "form_token": form_token})
            got = paragraphs(body)
            want = expected(keys, lang)
            good = status == 200 and got == want
            good &= ("/planner/%s/p/" % lang) not in body
            for marker in markers:
                good &= marker not in body
            total += 1
            print("%s %s %s %s lines=%d" % (
                label, lang, status, "PASS" if good else "FAIL", len(got)))
            if not good:
                print("  expected: %s" % want)
                print("  got: %s" % got)
                ok = False
    form_token = token("valid-en")
    prefix = hashlib.sha256(form_token.encode("ascii")).hexdigest()[:12]
    print("marker valid-en token-hash12 %s" % prefix)
    status, body = post(
        "/planner/en/submit/", {**VALID, "form_token": form_token})
    shown = "Your preliminary plan (draft)" in body
    good = status == 200 and shown
    print("valid en %s %s plan shown=%s" % (
        status, "PASS" if good else "FAIL", shown))
    if not good:
        ok = False
    end = int(time.time())
    print("window end %s %d" % (stamp(), end))
    print("summary refusals=%d passed=%s valid=%s" % (
        total, "all" if ok else "not all", "1" if good else "0"))
    print("RUN_WINDOW_START=%d" % start)
    print("RUN_WINDOW_END=%d" % end)
    return ok


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "ac2"
    if mode == "ac2":
        ok = ac2()
    elif mode == "run":
        ok = run()
    else:
        print("usage: ac2 | run")
        sys.exit(2)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
