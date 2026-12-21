# Putting the clearer planner message on the internet test copy — guide for komy

This is the sitting for **I-002 TASK-016** (building task **T-034**). You will put
the newest version on the internet test copy (the hosted DigitalOcean server),
wait for the planner's own check to pass, look at the two budget bands and the
new refusal lines in English and Swahili, send the scripted made-up requests
with the lead, search the logs, and leave the planner **on** exactly as it is
now.

Read it one step at a time. **Do not run several boxes at once.** After each
box, paste back only what the box asks for. The lead checks each answer before
giving you the next step.

You run the console boxes (`K...`) and the browser boxes (`B...`). The boxes
marked **Lead only** are run by the lead from the cloud session, outside the
server; you do not run them. You send screenshots of the browser page and the
terminal output as the boxes ask.

The copy runs `8c5f960` and moves to `1756d3c` by the existing update route.
The planner stays **on** throughout; this sitting does not switch it off.

---

## The five rules for the whole sitting

1. **Never show or paste a password, a key, a console login address or the
   sending machine's internet address.** When you screenshot the console, crop
   to the terminal output: never keep the DigitalOcean page before the terminal
   opens, and never keep a screenshot that shows the console's login address.
   If one is kept by mistake, delete it and take another. The commands below
   print **setting names, counts, statuses, hashes and dates only**; they never
   print `app.env` or `.env` contents. If a command ever shows a value, stop and
   tell the lead — do not copy it.
2. **Made-up data only.** Every plan, answer, marker and token in this sitting
   is made up. If you see anything that looks real, stop and tell the lead.
3. **Only this copy.** Nothing here touches production, another Droplet, the
   repository or your own computer.
4. **A step that is not what the guide says is a stop, not a guess.** Say what
   you see, in words, and wait.
5. **Stopping is safe.** The planner's database is never dropped or renamed.
   `app.env` and `.env` gain no entry and lose none. Visitors' plans are not
   touched and are not counted against the tester. The rollback section at the
   end puts the copy back only if the lead and you decide to.

**The console's paste artefact.** This console once inserted `^[[200~` at the
start of a pasted block and broke the command. If you see those characters, an
unfinished `>` or `<<'PY'` prompt, or a command did not run as written: press
Enter once, press `Ctrl-C` once to leave any unfinished block, clear the line,
and paste the block again from its first line. Never run a half-finished block.
Tell the lead, and treat the interrupted step as not done.

**The planner is already public.** It has been on since TASK-010, with no end
date (your v018 decision); this sitting keeps it on. A visitor may submit on the
copy while you work. Visitors' plans are recorded separately and are never a
failure in this sitting.

---

## What the lead fills in before the sitting

| Item | Value |
| --- | --- |
| The copy's public address | `https://139-59-189-18.sslip.io` — check this is still the address; if not, use the one the lead gives you |
| The platform folder on the server | `/root/nakuru-poultry-platform` |
| The commit before this deploy | `8c5f96020960c0ad9e9f309ce403512e22b3e5a1` (short: `8c5f960`) |
| The commit after this deploy | `1756d3c5e3c9eb47913f6513d4eab1c386cfd8ad` (short: `1756d3c`) |
| GitHub's `main` before and after the sitting | the lead runs `pex.sh check-drift I-002`: main must still be `1756d3c`; if it moved, stop (S7) |
| The expected migrations on the platform database | `farmers.0006_notice_platform_wording` and `planner.0006_limits_check_and_counts` |
| The expected migrations recorded on the planner database | the same two, recorded only; the table listing must still show only `planner_plan` and `django_migrations` |
| The worker's first pass | must show **pass** before any form GET or submit that counts; `release unknown` is expected; times are East Africa Time (EAT) |
| The made-up refusal fixtures | (1) length below, (9) layers not whole, (14) land too small on flat and dry, (17) two failing answers, (18) the removed budget band; each sent in English and Swahili |
| The made-up valid submit | FR-002's example: 10 m by 6 m, Nakuru, KES 200,000 to 500,000, 300 layers, borehole, solar, birds ready to lay, warm, flat and dry, first time |
| The run's plan marker | the plan made by the valid submit has token-hash prefix `f0a7a46cb8b1`; use it to find the run's own plan |
| The lead's program | `i002_t016_lead.py`, sha256 `e18fea476ff9ed8367aa2da7c78a9ef2692696cf072613e9b8cfd000257206bc`, 210 lines |
| The server search program | `i002_t016_search.py`, sha256 `12c50a3039412397bc44ad2e47764da1ac2f1e220866307020dcec76fd0327a0`, 144 lines |
| The log-search terms | `2.6001`, `443.57`, `4471`, `2.4001`, `444.53`, `under_200k` |

The lead runs `pex.sh check-drift I-002` before the sitting and again at the end
(S7). Expected: main is still `1756d3c`.

The tokens and markers in this guide are **made-up test values**, not
credentials. They are safe to type; their log output is still never pasted.

---

# Part 1 — record the before-state (nothing is changed)

## K1. The commit and the tree

```
cd /root/nakuru-poultry-platform && git rev-parse HEAD && git status --porcelain
```

**What you should see:** `8c5f96020960c0ad9e9f309ce403512e22b3e5a1`, then
nothing after it (a clean tree).

**Paste back:** the full commit and "clean" or the file names you see.

**If not:** if the commit is not `8c5f960…`, or files are listed, **stop** (S7
or S9). Do not pull or repair the copy.

## K2. The settings entry names, before

This prints **names only**, never values.

```
cd /root/nakuru-poultry-platform/deploy/server && grep -oE '^[A-Za-z_][A-Za-z0-9_]*' .env app.env | sort
```

**What you should see:** a list of setting names, each with its file (`.env:` or
`app.env:`). Write the list down. The same list must come back at the end.

**Paste back:** the whole list.

## K3. The settings fingerprints, before

```
cd /root/nakuru-poultry-platform/deploy/server && wc -l < app.env && sha256sum .env app.env
```

**What you should see:** the `app.env` line count (about `25`; a blank line is
not a setting) and two `sha256` fingerprints. Write them down. The same line
count and the same two fingerprints must come back at the end.

**Paste back:** the line count and both fingerprints.

## K4. No AI key name, before

```
cd /root/nakuru-poultry-platform/deploy/server && grep -Eo '^[A-Za-z_][A-Za-z0-9_]*' .env app.env | grep -Ei 'anthropic|claude|openai|api_key' || echo 'no AI key name'
```

**What you should see:** `no AI key name`.

**If a name is listed:** stop; do not open it. Report S9.

