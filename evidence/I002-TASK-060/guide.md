# The short sitting: daily limits on the internet test copy — guide for komy

This sitting is **TASK-060** (building task T-090). You will take a safety copy,
put the newest planner (`c95909a`) on the internet test copy, add one setting,
and then check the two daily limits: the one for a single internet connection
and the wording a farmer sees when it is reached. The planner stays **on**.

**Time:** about **1 to 2 hours** (an estimate, not timed with a person).

| Part | What happens | About |
| --- | --- | --- |
| 1 | Checks, two small programs pasted in, safety copy | 30 minutes |
| 2 | The new version goes on, and is checked | 20 minutes |
| 3 | The daily-limit checks | 35 minutes |
| 4 | Log search and end checks | 15 minutes |

**You need:** your tablet (charged), the DigitalOcean web console, the browser,
your usual sign-in (phone code and authenticator), and **two different internet
connections**.

**Tell the lead before the sitting:**

1. Which **two connections** you will use. Recommended: **first** your Wi-Fi,
   **second** mobile data (your tablet's own SIM, or a phone's hotspot). They
   must be truly different: a hotspot from the same mobile line as the first
   connection is the same connection. If you have only one, say so; the sitting
   then waits for another day.
2. That you can open the planner form and your planner use page in the tablet's
   browser (your saved pages or bookmarks are fine). Do not send the lead any
   address.
3. When you will start. Start early enough: the limit checks must finish before
   **midnight Kenya time**.

**Words used here**

- **Console**: the black typing window on DigitalOcean.
- **Deploy**: putting the new version of the program on the server.
- **Front door**: the small program (Caddy) that receives every visit and passes
  it to the website.
- **Migrate**: the program updating its own database to fit the new version.
- **Setting**: one line in the server's settings file (`app.env`).
- **Stand-in**: a pretend helper on the test copy. It answers instead of the real
  AI or picture company, so nothing is sent outside.
- **Fingerprint** (`sha256`): a short code that changes if a file changes.
- **Log**: the server's diary of what happened.
- **Alert**: a warning the program records for you. On this test copy its email
  is only written to a file on the server and its text message goes to the
  pretend test phones. **Nothing reaches your real email or phone**, so we count
  the alert records instead.
- **Daily limit**: at most 5 new plans a day from one connection, and 60 a day
  for everyone together. The website runs as two halves that count apart, so one
  connection gets its first "no more today" message after 5 to 10 plans.
- **Forged header**: a false "I am really at another address" note added to a
  request. The check shows the website ignores it.

Boxes: **K** = you type in the console. **B** = you do in the browser.
**L** = the lead does it; you just wait.

---

## Rules for the whole sitting

1. **One box at a time.** Paste back only what the box asks. Wait for the lead.
2. **If what you see is not what the box says, stop.** Do not try again, do not
   repair, say what you see and wait.
3. **Never show, paste or type to the lead** a password, a key, a sign-in code,
   any web address or internet address, a **private link** (the last line of a
   plan page), or a log line. No box asks you to.
4. **Screenshots:** first type `clear` in the console and press Enter, then run
   the box. Crop below the last-login line and leave out the browser's address
   bar. Never include the bottom of a plan page. Typed words are just as good.
5. **Made-up data only.** Type only what the answers table says.
6. **The copy is public.** Visitors may use it while you work. Their plans are
   never opened, listed or deleted.
7. **The console's paste problem.** If you see `^[[200~`, or a `>` prompt that
   will not finish: press Enter once, press `Ctrl-C` once, and tell the lead
   before pasting again. The boxes marked **NEVER REPEAT** (the deploy, the
   setting line, the forged-header program, and "switch the planner off") are not
   pasted a second time unless the lead says so.

---

## The answers you type (made up, the same every time)

| Question | English form | Swahili form |
| --- | --- | --- |
| Unit | Metres | Mita |
| Length | 20 | 20 |
| Width | 12 | 12 |
| Budget (KES) | 500000 | 500000 |
| County | Nakuru | Nakuru |
| Tick | **Broilers** only | **Broileri** only |
| How many broilers | 300 | 300 |
| Water source | Borehole | Bomi |
| Power | Solar | Solar |
| How warm the area is | Warm | Kuna joto kidogo |
| What the ground is like | Flat and dry | Tambarare na kavu |
| Have you kept chickens before | First time | Mara ya kwanza |

