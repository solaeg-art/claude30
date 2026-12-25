"""I-002 sitting B (TASK-032 and TASK-054) lead's scripted web checks.

Made-up data only. Run from the cloud session, outside the hosted copy. The
copy's address is an argument; it is never stored or printed.

    python3 -I i002_t032_lead.py check   https://ADDRESS
    python3 -I i002_t032_lead.py run     https://ADDRESS
    python3 -I i002_t032_lead.py stopped https://ADDRESS

check:   the two public forms answer.
run:     the marker run, after the deploy and once the exchange rate is set:
         refused submits, mistyped and unmatched links, buttons pressed with
         non-plan tokens, one made-up plan submitted, opened, confirmed, its
         pictures fetched, then deleted; unknown, malformed and deleted picture
         addresses.
stopped: one made-up plan link and one made-up picture address, asked while
         komy has the web process stopped.

It prints status codes, true/false checks and sha256-12 prefixes of the
made-up tokens and markers. It never prints the address, a plan link, a
picture address, a submitted value or a page body.
"""
import hashlib
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone

TIMEOUT = 180
BASE = ""

# Made-up token: the sha256 of a fixed label (64 hex characters).
VALID_TOKEN = hashlib.sha256(b"I002-T032-valid").hexdigest()

# Made-up markers: 20 random letters and digits, no run of 3 digits.
M1 = "k5w5jubcttgp2b8x0r6e"    # length, refused, English
M2 = "rjgzz3a9to08oc5x25fn"    # budget, refused, Swahili
M3 = "wwk8lld2kuiof9fggyav"    # county, refused, English
M4 = "bkm9pywz4py75xg9opb7"    # water source, refused, English
M5 = "vaheaqat6l4diexmpbts"    # mistyped plan link, English
M6 = "vjuu85ntle53mmh9g91g"    # mistyped plan link, Swahili
M7 = "o4gzn78p2z7l8sp7iyox"    # a path under /planner/ that matches nothing
M8 = "l57zb7gsdvmjfieqvlko"    # "Open my plan" with a non-plan token
M9 = "o9vwgsgcw2iy3dq2utd6"    # "Open for help" with a non-plan token
M10 = "llzxwf0j2m34s8jtd4x9"   # "Show pictures" with a non-plan token
M11 = "g98n7l7ta9i5yvy3www3"   # malformed picture address
M12 = "wuojv7u7o32chg8ebs46"   # plan link asked while the web process is stopped
M13 = "yfijf4a90kclhy1exhah"   # picture address asked while it is stopped
M14 = "gv6qtx2jdcyrixp44hlb"   # "Delete my plan now" with a non-plan token
UNKNOWN_PICTURE = "d09d1d34e00e8a89b6c26f4eae9aa6f1"   # shaped like a real one
MARKERS = (M1, M2, M3, M4, M5, M6, M7, M8, M9, M10, M11, M14)

# The made-up valid submit's distinctive answers (they must never reach a log).
VALID = {
    "unit": "metres", "length": "10.739162", "width": "6.418257",
    "budget": "483271.649", "county": "Nakuru",
    "type_layers": "on", "layers": "100",
    "flock_start_layers": "ready_to_lay",
    "water_source": "borehole", "power": "solar", "warmth": "warm",
    "ground": "flat_dry", "experience": "first_time",
}

PLAN_TITLE = "Your preliminary plan (draft)"
STEP2_TITLE = "Your full plan (draft)"
EXPIRED = ("This link has expired", "Kiungo hiki kimeisha muda")
OPEN_BUTTON = "Open my plan"
REFUSED = {"en": "so the planner makes no plan", "sw": "hivyo mpangaji hautoi mpango"}


def stamp():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def h12(text):
    return hashlib.sha256(text.encode("ascii")).hexdigest()[:12]


def call(path, values=None):
    """(status, content type, body bytes). values None is a GET."""
    data = None if values is None else urllib.parse.urlencode(values).encode("ascii")
    try:
        with urllib.request.urlopen(urllib.request.Request(BASE + path, data=data),
                                    timeout=TIMEOUT) as response:
            return response.status, response.headers.get_content_type(), response.read()
    except urllib.error.HTTPError as error:
        return error.code, "", b""
    except Exception as error:  # noqa: BLE001 - the address must not reach the output
        print("  no answer: %s" % type(getattr(error, "reason", error)).__name__)
        return 0, "", b""


def page(path, values=None):
    status, _, body = call(path, values)
    return status, body.decode("utf-8", "replace")


def expired_page(body):
    return EXPIRED[0] in body and EXPIRED[1] in body


def say(label, status, good, extra=""):
    print("%s %s %s%s" % (label, status, "PASS" if good else "FAIL", extra))
    return good


def expired_check(label, path, values=None):
    status, body = page(path, values)
    good = status == 200 and expired_page(body) and not any(m in body for m in MARKERS)
    return say(label, status, good)


def placeholder_check(label, key):
    status, kind, body = call("/planner/pic/%s/" % key)
    return say(label, status, status == 200 and kind == "image/png" and len(body) < 500,
               " placeholder=%s" % (kind == "image/png"))


def check():
    ok = True
    for lang in ("en", "sw"):
        status, body = page("/planner/%s/" % lang)
        ok &= say("form %s" % lang, status, status == 200 and body.count('name="form_token"') == 1)
    print("CHECK", "PASS" if ok else "FAIL")
    return ok