## K5. The switch, the stand-in and the admins, before

```
cd /root/nakuru-poultry-platform/deploy/server && docker compose exec -T web python manage.py shell -c "from django.conf import settings; from apps.planner import client; from apps.planner.views import public_on; print('switch on:', public_on()); print('client LIVE:', client.LIVE); print('ai credential set:', bool(getattr(settings, 'PLANNER_AI_CREDENTIAL', None))); print('admins:', len(settings.ADMINS))"
```

**What you should see:** `switch on: True`, `client LIVE: False`,
`ai credential set: False`, `admins: 0`.

**Paste back:** the four lines.

**If not:** stop (S9). Do not switch the planner off or change a setting.

## K6. The database container id, before

```
cd /root/nakuru-poultry-platform/deploy/server && docker compose ps -q db
```

**What you should see:** one short container id. Write it down; it should be the
same after the deploy (the database service is not recreated by this move).

**Paste back:** the id.

## K7. The deploy start time

```
date -u +%FT%TZ; date +%s
```

**What you should see:** one UTC time and its epoch number. Write both down as
the **deploy start**. The epoch is used for the log search at the end.

**Paste back:** both lines.

---

# Part 2 — deploy `8c5f960` to `1756d3c`

## K8. The deploy (one line, several minutes)

This is the runbook's own line, unchanged, with the read-only deploy key. It
fast-forwards the copy, applies the host log settings, rebuilds, applies the
platform database changes, restarts web, worker and caddy, and runs the log
clean-up. It ends with `Updated.` Do not paste anything else while it runs.

```
cd /root/nakuru-poultry-platform && GIT_SSH_COMMAND="ssh -i /root/.ssh/github_deploy -o StrictHostKeyChecking=accept-new" git pull --ff-only git@github.com:solaeg-art/kenya-poultry.git main && SKIP_PULL=1 bash deploy/server/update.sh
```

**What you should see:**

- the pull fast-forwards `8c5f960..1756d3c`;
- the host log settings step;
- the build (a `WARN buildx not installed` line is harmless);
- `Applying farmers.0006_notice_platform_wording... OK`;
- `Applying planner.0006_limits_check_and_counts... OK`;
- `staticfiles.W004` may appear; it is harmless;
- web and worker `Started`, caddy `Running`, db `Healthy`;
- the clean-up and finally `Updated.`;
- no `Traceback` and no line saying `error`.

Record the exact time the worker line says `Started` (or the `Updated.` time) as
the start of the **6-minute wait** for the first pass.

**Paste back:** the last 5 lines; whether `Updated.` appeared; whether both
`Applying … OK` lines appeared; whether any line said `error` or `Traceback`
(say "one line said error"; do not paste a line that looks like a secret); and
whether you saw the planner model warning line:

```
Your models in app(s): 'planner' have changes that are not yet reflected in a migration
```

**Stop at the first of these:**

- the planner warning line above appears: **stop** (S9);
- `Permission denied (publickey)`: **stop**; do not try a password or another key;
- `Not possible to fast-forward` / `refusing to merge`: **stop**; do not force;
- a `Stopped:` line from the host step: **stop**; paste it and any `Rewrote` lines;
- a database change fails, or either expected `Applying … OK` line is missing:
  **stop**; paste the last 5 lines (redacted);
- anything else: **stop** at the error; paste the last 5 lines, redacted.

Do not run any later box until the lead has read this paste-back.

## K9. The commit after the deploy

```
cd /root/nakuru-poultry-platform && git rev-parse HEAD
```

**What you should see:** `1756d3c5e3c9eb47913f6513d4eab1c386cfd8ad`.

**If not:** stop (S9).

## K10. The four containers

```
cd /root/nakuru-poultry-platform/deploy/server && docker compose ps
```

**What you should see:** db, web, worker and caddy up; db also `healthy`.

**Paste back:** the four container lines (names and states).

**If a container is not up:** stop (S9).

## K11. The deploy end time — hand this to I-001

```
date -u +%FT%TZ; date +%s
```

**What you should see:** one UTC time and its epoch number. Write both down as
the **deploy end**. This is the point after which I-001's new day 0 falls; the
lead copies this time into I-001. Do not confuse it with the end of the checks.

**Paste back:** both lines.

## K12. The planner database migrate (recorded only)

```
cd /root/nakuru-poultry-platform/deploy/server && docker compose run --rm -T -e NAKURU_PROCESS=owner web python manage.py migrate --database planner --noinput
```

**What you should see:** one `Applying … OK` line for each migration new to the
planner database since `8c5f960`:

```
Applying farmers.0006_notice_platform_wording... OK
Applying planner.0006_limits_check_and_counts... OK
```

Django only records them there; it creates no table, because the routers send
none of them to that database.

**Paste back:** both lines.

**If not:** if either line is missing, or it says `No migrations to apply`, or
an error appears: **stop** (S9).

## K13. The planner database table listing

```
cd /root/nakuru-poultry-platform/deploy/server && docker compose exec -T db psql -U postgres -d nakuru_planner -c '\dt'
```

**What you should see:** exactly two tables: `django_migrations` and
`planner_plan`. The two new count tables belong to the platform database and
must **not** appear here.

**Paste back:** the table list.

**If not:** if another table appears, or an error appears: **stop** (S9). Do not
drop or rename anything.

## K14. The database container id, after

```
cd /root/nakuru-poultry-platform/deploy/server && docker compose ps -q db
```

**What you should see:** the same id as K6. If it differs, record it and tell
the lead; do not repair it by hand. The data volume must still be kept.

**Paste back:** the id and "same" or "different".

---

# Part 3 — wait for the worker's first drift-check pass

The form shows a busy message and new submits are closed until the worker has
checked the new answer-limits copy and written a **pass** record for the new
fingerprint. Every other page answers normally. **Do not count any form GET or
submit toward AC2 to AC4 until this pass is seen.** `release unknown` is
expected: the image has no git data and nothing sets the release name. Times on
the page are EAT.

## B1. Your planner page

Open your planner page in the tablet's browser (`https://139-59-189-18.sslip.io/komy/planner/`,
after your usual sign-in) and reload it. It should show a line like:

```
Limits list check: pass; checked 2026-12-10 15:xx EAT; age 0 h 1 min; release unknown; fingerprint xxxxxxxxxxxx.
```

Do **not** screenshot the sign-in page or the console's login address. If the
line says `fail`, or still says `no current pass`, wait and reload.

## K15. The same status line from the server

Repeat this box every 30 to 60 seconds until it says **pass**:

