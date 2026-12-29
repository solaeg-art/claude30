"""I-002 TASK-060 AC4: made-up submits with a forged X-Forwarded-For.

On the hosted copy:  python3 /root/i002-t060-forged.py
Run it once. It asks for the planner form through the front door, then sends
made-up plans, each with a different forged documentation-range address, until
one gets the daily-limit message or 11 plans have been shown. It reads the
site name from the server's own settings and never prints it. It prints only
counts, the order and fixed words. It creates made-up plans; it changes no
file and no setting.
"""
import http.client
import re
import sys
import urllib.parse
import urllib.request

ENV_FILE = "/root/nakuru-poultry-platform/deploy/server/.env"
FORGED = ("192.0.2.11 198.51.100.23 203.0.113.37 192.0.2.41 198.51.100.53 "
          "203.0.113.67 192.0.2.71 198.51.100.83 203.0.113.97 192.0.2.101 "
          "198.51.100.113 203.0.113.127").split()
MARKER = "t060q7xk2mvd9rhw4pzs"
# Made-up answers, the same on every submit.
ANSWERS = {"unit": "metres", "length": "20", "width": "12", "budget": "483271.649137",
           "county": "Nakuru", "type_broilers": "on", "broilers": "300",
           "water_source": "borehole", "power": "solar", "warmth": "warm",
           "ground": "flat_dry", "experience": "first_time", "note": MARKER}
SHOWN = "Your preliminary plan (draft)"
LIMITED = "No new plan can start today"
BUSY = "The planner is busy"
PAUSED = "New plans are paused"
MOST_SHOWN = 11
SENT = []  # one entry for each plan submitted, so a STOP says how many went


def stop(words):
    print("STOP", words)
    print("plans sent before this stop:", len(SENT))
    sys.exit(1)


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def site():
    with open(ENV_FILE) as handle:
        for line in handle:
            if line.startswith("SITE_ADDRESS="):
                value = line.split("=", 1)[1].strip()
                if value:
                    return value
    stop("the site name is not in the server's settings")


def main():
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}), NoRedirect)
    base = "https://" + site() + "/planner/en/"

    def fetch(url, data=None, headers={}):
        request = urllib.request.Request(url, data=data, headers=headers)
        try:
            with opener.open(request, timeout=150) as answer:
                return answer.read().decode("utf-8", "replace")
        except urllib.error.HTTPError as error:
            stop("the site answered with status %d" % error.code)
        except (OSError, http.client.HTTPException) as error:
            stop("the request did not get through (%s)" % type(error).__name__)

    order, shown, limited = "", 0, False
    for forged in FORGED:
        form = fetch(base)
        token = re.search(r'name="form_token" value="([0-9a-f]+)"', form)
        if not token or 'type="submit"' not in form:
            stop("the form does not offer to make a plan (switched off or paused)")
        data = urllib.parse.urlencode(dict(ANSWERS, form_token=token.group(1))).encode()
        SENT.append(1)
        page = fetch(base + "submit/", data, {"X-Forwarded-For": forged})
        if SHOWN in page:
            order, shown = order + "S", shown + 1
            if shown >= MOST_SHOWN:
                break
        elif LIMITED in page:
            order, limited = order + "L", True
            break
        else:
            print("order so far:", order or "(none)")
            stop("unexpected answer: %s" % ("busy" if BUSY in page else
                                            "paused" if PAUSED in page else "another page"))
    print("submit order (S = plan shown, L = daily-limit message):", order)
    print("plans shown before the daily-limit message:", shown)
    print("daily-limit messages:", int(limited))
    print("different forged addresses sent:", len(order))
    if limited and 5 <= shown <= 10:
        print("RESULT: PASS (the message came after 5 to 10 shown plans)")
    else:
        print("RESULT: FAIL")


if __name__ == "__main__":
    try:
        main()
    except SystemExit:
        raise
    except Exception as error:  # noqa: BLE001 - an error text can hold the site name
        stop("the program failed (%s)" % type(error).__name__)