Digits only: no commas, no spaces, no "KES".

**How to get an empty form for the next plan** (important): on the page you are
on, tap the **language link at the top** (it opens the other language's form),
then tap the **language link at the top** again. On a "no new plan" message page,
tap the link at the top. **Never use Back or reload**: that sends the old plan
again and counts nothing.

---

## Filled in for the sitting

| Item | Value |
| --- | --- |
| Version now | `973f7843eff082a80e30431ab41e93c6dcf072bf` |
| Version after | `c95909a534d5fa3d8cbb4cff21cab62c41db4977` |
| Forged-header program | `i002_t060_forged.py`, sha256 `3889ba6386c57896ca88ee74ee01abfa0f4facfb1d9620c0c764ab044a99748c`, 106 lines, pasted from `forged-part1.txt` and `forged-part2.txt` |
| Search program | `i002_t060_search.py`, sha256 `d87753ddf78087e89db2e36715df45773f877db45e3f75177eeb986019bf75fa`, 135 lines, pasted from `search-part1.txt` to `search-part3.txt` |
| Safety copy | `/root/backups/nakuru-before-task060.dump` |

---

# Part 1 — checks before anything changes

## L1. Has anything else changed? (Lead)

Lead: `scripts/pex/pex.sh check-drift I-002`, and read kenya-poultry `main`.

**What you should see (lead):** `main` is `c95909a`, and since `973f784` only
pull requests 70, 71, 72 and 73.
**Paste back:** nothing from komy.
**If not:** stop (S7).

## K1. Which version is running?

```
cd /root/nakuru-poultry-platform && git rev-parse HEAD && git status --porcelain
```

**What you should see:** `973f7843eff082a80e30431ab41e93c6dcf072bf` and nothing
after it.
**Paste back:** the line, and "clean" or the file names.
**If not:** stop (S11). Do not pull or repair.

## K2. Note the start time

The server keeps this number in a small file, so you never have to retype it.

```
date -u +%FT%TZ; date +%s > /root/i002-t060-start; cat /root/i002-t060-start
```

**What you should see:** a time and a long number.
**Paste back:** both.
**If not:** stop.

## K3. The names of the settings (no values)

```
cd /root/nakuru-poultry-platform/deploy/server && grep -oE '^[A-Za-z_][A-Za-z0-9_]*' .env app.env | sort
```

**What you should see:** lines like `.env:NAME` and `app.env:NAME`, no `=` and no
values, and **no** `app.env:NAKURU_PLANNER_FRONT_DOOR`.
**Paste back:** the list.
**If not:** if that name is already there, tell the lead before going on.

## K4. Settings fingerprints

```
cd /root/nakuru-poultry-platform/deploy/server && wc -l < app.env && sha256sum .env app.env
```

**What you should see:** a line count and two long codes.
**Paste back:** all three lines.
**If not:** stop.

## K5. No AI key and no picture key (names only)

```
cd /root/nakuru-poultry-platform/deploy/server && out=$(cat .env app.env | grep -iE '^[A-Za-z0-9_]*(anthropic|claude|openai|picture|image|api_?key|ai_credential)[A-Za-z0-9_]*=' | awk -F= '{print $1" -> "($2==""?"empty":"HAS A VALUE")}'); if [ -n "$out" ]; then echo "$out"; else echo 'no AI or picture key name'; fi
```

**What you should see:** `no AI or picture key name`. A listed name that shows
`empty` is also fine; tell the lead.
**Paste back:** what it shows (names and the words only).
**If not:** a key name for an AI or picture company that `HAS A VALUE` is a stop
(S12). A switch for a stand-in that has a value is fine if the lead agrees. Never
open or show the value.

## K6. The stand-ins are on

```
cd /root/nakuru-poultry-platform/deploy/server && docker compose exec -T web python manage.py shell -c "from django.conf import settings; from apps.planner import client, picture_status, picture_provider; from apps.planner.views import public_on; print('switch on:', public_on()); print('AI client LIVE:', client.LIVE); print('AI key set:', bool(getattr(settings, 'PLANNER_AI_CREDENTIAL', None))); print('picture key setting holds a value:', 'yes' if str(settings.PLANNER_PICTURE_CREDENTIAL).strip() else 'no'); print('picture stand-in on:', picture_status.standin_switch_on()); print('picture sender:', picture_provider.connector()); print('picture gate:', picture_status.gate())"
```

**What you should see** (a line about "objects imported" is normal):

```
switch on: True
AI client LIVE: False
AI key set: False
picture key setting holds a value: no
picture stand-in on: True
picture sender: standin
picture gate: stand-in
```

**Paste back:** the seven lines.
**If not:** stop (S12). Something could be sent outside.

## K7. Does the site have an IPv6 address record? (yes or no only)

IPv6 is the newer kind of internet address. If the site has one, the limit might
count many visitors as one, so we check first. It prints no address.

```
cd /root/nakuru-poultry-platform/deploy/server && python3 - <<'PY'
import socket
try:
    name = [l.split('=', 1)[1].strip() for l in open('.env') if l.startswith('SITE_ADDRESS=')][0]
    def has(family):
        try:
            found = socket.getaddrinfo(name, 443, family, socket.SOCK_STREAM)
        except socket.gaierror as error:
            if error.errno in (socket.EAI_NONAME, socket.EAI_NODATA, socket.EAI_ADDRFAMILY):
                return 'no'
            raise
        outside = [a for a in found if not a[4][0].startswith(('::ffff:', '127.')) and a[4][0] != '::1']
        return 'yes' if outside else 'only inside this server'
    four, six = has(socket.AF_INET), has(socket.AF_INET6)
    print('IPv4 record:', four)
    print('IPv6 record:', six)
except Exception:
    print('could not tell')
PY
```

**What you should see:** `IPv4 record: yes` and `IPv6 record: no`.
**Paste back:** the two lines.
**If not:** **stop** (S9). Nothing has been changed. The lead brings it to you as
a new question; the sitting does not go on.

## B1. Before: the form and your page

Open the planner form (English). Then open your **planner use page** and sign in
as usual.

**What you should see:** the form has its button (**Get my preliminary plan**)
and no "New plans are paused" text. Your page shows `Exchange rate now: 130.0000
KES for one US dollar (set ...)`. It has **no** line about turning away by a
daily limit yet; the old version does not show one.
**Paste back:** "form has its button", and the exchange rate line.
**If not:** stop. Do not set a rate or change anything.

## K8. Image ids before

"Image" = the packaged program the server runs.

```
cd /root/nakuru-poultry-platform/deploy/server && docker compose images
```

**What you should see:** four rows (caddy, db, web, worker).
**Paste back:** the names and ids.
**If not:** stop.

## K9 and K10. Paste the forged-header program (two parts)

The lead sends you the contents of `forged-part1.txt`, then `forged-part2.txt`.
Paste each as **one block**, in order.

**What you should see:** after each, just a new prompt (no words).
**Paste back:** "part 1 done", then "part 2 done".
**If not:** a `>` that stays means the paste broke (rule 7); the lead has you
start again from part 1.

## K11, K12 and K13. Paste the search program (three parts)

The same way: `search-part1.txt`, `search-part2.txt`, `search-part3.txt`.

**What you should see:** after each, just a new prompt.
**Paste back:** "part N done".
**If not:** as above, start again from search part 1.

## K14. Check both programs

```
sha256sum /root/i002-t060-forged.py /root/i002-t060-search.py; wc -l /root/i002-t060-forged.py /root/i002-t060-search.py
```

**What you should see:**

```
3889ba6386c57896ca88ee74ee01abfa0f4facfb1d9620c0c764ab044a99748c  /root/i002-t060-forged.py
d87753ddf78087e89db2e36715df45773f877db45e3f75177eeb986019bf75fa  /root/i002-t060-search.py
  106 /root/i002-t060-forged.py
  135 /root/i002-t060-search.py
  241 total
```

**Paste back:** all five lines.
**If not:** stop; the lead has you paste that program again from its part 1.
Do not run either program yet.

## K15. Take the safety copy

It copies the main database into one file on the server and prints no data.

```
cd /root/nakuru-poultry-platform/deploy/server && mkdir -p /root/backups && docker compose exec -T db pg_dump -U postgres -d nakuru -Fc > /root/backups/nakuru-before-task060.dump && ls -l /root/backups/nakuru-before-task060.dump && sha256sum /root/backups/nakuru-before-task060.dump && df -h /root | tail -1
```

**What you should see:** a file line with a size well above 0, a long code, a
disk line.
**Paste back:** the file size, the code, the free space ("Avail").
**If not:** stop. No deploy without it.

## K16. Prove the safety copy can be read

The first command reads the whole file; the other two count the tables in it.

```
cd /root/nakuru-poultry-platform/deploy/server && docker compose exec -T db pg_restore -f /dev/null < /root/backups/nakuru-before-task060.dump && echo 'whole file read: yes'; docker compose exec -T db pg_restore --list < /root/backups/nakuru-before-task060.dump | grep -c ' TABLE public '; docker compose exec -T db pg_restore --list < /root/backups/nakuru-before-task060.dump | grep -c ' TABLE public planner_'
```

**What you should see:** `whole file read: yes`, then two numbers: the first
10 or more, the second `25`.
**Paste back:** all three lines.
**If not:** stop. Do not deploy.

> **BREAK POINT A.** You may pause here. The copy still runs the old version; the
> only changes are the two pasted programs, a small time file and the safety
> copy. If more than a day passes, the lead repeats L1 and you repeat K1, K2 and
> K15, K16.

---

# Part 2 — the new version

Do K17 to K21 in one go, without pausing.

## K17. Fetch the new version (the website keeps running the old one)

```
cd /root/nakuru-poultry-platform && GIT_SSH_COMMAND="ssh -i /root/.ssh/github_deploy -o StrictHostKeyChecking=accept-new" git pull --ff-only git@github.com:solaeg-art/kenya-poultry.git main && git rev-parse HEAD
```

**What you should see:** `Updating 973f784..c95909a`, `Fast-forward`, a list of
file names, and as the last line `c95909a534d5fa3d8cbb4cff21cab62c41db4977`.
**Paste back:** the last line.
**If not:** stop at `Permission denied (publickey)`, `Not possible to
fast-forward`, or any other last line. Do not deploy.

## K18. Add the one setting — NEVER REPEAT

It tells the website which program is its front door. The word `caddy` is the
front door's name inside the server, not an internet address. The box adds the
line only if it is not there.

```
cd /root/nakuru-poultry-platform/deploy/server && if grep -q '^NAKURU_PLANNER_FRONT_DOOR=' app.env; then echo 'already there: nothing added'; else [ -n "$(tail -c1 app.env)" ] && echo >> app.env; echo 'NAKURU_PLANNER_FRONT_DOOR=caddy' >> app.env; echo 'added'; fi; grep -c '^NAKURU_PLANNER_FRONT_DOOR=caddy$' app.env; grep -c '^NAKURU_PLANNER_FRONT_DOOR=' app.env; wc -l < app.env
```

**What you should see:** `added`, `1`, `1`, and the K4 line count **plus 1**.
**Paste back:** the four lines.
**If not:** stop. Do not paste it again and do not edit the file.

## K19. Deploy (several minutes) — NEVER REPEAT

This rebuilds the program, updates the main database and restarts the website and
the worker. Visitors see an error page for a short while. The front door is not
restarted.

```
cd /root/nakuru-poultry-platform && SKIP_PULL=1 bash deploy/server/update.sh
```

**What you should see:** a build (a `WARN buildx` line is harmless); two lines
`Applying planner.0020_daily_limit_count... OK` and `Applying
planner.0021_address_turn_away_count... OK`; a `staticfiles.W004` warning is
harmless; containers `Started`/`Running`; finally `Updated.`
**Paste back:** did `Updated.` appear; were both `OK` lines there; any `error` or
`Traceback` (yes or no; do not paste such a line).
**If not:** stop at the first `STOP:`, `Stopped:`, missing `OK` line or "have
changes that are not yet reflected in a migration". The lead decides what happens
next (see "If something goes wrong").

## K20. Update the plan database too (straight away)

```
cd /root/nakuru-poultry-platform/deploy/server && docker compose run --rm -T -e NAKURU_PROCESS=owner web python manage.py migrate --database planner --noinput && date +%s > /root/i002-t060-deploy && cat /root/i002-t060-deploy
```

**What you should see:** the same two lines `Applying
planner.0020...` and `planner.0021...`, each `OK` (this database gets no new
table), and as the last line a long number.
**Paste back:** any `Applying` lines, and the number.
**If not:** an `error` is a stop.

## K21. Versions, services and the database updates

```
cd /root/nakuru-poultry-platform && git rev-parse HEAD && git status --porcelain && cd deploy/server && docker compose ps --format '{{.Service}} {{.State}} {{.Health}}' && docker compose images && docker inspect -f '{{.Name}} since {{.State.StartedAt}}' nakuru-test-web-1 nakuru-test-caddy-1 && docker compose exec -T db psql -U postgres -d nakuru -tAc "SELECT name FROM django_migrations WHERE app='planner' AND name LIKE '002%' ORDER BY name"
```

**What you should see:** `c95909a534d5fa3d8cbb4cff21cab62c41db4977`; caddy,
db (`healthy`), web and worker all `running`; web and worker with a **new** image
id (different from K8), db and caddy the same; the web start time just now and
the caddy start time **older** (from before this sitting); then
`0020_daily_limit_count` and `0021_address_turn_away_count`.
**Paste back:** all of it. The lead keeps the web start time for K31.
**If not:** stop.

## K22. Keys and stand-ins after the deploy

Paste the **same box as K5**, then the **same box as K6**.

**What you should see:** the same as before: no AI or picture key with a value,
and the same seven lines.
**Paste back:** both answers.
**If not:** stop (S12).

## K23. The front-door setting is in use (true or false only)

```
cd /root/nakuru-poultry-platform/deploy/server && docker compose exec -T web python manage.py shell -c "import os; from apps.planner import address_limit; print('setting is the expected name:', os.environ.get('NAKURU_PLANNER_FRONT_DOOR') == 'caddy'); print('front door found:', bool(address_limit._front_door()))"
```

**What you should see:** `setting is the expected name: True` and `front door
found: True`.
**Paste back:** both lines.
**If not:** stop. Do not start the limit checks.

## K24. Alerts and fixed log lines since the start (counts only)

```
cd /root/nakuru-poultry-platform/deploy/server && T=$(cat /root/i002-t060-start) && docker compose exec -T db psql -U postgres -d nakuru -tAc "SELECT v.kind || ': ' || count(a.id) FROM (VALUES ('front-door address missing'),('front-door not found'),('planner_claude_refusal'),('planner_withheld_share'),('planner_not_made_share')) AS v(kind) LEFT JOIN core_alert a ON a.kind = v.kind AND a.at >= to_timestamp($T) GROUP BY v.kind ORDER BY v.kind" -c "SELECT 'alerts of any other kind: ' || count(*) FROM core_alert WHERE at >= to_timestamp($T) AND kind NOT IN ('front-door address missing','front-door not found','planner_claude_refusal','planner_withheld_share','planner_not_made_share')"; echo "missing-address log lines: $(journalctl -q --no-pager -o cat --since @$T CONTAINER_NAME=nakuru-test-web-1 | grep -c 'front-door address missing')"; echo "front-door-not-found log lines: $(journalctl -q --no-pager -o cat --since @$T CONTAINER_NAME=nakuru-test-web-1 | grep -c 'front door cannot be looked up')"
```

**What you should see:** five kinds, each `: 0`; `alerts of any other kind: 0`;
both log-line counts `0`.
**Paste back:** all eight lines.
**If not:** tell the lead. A front-door count above 0 is a stop.

## K25. Wait for the picture maker (about 2 minutes, type nothing)

```
cd /root/nakuru-poultry-platform/deploy/server && sleep 130 && docker compose exec -T web python manage.py shell -c "from apps.planner import pictures; print('picture loop running:', pictures.loop_alive())"
```

**What you should see:** `picture loop running: True`.
**Paste back:** that line.
**If not:** stop.

> **BREAK POINT B.** You may pause here. The new version is on and working.

---

# Part 3 — the daily limits

**From B2 until K31 the website must not be restarted**, because a restart sets
the per-connection counts back to zero. Do not run any "switch" or "update" box
in between, unless it is a stop.

**Switch VPN off.** Put the tablet on your **first** connection (Wi-Fi) and do not
change it until B6 says so. (If the console disconnects when you change
connections later, just open it again.)

## K26. Room and time

```
cd /root/nakuru-poultry-platform/deploy/server && docker compose exec -T db psql -U postgres -d nakuru -tAc "SELECT 'plans started today: ' || COALESCE((SELECT starts FROM planner_dailylimitcount WHERE day = (now() AT TIME ZONE 'Africa/Nairobi')::date), 0)"; TZ=Africa/Nairobi date +'Kenya time: %H:%M'
```

**What you should see:** `plans started today:` a number **30 or less** (usually
0), and a Kenya time **before 22:00**.
**Paste back:** both lines.
**If not:** stop (S8: not a failure). More than 30 means visitors have used much
of today's 60; 22:00 or later is too close to midnight. Go on another day.

## B2. First plan on the first connection

On the **English** form, type the answers and press **Get my preliminary plan**
once. Wait.

**What you should see:** "Your preliminary plan (draft)"; "Your land holds the houses and
the other places for the 300 birds you asked for."; "Your budget of KES 500,000
covers the money needed, even at its high end."; setup cost KES 190,200 /
179,400 / 168,600; and
a **Confirm** button.

**Do not press Confirm yet.** Tap the private link at the very bottom. A small
page with **Open my plan** appears. **Keep this tab open** (call it **tab P**).
Do not screenshot it. Then open a **new tab** with the English form for the next
boxes.
**Paste back:** "plan 1 made, tab P kept".
**If not:** stop. A "no new plan can start" message on this first plan is a stop.

## B3. More plans, until the message (English)

In the new tab make plan after plan with the same answers. After each one, get an
empty form the way described under the answers table. **Count the plans shown,
including plan 1.** Stop at the first message.

**What you should see:** several "Your preliminary plan (draft)" pages, then a
page saying **"No new plan can start today, because the planner has reached its
limit of new plans for the day. Please try again tomorrow."** It comes after **at
least 5 and at most 10** shown plans.

**Read it on the tablet and say** (this is your check of the wording): does it
read as you intended, and does it say plainly that no new plan can start today?
**Paste back:** how many plans were shown before it, and your answer.
**If not:** stop if the message comes after fewer than 5, or if an **11th** plan
is shown, or if you see "The planner is busy" or "New plans are paused".

## B4. The same message in Swahili

Tap the link at the top of the message page (an empty English form), then the
Swahili link at the top. Type the Swahili answers and press the button.

**What you should see:** **"Hakuna mpango mpya unaoweza kuanzishwa leo, kwa
sababu mpangaji amefikia kikomo cha mipango mipya kwa siku. Tafadhali jaribu tena
kesho."** Because the website counts in two halves, you may first get a plan
instead: that is normal; make another from an empty form. In **B3 and B4
together** no more than **10** plans are ever shown.

**Say:** does it read as intended, and does it say plainly that no new plan can
start today?
**Paste back:** your answer, the number of daily-limit messages you have seen in
B3 and B4 together, and the number of plans shown in all.
**If not:** stop if an 11th plan is shown.

(No Swahili plan page needs reading here. If you see one, some English money lines
on it are expected, among them "Below zero because…" and "first year: income
less…".)

## B5. An earlier plan can still be confirmed

Go to **tab P**. Press **Open my plan**, scroll to **Confirm**, press it once.
Wait up to two minutes. Stay on the first connection.

**What you should see:** "Your full plan (draft)".
**Paste back:** "plan 1 became the full plan while limited".
**If not:** stop.

## B6. The second connection

Turn Wi-Fi off and switch to your **second** connection (mobile data or the
hotspot). VPN off. Open the English form (a new tab is fine), type the answers and
press the button **once**.

**What you should see:** "Your preliminary plan (draft)", even though the first
connection is limited.
**Paste back:** "second connection: plan shown".
**If not:** stop. Do not retry. A "no new plan can start" message here means the
two connections are counted as one.

## K27. The forged-header check (from the server itself) — NEVER REPEAT

The server's own console is the third connection. The program makes made-up plans
through the front door, each claiming a different made-up address, and stops at
the first "no new plan" message. You can stay on either connection. Its plans use
their own made-up budget (483271.649137, not the table's 500000): it is an unusual
number, so K32 can search the logs for it.

```
python3 /root/i002-t060-forged.py
```

**What you should see:** `submit order` (S = plan shown, L = message), for example
`SSSSSSL`; `plans shown before the daily-limit message:` a number from **5 to
10**; `daily-limit messages: 1`; `different forged addresses sent:` that number
plus 1; `RESULT: PASS (...)`.
**Paste back:** all of it.
**If not:** `RESULT: FAIL` or a `STOP` line is a stop. Do not run it again, with
**one exception**: if it shows `STOP the request did not get through (...)` (for
example a name or certificate problem) or `STOP the site answered with status`
and a number starting with 3 (the site pointed elsewhere, a "redirect"), **and**
the next line is `plans sent before this stop: 0`, nothing was submitted. Paste
it; after checking, the lead may have you run the box **once more**. A second
`STOP` is a stop.

## B7. Your page shows the turn-aways as a count

Open your planner use page (either connection).

**What you should see:** near the top, `Exchange rate now: 130.0000 ...`. Lower
down, above the tables, these lines:

```
No new plan has been turned away by the daily limit across Kenya.
Turned away by the daily limit for one internet address (East Africa Time).
Each month:
  YEAR-MONTH: N
Each day:
  YEAR-MONTH-DAY: N
```

The dates are this month and today. **N** (the same on both) is the number of
messages you saw in B3 and B4 **plus 1** (the program's). It is a count only, with
no address. The first line is about the limit for everyone together, which nobody
should have reached.
**Paste back:** those lines.
**If not:** tell the lead. A number higher than expected can be a visitor; an
address anywhere on the page is a stop.

## K28. Today's total (a number)

Paste the **same box as K26** again.

**What you should see:** `plans started today:` the K26 number plus the plans you
saw shown in B2, B3, B4 and B6 plus the program's shown number (visitors can add
more).
**Paste back:** the line.
**If not:** tell the lead.

## K29. Alerts again

Paste the **same box as K24**.

**What you should see:** all eight counts `0`, as before.
**Paste back:** all eight lines.
**If not:** tell the lead. A "front-door address missing" count above 0 fails the
check.

## K30. No AI or picture sending

Paste the **same box as K6**.

**What you should see:** the same seven lines.
**Paste back:** them.
**If not:** stop (S12).

## K31. The website was not restarted during the checks

```
docker inspect -f '{{.Name}} since {{.State.StartedAt}} restarts {{.RestartCount}}' nakuru-test-web-1
```

**What you should see:** the same web start time as at K21, and `restarts 0`.
**Paste back:** the line.
**If not:** tell the lead; the limit checks may have to be done again on another
day.

> **BREAK POINT C.** You may pause here. All limit checks are done.

---

# Part 4 — log search and the end

## K32. Search the logs of the whole sitting

The program reads the logs and prints only counts and names, never a log line.

```
python3 /root/i002-t060-search.py
```

**What you should see:** `window:` some minutes; `self-test, the journal is read:
yes`; lines starting `ok` with `0 matches` (among them `ok journal
nakuru-test-web-1` with more than 0 lines); counts of files; `log files that
could not be read: 0`; `--- totals: nothing found`; `RESULT: ZERO MATCHES`.
**Paste back:** the whole output.
**If not:** `MATCHES FOUND` or `STOP` is a stop. Paste the output; delete nothing.

## K33. Crashes since the database update

Only the time since K20 is judged.

```
echo "tracebacks since the database update: $(journalctl -q --no-pager -o cat --since @$(cat /root/i002-t060-deploy) CONTAINER_NAME=nakuru-test-web-1 CONTAINER_NAME=nakuru-test-worker-1 | grep -c -i traceback)"
```

**What you should see:** `0`.
**Paste back:** the line.
**If not:** tell the lead; paste no log line.

## B8 and K34. The planner is still on

B8: open the English form. **What you should see:** the form with its button, not
"The farm planner is not available right now".

K34:

```
cd /root/nakuru-poultry-platform/deploy/server && SA=$(grep '^SITE_ADDRESS=' .env | cut -d= -f2) && curl -s --max-time 15 "https://$SA/planner/en/" | grep -c 'type="submit"'
```

**What you should see:** `1`.
**Paste back:** "form has its button" and the number.
**If not:** tell the lead. Do not switch anything. `0` means this box got no page
with a button to make a plan: the planner is off or new plans are paused, or the
site did not answer.

## K35. Version and image ids at the end

```
cd /root/nakuru-poultry-platform && git rev-parse HEAD && cd deploy/server && docker compose images
```

**What you should see:** `c95909a534d5fa3d8cbb4cff21cab62c41db4977` and the image
ids of K21.
**Paste back:** all of it.
**If not:** tell the lead.

## K36. Only one setting was added

```
cd /root/nakuru-poultry-platform/deploy/server && grep -oE '^[A-Za-z_][A-Za-z0-9_]*' .env app.env | sort && sha256sum .env && grep -v '^NAKURU_PLANNER_FRONT_DOOR=' app.env | sha256sum
```

**What you should see:** the K3 names plus `app.env:NAKURU_PLANNER_FRONT_DOOR`;
the `.env` code of K4; and a code ending `-` that equals the `app.env` code of K4.
**Paste back:** "names: only the one new name" (or what differs), and the two
codes.
**If not:** tell the lead. If you used the switch-off under "If something goes
wrong", `app.env:NAKURU_PLANNER_PUBLIC` is missing from the names and the
`app.env` code differs from K4 on purpose.

## K37. Remove the two programs and the time files

```
rm /root/i002-t060-forged.py /root/i002-t060-search.py /root/i002-t060-start /root/i002-t060-deploy; ls /root/i002-t060-* 
```

**What you should see:** "No such file or directory". The safety copy stays.
**Paste back:** that line.
**If not:** paste what you see.

## K38. End time

```
date -u +%FT%TZ
```

**What you should see:** a time.
**Paste back:** it, and any box you could not do (or "I did every box").
**If not:** tell the lead.

## B9. Your data-owner statement

Say in your words: "Every value I typed came from the answers table, and I saw
nothing that looks like real data."

**What you should see:** nothing; this is your own statement.
**Paste back:** the sentence.
**If not:** if you saw something else, say what, without copying it.

**Done.** Send "Sitting done". Close tab P. **Do not switch the planner off.**
The lead fills in the sitting record.

---

# If something goes wrong

- **Before K17:** stop. Nothing important has changed.
- **After K17 or K18, before K19:** stop. The old version keeps running; the new
  setting is not used by it.
- **After K19 or later:** the safest step is to switch the planner off, **only if
  the lead says so** (NEVER REPEAT):

```
cd /root/nakuru-poultry-platform/deploy/server && sed -i '/^NAKURU_PLANNER_PUBLIC=on$/d' app.env && grep -c '^NAKURU_PLANNER_PUBLIC=' app.env; docker compose up -d --wait --force-recreate web worker
```

  **What you should see:** `0`, then web and worker `Started`/`Healthy` lines; the
  planner page then says "The farm planner is not available right now".

- **Going back to the old version** is only on the lead's **and your** decision.
  The old version has no daily limits; it ignores the two new tables and the new
  setting.

```
cd /root/nakuru-poultry-platform && git reset --keep 973f7843eff082a80e30431ab41e93c6dcf072bf && SKIP_PULL=1 bash deploy/server/update.sh
```

  **What you should see:** `Updated.` and then, with K1's box, the old version.
  Never delete the safety copy.

**Stops that apply:** S1 (a check fails), S4 (any task other than this one would
put a new version on the test copy or change one of its settings), S6 (real data
seen), S7 (main has moved), S8 (you, a second connection or room in today's limit not available:
reported, not a failure), S9 (something the design does not cover, or a defect:
not fixed here), S11 (the copy was changed by someone else), S12 (any sign of a
key, or of a request going to an AI or picture company), S16 and S18 (no change to
the front door or the runbooks here), S17 (a visitor's internet address, or a
count for one address, would be written to a table, file, log, alert, counter,
evidence record or your planner page).