```
cd /root/nakuru-poultry-platform/deploy/server && docker compose exec -T web python manage.py shell -c "from apps.planner import limitsgate; print(limitsgate.status_text())"
```

**What you should see:** `Limits list check: pass; checked … EAT; age …;
release unknown; fingerprint … .`

**Paste back:** the line each time it changes; when it passes, paste the pass
line once.

**If it says `fail`:** record the line and any `limits list check failed` alert
you received; **stop** and go to the three-option stop route below (S9). Do not
retry or change anything by hand.

**If no pass appears within 6 minutes after the worker's `Started` line:** do
the same: record the line, report S9, and go to the three-option stop route.

## K16. The form returns the form (after the pass)

```
printf 'form '; curl -s -o /dev/null -w '%{http_code}\n' --max-time 15 "https://139-59-189-18.sslip.io/planner/en/"
```

and

```
curl -s --max-time 15 "https://139-59-189-18.sslip.io/planner/en/" | grep -c 'name="form_token"'
```

**What you should see:** `form 200` and `1` (the hidden form token is present,
so this is the form, not the busy message).

**If not:** stop (S9); do not submit anything.

---

# Part 4 — AC2: the two budget bands and T-032's wording (lead only)

The lead runs this from the cloud session, outside the server. It uses no
session and no cookie.

## L1. Create the lead's program (lead only)

Paste this whole block as one block. The first and last lines are the heredoc.

```
cat > /tmp/i002_t016_lead.py <<'PY'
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
PY
```

## L2. Check the lead's program (lead only)

```
sha256sum /tmp/i002_t016_lead.py; wc -l /tmp/i002_t016_lead.py
```

**What you should see:** the full sha256
`e18fea476ff9ed8367aa2da7c78a9ef2692696cf072613e9b8cfd000257206bc` and
`210 /tmp/i002_t016_lead.py`. If either differs, **stop**; do not run it.

## L3. AC2 (lead only)

```
python3 /tmp/i002_t016_lead.py ac2
```

**What you should see (exact):**

```
form en 200
form sw 200
budget values en: k200k_to_500k,over_500k
budget labels en: KES 200,000 to 500,000 | Over KES 500,000
length step en: any
width step en: any
budget values sw: k200k_to_500k,over_500k
budget labels sw: KES 200,000 hadi 500,000 | Zaidi ya KES 500,000
length step sw: any
width step sw: any
front 200
front For helpers: True
front Contact the platform: True
front Contact komy: False
signin 200
signin For helpers: True
signin Contact komy: False
AC2 PASS
```

The exact choices are the option values `k200k_to_500k` and `over_500k`; the
removed `under_200k` value is absent. The English label is `Over KES 500,000`
with a capital O; that is the same choice the criterion names.

**Paste back:** the whole output.

**If any line says `FAIL`,** or a status is not `200`, **stop** (S9). Do not
change the page or the database.

---

# Part 5 — before the scripted run (komy)

The lead's run will send ten refusal submits and one valid submit. Before it
starts, record the planner's own readings.

## K18. The plan count, before

```
cd /root/nakuru-poultry-platform/deploy/server && docker compose exec -T db psql -U postgres -d nakuru_planner -tAc "SELECT count(*) FROM planner_plan"
```

**What you should see:** a number. Write it down.

**Paste back:** the number.

## K19. The plan list, before

This prints **token-hash prefixes only**, never a token.

```
cd /root/nakuru-poultry-platform/deploy/server && docker compose exec -T db psql -U postgres -d nakuru_planner -c "SELECT created_at AT TIME ZONE 'UTC' AS created_utc, left(token_hash,12) AS token_hash12 FROM planner_plan ORDER BY created_at"
```

**What you should see:** the existing plans with their UTC creation times and
12-character token-hash prefixes. Write the list down or screenshot it. Do not
delete any row.

**Paste back:** the list (it contains no secret).

## B2. Your planner page, before

Reload your planner page (`https://139-59-189-18.sslip.io/komy/planner/`) and
screenshot the **Each day (East Africa Time)** table. Write down today's row:

- Asked for
- Refused as not fitting
- Turned away (limits list check failed)
- Validator and engine disagree

**Paste back:** the screenshot, cropped so no sign-in page or console login
address is visible, and the four numbers.

---

# Part 6 — AC3 and AC4: the scripted made-up submits (lead only)

The lead sends these from the cloud session, outside the server. Each request
carries a made-up form token; the program prints only the token's sha256-12
prefix. The run window starts with the first refusal request and ends with the
valid submit.

## L4. Run the scripted submits (lead only)

```
python3 /tmp/i002_t016_lead.py run
```

**What you should see (exact):** the marker lines, then:

```
f1 en 200 PASS lines=2
f1 sw 200 PASS lines=2
f9 en 200 PASS lines=2
f9 sw 200 PASS lines=2
f14 en 200 PASS lines=2
f14 sw 200 PASS lines=2
f17 en 200 PASS lines=3
f17 sw 200 PASS lines=3
f18 en 200 PASS lines=2
f18 sw 200 PASS lines=2
valid en 200 PASS plan shown=True
```

with `summary refusals=10 passed=all valid=1`, and two numbers:

```
RUN_WINDOW_START=<epoch>
RUN_WINDOW_END=<epoch>
```

The marker prefixes the program prints are:

| Marker | sha256-12 of the made-up token |
| --- | --- |
| `f1-en` | `ebfd6f98f3ca` |
| `f1-sw` | `68fad9ee1e78` |
| `f9-en` | `2f0ecf196741` |
| `f9-sw` | `344ab5da931d` |
| `f14-en` | `6e32ebfe670d` |
| `f14-sw` | `a4172803611e` |
| `f17-en` | `741419515a44` |
| `f17-sw` | `98b90ed79b65` |
| `f18-en` | `6622e19bc3fc` |
| `f18-sw` | `2bcc9b6cc8c6` |
| `valid-en` | `f0a7a46cb8b1` |

The `valid-en` prefix `f0a7a46cb8b1` is how the run's own plan is found in the
plan list afterwards.

**The exact refusal lines.** In both languages the page starts with the heading
line, then exactly these lines in this order. No line contains a number the
farmer typed, and no refusal page carries a plan link.