def run():
    print("window start %s %d" % (stamp(), int(time.time())))
    for index, marker in ((1, M1), (2, M2), (3, M3), (4, M4), (5, M5), (6, M6), (7, M7),
                          (8, M8), (9, M9), (10, M10), (11, M11), (14, M14)):
        print("marker M%d hash12 %s" % (index, h12(marker)))
    print("marker valid-token hash12 %s" % h12(VALID_TOKEN))
    ok = True
    for label, lang, change in (("refuse-1", "en", {"length": M1}),
                                ("refuse-2", "sw", {"budget": M2}),
                                ("refuse-3", "en", {"county": M3, "water_source": M4})):
        token = hashlib.sha256(("I002-T032-" + label).encode("ascii")).hexdigest()
        status, body = page("/planner/%s/submit/" % lang, {**VALID, **change, "form_token": token})
        good = status == 200 and REFUSED[lang] in body
        good &= not any(value in body for value in change.values())
        ok &= say("%s %s" % (label, lang), status, good)
    ok &= expired_check("mistyped link en", "/planner/en/p/%s/" % M5)
    ok &= expired_check("mistyped link sw", "/planner/sw/p/%s/" % M6)
    ok &= expired_check("unmatched path", "/planner/en/%s/" % M7)
    ok &= expired_check("open, not a plan", "/planner/en/open/", {"form_token": M8})
    ok &= expired_check("help, not a plan", "/planner/sw/help/", {"form_token": M9})
    ok &= expired_check("show pictures, not a plan", "/planner/en/show/", {"form_token": M10})
    ok &= expired_check("delete, not a plan", "/planner/en/delete/confirm/", {"form_token": M14})
    ok &= placeholder_check("unknown picture address", UNKNOWN_PICTURE)
    ok &= placeholder_check("malformed picture address", M11)

    mine = {"form_token": VALID_TOKEN}
    status, body = page("/planner/en/submit/", {**VALID, **mine})
    good = say("made-up submit", status, status == 200 and PLAN_TITLE in body)
    if not good:
        print("summary passed=not all (stopped at the submit; nothing else was run)")
        return False
    ok &= good
    status, body = page("/planner/en/p/%s/" % VALID_TOKEN)
    ok &= say("its link page", status, status == 200 and OPEN_BUTTON in body)
    status, body = page("/planner/en/open/", mine)
    ok &= say("open it", status, status == 200 and PLAN_TITLE in body)
    status, body = page("/planner/en/help/", mine)
    ok &= say("help view of it", status, status == 200 and PLAN_TITLE in body)
    status, body = page("/planner/en/confirm/", mine)
    ok &= say("confirm it", status, status == 200 and STEP2_TITLE in body)

    keys = []
    for _ in range(12):
        keys = re.findall(r"/planner/pic/([0-9a-f]{32})/", body)
        if len(keys) == 3:
            break
        time.sleep(10)
        status, body = page("/planner/en/show/", mine)
    ok &= say("three pictures on the page", status, len(keys) == 3, " count=%d" % len(keys))
    status, body = page("/planner/en/show/", mine)
    ok &= say("show pictures press", status, status == 200 and STEP2_TITLE in body)
    real = []
    for key in keys:
        status, kind, data = call("/planner/pic/%s/" % key)
        real.append(status == 200 and kind == "image/jpeg" and len(data) > 500)
    ok &= say("known picture addresses", 200 if real else 0, len(real) == 3 and all(real))

    status, body = page("/planner/en/delete/", mine)
    ok &= say("delete, asked", status, status == 200 and "delete/confirm/" in body)
    status, body = page("/planner/en/delete/confirm/", mine)
    ok &= say("delete, confirmed", status, status == 200 and expired_page(body))
    ok &= expired_check("deleted link en", "/planner/en/p/%s/" % VALID_TOKEN)
    ok &= expired_check("deleted link sw", "/planner/sw/p/%s/" % VALID_TOKEN)
    ok &= expired_check("open the deleted plan", "/planner/en/open/", mine)
    ok &= expired_check("show pictures of the deleted plan", "/planner/en/show/", mine)
    for number, key in enumerate(keys, 1):
        ok &= placeholder_check("deleted picture address %d" % number, key)
    print("window end %s %d" % (stamp(), int(time.time())))
    print("summary passed=%s" % ("all" if ok else "not all"))
    return ok


def stopped():
    print("time %s" % stamp())
    print("marker M12 hash12 %s" % h12(M12))
    print("marker M13 hash12 %s" % h12(M13))
    ok = True
    for label, path in (("plan link while stopped", "/planner/en/p/%s/" % M12),
                        ("picture address while stopped", "/planner/pic/%s/" % M13)):
        status, _, _ = call(path)
        ok &= say(label, status, status == 502)
    print("STOPPED", "PASS" if ok else "FAIL")
    return ok


def main():
    global BASE
    modes = {"check": check, "run": run, "stopped": stopped}
    if len(sys.argv) != 3 or sys.argv[1] not in modes or not sys.argv[2].startswith("https://"):
        print("usage: check|run|stopped https://ADDRESS")
        sys.exit(2)
    BASE = sys.argv[2].rstrip("/")
    sys.exit(0 if modes[sys.argv[1]]() else 1)


if __name__ == "__main__":
    main()
