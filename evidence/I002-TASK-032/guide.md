# Sitting B: the full plan and the pictures on the internet test copy — guide for komy

This one sitting covers **TASK-032** (building task T-083) and **TASK-054**
(T-084). You will take a safety copy, put the newest planner (`139123d`) on the
internet test copy (the DigitalOcean server), set a made-up exchange rate, look
at the full plan and its drawing, practise clearing the picture key setting with
a pretend value, and check the logs. The planner stays **on**.

You need: your tablet (charged, plugged in if you can), the DigitalOcean web
console, the browser, your usual sign-in (phone code and authenticator), about
**3 hours** (with places to pause), and a way to **print or save as PDF** (the
tablet's "Save as PDF" is enough; no printer is needed).

**Words used here**
- **Console**: the black typing window on DigitalOcean.
- **Deploy**: putting the new version of the program on the server.
- **Migrate**: the program updating its own database to fit the new version.
- **Stand-in**: a pretend helper on the test copy. It answers instead of the real
  AI or picture company, so nothing is sent outside.
- **Fingerprint** (`sha256`): a short code that changes if a file changes.
- **Log**: the server's diary of what happened.
- **Marker**: a made-up nonsense word we type, then search the logs for.

Boxes: **K** = you type in the console. **B** = you do in the browser.
**L** = the lead does it from their own computer; you just wait.

---

## Rules for the whole sitting

1. **One box at a time.** Paste back only what the box asks. Wait for the lead.
2. **If what you see is not what the box says, stop.** A stop is a stop: do not
   try again, do not repair, say what you see and wait. This applies to every
   box, also where "If not" is not written.
3. **Never show or paste** a password, a key, a sign-in code, the console's
   login address, the copy's web address, a **private link** (the last line of a
   plan page) or a picture's address. No box asks you to.
4. **Screenshots:** first type `clear` in the console and press Enter, then run
   the box. Crop below the last-login line and leave out the browser's address
   bar. Typed words are just as good as a screenshot.
5. **Made-up data only.** Type only what the fixtures table says.
6. **The copy is public.** Visitors may use it while you work. Their plans are
   never opened, listed or deleted. Extra counts from them are written down
   apart and are not a failure.
7. **The console's paste problem.** If you see `^[[200~`, or a `>` prompt that
   will not finish: press Enter once, press `Ctrl-C` once (the same key pair used
   in the last sitting), and tell the lead before pasting the box again from its
   first line. The deploy box (K12) and the append box (K26) are **never**
   repeated without the lead.

---

## Fixtures (all made up)

**The same for every plan:**

| Question | English form | Swahili form |
| --- | --- | --- |
| Unit | Metres | Mita |
| County | Nakuru | Nakuru |
| Water source | Borehole | Bomi |
| Power | Solar | Solar |
| How warm the area is | Warm | Kuna joto kidogo |
| What the ground is like | Flat and dry | Tambarare na kavu |
| Have you kept chickens before | First time | Mara ya kwanza |
| How the layers start | Birds ready to lay | Kuku wakarabu wa kutaga |

**What differs:**

| Name | Length | Width | Budget (KES) | Tick and type |
| --- | --- | --- | --- | --- |
| **F1** "fits" | 15 | 10 | 400000 | Layers (Tabaka) 100 |
| **F2** mixed | 20 | 12 | 1000000 | Layers (Tabaka) 300 and Broilers (Broileri) 300 |
| **F3** far too small | 3 | 3 | 10000 | Layers (Tabaka) 300 |
| **F4** big flock | 80 | 60 | 10000000 | Layers (Tabaka) 4800 |

Type digits only: no commas, no spaces, no "KES". Do not tick a type the table
does not list, and leave that type's "how they start" on "Choose one".

**Other made-up values**

| Value | Used in |
| --- | --- |
| Exchange rate `130` (KES for one US dollar) | B3 |
| Pretend picture key `REHEARSAL-NOT-A-KEY` (it is not a key) | K26 |

**Markers and tokens (the lead's program uses them; they are typed by nobody
unless the lead box fails)**

| Name | Value | What it is |
| --- | --- | --- |
| M1 | `k5w5jubcttgp2b8x0r6e` | length on a refused form |
| M2 | `rjgzz3a9to08oc5x25fn` | budget on a refused form |
| M3 | `wwk8lld2kuiof9fggyav` | county on a refused form |
| M4 | `bkm9pywz4py75xg9opb7` | water source on the same form |
| M5 | `vaheaqat6l4diexmpbts` | mistyped link, English |
| M6 | `vjuu85ntle53mmh9g91g` | mistyped link, Swahili |
| M7 | `o4gzn78p2z7l8sp7iyox` | a page that does not exist |
| M8 | `l57zb7gsdvmjfieqvlko` | "Open my plan" with no plan |
| M9 | `o9vwgsgcw2iy3dq2utd6` | "Open for help" with no plan |
| M10 | `llzxwf0j2m34s8jtd4x9` | "Show pictures" with no plan |
| M11 | `g98n7l7ta9i5yvy3www3` | a badly formed picture address |
| M12 | `wuojv7u7o32chg8ebs46` | plan link while the website is stopped |
| M13 | `yfijf4a90kclhy1exhah` | picture address while it is stopped |
| M14 | `gv6qtx2jdcyrixp44hlb` | "Delete" with no plan |
| Unknown picture | `d09d1d34e00e8a89b6c26f4eae9aa6f1` | a picture address that was never made |
| Lead's token | the `sha256` of the words `I002-T032-valid` | the lead's one made-up plan |
| Lead's answers | length `10.739162`, width `6.418257`, budget `483271.649` | on the lead's forms |