| Fixture | Made-up submitted change | English lines after the heading | Swahili lines after the heading |
| --- | --- | --- | --- |
| (1) length below | length `2.6001`, width 6, layers 300, metres | `Length: must be from 3 to 30 metres.` | `Urefu: lazima uwe kuanzia mita 3 hadi mita 30.` |
| (9) layers not whole | length 10, width 6, layers `443.57` | `Number of layers: must be a whole number from 20 to 5000.` | `Idadi ya tabaka: lazima iwe namba nzima kuanzia 20 hadi 5000.` |
| (14) land too small, flat and dry | length 3, width 6, layers `4471`, metres | `Land size: too small for the house and the other places the plan needs. The smallest land the planner can plan for here is about 8 by 4 metres.` | `Ukubwa wa eneo: ni dogo mno kwa nyumba na sehemu nyingine ambazo mpango unahitaji. Eneo dogo zaidi ambalo mpangaji anaweza kupanga hapa ni takriban mita 8 kwa 4.` |
| (17) two failing answers | length `2.4001`, width 6, layers `444.53` | `Length: must be from 3 to 30 metres.` then `Number of layers: must be a whole number from 20 to 5000.` | `Urefu: lazima uwe kuanzia mita 3 hadi mita 30.` then `Idadi ya tabaka: lazima iwe namba nzima kuanzia 20 hadi 5000.` |
| (18) removed budget band | budget `under_200k`, otherwise valid | `Budget: choose one of the listed budgets.` | `Bajeti: chagua moja ya bajeti zilizoorodheshwa.` |

The heading lines are:

- English: `Some answers do not fit the rules, so the planner makes no plan:`
- Swahili: `Baadhi ya majibu hayafai kwa sheria, hivyo mpangaji hautoi mpango:`

**Paste back:** the whole output, including the two window numbers. Tell komy
`RUN_WINDOW_START`, `RUN_WINDOW_END` and the valid plan prefix
`f0a7a46cb8b1`.

**If any line says `FAIL`,** or a status is not `200`, or the valid plan is not
shown: **stop** (S9). Do not repeat the same submit with the same token and hope
for a different answer.

---

# Part 7 — after the scripted run (komy)

## K20. The plan count, after

```
cd /root/nakuru-poultry-platform/deploy/server && docker compose exec -T db psql -U postgres -d nakuru_planner -tAc "SELECT count(*) FROM planner_plan"
```

**What you should see:** the before count plus the run's one valid plan, plus
any visitor plans made in the window.

**Paste back:** the number.

## K21. The plan list, after

```
cd /root/nakuru-poultry-platform/deploy/server && docker compose exec -T db psql -U postgres -d nakuru_planner -c "SELECT created_at AT TIME ZONE 'UTC' AS created_utc, left(token_hash,12) AS token_hash12 FROM planner_plan ORDER BY created_at"
```

**What you should see:** the before list, plus one row with the prefix
`f0a7a46cb8b1` created inside the run window. Any other new row is a visitor's
plan: record its time and prefix separately; do not touch it.

**Paste back:** the list and the `f0a7a46cb8b1` row's creation time.

**If a refusal's time or count matches a new plan:** stop (S9). A refusal must
never create a plan.

## B3. Your planner page, after

Reload your planner page and screenshot the **Each day (East Africa Time)**
table again. Write down today's row.

**What you should see, compared with B2:**

- **Asked for** rises by **1** (the valid plan);
- **Refused as not fitting** rises by **10** (five fixtures × two languages);
- **Turned away (limits list check failed)** rises by **0**;
- **Validator and engine disagree** rises by **0**.

Any difference beyond those numbers is visitor activity: record it separately,
never as a failure. If a refusal appears to have created a plan or a "requested"
count, that is a failure: stop (S9).

**Paste back:** the screenshot (cropped) and the four numbers.

## K22. The alert outbox, from the run window

Replace the placeholder `RUN_START_EPOCH` with the **number** printed as
`RUN_WINDOW_START` in L4 (for example `1796890123`, not the name).

```
cd /root/nakuru-poultry-platform/deploy/server && docker compose exec -T web python manage.py shell -c "from datetime import datetime, timezone
from apps.core.models import Alert
start = datetime.fromtimestamp(RUN_START_EPOCH, tz=timezone.utc)
rows = Alert.objects.filter(at__gte=start, kind__in=['limits list check failed', 'refusal disagreement'])
print('alerts from run window:', rows.count())
print('kinds:', sorted(rows.values_list('kind', flat=True)))"
```

**What you should see:** `alerts from run window: 0` and `kinds: []`.

**Paste back:** both lines.

**If any such alert exists:** record it and stop (S9); do not delete it.

---

# Part 8 — AC5: the log search and the database log settings (komy)

This is a read-only search. The program prints counts and short sha256 prefixes
only; it never prints a log line, a token, a submitted value or an address.

## K23. Create the search program

Paste this whole block as one block. The first and last lines are the heredoc.

```
cat > /root/t016-search.py <<'PY'
"""I-002 TASK-016 (T-034) log search. Read-only; counts and short hashes only.

Usage on the hosted copy:

    python3 /root/t016-search.py START END "TERM,TERM,..." [DB_NAME]

START and END are epoch seconds: START is the deploy start, END is the end
of AC4. DB_NAME defaults to nakuru-test-db-1. It prints counts and
sha256-12 prefixes only: never a log line, a submitted value, a token, a
sending address or a timestamp's message content.
"""
import datetime
import glob
import gzip
import hashlib
import os
import re
import subprocess
import sys

start = int(sys.argv[1])
end = int(sys.argv[2])
terms = [term for term in sys.argv[3].split(",") if term]
db_name = sys.argv[4] if len(sys.argv) > 4 else "nakuru-test-db-1"
label = {term: hashlib.sha256(term.encode()).hexdigest()[:12] for term in terms}
logs = ("syslog", "kern.log", "ufw.log", "messages")


def iso(epoch):
    return datetime.datetime.fromtimestamp(
        epoch, datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def journal(*extra):
    cmd = ["journalctl", "-q", "--no-pager", "-o", "cat",
           "--since", "@%d" % start, "--until", "@%d" % end] + list(extra)
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True,
                              errors="replace", timeout=900)
        return proc.stdout.splitlines()
    except Exception:
        return []


def lines_of(path):
    opener = gzip.open if path.endswith(".gz") else open
    try:
        with opener(path, "rt", errors="replace") as handle:
            for line in handle:
                yield line
    except Exception:
        return


def scan(lines):
    counts = {term: 0 for term in terms}
    for line in lines:
        for term in terms:
            if term in line:
                counts[term] += 1
    return counts


def show(name, counts):
    hits = {label[term]: count for term, count in counts.items() if count}
    if hits:
        print("MATCH", name, hits)
        return True
    print("ok", name, "0 matches")
    return False


def ts_of(line):
    match = re.match(r"^(\d{4}-\d\d-\d\d[T ]\d\d:\d\d:\d\d)", line)
    if not match:
        return None
    try:
        moment = datetime.datetime.strptime(
            match.group(1).replace(" ", "T"), "%Y-%m-%dT%H:%M:%S")
        return int(moment.replace(tzinfo=datetime.timezone.utc).timestamp())
    except ValueError:
        return None


def hits_of(line):
    return sorted(label[term] for term in terms if term in line)


print("window @%d (%s) .. @%d (%s)" % (start, iso(start), end, iso(end)))
print("db=%s" % db_name)
db_lines = journal("CONTAINER_NAME=" + db_name)
db_bad = 0
for kind in ("ERROR", "WARNING", "STATEMENT", "DETAIL"):
    count = sum(1 for line in db_lines if kind in line)
    db_bad += count
    print("db new-window %s lines: %d" % (kind, count))
bad = show("journal (all)", scan(journal()))
try:
    names = subprocess.run(
        ["docker", "ps", "-a", "--filter",
         "label=com.docker.compose.project=nakuru-test",
         "--format", "{{.Names}}"],
        capture_output=True, text=True, timeout=30).stdout.split()
except Exception:
    names = []
for name in names:
    bad |= show("journal " + name, scan(journal("CONTAINER_NAME=" + name)))
text_files = []
for pattern in ("/var/log/syslog*", "/var/log/kern.log*",
                "/var/log/ufw.log*", "/var/log/messages*"):
    text_files.extend(path for path in glob.glob(pattern) if os.path.isfile(path))
others = []
for base, dirs, files in os.walk("/var/log"):
    if base == "/var/log/journal" or base.startswith("/var/log/journal/"):
        dirs[:] = []
        continue
    for name in files:
        if any(name == log or name.startswith(log + ".") for log in logs):
            continue
        others.append(os.path.join(base, name))
before = inside = undated = 0
for path in sorted(set(text_files) | set(others)):
    for line in lines_of(path):
        if not any(term in line for term in terms):
            continue
        moment = ts_of(line)
        fingerprints = hits_of(line)
        if moment is None:
            undated += 1
            print("UNDATED MATCH", path, "length", len(line.rstrip("\n")),
                  "terms", fingerprints)
        elif start <= moment <= end:
            inside += 1
            print("MATCH INSIDE WINDOW", path, "timestamp", iso(moment),
                  "terms", fingerprints)
        else:
            before += 1
            print("BEFORE WINDOW", path, "timestamp", iso(moment),
                  "terms", fingerprints)
print("before-window lines: %d" % before)
print("inside-window lines: %d" % inside)
print("undated lines: %d" % undated)
print("RESULT:", "STOP" if (bad or inside or undated or db_bad)
      else "ZERO MATCHES IN WINDOW; OTHER LINES REPORTED")
PY
```

## K24. Check the search program

```
sha256sum /root/t016-search.py; wc -l /root/t016-search.py
```

**What you should see:** the full sha256
`12c50a3039412397bc44ad2e47764da1ac2f1e220866307020dcec76fd0327a0` and
`144 /root/t016-search.py`. If either differs, **stop**; do not run it.

## K25. Run the search

Replace the placeholder `DEPLOY_START_EPOCH` with the number from K7 (the
deploy start epoch) and `AC4_END_EPOCH` with the number printed as
`RUN_WINDOW_END` in L4. Use numbers only, not the names. Keep the quoted term
list exactly.

```
python3 /root/t016-search.py DEPLOY_START_EPOCH AC4_END_EPOCH "2.6001,443.57,4471,2.4001,444.53,under_200k" nakuru-test-db-1
```

**What you should see:**

```
db new-window ERROR lines: 0
db new-window WARNING lines: 0
db new-window STATEMENT lines: 0
db new-window DETAIL lines: 0
ok journal (all) 0 matches
ok journal nakuru-test-caddy-1 0 matches
ok journal nakuru-test-db-1 0 matches
ok journal nakuru-test-web-1 0 matches
ok journal nakuru-test-worker-1 0 matches
before-window lines: 0
inside-window lines: 0
undated lines: 0
RESULT: ZERO MATCHES IN WINDOW; OTHER LINES REPORTED
```

The container lines may print in a different order. A `BEFORE WINDOW` line is
**reported, not a stop** (it is dated before the deploy start). A `MATCH`,
`MATCH INSIDE WINDOW`, `UNDATED MATCH`, any `db new-window` count above 0, or
`RESULT: STOP` is a **stop** (S9): do not delete anything; paste the store,
timestamp, tag, length and fingerprints only.

**Paste back:** the whole output (counts and fingerprints only).

## K26. Remove the search program

```
rm /root/t016-search.py
```

**What you should see:** no output.

## K27. The three database log settings

This opens new sessions as `nakuru_web` to the platform and planner databases.

```
cd /root/nakuru-poultry-platform/deploy/server && docker compose exec -T web python manage.py shell -c "from django.db import connections
connections.close_all()
for alias in ('default','planner'):
    with connections[alias].cursor() as cur:
        cur.execute(\"SELECT current_user, current_setting('log_min_messages'), current_setting('log_min_error_statement'), current_setting('log_error_verbosity')\")
        row = cur.fetchone()
        print(alias, 'user=', row[0], 'log_min_messages=', row[1], 'log_min_error_statement=', row[2], 'log_error_verbosity=', row[3])"
```

**What you should see:** two lines (default and planner), each with
`user= nakuru_web`, `log_min_messages= log`, `log_min_error_statement= panic`,
`log_error_verbosity= terse`.

**Paste back:** both lines.

**If any value differs:** stop (S9); do not change a database setting by hand.

---

# Part 9 — AC6: the end state

## K28. The switch is on

```
cd /root/nakuru-poultry-platform/deploy/server && docker compose exec -T web python manage.py shell -c "from apps.planner.views import public_on; print('switch on:', public_on())"
```

**What you should see:** `switch on: True`.

**If not:** stop (S9); do not switch it off.

## K29. The form answers 200

```
curl -s -o /dev/null -w 'form %{http_code}\n' --max-time 15 "https://139-59-189-18.sslip.io/planner/en/"
```

**What you should see:** `form 200`.

## K30. The commit is the refreshed Base-sha

```
cd /root/nakuru-poultry-platform && git rev-parse HEAD
```

**What you should see:** `1756d3c5e3c9eb47913f6513d4eab1c386cfd8ad`.

## K31. The end-of-checks time

```
date -u +%FT%TZ; date +%s
```

**What you should see:** one UTC time and its epoch. This is the end of the
checks, not the deploy end. The deploy end from K11 is the time handed to I-001.

**Paste back:** both lines.