---

## Filled in by the lead before the sitting

| Item | Value |
| --- | --- |
| Commit now | `4aedfda162c7060d8fceaf153cb6adaf61380595` |
| Commit after | `139123d16b7a89650120e90c98e5e99a7d9d861d` |
| Lead program | `i002_t032_lead.py`, sha256 `2be434712a4b2dcf2da009b4eecb7ce2d0e0573e5440081241f01f41d5e0c9ae`, 226 lines |
| Search program | `i002_t032_search.py`, sha256 `2e67c2c0d0448da1327b403f4b7df41a796ec79f9641aaadd416a824c02c3253`, 184 lines, pasted from `search-part1.txt` to `search-part5.txt` |
| Safety copy | `/root/backups/nakuru-before-task032.dump` |
| Copy's address | **not written here.** You use your own saved address where this guide says `COPY-ADDRESS`. The lead gives it to their program at run time. |
| Big-flock pictures (T-084 question 1) | answered by komy 2026-12-25: "Yes, move it": checked with the first real pictures before launch, still open; here the big flock is viewed with the test picture |

**Read this before starting (known finding).** On a local practice copy the web
front door wrote the address of a request into its log when the website behind
it was stopped. That includes a plan link or picture address. So the check in
K39 to K41 is **expected to find M12 and M13**. That is a real defect: it is
recorded as a failure of that check, not passed. The lead decides before the
sitting whether to run it now or fix it first.

---

# Part 1 — checks before anything changes

## L1. Has anything else changed? (Lead)

Lead: `scripts/pex/pex.sh check-drift I-002` (or read `main` if no clone).

**Expect:** main is `139123d`; since `e9ba68d` only pull requests 63 to 68
(`501bff4`, `1ff3f9e`, `4e60b0a`, `01ad49d`, `0fec947`, `139123d`). Anything
else: **stop** (S7).

## L2. Can the lead reach the copy? (Lead)

```
python3 -I /tmp/i002_t032_lead.py check https://COPY-ADDRESS
```

(Lead: first copy the program to `/tmp` and compare sha256 and line count with
the table above.) **Expect:** `form en 200 PASS`, `form sw 200 PASS`,
`CHECK PASS`.

**If not:** the lead box is replaced by the browser steps at the end
("If a lead box fails").

## K1. Which version is running?

```
cd /root/nakuru-poultry-platform && git rev-parse HEAD && git status --porcelain
```

**You should see:** `4aedfda162c7060d8fceaf153cb6adaf61380595` and nothing after
it. **Paste back:** the line, and "clean" or the file names.
**If not:** stop (S11). Do not pull or repair.

## K2. The names of the settings (no values)

```
cd /root/nakuru-poultry-platform/deploy/server && grep -oE '^[A-Za-z_][A-Za-z0-9_]*' .env app.env | sort
```

**You should see:** lines like `.env:NAME` and `app.env:NAME`, with no `=` and no
values. **Paste back:** the list.

## K3. Settings fingerprints

```
cd /root/nakuru-poultry-platform/deploy/server && wc -l < app.env && sha256sum .env app.env
```

**You should see:** a line count (about 25) and two long codes. They must be the
same at K48. **Paste back:** all three lines.

## K4. No AI key and no picture key

```
cd /root/nakuru-poultry-platform/deploy/server && out=$(cat .env app.env | grep -iE '^[A-Za-z0-9_]*(anthropic|claude|openai|picture|image|api_?key|ai_credential)[A-Za-z0-9_]*=' | awk -F= '{print $1" -> "($2==""?"empty":"HAS A VALUE")}'); if [ -n "$out" ]; then echo "$out"; else echo 'no AI or picture key name'; fi
```

**You should see:** `no AI or picture key name`. **Paste back:** that line.
**If a name is listed:** report only the name and `empty` or `HAS A VALUE`. A
value: stop.

## K5. The switch and the AI stand-in

```
cd /root/nakuru-poultry-platform/deploy/server && docker compose exec -T web python manage.py shell -c "from django.conf import settings; from apps.planner import client; from apps.planner.views import public_on; print('switch on:', public_on()); print('AI client LIVE:', client.LIVE); print('AI key set:', bool(getattr(settings, 'PLANNER_AI_CREDENTIAL', None))); print('admins:', len(settings.ADMINS))"
```

**You should see:** `switch on: True`, `AI client LIVE: False`,
`AI key set: False`, `admins: 0` (a line about "objects imported" is normal).
**Paste back:** those lines.

## K6. The website's waiting time setting

The new version can wait up to two minutes for pictures. This checks the server
already allows a wait of at least 120 seconds. It prints only a count.

```
cd /root/nakuru-poultry-platform/deploy/server && grep -cE '^GUNICORN_CMD_ARGS=.*--timeout[ =](1[2-9]|[2-9][0-9])[0-9]' app.env
```

**You should see:** `1`. **Paste back:** the number.
**If `0`:** stop. Do not deploy.

## K7. Image ids before

"Image" = the packaged program the server runs.

```
cd /root/nakuru-poultry-platform/deploy/server && docker compose images
```

**You should see:** four rows (caddy, db, web, worker). **Paste back:** the names
and ids.

## K8. Sitting start time

```
date -u +%FT%TZ; date +%s
```

**You should see:** a time and a long number. **Write the number down**: you need
it at K38. **Paste back:** both.

## K9. How many plans are stored (a number only)

```
cd /root/nakuru-poultry-platform/deploy/server && docker compose exec -T db psql -U postgres -d nakuru_planner -tAc "SELECT count(*) FROM planner_plan"
```

**You should see:** a number. **Paste back:** it.

## B1. Your planner page before

Open `COPY-ADDRESS/komy/planner/` (sign in as usual). In the table **Each day
(East Africa Time)** read today's row.

**You should see:** six numbers (Asked for, Withheld, Not made, Turned away,
Refused as not fitting, Table errors). If there is no row for today, they are all
0. **Paste back:** the six numbers and the date. No screenshot of the sign-in.

## B2. The "old" plan, made before the deploy

Open `COPY-ADDRESS/planner/en/`. Fill in **F1** and press **Get my preliminary
plan** once. Wait (up to about a minute and a half).

**You should see:** "Your preliminary plan (draft)"; "Your land holds the houses
and the other places for the 100 birds you asked for."; setup cost KES 153,200 /
147,300 / 141,400; a **Confirm** button. **Do not press Confirm.**

Then tap the private link at the very bottom. A small page with **Open my plan**
appears. **Keep this tab open** (you can also bookmark it). We call it **tab P**.
Do not screenshot it.

**Paste back:** "plan made, tab P kept".

## K10. Take the safety copy

It copies the main database into one file on the server and prints no data.

```
cd /root/nakuru-poultry-platform/deploy/server && mkdir -p /root/backups && docker compose exec -T db pg_dump -U postgres -d nakuru -Fc > /root/backups/nakuru-before-task032.dump && ls -l /root/backups/nakuru-before-task032.dump && sha256sum /root/backups/nakuru-before-task032.dump && df -h /root | tail -1
```

**You should see:** a file line with a size well above 0, a long code, a disk
line. **Paste back:** the file size, the code, the free space ("Avail").
**If not:** stop. No deploy without it.

## K11. Prove the safety copy can be read

```
cd /root/nakuru-poultry-platform/deploy/server && docker compose exec -T db pg_restore --list < /root/backups/nakuru-before-task032.dump | grep -c ' TABLE public ' && docker compose exec -T db pg_restore --list < /root/backups/nakuru-before-task032.dump | grep -c ' TABLE public planner_'
```

**You should see:** two numbers: the first 10 or more, the second `5`.
**Paste back:** both. **If not:** stop. Do not deploy.

> **BREAK POINT A.** You may pause here. The copy still runs the old version; the
> only changes are your made-up plan and the safety copy file. Tomorrow is fine
> (keep tab P). If more than a day passes, the lead repeats L1 and K1.

---

# Part 2 — the deploy

Do K12 to K17 in one go. Do not pause between K12 and K14.

## K12. Deploy (several minutes)

```
cd /root/nakuru-poultry-platform && GIT_SSH_COMMAND="ssh -i /root/.ssh/github_deploy -o StrictHostKeyChecking=accept-new" git pull --ff-only git@github.com:solaeg-art/kenya-poultry.git main && SKIP_PULL=1 bash deploy/server/update.sh
```

**You should see:** `4aedfda..139123d`; a build (a `WARN buildx` line is
harmless); ten lines `Applying planner.00NN_... OK` from `0010` to `0019`; a
`staticfiles.W004` warning is harmless; containers `Started`; finally
`Updated.` No line says `Traceback` or `error`.

**Paste back:** did `Updated.` appear; were all ten `OK` lines there; any `error`
or `Traceback` (yes or no, do not paste such a line).

**Stop at the first of:** `Permission denied (publickey)`, `Not possible to
fast-forward`, a `Stopped:` line, a missing `OK` line, or "have changes that are
not yet reflected in a migration".

## K13. The version now

```
cd /root/nakuru-poultry-platform && git rev-parse HEAD
```

**You should see:** `139123d16b7a89650120e90c98e5e99a7d9d861d`. **Paste back:** it.

## K14. Update the plan database too (straight away)

```
cd /root/nakuru-poultry-platform/deploy/server && docker compose run --rm -T -e NAKURU_PROCESS=owner web python manage.py migrate --database planner --noinput
```