## K32. The settings entry names, after

```
cd /root/nakuru-poultry-platform/deploy/server && grep -oE '^[A-Za-z_][A-Za-z0-9_]*' .env app.env | sort
```

**What you should see:** exactly the same list as K2.

**If one name was added, removed or changed:** stop (AC1, S9).

## K33. The settings fingerprints, after

```
cd /root/nakuru-poultry-platform/deploy/server && wc -l < app.env && sha256sum .env app.env
```

**What you should see:** exactly K3's line count and both fingerprints.

**If not:** stop (AC1, S9).

## K34. No AI key name, after

```
cd /root/nakuru-poultry-platform/deploy/server && grep -Eo '^[A-Za-z_][A-Za-z0-9_]*' .env app.env | grep -Ei 'anthropic|claude|openai|api_key' || echo 'no AI key name'
```

**What you should see:** `no AI key name`.

## K35. The switch, the stand-in and the admins, after

```
cd /root/nakuru-poultry-platform/deploy/server && docker compose exec -T web python manage.py shell -c "from django.conf import settings; from apps.planner import client; from apps.planner.views import public_on; print('switch on:', public_on()); print('client LIVE:', client.LIVE); print('ai credential set:', bool(getattr(settings, 'PLANNER_AI_CREDENTIAL', None))); print('admins:', len(settings.ADMINS))"
```

**What you should see:** `switch on: True`, `client LIVE: False`,
`ai credential set: False`, `admins: 0`.

**If not:** stop (AC1, S9).

## K36. Tell the lead the sitting is done

Send one short message with:

- "Sitting done."
- the commit before (`8c5f960…`) and after (`1756d3c…`);
- the **deploy end** from K11 in UTC and epoch (this is the time for I-001);
- the end-of-checks time from K31;
- `switch on: True`, `form 200`;
- the pass line from K15: pass, checked time in EAT, `release unknown`,
  fingerprint prefix;
- the plan count before and after (K18, K20), the run plan's creation time and
  prefix `f0a7a46cb8b1` (K21), and any visitor plans (times and prefixes);
- your planner page's four counts before and after (B2, B3), with any visitor
  activity recorded separately;
- the alert-outbox count from K22 (expected 0);
- the log-search result from K25 and the settings lines from K27;
- **the planner stays on with no end date; do not switch it off.**

The lead records the result and copies the deploy end time from K11 into I-001
as the point after which its new day 0 falls. **Do not change the copy after
this sitting.**

---

# Stop conditions S1 to S10 (copied from the packet, unchanged)

Execution stops the affected task and reports to the pre-execution lead, with
the evidence, without working around it, when any of these occurs:

- **S1** (reader; DEC-007, ADR-004, RISK-003, RISK-012): after TASK-004, the
  reader still misses a number, finds an extra one or gives a wrong value in any
  sentence of the frozen set f869375 or of TASK-004's new tests, or a form (1)
  to (5) cannot be read without breaking a frozen-set sentence; or the Swahili
  reader of TASK-004 AC6 finds that the delivery map's expected value for "laki
  moja na tano" (105000) is not what the words plainly mean. Not to be worked
  around: no sentence removed, no expected value changed except as TASK-004 AC6
  allows, no form dropped.
- **S2** (the check; FR-003, NFR-006): TASK-007 AC3 shows any bad text shown, or
  more than 1 in 10 good texts withheld, in either language, after the check is
  complete. Stop; the lead takes it to komy (risk-owner). Not to be worked
  around: no text removed from the set, and no threshold relaxed.
- **S3** (CON-001, VER-013): any test or build check present at the original
  base fails, or would pass only if an existing test, helper, fixture, build
  check or other file of the original base outside Prohibited-paths' allowed
  list were changed; or any test that pull requests 15 to 19 added (present at
  Base-sha) fails, or would pass only by weakening what it checks. Existing
  tests of the original base this packet allows to change: only
  test_nothing_outside_the_package_imports_the_reader in
  tests/test_numreader_score.py, as Prohibited-paths (2) states
  (tests/test_numreader_score.py was modified by the merged tasks within that
  allowance). I-002's own test files added after the original base may change
  only as Prohibited-paths states. For TASK-016 the same applies at Base-sha
  1756d3c (as it did for TASK-015 at 593bcaf, TASK-010 at 8c5f960, TASK-011 at
  3d1aca6, TASK-012 at 1edc74c, TASK-013 at b7fd1c8 and TASK-014 at 246c188):
  every test present there that is not I-002's own (I-001's
  tests/test_log_age_job.py, tests/test_log_cleanup.py and
  tests/test_log_limits_deploy.py and pull request 28's tests included) stays
  unchanged and passes; the engine's merged tests (tests/test_planner_plan.py,
  tests/test_planner_rules.py) stay unchanged and pass; other I-002 tests change
  only as Prohibited-paths states for TASK-015. No re-run rule applies (see
  Q-096 under "Accepted non-blocking uncertainties").
- **S4** (ADR-015 v005, RISK-207, VER-211; reworded for komy's allowance E-3 and
  Q-107 (a)): any check of TASK-009 AC2 or AC7 fails with I-002's own lines, the
  line-136 insertion and the two fit blocks within Prohibited-paths (1)(a) and
  (b) at values at or above their floors; or the link, tab or fit cannot be made
  without one of these: a property, selector form, functional pseudo-class,
  media bound or second block that Prohibited-paths (1)(a) or (b) does not list;
  a value below a floor; hiding, rewording or removing anything (the brand
  tagline included); changing any existing line of templates/web/_styles.html;
  changing an I-001 line other than by the single insertion before `</nav>` on
  templates/web/landing.html line 136 (Q-104); adding a line break inside that
  line; or editing a file outside ADR-015 v005's list. Building stops and
  returns to planning; the existing state is not worked around.
- **S5**: any new runtime or test dependency other than Anthropic's Python
  library, any new permission, any new outside service or outbound connection,
  or any change to deploy files, Caddy, the compose file, setup.sh or update.sh
  is needed. One exception, for TASK-013 and TASK-014 only (both done), by
  komy's decisions of 2026-12-09 ("Database setting for all (Recommended)") and
  2026-12-10 ("Merge, then close gap (Recommended)"): the db service's logging
  start-up settings in deploy/server/compose.yaml, within Prohibited-paths'
  allowance for each (for TASK-014: adding `log_min_messages` only); anything
  more there, any non-logging server parameter included, is S5. For TASK-015
  and TASK-016 there is no exception: no deploy file, no new dependency and no
  new outside service (komy's alerts use the platform's existing alert
  function, `alerts.send`, which is not a new integration).