**You should see:** the same ten `Applying planner.0010...` to `0019...` lines,
each `OK`. **Paste back:** "ten OK" or what differs.
**If it says `No migrations to apply`, or an error:** stop.

## K15. Tables in the plan database

```
cd /root/nakuru-poultry-platform/deploy/server && docker compose exec -T db psql -U postgres -d nakuru_planner -c '\dt'
```

**You should see:** exactly four names: `django_migrations`, `planner_picture`,
`planner_picturelaunch`, `planner_plan`. **Paste back:** the names.

## K16. Tables in the main database (a number)

```
cd /root/nakuru-poultry-platform/deploy/server && docker compose exec -T db psql -U postgres -d nakuru -tAc "SELECT count(*) FROM information_schema.tables WHERE table_name LIKE 'planner%'" && docker compose exec -T db psql -U postgres -d nakuru -tAc "SELECT name FROM django_migrations WHERE app='planner' ORDER BY id DESC LIMIT 1"
```

**You should see:** `25`, then `0019_pictures`. **Paste back:** both lines.

## K17. Services and image ids after

```
cd /root/nakuru-poultry-platform/deploy/server && docker compose ps && docker compose images
```

**You should see:** db (healthy), web, worker, caddy all up; web and worker have
a **new** image id (different from K7); db and caddy the same.
**Paste back:** the names, states and image ids.

---

# Part 3 — the exchange rate and the first checks

Until the rate is set, new plans cannot start, so go straight on.

## B3. Set the made-up exchange rate

On `COPY-ADDRESS/komy/planner/`, reload. At **Set the exchange rate** type `130`
and press the button.

**You should see:** "The exchange rate is saved; every open amount is re-valued
at it." and "Exchange rate now: 130". No warning about the picture hold.
**Paste back:** those two lines.

## K18. No key holds a value (after the deploy)

Paste the **same box as K4** again.

**You should see:** `no AI or picture key name`. **Paste back:** that line.

## K19. Both stand-ins are on

```
cd /root/nakuru-poultry-platform/deploy/server && docker compose exec -T web python manage.py shell -c "from django.conf import settings; from apps.planner import client, picture_status, picture_provider; from apps.planner.views import public_on; print('switch on:', public_on()); print('AI client LIVE:', client.LIVE); print('AI key set:', bool(getattr(settings, 'PLANNER_AI_CREDENTIAL', None))); print('picture key setting holds a value:', 'yes' if str(settings.PLANNER_PICTURE_CREDENTIAL).strip() else 'no'); print('picture stand-in on:', picture_status.standin_switch_on()); print('picture sender:', picture_provider.connector()); print('picture gate:', picture_status.gate()); print('admins:', len(settings.ADMINS))"
```

**You should see, exactly:**

```
switch on: True
AI client LIVE: False
AI key set: False
picture key setting holds a value: no
picture stand-in on: True
picture sender: standin
picture gate: stand-in
admins: 0
```

**Paste back:** all eight. **If any differs:** stop. Something could be sent
outside.

## K20. Wait for the picture maker (about 2 minutes, type nothing)

```
cd /root/nakuru-poultry-platform/deploy/server && sleep 130 && docker compose exec -T web python manage.py shell -c "from apps.planner import pictures; print('picture loop running:', pictures.loop_alive())"
```

**You should see:** `picture loop running: True`. **Paste back:** that line.

## B4. Confirm the old plan (a "late confirmation")

Go to **tab P**. Press **Open my plan**, scroll to the **Confirm** button and
press it once. Wait up to two minutes.

**You should see:** "Your full plan (draft)" with the same budget check as before
and setup cost KES 153,200 / 147,300 / 141,400; a black band "Picture only..."
and a grey "test picture". **Paste back:** "old plan became the full plan", or
what you see.

**If it says "The planner is busy" or a message that there is no room:** stop.

## K21. The picture money settings match

```
cd /root/nakuru-poultry-platform/deploy/server && docker compose exec -T web python manage.py shell -c "from apps.planner import picture_money; print('picture settings match:', picture_money.settings_match())"
```

**You should see:** `picture settings match: True`. **Paste back:** that line.
**If `False`:** stop. Do **not** run any re-sizing step.

## B5. Your page shows the late confirmation

Reload `COPY-ADDRESS/komy/planner/`.

**You should see:** "Late confirmations this month: 1 passed, 0 turned away."
(higher only if a visitor confirmed an old plan), "Late picture confirmations
this month: 1 given pictures, ..." and "Picture company: gate says stand-in."
**Paste back:** those three lines.

> **BREAK POINT B.** You may pause here. The copy runs the new version, the
> planner is on and works, nothing is half done.

---

# Part 4 — reading the full plan (TASK-032)

For each plan: choose the form's language, fill in the fixture, press the button
once, then press **Confirm** / **Thibitisha** once, and wait (usually a few
seconds, up to two minutes). Say in your own words what you think; the lead
writes it down.

**Some English on Swahili pages is expected**: the money count's own lines. In
this version these also include the feed bag lines ("per 50 kg bag"), the small
notes under the profit rows ("per month from about month ...", "Whole plan, per
month ..."), "When your setup money comes back" sentences and "buying new birds
later". Tell the lead about English anywhere else.

"No reliable published figure was found." under **Rent a ready-built house** is
expected.

## B6. F1 "fits", English

Open `COPY-ADDRESS/planner/en/`, fill in **F1**, make the plan, **Confirm**.

**You should see:** "Your full plan (draft)"; "Your land holds the houses...
100 birds"; "Your budget of KES 400,000 covers the money needed"; setup cost KES
153,200 / 147,300 / 141,400; profit per month KES 6,400 / 8,900 / 10,800.

Read down the whole page. **Say:** do the money items, the profit, the "setup
money comes back" (payback) and "buying new birds" (restock) lines, the renting /
leasing / building comparison, the step-by-step roadmap and the warnings read as
you intended?

**Then:** tap the private link at the bottom and **keep that tab** (bookmark it
too). We call it **tab F1**. You delete this plan later.

**Paste back:** your judgement, and "tab F1 kept".

## B7. The two "none" choices in Swahili

Open `COPY-ADDRESS/planner/sw/`. Open the list **Chanzo cha maji**, look at the
last choice. Then the list **Umeme**, look at its last choice. Choose nothing
from them yet.

**You should see:** "Hakuna chanzo cha maji" (water) and "Hakuna umeme" (power).
**Say:** do they read differently? **Paste back:** yes or no, with the words.

## B8. F2 mixed, Swahili

On the same Swahili form, fill in **F2** (tick **both** Tabaka and Broileri),
make the plan, **Thibitisha**.

**You should see:** "Mpango wako kamili (rasimu)"; "Eneo lako halitoshi ... ndege
600"; "Tabaka: ndege 240 kati ya 300" and the same for Broileri; "Bajeti yako ya
KES 1,000,000 inatosha"; setup cost KES 371,000 / 356,200 / 341,400.

**Say:** do the same things as in B6 read as intended? Keep this page open for
B9. **Paste back:** your judgement.

## B9. The drawing, printed in grey (on the F2 page)

1. Look at **Mchoro wako** (the drawing) on the screen.
2. Scroll to the very bottom once, so all pictures load.
3. Menu (the three dots) → **Share** → **Print**. Choose **Save as PDF**. Open the
   print options (the small arrow) and set **Colour: Black and white**. Press the
   PDF button and save. Open the saved PDF.

**You should see:** the drawing pages in grey.
**If there is no black-and-white choice:** tell the lead; do not guess.

**Say:** (a) is this the drawing to build from? (b) are the sizes readable?
(c) can you tell roof, walls, dwarf wall (the low wall) and ground apart in grey?
(d) does anything on it copy the reference pictures, the Ghanaian plan or your
own example pictures? (the answer should be no)

**Do not send the PDF** (its last page holds the private link). **Paste back:**
your answers to (a) to (d).

## B10. F3 far too small, English, on the screen

New form at `COPY-ADDRESS/planner/en/`, fill in **F3**, make the plan,
**Confirm**.

**You should see:** first thing at the top, in a box: "Your land and money are
not enough; you would need about 166 m² more and about KES 519,600 to 552,400
more." Just above **Setup costs**: "These costs are for the birds you asked for.
Your money does not cover them." In **Your drawing**: "This drawing is for the
birds you asked for. It does not fit your land." and a long house drawn far past
the small land (house 25.0 m, land 3.0 m by 3.0 m).

**Say:** does the "not enough" line come first? Does the money line head the money
part? Does the drawing show the houses running past the land, with that line?
**Paste back:** your judgement.

## B11. F3 printed

On the same page: scroll to the bottom, then **Share → Print → Save as PDF**, and
open the PDF.

**You should see:** page 1 begins with the "not enough" line.
**Say:** does it come first when printed? Is the money line at the head of the
money part? **Do not send the PDF. Paste back:** your answers.

> **BREAK POINT C.** You may pause here. All TASK-032 reading is done.

---

# Part 5 — the pictures (TASK-054)

Start only when the lead has said that Parts 2 to 4 passed.

The "test picture" is the **stand-in**. It is the same for every plan and does not
depend on the number of houses, so it **cannot show how a real picture of a big
flock would look**.

## K22. Picture key and stand-in, by name

Paste the **same box as K19** again.

**You should see:** the same eight lines, among them
`picture key setting holds a value: no`, `picture stand-in on: True`,
`picture gate: stand-in`. **Paste back:** the eight lines.

## B12. Your page shows the gate

Reload `COPY-ADDRESS/komy/planner/`.

**You should see:** "Picture company: gate says stand-in." and "First real sending
time held: not set." **Paste back:** those two lines.

## B13. F4 big flock, English

New form at `COPY-ADDRESS/planner/en/`, fill in **F4** (4800 layers), make the
plan, **Confirm**.

**You should see:** "Your land holds the houses and the other places for the 4800
birds you asked for." (no "figures are for fewer birds" line). Further down, in
this order: the black band "Picture only: not your size or number of birds. Build
from the measured drawing below."; a big **test picture** directly above the
drawing; under it "This picture is an illustration only..."; **Your drawing**;
two more test pictures **below** the drawing. The plan of the land lists "12 ×
Layers house: 29.0 m × 3.0 m" and "2 × Layers house: 28.5 m × 3.0 m".

**Say:** do the band and the two lines read as intended? Does the drawing still
read as the one to build from? **Paste back:** your judgement.

## B14. F4 English printed

Scroll to the bottom and wait for all pictures, then **Share → Print → Save as
PDF** and open it.

**You should see:** the big test picture starts a new page with the band on top,
and the drawing **follows straight after it** (it does not start its own page);
then the house drawing and the plan of the land; then the two small pictures.
Page breaks on the tablet may differ a little from this.

**Say:** does it read well on paper like this? **Do not send the PDF. Paste
back:** your judgement and anything odd about page breaks.

## B15. F4 in Swahili, screen and print

New form at `COPY-ADDRESS/planner/sw/`, fill in **F4**, make the plan,
**Thibitisha**. Then print it as in B14.

**You should see:** "Mpango wako kamili (rasimu)"; black band "Picha tu: si ukubwa
wako wala idadi ya ndege wako. Jenga kutoka kwenye mchoro uliopimwa hapa chini.";
big test picture above **Mchoro wako**; under it "Picha hii ni kielelezo tu...";
two pictures below.

**Say:** as B13 and B14, in Swahili. **Paste back:** your judgement.

> **BREAK POINT D.** You may pause here. Do not pause in the middle of Part 6.

---

# Part 6 — practising: clear the picture key setting (tablet only)

The value used is **pretend** (`REHEARSAL-NOT-A-KEY`). The runbooks (the written
instructions in the project) do not name this setting; the lead records that. The
website restarts three times; visitors may see an error for a few seconds.

Each command below changes only one line of the settings file and never shows it.

## K23. Start time

```
date -u +%FT%TZ
```

**Paste back:** it.

## K24. Clear the setting (first time) and restart

```
cd /root/nakuru-poultry-platform/deploy/server && sed -i '/^NAKURU_PLANNER_PICTURE_CREDENTIAL=/d' app.env; grep -c '^NAKURU_PLANNER_PICTURE_CREDENTIAL=' app.env; docker compose up -d --force-recreate web worker
```

**You should see:** `0`, then web and worker `Started`. **Paste back:** the number
and "Started" or not.

## K25. Read the state: cleared

Paste the **same box as K19** again.

**You should see:** `picture key setting holds a value: no`, `picture gate:
stand-in`, `picture sender: standin`. **Paste back:** those three lines.

## K26. Set the pretend value and restart (run once only)

```
cd /root/nakuru-poultry-platform/deploy/server && [ -z "$(tail -c1 app.env)" ] && echo 'NAKURU_PLANNER_PICTURE_CREDENTIAL=REHEARSAL-NOT-A-KEY' >> app.env; grep -c '^NAKURU_PLANNER_PICTURE_CREDENTIAL=' app.env; docker compose up -d web worker
```

**You should see:** `1`, then web and worker `Recreated` / `Started`.
**Paste back:** the number and "Recreated" or not.
**If `0` or `2`:** stop. Do not paste it again.

## K27. Read the state: set

Paste the **same box as K19** again.

**You should see:** `picture key setting holds a value: yes`, **and still**
`picture gate: stand-in`, `picture sender: standin`. **Paste back:** those three
lines. **If the gate or sender differs:** stop, then do K29 only.

## K28. Wait for the picture maker (about 2 minutes)

Paste the **same box as K20** again.

**You should see:** `picture loop running: True`. **Paste back:** that line.

## B16. A plan while the pretend value is set

New form at `COPY-ADDRESS/planner/en/`, fill in **F1**, make the plan,
**Confirm**.

**You should see:** "Your full plan (draft)" with the **test picture**.
**Paste back:** "test picture shown", or what you see.
**If any other picture appears:** stop.

## K29. Clear the setting again and restart

```
cd /root/nakuru-poultry-platform/deploy/server && sed -i '/^NAKURU_PLANNER_PICTURE_CREDENTIAL=/d' app.env; grep -c '^NAKURU_PLANNER_PICTURE_CREDENTIAL=' app.env; docker compose up -d web worker
```

**You should see:** `0`, then web and worker `Recreated` / `Started`.
**Paste back:** the number and "Recreated" or not.

## K30. Read the state: cleared, and the file as at the start

Paste the **same box as K19**, then the **same box as K3**.

**You should see:** `picture key setting holds a value: no`, `picture gate:
stand-in`; the line count and both codes **the same as at K3**.
**Paste back:** those lines and the three K3 lines.
**If a code differs:** stop.

## K31. End time

```
date -u +%FT%TZ
```

**Paste back:** it, and **say any step you could not do** (or "I did every step").

> **BREAK POINT E.** You may pause here. The picture key setting is empty.

---

# Part 7 — the lead's marker run, and deleting a plan

## L3. The lead's marker run (Lead)

First komy pastes the **same box as K20** again and sees `picture loop running:
True` (the website was restarted in Part 6).

```
python3 -I /tmp/i002_t032_lead.py run https://COPY-ADDRESS
```

The lead makes refused, mistyped and unknown requests, one made-up plan that it
confirms and deletes, and picture addresses (known, unknown, deleted, badly
formed) and "Show pictures" presses.

**Expect:** every line `200 PASS`, then `summary passed=all`. The lead records the
output (it holds no secret). **If any line says `FAIL`:** stop; do not rerun
without the lead deciding.

## B17. Delete your F1 plan

Go to **tab F1** (the one from B6). Press **Open my plan**, scroll down to
**Delete my plan now**, press it, then **Yes, delete my plan now**.

**You should see:** "This link has expired". Now open the bookmark (or reload the
link page) of tab F1: it must show only "This link has expired / Kiungo hiki
kimeisha muda".
**Paste back:** "deleted; link shows only the expired page", or what you see.

---

# Part 8 — searching the logs

The search program reads the logs and prints only counts and names, never a log
line. It is too long for one paste, so it goes in five parts.

## K32 to K36. Paste the five parts

The lead sends you the contents of `search-part1.txt`, then `part2`, and so on up
to `part5`. Paste each as **one block**, in order.

**You should see:** after each part, just a new prompt (no words). A `>` that
stays means the paste broke: rule 7. **Paste back:** "part N done".

## K37. Check the program

```
sha256sum /root/i002-t032-search.py; wc -l /root/i002-t032-search.py
```

**You should see:** `2e67c2c0d0448da1327b403f4b7df41a796ec79f9641aaadd416a824c02c3253` and `184`. **Paste back:** both
lines. **If not:** stop; the lead has you paste again from part 1 (part 1 starts
the file afresh).

## K38. Search 1: the whole sitting

Replace `START` with your number from K8.

```
python3 /root/i002-t032-search.py START
```

**You should see:** `self-test, a real picture key is found: yes`, `self-test,
the journal is read: yes`, lines starting `ok ... 0 matches`, a list headed
"inventory: where the copy logs", `--- totals: nothing found` and
`RESULT: ZERO MATCHES`.

**Paste back:** the whole output.
**If `MATCHES FOUND` or `STOP`:** stop and paste the output; delete nothing. (A
match named `REAL-plan-token` or `plan-link-address` can come from a visitor
during a restart; the lead still records it.)

## K39. Stop the website for a moment

Visitors will see an error until K40. Tell the lead first; do K40 as soon as the
lead says.

```
cd /root/nakuru-poultry-platform/deploy/server && docker compose stop web
```

**You should see:** web `Stopped`. **Paste back:** "stopped".

## L4. Two made-up requests while stopped (Lead)

```
python3 -I /tmp/i002_t032_lead.py stopped https://COPY-ADDRESS
```

**Expect:** `plan link while stopped 502 PASS`, `picture address while stopped 502
PASS`. (502 = "the website behind the front door is not answering".) Whatever the
result, komy does K40 next.

## K40. Start the website again

```
cd /root/nakuru-poultry-platform/deploy/server && docker compose start web
```

**You should see:** web `Started`. **Paste back:** "started". If it does not
start, say so at once.

## K41. Search 2: including the stopped moment

Same command as K38 (same number).

**You should see (expected, the known defect):** `MATCH journal (all)` and `MATCH
journal nakuru-test-caddy-1`, naming `M12`, `M13`, `plan-link-address`,
`picture-address`; every other store `ok`; `RESULT: MATCHES FOUND`.
**Paste back:** the whole output.
**If anything else is named** (another marker, another store, `REAL-...`, an
answer, a company host): say so; the lead records each.

## K42. The database log settings

```
cd /root/nakuru-poultry-platform/deploy/server && docker compose exec -T web python manage.py shell -c "from django.db import connections
connections.close_all()
for alias in ('default','planner'):
    with connections[alias].cursor() as cur:
        cur.execute(\"SELECT current_user, current_setting('log_min_messages'), current_setting('log_min_error_statement'), current_setting('log_error_verbosity')\")
        row = cur.fetchone()
        print(alias, 'user=', row[0], 'log_min_messages=', row[1], 'log_min_error_statement=', row[2], 'log_error_verbosity=', row[3])"
```

**You should see:** two lines, each `user= nakuru_web`, `log_min_messages= log`,
`log_min_error_statement= panic`, `log_error_verbosity= terse`. **Paste back:**
them.

## K43. Crashes since the start (a number)

Replace `START` with your number from K8.

```
journalctl -q --no-pager -o cat --since @START CONTAINER_NAME=nakuru-test-web-1 CONTAINER_NAME=nakuru-test-worker-1 | grep -c -i traceback
```

**You should see:** `0`. **Paste back:** the number. A number above 0 is told to
the lead; paste no log line.

## K44. Remove the search program

```
rm /root/i002-t032-search.py; ls /root/i002-t032-search.py
```

**You should see:** "No such file or directory". **Paste back:** that.

---

# Part 9 — the end

## K45. Plans stored now

Paste the **same box as K9** again.

**You should see:** the K9 number **plus 6** (your plans from B2, B8, B10, B13,
B15 and B16; F1 from B6 and the lead's plan are deleted), plus any visitors'.
**Paste back:** the number.

## B18. Your planner page, at the end

Reload `COPY-ADDRESS/komy/planner/`. Read today's row (both days if you crossed
midnight), this month's row in **Each month**, and the picture lines.

**You should see**, compared with B1:
- **Asked for** up by **16** (8 new plans and 8 Confirms);
- **Refused as not fitting** up by **3** (the lead's);
- **Step 2 plans made** up by **8**;
- Withheld, Not made, Turned away, Table errors: no change;
- "Pictures in ...": **24 requested, 24 made, 0 not made**;
- "Picture budget this month: KES 10000. Picture cost recorded: KES ..." (a
  small made-up figure), "Picture set-asides open", "Free picture room";
- "Picture company: gate says stand-in.";
- **no list of plans** anywhere.

Extra numbers come from visitors; a form you mistyped adds 1 refused.
**Paste back:** the day's numbers, the month's "Step 2 plans made" number, the
"Pictures in" line, the "Picture budget" line, the gate line.

## B19 and K46. The planner is still on

B19: open `COPY-ADDRESS/planner/en/`. **You should see** the form with its button,
**not** "The farm planner is not available right now".

K46:

```
cd /root/nakuru-poultry-platform/deploy/server && SA=$(grep '^SITE_ADDRESS=' .env | cut -d= -f2) && curl -s -o /dev/null -w 'form %{http_code}\n' --max-time 15 "https://$SA/planner/en/"
```

**You should see:** `form 200`. **Paste back:** "form opens" and `form 200`.

## K47. The version and image ids at the end

```
cd /root/nakuru-poultry-platform && git rev-parse HEAD && cd deploy/server && docker compose images
```

**You should see:** `139123d16b7a89650120e90c98e5e99a7d9d861d` and the image ids
of K17. **Paste back:** both.

## K48. Settings unchanged

Paste the **same box as K2**, then the **same box as K3**.

**You should see:** the same names and the same three lines as at the start.
**Paste back:** "same" or what differs.

## K49. End time

```
date -u +%FT%TZ; date +%s
```

**Paste back:** both.

## B20. Your data-owner statement

Say in your words: "Every value I typed came from the fixtures table, and I saw
nothing that looks like real data." If you saw something else, say what.

## K50. Done

Send "Sitting done". The lead fills in the sitting record. You may delete the
bookmarks and the saved PDFs. **Do not switch the planner off.**

---

# If something goes wrong

- **Before K12:** stop. Nothing important has changed.
- **After K12:** the safest step is to switch the planner off, only if the lead
  says so:

```
cd /root/nakuru-poultry-platform/deploy/server && sed -i '/^NAKURU_PLANNER_PUBLIC=/d' app.env && grep -c '^NAKURU_PLANNER_PUBLIC=' app.env; docker compose up -d --wait --force-recreate web worker
```

  **You should see:** `0`, then web and worker `Started`/`Healthy` lines; the
  planner page then says "The farm planner is not available right now".
  Going back to the old version (`4aedfda`) is the lead's and your decision, not a
  step here. Never delete the safety copy.
- **In Part 6:** always finish with K29, so the setting ends empty.
- **If the website is stopped (after K39):** run K40.

**Stops that apply:** S1 (a check fails), S4 (only these two tasks change the
copy), S6 (real data seen), S7 (main has moved), S8 (you or the copy not
available: reported, not a failure), S9 (something the design does not cover, or
a defect: not fixed here), S11 (the copy was changed by someone else), S12 (any
sign of a key, or of a request going to the picture company).

# If a lead box fails (the lead cannot reach the copy)

The lead's forms, Confirm, delete and "Show pictures" presses then cannot be
done; the lead records them as not done (S8). You can still type these into the
browser's address bar, and each must show "This link has expired" (first two) or
a small grey square (the others):

- `COPY-ADDRESS/planner/en/p/vaheaqat6l4diexmpbts/`
- `COPY-ADDRESS/planner/sw/p/vjuu85ntle53mmh9g91g/`
- `COPY-ADDRESS/planner/pic/d09d1d34e00e8a89b6c26f4eae9aa6f1/`
- `COPY-ADDRESS/planner/pic/g98n7l7ta9i5yvy3www3/`

In place of L4 (between K39 and K40), open these two; each shows an error page:

- `COPY-ADDRESS/planner/en/p/wuojv7u7o32chg8ebs46/`
- `COPY-ADDRESS/planner/pic/yfijf4a90kclhy1exhah/`

If L3 did not run, the expected numbers change: K45 is unchanged (plus 6); B18 is
Asked for 14, Refused 0, Step 2 plans 7, pictures 21.