- **S6** (CON-004): any step needs real data, or any copy is found to hold
  anything that is not made up. Within TASK-010's sitting this applies as
  written (AC6). After TASK-010 has passed, plans visitors enter on the hosted
  copy while the planner is on are not S6: komy's v018 data-owner decision
  ("Widened exposure"). TASK-010 has passed (2026-12-10), so in TASK-016's
  sitting visitors' plans are not S6 and are not touched (left to the 30-day
  deletion); every value TASK-016 itself submits is made up.
- **S7**: before TASK-016 starts or at any point during it, `pex.sh check-drift
  I-002` reports that main has moved from Base-sha 1756d3c by anything other
  than the merge of TASK-016's own pull request, if it has one, at the end of
  the task (for example a further I-001 merge, a platform fix, or a pull
  request from outside this packet). Pull requests 15 to 29 are inside Base-sha
  and are not drift. (TASK-010 ran against 8c5f960, and TASK-012 to TASK-015
  under the same rule; their merges, pull requests 25 to 27 and 29, and pull
  request 28 from outside I-002, are the moves the b7fd1c8, 246c188, 8c5f960,
  593bcaf and 1756d3c refreshes recorded.) Reject to readiness rework; the
  slicer assesses the changed paths. Never substitute a SHA.
- **S8** (hosted measurement validity, not a failure): the hosted test copy or
  komy is not available; TASK-010's attempt rule ends invalid. Report to the
  lead; local tasks are unaffected.
- **S9**: the approved design does not say something a criterion needs and no
  delegated choice covers it. Ask through the lead; do not guess.
- **S10** (VER-202, ADR-006, RISK-203): with the planner's thread and timeout
  values present, an existing test fails, a threaded local run of planner and
  platform pages shows a server error, traceback, worker timeout or restart, or
  TASK-010 AC3 or AC4 ends in a failure under its attempt rule. Building stops
  and the lead takes it to komy; SPIKE-004's "yes" was for the platform without
  planner pages.

## Owner's standing rules (copied from the packet, unchanged)

- Made-up data only, everywhere this work builds or tests (CON-004). One
  exception, by komy's v018 data-owner decision: after a successful TASK-010,
  the rule no longer holds for the planner on the hosted test copy while it is
  on ("Widened exposure").
- No SMS-provider, payment, credit-bureau or messaging-app integration (CON-002).
- Every test of the original base stays unchanged except the one named above
  (CON-001, VER-013); I-002's own later tests change only as Prohibited-paths
  allows.
- Nothing is sent to Anthropic; no key exists on any copy (VER-205).
- Production receives each release with the planner switched off (DEC-016); no
  production host exists yet (platform LP-1), so no production deployment is
  part of this slice.

---

# The three-option stop route (if the pass fails or does not appear)

Use this only when K15 shows `fail`, or no pass appears within **6 minutes**
after the worker's `Started` line (the worker's start-up run stops at 5 minutes,
plus a 1-minute margin). Also use it if the pass line appears but the form still
shows the busy message after the pass.

1. **Record and report.** Paste K15's line, the time, the fingerprint prefix and
   any `limits list check failed` alert you received. Tell the lead: this is S9.
2. **Komy chooses one of these three; nothing else is changed on the copy:**
   - **A. Switch the planner off** by the existing guided switch-off route:
     ```
     cd /root/nakuru-poultry-platform/deploy/server && sed -i '/^NAKURU_PLANNER_PUBLIC=on$/d' app.env && grep -c '^NAKURU_PLANNER_PUBLIC=' app.env
     ```
     then
     ```
     cd /root/nakuru-poultry-platform/deploy/server && docker compose up -d --wait --force-recreate web worker
     ```
     then
     ```
     cd /root/nakuru-poultry-platform/deploy/server && curl -s --max-time 15 "https://139-59-189-18.sslip.io/planner/en/" | grep -c 'The farm planner is not available right now'
     ```
     Expected: `0` from the count and `1` from the page.
   - **B. Leave it on with new submits closed** while a fix is prepared: do
     nothing; the form stays on the busy message until a pass. Record this
     choice.
   - **C. Put the copy back on `8c5f960`** by the existing route (packet
     Rollback). If you also want the planner off, use option A first. Then:
     ```
     cd /root/nakuru-poultry-platform && git checkout 8c5f96020960c0ad9e9f309ce403512e22b3e5a1
     ```
     then
     ```
     cd /root/nakuru-poultry-platform && SKIP_PULL=1 SKIP_HOST=1 bash deploy/server/update.sh
     ```
     If `git checkout` refuses, **stop**; never use `--force`. After it, check
     that the four containers are up and the site answers. The migrations are
     not reversed; the two new count tables and the status table stay in the
     platform database (unread by `8c5f960`'s code), and consent notice v2.0
     stays the current notice version in the platform database. The `8c5f960`
     pages again say "komy".
3. **Do not repair by hand, do not pull again, and do not delete anything.**

---

# Rollback notes (for the lead and komy)

Do this only if the lead says so, or if a stop needs the old copy back. **Do not
drop or rename the planner database.** The planner is never switched off by
this sitting unless komy chooses option A above.

- The code rollback is the existing route: `git checkout` the before commit and
  run `SKIP_PULL=1 SKIP_HOST=1 bash deploy/server/update.sh`. The host log
  settings were already applied and are skipped.
- The rollback does not undo the platform database changes already applied by
  `update.sh` (the two new count tables and the status table stay), and it does
  not reverse the migrations. Consent notice v2.0 stays the current notice
  version in the platform database; the `8c5f960` pages again say "komy".
- Visitors' plans are not touched; they delete themselves 30 days after the
  last visit.
- Record what was rolled back and why. If the whole deployment is abandoned,
  the lead decides what else to note; do not delete anything else by hand.

---

# The one-page reminder

| Always paste back | Never paste |
| --- | --- |
| commit identifiers | a password, key or token |
| setting entry **names** | setting values or file contents |
| the `sha256` fingerprints | a line with `=value` |
| counts, status codes, words (`pass`, `on`, `0`) | a log line or a page body |
| file names and dates | the sending machine's address |
| token-hash prefixes (`f0a7a46cb8b1`) | a raw token, a plan id or a plan link |
| the switch state | the console's login address |

The copy's own public address (the one typed at the start) is **not** a secret.
Everything else in the "never paste" column is.

No box in this sitting uses a `]` in a path. If you ever add a path with `]` to
a `curl` command, use `curl -g`; curl otherwise treats the bracket as a glob.

---

# Appendix A — T-034 acceptance criteria (as written)

- **AC1** — Before the deploy and after the sitting, the copy's settings files
  hold no Anthropic or other AI key, the planner client is the stand-in with the
  live client off, and app.env and .env hold exactly the entry names they held
  before the deploy, none changed. [Verification: VER-205. Environment: hosted
  test copy. Fixtures: the entry names recorded before. Tolerance: zero keys;
  zero added, removed or changed entries. Method: inspection by name only,
  guided. Evidence owner: data-owner (komy), with the tester.]
- **AC2** — After the deploy, GET of the Swahili and the English form with no
  session answers 200; the budget band offers exactly "KES 200,000 to 500,000"
  and "over KES 500,000" and no "under KES 200,000"; the length and width inputs
  accept decimals (`step` "any"); and T-032's wording is live (readiness-023
  F-075): the front page holds "For helpers, suppliers, pickup agrovets and the
  platform team." and "Contact the platform" and no longer holds "Contact komy".
  [Verification: VER-001. Environment: hosted test copy behind the unchanged
  Caddy file. Fixtures: none. Tolerance: exact choices; the named strings
  present and absent as stated. Method: HTTP requests from one client outside
  the server. Evidence owner: tester (building team).]
- **AC3** — Made-up submits in both languages for FR-009 fixtures (1) length
  below the range, (9) layers not a whole number, (14) land too small on flat
  and dry ground (3 m by 6 m with the made-up tables), (17) two failing answers
  and (18) the removed budget band sent by a crafted POST, each carrying a
  distinctive made-up marker number, each show, on the response page the client
  receives, the heading line and exactly the lines that fixture lists, in the
  wording entries of the page's language, with numbers equal to the made-up
  copy's limits in the submitted unit, no typed number and no plan link
  (readiness-023 F-072: judged by what the client observes for its own submits);
  copy-wide readings are taken as differences over the run's exact window (first
  to last request): plans created in the window and the counts on komy's page
  (requested, invalid inputs) are compared with the run's own submits, and any
  difference that plan creation times or count timing show is not the run's is
  recorded as visitor activity, never a failure. [Verification: VER-009.
  Environment: hosted test copy with the stand-in. Fixtures: made-up answers and
  markers. Tolerance: exact lines per fixture and language; no plan link on any
  refusal page; no plan or "requested" count that matches a run refusal; visitor
  activity recorded, not failed. Method: HTTP requests from one client outside
  the server; before and after readings over the window, guided. Evidence owner:
  tester (building team).]
- **AC4** — A valid made-up submit (FR-002's example) answers 200 with its plan
  shown, as before the deploy; over the run's window, komy's planner page shows
  the new counts, and the "validator and engine disagree" count rises by 0 for
  the run's submits and "limits list check failed" by 0 after the worker's first
  pass for the new fingerprint (differences seen before that pass, or from
  visitors, are recorded separately, never a failure); komy's alert outbox holds
  no "refusal disagreement" or "limits list check failed" alert from the window.
  [Verification: VER-212. Environment: hosted test copy with the stand-in.
  Fixtures: made-up inputs. Tolerance: plan shown; zero rise attributable to the
  run; zero such alerts. Method: HTTP request and before and after page readings,
  guided. Evidence owner: tester (building team).]
- **AC5** — From the deploy's start to the end of AC4, every container journal
  (web, worker, db, caddy) and every text log under /var/log is searched for the
  distinctive made-up numbers and the crafted choice value AC3 used: zero
  matches; the db container's lines in that window include no ERROR, WARNING,
  STATEMENT or DETAIL line; new sessions as nakuru_web to the planner and
  platform databases read `log_min_error_statement` panic, `log_error_verbosity`
  terse and `log_min_messages` log. [Verification: VER-201. Environment: hosted
  test copy. Fixtures: AC3's values as hash prefixes. Tolerance: zero matches;
  zero such db lines; the three values. Method: log search and read-only database
  query, guided. Evidence owner: tester (building team); inspection by
  data-owner.]
- **AC6** — At the end of the sitting: the planner switch is on and the form
  answers 200; the plan count and the creation times of the plans this sitting
  made are recorded (visitors' plans are not touched and not counted against the
  tester); the commit is the refreshed Base-sha; the deploy's end time in UTC is
  recorded and handed to I-001 as the point after which its new day 0 falls.
  [Verification: VER-014. Environment: hosted test copy. Fixtures: the sitting's
  run records. Tolerance: switch on; commit as expected; times recorded. Method:
  inspection on the copy and HTTP check, guided. Evidence owner: data-owner
  (komy), with the tester.]

---

# Appendix B — TASK-016 contract fields (copied from the packet)

**Outcome:** the hosted copy runs main at the refreshed Base-sha 1756d3c
(TASK-015 merged) by the existing route with the planner left on; its form
offers only the two budget bands; refused made-up submits in both languages show
the heading and exactly the right per-answer lines with no plan and no stand-in
request; a valid made-up submit still gets its plan; no submitted value appears
in any log; settings files gain no entry and hold no AI key; the three database
log settings stay in effect; the deploy's end time is recorded for I-001.

**Migration:** on the default database, farmers.0006_notice_platform_wording
(pull request 28) and planner.0006_limits_check_and_counts (TASK-015: two new
tables, planner_limitscheckstatus for the drift-check status record and
planner_limitscount for the two new counts, and one index); on the planner
database, every migration new since 8c5f960, farmers.0006_notice_platform_wording
and planner.0006_limits_check_and_counts, recorded only, no table created, shown
by the read-only table listing (see In-scope).

**Rollback:** put the copy back on 8c5f960 by the existing route (refusals
stored nothing; the added count columns or tables and the status record table
stay harmless and unread by 8c5f960's code; migrations are not reversed);
consent notice v2.0 stays the current notice version in the platform database,
because the route reverses no migration (and farmers.0006's own reverse keeps
v2.0 once any acceptance points to it), while the 8c5f960 pages again say
"komy"; komy may switch the planner off at any time, guided, as before.

**Documentation:** evidence (the relay record, and docs/evidence/TASK-016-evidence.md
if the task changes a repository file): a pointer to TASK-015's reading record;
the commit before and after; the deploy start and end times; the migrate outputs
and the planner database's table listing; the drift-check status record for the
new fingerprint (pass or fail, time, release) as komy's planner page showed it,
and the wait from restart to the pass; the run window (first and last request of
the scripted run) and any visitor activity seen in it, recorded separately; each
check's requests and results with values as counts or hash prefixes; the log
search terms (hash prefixes) and results; the end state; the time handed to
I-001.
