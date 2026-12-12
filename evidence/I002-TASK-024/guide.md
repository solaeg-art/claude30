# Putting the new planner (step 1) on the internet test copy — guide for komy

This is the sitting for **I-002 TASK-024** (building task **T-043**). In one
sitting you will put the finished step 1 planner on the internet test copy (the
hosted DigitalOcean server), take a safety copy of the platform database first,
look at what the new planner shows in English and Swahili, and leave the planner
**on**, exactly as your earlier decision says.

Read it one step at a time. **Do not run several boxes at once.** After each
box, paste back only what the box asks for. The lead checks each answer before
giving you the next step.

You run the console boxes (`K...`) and the browser boxes (`B...`). The boxes
marked **Lead only** (`L...`) are run by the lead from the cloud session,
outside the server; you do not run them. The browser boxes are done on your
tablet.

The copy runs `1756d3c` now and moves to `5407f99` (the merge of TASK-023, the
last piece of step 1) by the existing update route.

**What changes on the copy, in plain words**

- The old planner form (with the two budget bands) is replaced by the new step 1
  form (typed budget, bird types you tick, typed bird numbers).
- Every plan made with the old form is **deleted on purpose**. Their private links
  stop working and answer "This link has expired". This is forward only: a deleted
  plan is not brought back. That is why the safety copy comes first.
- Two old database tables the new planner no longer uses (the limits-list check
  record and its counts) are **dropped** from the platform database. That is also
  forward only, and also why the safety copy comes first.
- One new count table is added (table errors, shown on your planner page).
- The planner stays **on** all the time. The worker's "limits list check" and its
  wait no longer exist, so there is no pass to wait for this time.

**A thing to know before you start: some English on Swahili pages is expected.**
The money count's own lines (the lines beside the money figures, the
"per month from about month ..." notes under the profit rows, the "when your setup
money comes back" sentence, the "buying new birds later" lines and the borrowed
figures note) have **no Swahili yet**. On a Swahili page they show in English.
That is on your end list. It is **expected, not a failure**. Tell the lead if you
see English anywhere else.

---

## The five rules for the whole sitting

1. **Never show or paste a password, a key, a console login address or the
   sending machine's internet address.** When you screenshot the console, crop
   to the terminal output: never keep the DigitalOcean page before the terminal
   opens, and never keep a screenshot that shows the console's login address.
   If one is kept by mistake, delete it and take another. The commands below
   print **setting names, counts, statuses, hashes and dates only**; they never
   print `app.env` or `.env` contents. If a command ever shows a value, stop and
   tell the lead; do not copy it.
2. **Made-up data only.** Every plan, answer, marker and token in this sitting is
   made up. Type only the values in the fixtures table below. If you see anything
   that looks real, stop and tell the lead.
3. **Only this copy.** Nothing here touches production, another Droplet, the
   repository or your own computer.
4. **A step that is not what the guide says is a stop, not a guess.** Say what
   you see, in words, and wait.
5. **Stopping is safe until the deploy box (K13).** Before it, nothing on the copy
   is changed except one made-up old plan and the safety copy file. After it, the
   way back is forward: see "If something goes wrong" near the end.

**The console's paste artefact.** This console once inserted `^[[200~` at the
start of a pasted block and broke the command. If you see those characters, an
unfinished `>` or `<<'PY'` prompt, or a command did not run as written: press
Enter once, press `Ctrl-C` once to leave any unfinished block, clear the line,
and paste the block again from its first line. Never run a half-finished block.
Tell the lead, and treat the interrupted step as not done.

**The planner is already public.** It has been on since TASK-010, with no end
date (your v018 decision); this sitting keeps it on. A visitor may submit on the
copy while you work. Visitors' plans are not part of the sitting and are never a
failure. The only plans this sitting touches are the old ones the release deletes.

**Screenshots and pasting plan pages.** For the plan pages in Part 6, your words
are what is recorded. If you send a screenshot, send only the top part of the
page. **Never screenshot or paste the "private link" line near the bottom of a
plan page**, and never paste a link.

---

## What the lead fills in before the sitting

| Item | Value |
| --- | --- |
| The copy's public address | `https://139-59-189-18.sslip.io` — check this is still the address; if not, use the one the lead gives you |
| The platform folder on the server | `/root/nakuru-poultry-platform` |
| The commit before this deploy | `1756d3c5e3c9eb47913f6513d4eab1c386cfd8ad` (short: `1756d3c`) |
| The commit after this deploy | `5407f9989900c8fe609aaf5b4e06338b7452b819` (short: `5407f99`, TASK-023's merge, pull request 36) |
| Drift check (lead, before and again at the end) | `scripts/pex/pex.sh check-drift I-002`: main is `5407f99`; since `1756d3c` only this packet's seven merges (pull requests 30 to 36, TASK-017 to TASK-023); anything else is drift (S7) |
| The reading of the new lines | komy's end-of-step reading (`docs/end-of-step-reading-2026-12-12.md`): all 14 lines fine, end list confirmed (the lead records this) |
| Migrations the deploy applies on the platform database | `planner.0007_delete_old_shape_plans`, `planner.0008_table_error_count`, `planner.0009_drop_limits_models` |
| The same three on the planner database | recorded there; `0007` deletes the old plans there; the table listing must still show only `planner_plan` and `django_migrations` |
| The safety copy | `/root/backups/nakuru-before-task024.dump` (a copy of the platform database `nakuru`, taken before the deploy) |
| The lead's program | `i002_t024_lead.py`, sha256 `238e61b08f1e28181233a9e101a28a04563325e73d2f479122cc5e46000ce53e`, 253 lines |
| The server search program | `i002_t024_search.py` (a copy of TASK-016's), sha256 `12c50a3039412397bc44ad2e47764da1ac2f1e220866307020dcec76fd0327a0`, 144 lines |
| The made-up old link | the lead's program makes one made-up plan on the old form before the deploy; its token fingerprint (first 12 characters of its hash) is `44ed27f9874d` |
| The made-up valid submit by the lead | its token fingerprint is `e0762038db91` |
| Times | UTC unless the box says EAT (East Africa Time) |

The tokens and markers in this guide are **made-up test values**, not
credentials. They are safe to type; their log output is still never pasted.

---

## The fixtures (all made up)

Five made-up farms. They differ only in the numbers, the bird types and, for the
last one, the water. Everything else is the same for all five, so after the first
one you only change a few things.

**Typing rules:** type digits only. **No commas, no spaces, no "KES"** (the form
does not read "400,000"). Do not tick a bird type that the fixture does not list, and leave the "how they
start" list of a type you do not tick on "Choose one". Do not touch any other box.

**The same for every fixture** (choose these from the lists):

| Question | English form | Swahili form |
| --- | --- | --- |
| Unit | Metres | Mita |
| County | Nakuru | Nakuru |
| Power | Solar | Solar |
| How warm the area is | Warm | Kuna joto kidogo |
| What the ground is like | Flat and dry | Tambarare na kavu |
| Have you kept chickens before | First time | Mara ya kwanza |
| How the layers start (when you tick layers) | Birds ready to lay | Kuku wakarabu wa kutaga |
| Water source (all except F5) | Borehole | Bomi |

**What changes from fixture to fixture:**

| Fixture | Name | Length (m) | Width (m) | Budget (KES) | Tick and type | Water | Cut plan? |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **F1** | "fits" | 15 | 10 | 400000 | Layers (Tabaka): 100 | Borehole | no |
| **F2** | mixed | 20 | 12 | 1000000 | Layers (Tabaka): 300 **and** Broilers (Broileri): 300 | Borehole | **yes: this is the cut plan** |
| **F3** | far too small | 3 | 3 | 10000 | Layers (Tabaka): 300 | Borehole | no |
| **F4** | money short | 15 | 10 | 20000 | Layers (Tabaka): 100 | Borehole | no |
| **F5** | water "none" | 15 | 10 | 400000 | Layers (Tabaka): 100 | None (Hakuna) | no |

F5 is F1 with only the water changed, so you can see what "no water" changes.
F2 is the one that makes a **cut plan** (a plan for fewer birds than you asked
for), so it also runs the money count a second time for the smaller flock.

**The form's order, English and Swahili:**

| English | Swahili |
| --- | --- |
| Unit | Kipimo |
| Length of the space you can build on | Urefu wa eneo unaloweza kujengea |
| Width of the space you can build on | Upana wa eneo unaloweza kujengea |
| Your budget in Kenya shillings (KES) | Bajeti yako kwa shilingi za Kenya (KES) |
| County | Kaunti |
| Bird types you want to keep (tick box, number, and for layers: how they start) | Aina za ndege unaotaka kufuga |
| Water source | Chanzo cha maji |
| Power | Umeme |
| How warm the area is | Jinsi eneo likivyo joto |
| What the ground is like | Hali ya eneo |
| Have you kept chickens before | Je, umewahi kufuga kuku? |

The button is **Get my preliminary plan** / **Nipatie mpango wa awali**.

**The sitting's submits, so the counts can be checked at the end.** You make
**8** plans (F1 English and Swahili, F2 English and Swahili, F3 Swahili, F4
English and Swahili, F5 Swahili). The lead's program adds **1** valid plan and
**3** refused submits. So your planner page should rise by **9** "Asked for" and
**3** "Refused as not fitting" (plus anything visitors do, recorded separately).

**Each plan can take up to about a minute and a half to appear** (the made-up
stand-in answer can be slow). Wait. Do not tap the button twice.

---

# Part 1 — record the before-state (the only change is one made-up old plan)

## L1. The drift check (Lead only)

From the claude30 folder:

```
scripts/pex/pex.sh check-drift I-002
```

**What you should see:** main is `5407f99`; the only commits since `1756d3c` are
this packet's seven merges (pull requests 30 to 36). A merge from I-001 or from
outside the packet is drift: **stop** (S7). If the copy was updated by anyone
since `1756d3c`: **stop** (S11).

**Record in the sitting record:** the result, and the reading status (komy's
end-of-step reading complete, every line fine, S4).

## L2. Two checks before komy starts (Lead only)

1. The AC5 wording note: the packet's AC5 speaks of "two fixed lines"; the merged
   page, by komy's ruling of 2026-12-12 (TASK-020 evidence, item 1), shows **one**
   fixed line on step 1 (the money line) because the drawing's land line moved
   to the drawing (SLICE-010). Confirm with komy that this stands. The guide
   below asks komy about the line the page actually shows.
2. The retired wording keys `layers_only` and `field_budget_band` must not
   appear on any page. If a page shows a refusal band wording line, report it
   (S9); do not work around it.

## K1. The commit and the tree

```
cd /root/nakuru-poultry-platform && git rev-parse HEAD && git status --porcelain
```

**What you should see:** `1756d3c5e3c9eb47913f6513d4eab1c386cfd8ad`, then
nothing after it (a clean tree).

**Paste back:** the full commit and "clean" or the file names you see.

**If not:** if the commit is not `1756d3c…`, or files are listed, **stop** (S11
or S7). Do not pull or repair the copy.

## K2. The settings entry names, before

This prints **names only**, never values.

```
cd /root/nakuru-poultry-platform/deploy/server && grep -oE '^[A-Za-z_][A-Za-z0-9_]*' .env app.env | sort
```

**What you should see:** a list of setting names, each with its file (`.env:` or
`app.env:`). The same list must come back at the end.

**Paste back:** the whole list.

## K3. The settings fingerprints, before

```
cd /root/nakuru-poultry-platform/deploy/server && wc -l < app.env && sha256sum .env app.env
```

**What you should see:** the `app.env` line count (about `25`; a blank line is
not a setting) and two `sha256` fingerprints. The same line count and the same two
fingerprints must come back at the end.

**Paste back:** the line count and both fingerprints.

## K4. No Claude key and no picture key holds a value, before

This reads **by name only**. It prints a name and the words `empty` or
`HAS A VALUE`; it never prints the value.

```
cd /root/nakuru-poultry-platform/deploy/server && out=$(cat .env app.env | grep -iE '^[A-Za-z0-9_]*(anthropic|claude|openai|picture|image|api_?key|ai_credential)[A-Za-z0-9_]*=' | awk -F= '{print $1" -> "($2==""?"empty":"HAS A VALUE")}'); if [ -n "$out" ]; then echo "$out"; else echo 'no AI or picture key name'; fi
```

**What you should see:** `no AI or picture key name`.

**If a name is listed:** do not open it. Report the name and the word `empty` or
`HAS A VALUE` only. A listed name that is **not** an AI-credential name (for
example a setting about picture addresses added later) is **reported, not a
failure**, as long as it is `empty` or the lead agrees. A name that is an AI
credential holding a value is a stop (S9).

## K5. The switch, the stand-in and the admins, before

```
cd /root/nakuru-poultry-platform/deploy/server && docker compose exec -T web python manage.py shell -c "from django.conf import settings; from apps.planner import client; from apps.planner.views import public_on; print('switch on:', public_on()); print('client LIVE:', client.LIVE); print('ai credential set:', bool(getattr(settings, 'PLANNER_AI_CREDENTIAL', None))); print('admins:', len(settings.ADMINS))"
```

**What you should see:** `switch on: True`, `client LIVE: False` (the stand-in is
on), `ai credential set: False`, `admins: 0`.

**Paste back:** the four lines.

**If not:** stop (S9). Do not switch the planner off or change a setting.

## K6. The database container id, before

```
cd /root/nakuru-poultry-platform/deploy/server && docker compose ps -q db
```

**What you should see:** one short container id. It should be the same after the
deploy (the database service is not recreated by this move).

**Paste back:** the id.

## K7. The image ids, before

```
cd /root/nakuru-poultry-platform/deploy/server && docker compose images
```

**What you should see:** a short table of the four services with their image
names and ids. This is recorded as the "before" image ids.

**Paste back:** the table (names and ids only).

## K8. The sitting start time

```
date -u +%FT%TZ; date +%s
```

**What you should see:** one UTC time and its epoch number. Write both down as
the **sitting start**. The epoch is used for the log search at the end.

**Paste back:** both lines.

## L3. Check the lead's program (Lead only)

From the claude30 folder:

```
cp evidence/I002-TASK-024/i002_t024_lead.py /tmp/i002_t024_lead.py && sha256sum /tmp/i002_t024_lead.py && wc -l /tmp/i002_t024_lead.py
```

**What you should see:** the full sha256
`238e61b08f1e28181233a9e101a28a04563325e73d2f479122cc5e46000ce53e` and
`253 /tmp/i002_t024_lead.py`. If either differs, **stop**; do not run it.

## L4. Make the made-up old link (Lead only)

The copy still runs `1756d3c`, so this uses the **old** form. It makes one made-up
plan in the old shape and checks its private link is alive. It prints the token's
fingerprint only.

```
python3 -I /tmp/i002_t024_lead.py before
```

**What you should see (exact):**

```
old form en 200 budget_band field: True
old plan submit 200 plan shown=True token-hash12 44ed27f9874d
old link page 200 alive=True
BEFORE PASS
```

**Record:** the output (it holds no secret). If anything differs, **stop** (S9);
do not repeat the submit with the same token.

## K9. The plan count of the old shape, before

Every plan on the copy now is in the old shape. This counts them (your made-up
old plan included, so the number is at least 1).

```
cd /root/nakuru-poultry-platform/deploy/server && docker compose exec -T db psql -U postgres -d nakuru_planner -tAc "SELECT count(*) FROM planner_plan"
```

**What you should see:** a number of 1 or more. Write it down.

**Paste back:** the number.

## K10. The two old tables, before

This lists table **names** only, on the platform database. Two old planner tables
(the limits-list check) should exist now; the new table should not.

```
cd /root/nakuru-poultry-platform/deploy/server && docker compose exec -T db psql -U postgres -d nakuru -tAc "SELECT table_name FROM information_schema.tables WHERE table_name IN ('planner_limitscount','planner_limitscheckstatus','planner_tableerrorcount') ORDER BY 1"
```

**What you should see:** `planner_limitscheckstatus` and `planner_limitscount`
(two lines); no `planner_tableerrorcount`.

**Paste back:** the lines.

---

# Part 2 — the safety copy of the platform database comes first

## K11. Take the safety copy

This writes a copy of the platform database `nakuru` into one file on the server.
It prints the file's size and fingerprint and the free disk space; it prints no
data. Nothing in the database changes.

```
cd /root/nakuru-poultry-platform/deploy/server && mkdir -p /root/backups && docker compose exec -T db pg_dump -U postgres -d nakuru -Fc > /root/backups/nakuru-before-task024.dump && ls -l /root/backups/nakuru-before-task024.dump && sha256sum /root/backups/nakuru-before-task024.dump && df -h /root | tail -1
```

**What you should see:** a file line with a size well above 0 bytes, a `sha256`
fingerprint, and one disk line.

**Paste back:** the file line (name and size), the fingerprint, and the disk
line's "Avail" figure only.

**If not:** if there is any error, or the size is 0 or tiny: **stop**. Do not
deploy without the safety copy.

## K12. Prove the safety copy can be read

```
cd /root/nakuru-poultry-platform/deploy/server && docker compose exec -T db pg_restore --list < /root/backups/nakuru-before-task024.dump | grep -c ' TABLE public ' && docker compose exec -T db pg_restore --list < /root/backups/nakuru-before-task024.dump | grep -c ' TABLE public planner_limits'
```

**What you should see:** two numbers: the first is the number of tables in the
copy (10 or more), the second is `2` (the two old limits tables, which the deploy
will drop).

**Paste back:** both numbers.

**If not:** stop; do not deploy. The lead records "safety copy exists, readable"
only after this passes.

---

# Part 3 — the deploy (the point after which the way back is forward)

## K13. The deploy (one line, several minutes)

This is the runbook's own line, unchanged, with the read-only deploy key. It
fast-forwards the copy, applies the host log settings, rebuilds, applies the
platform database changes, restarts web, worker and caddy, and runs the log
clean-up. It ends with `Updated.` Do not paste anything else while it runs.

```
cd /root/nakuru-poultry-platform && GIT_SSH_COMMAND="ssh -i /root/.ssh/github_deploy -o StrictHostKeyChecking=accept-new" git pull --ff-only git@github.com:solaeg-art/kenya-poultry.git main && SKIP_PULL=1 bash deploy/server/update.sh
```

**What you should see:**

- the pull fast-forwards `1756d3c..5407f99`;
- the host log settings step;
- the build (a `WARN buildx not installed` line is harmless);
- `Applying planner.0007_delete_old_shape_plans... OK`;
- `Applying planner.0008_table_error_count... OK`;
- `Applying planner.0009_drop_limits_models... OK`;
- `staticfiles.W004` may appear; it is harmless;
- web and worker `Started`, caddy `Running`, db `Healthy`;
- the clean-up and finally `Updated.`;
- no `Traceback` and no line saying `error`.

(The old plans in the planner database are deleted in the next box; this box
changes the platform database.)

**Paste back:** the last 5 lines; whether `Updated.` appeared; whether the three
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
- a database change fails, or any of the three expected `Applying … OK` lines is
  missing: **stop**; paste the last 5 lines (redacted);
- anything else: **stop** at the error; paste the last 5 lines, redacted.

Do not run any later box until the lead has read this paste-back.

## K14. The commit after the deploy

```
cd /root/nakuru-poultry-platform && git rev-parse HEAD
```

**What you should see:** `5407f9989900c8fe609aaf5b4e06338b7452b819`.

**If not:** stop (S9).

## K15. The planner database migrate (this deletes the old plans)

Run this **straight away**. It records the three migrations on the planner
database, and migration `0007` there deletes every plan in the old shape (and
only those; there are no others yet).

```
cd /root/nakuru-poultry-platform/deploy/server && docker compose run --rm -T -e NAKURU_PROCESS=owner web python manage.py migrate --database planner --noinput
```

**What you should see:**

```
Applying planner.0007_delete_old_shape_plans... OK
Applying planner.0008_table_error_count... OK
Applying planner.0009_drop_limits_models... OK
```

All three are **applied and recorded on the planner database**, so you should see
all three lines. `0007` is the one that **deletes the old plans** there. `0008` and
`0009` create and drop **no table** on the planner database, because the routers
send those models to the platform database; they are only recorded there.

**Paste back:** the three lines.

**If not:** if a line is missing, or it says `No migrations to apply`, or an error
appears: **stop** (S9).

## K16. The planner database table listing

```
cd /root/nakuru-poultry-platform/deploy/server && docker compose exec -T db psql -U postgres -d nakuru_planner -c '\dt'
```

**What you should see:** exactly two tables: `django_migrations` and
`planner_plan`.

**Paste back:** the table list.

**If not:** if another table appears, or an error appears: **stop** (S9). Do not
drop or rename anything.

## K17. The plan count of the old shape, after

```
cd /root/nakuru-poultry-platform/deploy/server && docker compose exec -T db psql -U postgres -d nakuru_planner -tAc "SELECT count(*) FROM planner_plan"
```

**What you should see:** `0`. (If a visitor made a plan in the minutes since the
deploy, tell the lead the number and its time; the lead decides. Do not delete
anything.)

**Paste back:** the number.

## K18. The platform tables, after

```
cd /root/nakuru-poultry-platform/deploy/server && docker compose exec -T db psql -U postgres -d nakuru -tAc "SELECT table_name FROM information_schema.tables WHERE table_name IN ('planner_limitscount','planner_limitscheckstatus','planner_tableerrorcount') ORDER BY 1"
```

**What you should see:** only `planner_tableerrorcount` (the two old limits tables
are gone; the new table exists).

**Paste back:** the lines.

## K19. The recorded migrations, on both databases

This prints **names** of the last four planner migrations on each database.

```
cd /root/nakuru-poultry-platform/deploy/server && docker compose exec -T db psql -U postgres -d nakuru -tAc "SELECT name FROM django_migrations WHERE app='planner' ORDER BY id DESC LIMIT 4" && echo --- && docker compose exec -T db psql -U postgres -d nakuru_planner -tAc "SELECT name FROM django_migrations WHERE app='planner' ORDER BY id DESC LIMIT 4"
```

**What you should see:** twice (above and below the `---`) the four names
`0009_drop_limits_models`, `0008_table_error_count`, `0007_delete_old_shape_plans`,
`0006_limits_check_and_counts`.

**Paste back:** both lists.

**If either list does not show the four expected names:** stop (S9).

## K20. The four containers and the image ids, after

```
cd /root/nakuru-poultry-platform/deploy/server && docker compose ps && docker compose images
```

**What you should see:** db, web, worker and caddy up; db also `healthy`; the
image table.

**Paste back:** the four container lines (names and states) and the image table
(names and ids).

**If a container is not up:** stop (S9).

## K21. The database container id, after

```
cd /root/nakuru-poultry-platform/deploy/server && docker compose ps -q db
```

**What you should see:** the same id as K6. If it differs, record it and tell the
lead; do not repair it by hand. The data volume must still be kept.

**Paste back:** the id and "same" or "different".

## K22. Errors since the restart (a count only)

This prints **one number**. It prints no log line.

```
journalctl -q --no-pager -o cat --since @SITTING_START_EPOCH CONTAINER_NAME=nakuru-test-web-1 CONTAINER_NAME=nakuru-test-worker-1 | grep -c -i 'traceback'
```

Replace `SITTING_START_EPOCH` with the number from K8 (a number only, not the
name). The window is therefore the whole sitting so far, from K8 to now.

**What you should see:** `0`.

**Paste back:** the number and the K8 epoch you used.

**If not 0:** tell the lead the number and the window (the K8 epoch to now); do not
paste any log line. A non-zero count is **reported, not a deploy defect by
itself**: the window also covers the time before the deploy, and the lead decides.

## K23. The deploy end time — hand this to I-001

```
date -u +%FT%TZ; date +%s
```

**What you should see:** one UTC time and its epoch number. Write both down as
the **deploy end**. I-001's earlier 8-day run (day 0 = 2026-12-11) is **void**; this is
the point after which I-001's **new day 0** falls. The lead copies this time into
I-001. Do not confuse it with the end of the checks.

**Paste back:** both lines.

---

# Part 4 — the old link, the new form and your planner page

## L5. The deleted old link and the new form (Lead only)

```
python3 -I /tmp/i002_t024_lead.py after
```

**What you should see (exact):**

```
old link en 200 expired page=True token-hash12 44ed27f9874d
old link sw 200 expired page=True token-hash12 44ed27f9874d
form en 200 hidden token=True new fields=True old band field=False
form sw 200 hidden token=True new fields=True old band field=False
AFTER PASS
```

**Record:** the output. If any line says `False`, `FAIL` or a status is not
`200`: **stop** (S9). Do not change the page or the database.

## B1. Your planner page, before the sitting's submits

Open your planner page in the tablet's browser
(`https://139-59-189-18.sslip.io/komy/planner/`, after your usual sign-in) and
reload it. It lists counts only: no plan, no link, no answer. The columns are:
**Asked for, Withheld, Not made, Turned away (four already running), Refused as
not fitting, Table errors.** There is **no** "limits list check" line or column any
more; that is expected.

Write down **today's row** in the **Each day (East Africa Time)** table: the six
numbers. (This is the baseline; it may already show the lead's old-link submit
and any visitors.) If it is close to midnight (East Africa Time) and a new day row
may appear during the sitting, also write down the next day's row if it exists
(it is added at the end, as in B11).

Do **not** screenshot the sign-in page or the console's login address.

**Paste back:** the six numbers, and the day.

## B2. Open the new form in English and in Swahili

On the tablet, open `https://139-59-189-18.sslip.io/planner/en/` and then
`https://139-59-189-18.sslip.io/planner/sw/`. Look at them; do not submit.

Say, in your words, whether each page reads as intended: the heading, the
questions in the order in "The form's order", the bird type tick boxes with the
allowed range under each number, the coverage line, the warning and the notice
above the button. There must be **no** budget band list and **no** "refusal band"
wording.

**Paste back:** "English form reads as intended / not, because …" and the same for
Swahili.

---

# Part 5 — AC2: the environment, by name only

## K24. No Claude key and no picture key holds a value, after

```
cd /root/nakuru-poultry-platform/deploy/server && out=$(cat .env app.env | grep -iE '^[A-Za-z0-9_]*(anthropic|claude|openai|picture|image|api_?key|ai_credential)[A-Za-z0-9_]*=' | awk -F= '{print $1" -> "($2==""?"empty":"HAS A VALUE")}'); if [ -n "$out" ]; then echo "$out"; else echo 'no AI or picture key name'; fi
```

**What you should see:** `no AI or picture key name`.

**If a name is listed:** do not open it. Report the name and the word `empty` or
`HAS A VALUE` only. As in K4, a name that is not an AI-credential name is reported,
not a failure; an AI-credential name holding a value is a stop (S9).

## K25. The stand-in is on, after

```
cd /root/nakuru-poultry-platform/deploy/server && docker compose exec -T web python manage.py shell -c "from django.conf import settings; from apps.planner import client; from apps.planner.views import public_on; print('switch on:', public_on()); print('client LIVE:', client.LIVE); print('ai credential set:', bool(getattr(settings, 'PLANNER_AI_CREDENTIAL', None))); print('admins:', len(settings.ADMINS))"
```

**What you should see:** `switch on: True`, `client LIVE: False`,
`ai credential set: False`, `admins: 0`.

**If not:** stop (AC2, S9).

The "no connection to any AI service while a submit runs" part is checked in
Part 8 from the copy's own records (the search for the AI service's name over the
whole sitting, which includes your eight submits).

---

# Part 6 — AC4 to AC6: your made-up submits on the tablet

You make **eight** plans, one box each. For each box:

1. Open the form in the language the box names.
2. Fill it from the fixtures table (digits only; tick only the types listed).
3. Tap the button once, and wait for the plan page (up to about a minute and a
   half).
4. Read the page from the top, then say in your own words whether each thing
   below reads as intended. If a line is wrong, say which line and why.
5. Tap **Back to the form** / **Rudi kwenye fomu** to start the next one.
6. **Check it is the made-up stand-in's plan.** The page title is "Your preliminary
   plan (draft)" / "Mpango wako wa awali (rasimu)", and the figures match the
   lead's reference figures in the box. The text that explains the space and the
   money is a fixed made-up draft, not a real AI answer. Say "stand-in plan: yes"
   or what looks different. (This is evidence for AC2, with K5 and K25.)

**If the page says "The planner is busy, please try again later" instead of a
plan:** stop, tell the lead (S9). Do not try again.
**If the page lists "Some answers are missing or cannot be read":** you mistyped
or missed something. Say which line it names; tell the lead (it adds one to the
refused count; it is not a failure). Then fill the form again carefully.

**What every plan page has, from the top** (the lead's reference; you only judge
how it reads):

1. When a "not enough" box shows, it is the **first thing on the page**.
2. The heading, then the warning note.
3. **Space check:** does the land hold the birds you asked for?
4. **Budget check:** does your budget cover the money needed, or what is the
   "about KES X more"?
5. **Rough money figures:** setup cost, running cost per month, profit per month,
   and the first-year figure, each for a bad, typical and good case, with
   "Last checked in December 2026."; the lines beside the figures.
6. **When your setup money comes back**, and **Buying new birds later**.
7. **Before you build:** the notes, including the county note, the money warning,
   the estimate line and the structure note.
8. Near the bottom: the private link line. Do not copy it.

## B3. F1 "fits", English (AC4, and AC2's one made-up submit)

Fixture F1. Open `https://139-59-189-18.sslip.io/planner/en/`.

**What you should see (the lead's reference):**

- no "not enough" box at the top;
- space check: `Your land holds the houses and the other places for the 100 birds you asked for.`
- budget check: `Your budget of KES 400,000 covers the money needed, even at its high end.`
- setup cost KES 153,200 (bad), 147,300 (typical), 141,400 (good);
- running cost per month KES 19,900 / 19,900 / 19,800;
- profit per month KES 6,400 / 8,900 / 10,800;
- first-year figure -KES 59,900 / -KES 24,700 / -KES 1,800, each with its line
  ("You could lose money: your setup money may not come back within 3 years." for
  the bad case; "Below zero because your setup money has not yet come back in the
  first year. See when it comes back below." for the other two);
- payback: `Your setup money is back to stay in about 20 to 23 months, or not within 3 years in a bad case. It may come back around month 13 but drop below again while you raise new birds.`

**Paste back:** your words: do the space check, budget check, money rows and
lines, and the warnings read as intended? Anything wrong, with the line.

## B4. F1 "fits", Swahili (AC4)

Fixture F1. Open `https://139-59-189-18.sslip.io/planner/sw/` and choose the
Swahili names from the table.

**What you should see:** the same numbers as B3. The space check says
`Eneo lako linatosha mabanda na sehemu nyingine kwa ndege 100 uliowaomba.` The
budget check says `Bajeti yako ya KES 400,000 inatosha pesa zinazohitajika, hata
kwa upande wa juu.` Row names and "Hali mbaya / Hali ya kawaida / Hali nzuri" are
in Swahili. **Expected in English:** the lines beside the figures, the "per month
from about month …" notes, the payback sentence and the "buying new birds later"
lines.

**Paste back:** your words, as for B3, and whether the Swahili reads naturally.

## B5. F2 mixed, English (AC4) — the cut plan

Fixture F2: tick **both** Layers and Broilers; type 300 for each; layers start
"Birds ready to lay". Open `https://139-59-189-18.sslip.io/planner/en/`.

**What you should see (the lead's reference):**

- no "not enough" box at the top (the land is short but a smaller plan fits);
- space check, three lines: `Your land does not hold the houses and the other places for the 600 birds you asked for.` then `To hold the 600 birds you asked for, your land would need about 85 m² more.` then `The figures below are for 480 of the 600 birds you asked for, the most that your land and your budget hold.`
- under them, two list lines: `Layers: 240 of 300 birds` and `Broilers: 240 of 300 birds`;
- budget check: `Your budget of KES 1,000,000 covers the money needed, even at its high end.`
- setup cost KES 371,000 / 356,200 / 341,400;
- a profit row for Layers, one for Broilers and one for the whole plan (the
  second money count for the smaller flock);
- first-year figure -KES 26,400 (bad) with "Below zero because your setup money
  has not yet come back…", KES 125,400 (typical), KES 202,200 (good).

**Paste back:** your words: do the space check, budget check, money rows and
lines, and the warnings read as intended? Is it clear that the figures are for
the smaller flock?

## B6. F2 mixed, Swahili (AC4)

Fixture F2, in Swahili. **What you should see:** the same numbers as B5, with the
list lines `Tabaka: ndege 240 kati ya 300` and `Broileri: ndege 240 kati ya 300`.
Lines beside the money figures are English (expected).

**Paste back:** your words, as for B5.

## B7. F3 far too small, Swahili (AC5)

Fixture F3 (3 by 3 metres, budget 10000, layers 300), in Swahili.

**What you should see (the lead's reference):** a boxed note at the very top, as
the first thing on the page, with two lines:

1. `Eneo lako na pesa zako havitoshi; ungehitaji takriban 166 m² zaidi na takriban KES 519,600 hadi 552,400 zaidi.`
2. `Gharama hizi ni za ndege uliowaomba. Pesa zako hazitoshi kuzigharamia.`

Then the space check says the land does not hold the 300 birds, and
`Eneo lako au bajeti yako haitoshi hata mpango mdogo zaidi, hivyo takwimu zilizo hapa chini ni za ndege 300 uliowaomba.`
The English meaning of the two top lines: "Your land and money are not enough;
you would need about 166 m² more and about KES 519,600 to 552,400 more." and
"These costs are for the birds you asked for. Your money does not cover them."

**Paste back:** your words: (1) does the "not enough" top line come **first**?
(2) the packet speaks of two fixed lines that say "do not build or borrow for this";
the page now has the one costs line above (the land line moves to the drawing
later). Does what you see read as "do not build or borrow for this"? Anything
wrong, with the line.

## B8. F4 money short, English (AC6)

Fixture F4 (15 by 10 metres, budget 20000, layers 100), in English.

**What you should see (the lead's reference):**

- a boxed note at the top: `Your money is not enough; you would need about KES 197,400 to 213,200 more.` and `These costs are for the birds you asked for. Your money does not cover them.`
- space check: `Your land holds the houses and the other places for the 100 birds you asked for.`, then `Your land or your budget does not hold even the smallest plan, so the figures below are for the 100 birds you asked for.`
- budget check: `Your budget of KES 20,000 does not cover the money needed at its high end. For the 100 birds you asked for you would need about KES 197,400 to 213,200 more.` with `Last checked in December 2026.`
- the money rows as in F1 (setup KES 153,200 / 147,300 / 141,400), and the lines
  beside the first-year figures ("You could lose money: …").

**Paste back:** your words: does the "about KES X to Y more" range read as
intended? Do the lines that give honest advice (the "You could lose money" and
"Below zero because…" lines and the costs line) read as intended?

## B9. F4 money short, Swahili (AC6)

Fixture F4, in Swahili. **What you should see:** the top box
`Pesa zako hazitoshi; ungehitaji takriban KES 197,400 hadi 213,200 zaidi.` and
`Gharama hizi ni za ndege uliowaomba. Pesa zako hazitoshi kuzigharamia.`; the
budget check `Bajeti yako ya KES 20,000 haitoshi pesa zinazohitajika kwa upande wa
juu. Kwa ndege 100 uliowaomba ungehitaji takriban KES 197,400 hadi 213,200 zaidi.`
with `Ilikaguliwa mwisho mwezi Desemba 2026.` The lines beside the money figures
are English (expected).

**Paste back:** your words, as for B8.

## B10. F5 water "none", Swahili (AC6)

Fixture F5 (as F1 but **Chanzo cha maji: Hakuna**), in Swahili.

**What you should see (the lead's reference):** no "not enough" box; the same
space and budget lines as F1. Compared with B4 the **setup cost is higher**:
KES 156,900 / 150,800 / 144,700 (instead of 153,200 / 147,300 / 141,400) and the
first-year figure is lower: -KES 63,600 / -KES 28,200 / -KES 5,100. The lines
beside the figures are the same as in F1 (English, expected).

**Paste back:** your words: do the changed setup cost and the honest-advice lines
read as intended for a farm with no water?

---

# Part 7 — AC3: the scripted markers (lead only)

The lead sends these from the cloud session, outside the server, after all eight
of your submits. Every marker is a made-up 20-character random value; the program
prints only each marker's short fingerprint. The run covers: three refused
submits (a marker typed as the length, as the budget, and as the county and water
source), two mistyped links, a path that matches nothing, an "open" and a "help"
with a token that is not a plan, the **deleted** old link in both languages, and
one valid made-up submit whose link is then looked at, opened and opened for help.

## L6. Run the markers (Lead only)

```
python3 -I /tmp/i002_t024_lead.py run
```

**What you should see (exact):** the window start line, the marker fingerprint
lines, then:

```
refuse-1 en 200 PASS lines=2
refuse-2 sw 200 PASS lines=2
refuse-3 en 200 PASS lines=3
mistyped link en 200 PASS
mistyped link sw 200 PASS
unmatched path 200 PASS
open, not a plan 200 PASS
help, not a plan 200 PASS
deleted link en 200 PASS
deleted link sw 200 PASS
valid en 200 PASS plan shown=True
valid link page 200 PASS
valid open 200 PASS
valid help 200 PASS
```

then `summary refused=3 valid=1 passed=all`, and two numbers:

```
RUN_WINDOW_START=<epoch>
RUN_WINDOW_END=<epoch>
```

The marker fingerprints it prints are:

| Marker | Used for | Fingerprint |
| --- | --- | --- |
| M1 | length typed on a refused submit (English) | `02b7cdc68748` |
| M2 | budget typed on a refused submit (Swahili) | `62c73ec6af28` |
| M3 | county typed on a refused submit (English) | `4d6249239487` |
| M4 | water source typed on the same refused submit | `120aca652a57` |
| M5 | a mistyped link (English) | `1c33eb91c818` |
| M6 | a mistyped link (Swahili) | `daf9c9d85fc1` |
| M7 | a path under /planner/ that matches nothing | `a308d371d22c` |
| M8 | an "open" with a token that is not a plan | `efba6674ab5b` |
| M9 | a "help" with a token that is not a plan | `e77f27b4bb87` |
| old link | the deleted old plan's token | `44ed27f9874d` |
| valid-en | the valid submit's token | `e0762038db91` |

**Tell komy** `RUN_WINDOW_END` (a number) for the search in Part 8.

**If any line says `FAIL`,** or a status is not `200`, or the valid plan is not
shown: **stop** (S9). Do not repeat the same submit with the same token. On a
`FAIL` line the program also prints `expected:` and `got:` lines: **do not paste or
record those two lines**; report only the status and the marker fingerprints.

---

# Part 8 — the log search (AC2's "no AI connection" and AC3)

This is a read-only search. The program prints counts and short sha256 prefixes
only; it never prints a log line, a token, a submitted value or an address. It
searches the journal, every container's journal (including the database and the
front door, caddy) and every text log under `/var/log`, from the **sitting
start** (K8) to the **end of the lead's run** (`RUN_WINDOW_END`).

## K26. Create the search program

Paste this whole block as one block. The first and last lines are the heredoc.
(It is the same program as TASK-016's, copied unchanged.) Its first lines still
name `/root/t016-search.py` and say "START is the deploy start". That is the old
text, kept on purpose so the program stays byte-for-byte the same. Use this
guide's file name (`/root/t024-search.py`) and window (the sitting start K8 to the
end of the lead's run).

```
cat > /root/t024-search.py <<'PY'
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

## K27. Check the search program

```
sha256sum /root/t024-search.py; wc -l /root/t024-search.py
```

**What you should see:** the full sha256
`12c50a3039412397bc44ad2e47764da1ac2f1e220866307020dcec76fd0327a0` and
`144 /root/t024-search.py`. If either differs, **stop**; do not run it.

## K28. Search for the AI service's name (AC2)

Replace `SITTING_START_EPOCH` with the number from K8 and `RUN_END_EPOCH` with the
number the lead gave you (`RUN_WINDOW_END`). Use numbers only, not the names.
Keep the quoted term exactly.

```
python3 /root/t024-search.py SITTING_START_EPOCH RUN_END_EPOCH "anthropic" nakuru-test-db-1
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

The container lines may print in a different order **and in a different number**
(a stopped container from an earlier deploy adds a line). Every one of them must
read `0 matches`; `RESULT:` is the decision.

A `BEFORE WINDOW` line is **reported, not a stop** (it is dated before the sitting
start). A `MATCH`, a `MATCH INSIDE WINDOW`, any `db new-window` count above 0, or
`RESULT: STOP` is a **stop** (S9): do not delete anything; paste the store,
timestamp, tag, length and fingerprints only.

An `UNDATED MATCH` (a line the program cannot date, for example a system
statistics file) is **closed by the read-only follow-up in K29b, not by stopping
at once**: run K29b first, and stop only if it shows a file written inside the
window. This is how TASK-016's sitting closed the same case.

**What this search proves, and what it does not.** The name-only settings (K4, K24)
and `client LIVE: False` with no credential (K5, K25) are the **primary evidence**
that nothing can reach an AI service. This search covers the one provider the
copy could reach (`anthropic`): zero matches in the journal and logs over the
whole sitting, your eight submits included.

**Paste back:** the whole output.

## K29. Search for the markers, the tokens and the answers (AC3)

Same two numbers as K28. The term list is made up of the nine markers, the two
made-up tokens and the three distinctive answers of the lead's valid submit.
Paste it exactly, as one line. The command line holds the two made-up 64-character
tokens, so **paste back only the output of this box, never the command line**.

```
python3 /root/t024-search.py SITTING_START_EPOCH RUN_END_EPOCH "cr4pqwhhrijfgh16pxzv,p4dvmdoh8gu1coa2c66j,gkybfgl70z0p4aq6f6mz,tld1s1exp3i4o8b9q5i5,zf8xlwaawg1amdpizt82,0ufe5h6imdvtk0t3cx3f,jvzztoh0og8kbs5y2lb0,8oeux5e5ledj2yo08i86,gb1an8a8sccyl3wjio3r,11cefa70a0a148969a4327af784ff73a425f9b8db4df151eda1a76277676c4e9,5f01e1a426821ea041a4364d047b4ad946f0b77b2e61d978a161c64625e0cf67,10.739162,6.418257,483271.649" nakuru-test-db-1
```

**What you should see:** the same output as K28 (container lines in any order and
number, each `0 matches`; `RESULT: ZERO MATCHES IN WINDOW; OTHER LINES REPORTED`).

**Paste back:** the whole output (counts and fingerprints only).

## K29b. Only if K28 or K29 printed an `UNDATED MATCH`: the read-only follow-up

This shows which files hold a match and when each was last written. It prints, for
each file, **its name, a count and its last-written time (UTC)**. It prints no
line and no content. Use the same term list as the search that printed the
`UNDATED MATCH` (K28's `"anthropic"` or K29's list, the whole quoted string).

```
python3 - TERM_LIST <<'PY'
import datetime, gzip, os, sys
terms = [t for t in sys.argv[1].split(",") if t]
for base, dirs, files in os.walk("/var/log"):
    if base.startswith("/var/log/journal"):
        dirs[:] = []
        continue
    for name in sorted(files):
        path = os.path.join(base, name)
        try:
            opener = gzip.open if path.endswith(".gz") else open
            count = 0
            with opener(path, "rt", errors="replace") as handle:
                for line in handle:
                    if any(t in line for t in terms):
                        count += 1
            if count:
                when = datetime.datetime.fromtimestamp(os.path.getmtime(path), datetime.timezone.utc)
                print(path, count, when.strftime("%Y-%m-%dT%H:%M:%SZ"))
        except Exception:
            pass
PY
```

Replace `TERM_LIST` with the term list exactly as it appears in the K28 or K29
command, **including its quotes**. Paste back only the output, never the command
line.

**What you should see:** at least one line `file count time`. This box is run only
because the program found a match, so some file must be listed.

**Reading, done by the lead:** if **every** file listed was last written **before
the sitting start (K8)**, none of its lines can come from this sitting, and the
`UNDATED MATCH` is closed (record the files, counts and times). If any file was
last written **after** K8 and its matches are not already shown as `BEFORE WINDOW`
by the program, **stop** (S9); do not delete anything. **Also stop (S9) if the output is empty**
(a match was found, so an empty list means something is wrong). Run it twice if you like;
the counts of a file written after K8 may grow, the others must not.

## K30. Remove the search program

```
rm /root/t024-search.py
```

**What you should see:** no output.

## K31. The three database log settings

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

**If any value differs:** stop (S9); do not change a database setting by hand.

---

# Part 9 — AC7 and the end state

## K32. The plan count, after the sitting

```
cd /root/nakuru-poultry-platform/deploy/server && docker compose exec -T db psql -U postgres -d nakuru_planner -tAc "SELECT count(*) FROM planner_plan"
```

**What you should see:** `9` (your eight and the lead's one), plus any visitor
plans (record their number separately; do not touch them).

**Paste back:** the number.

## B11. Your planner page, after the sitting (AC7)

Reload your planner page and read **today's row** in the **Each day (East Africa
Time)** table again. If the sitting crossed midnight (East Africa Time), read
both days and add them.

**What you should see, compared with B1:**

- **Asked for** rises by **9** (your eight plans and the lead's one);
- **Refused as not fitting** rises by **3** (the lead's three refused submits),
  plus one for each time you mistyped a form (say so);
- **Withheld** rises by **0**;
- **Not made** rises by **0**;
- **Turned away (four already running)** rises by **0**;
- **Table errors** rises by **0**.

Any difference beyond those numbers is visitor activity: record it separately,
never as a failure. The page shows **counts only**: no plan, no link, no answer,
no list of plans. Say so if that is not what you see.

**Paste back:** the six numbers (today's row after) and the difference from B1.

## K33. The switch is on

```
cd /root/nakuru-poultry-platform/deploy/server && docker compose exec -T web python manage.py shell -c "from apps.planner.views import public_on; print('switch on:', public_on())"
```

**What you should see:** `switch on: True`.

**If not:** stop (S9); do not switch it off.

## B12. The form is open (the switch is checked by opening the form)

On the tablet, open `https://139-59-189-18.sslip.io/planner/en/`. It must show
the form (the questions and the button), **not** a page saying "The farm planner
is not available right now".

Then, as a second check from the console:

```
curl -s -o /dev/null -w 'form %{http_code}\n' --max-time 15 "https://139-59-189-18.sslip.io/planner/en/"
```

**What you should see:** `form 200`.

**Paste back:** "the form opens" and `form 200`.

## K34. The commit is TASK-023's merge

```
cd /root/nakuru-poultry-platform && git rev-parse HEAD
```

**What you should see:** `5407f9989900c8fe609aaf5b4e06338b7452b819`.

## K35. The end-of-checks time

```
date -u +%FT%TZ; date +%s
```

**What you should see:** one UTC time and its epoch. This is the end of the
checks, not the deploy end. The deploy end from K23 is the time handed to I-001.

**Paste back:** both lines.

## K36. The settings entry names and fingerprints, after

```
cd /root/nakuru-poultry-platform/deploy/server && grep -oE '^[A-Za-z_][A-Za-z0-9_]*' .env app.env | sort
```

and then

```
cd /root/nakuru-poultry-platform/deploy/server && wc -l < app.env && sha256sum .env app.env
```

**What you should see:** exactly the same list as K2, and exactly K3's line count
and both fingerprints.

**If one name was added, removed or changed, or a fingerprint differs:** stop
(S9). (If you used the rollback switch-off below, `app.env` differs on purpose:
say so.)

## B13. You are the data-owner: everything was made up

Say, in your words: "Every value I typed in this sitting came from the fixtures
table, and I saw nothing that looks like real data." If you saw anything else,
say what.

## K37. Tell the lead the sitting is done

Send one short message with:

- "Sitting done."
- the commit before (`1756d3c…`) and after (`5407f99…`);
- the **deploy end** from K23 in UTC and epoch (this is the time for I-001);
- the end-of-checks time from K35;
- the safety copy: file name, size and fingerprint from K11, and "readable" from K12;
- the plan count before (K9) and after (K17), and the end count (K32);
- `switch on: True`, `form 200`;
- your planner page's six counts before and after (B1, B11), with any visitor
  activity recorded separately;
- the results of K28 and K29, and the settings lines from K31;
- your judgements from B3 to B10 and the form pages from B2;
- **the planner stays on with no end date; do not switch it off.**

The lead records the result and copies the deploy end time from K23 into I-001
as the point after which its **new day 0** falls. The old I-001 run (day 0
2026-12-11) is void. **Do not change the copy after this sitting.**

---

# If something goes wrong

**Before K13:** stop. Nothing on the copy has changed except the one made-up old
plan and the safety copy file. Tell the lead.

**After K13 the way is forward.** Do not put `1756d3c` back: the old code needs
the two limits tables that `0009` dropped, and it brings back refusals; the old
plans are already deleted. The safety copy from K11 is what any later repair would
start from, and that is the lead's and your decision, not a step of this sitting.

**To stop visitors at once, switch the planner off (guided, nothing else
changes):**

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

What each command should print:

- the first command: the count line is `0`;
- the second command: no output (it prints nothing);
- the third command: the count line is `1` (the "not available" message is on the
  page).

This changes `app.env` on
purpose; the settings fingerprint at the end will then differ, and the lead
records that. Do not drop or rename any database. Do not delete the safety copy.
Visitors' plans are not touched.

---

# Stop conditions that apply (copied from the packet, unchanged)

Execution stops the affected task and reports to the lead, with the evidence,
without working around it, when any of these occurs:

- **S1** (CON-001, VER-013): any test or build check present at Base-sha fails,
  or would pass only by changing a file or line that "Planner tests at the base"
  does not allow to change.
- **S4** (Q-176): a task other than TASK-024 would deploy to the hosted test copy
  or change one of its settings, or a task would merge to main before it has
  passed its own review and tests, or out of task order. A task would merge
  before komy's reading of its new Swahili lines is recorded. TASK-024 would start
  before TASK-023 has merged and every task's reading is recorded.
- **S5**: any new runtime or test dependency, new permission, outside service or
  outbound connection is needed, or any change to a prohibited path (shared
  templates and styles, URLs, settings, the job list, the ops module, deploy
  files, runbooks).
- **S6** (CON-004): any step needs real data, or a copy the team builds or tests
  on is found to hold data that is not made up. Exception: plans visitors enter
  on the hosted test copy while the planner is on (komy's v018 decision). They are
  not touched and are not S6.
- **S7**: before any task starts, and before TASK-024's sitting, `pex.sh
  check-drift I-002` reports that main has moved from Base-sha by anything other
  than this packet's own merges, made task by task as each passes (Q-176). A merge
  from I-001 or from outside this packet counts as drift.
- **S8** (hosted measurement validity, not a failure): the hosted test copy or
  komy is not available for TASK-024. Report to the lead; nothing else is
  affected.
- **S9**: the approved design does not say something a criterion needs, and no
  delegated choice covers it. Ask through the lead; do not guess.
- **S11** (Q-177, hosted-copy hold): between the start of TASK-017 and TASK-024's
  sitting, anyone (I-001, a platform fix, anyone else) needs to update the hosted
  test copy from main, or it is found to have been updated. Execution stops and
  reports to the lead, and komy decides, for example by switching the planner off
  first. The same stop applies if a task other than TASK-019 to TASK-022 adds a
  Swahili line without a recorded reading.

A defect found on the copy is reported under S9 or S1 and is **not fixed in this
sitting**. A line komy marks wrong on a deployed page goes back to the task that
owns it.

---

# The one-page reminder

| Always paste back | Never paste |
| --- | --- |
| commit identifiers | a password, key or token |
| setting entry **names** (and `empty` or `HAS A VALUE`) | setting values or file contents |
| the `sha256` fingerprints | a line with `=value` |
| counts, status codes, words (`pass`, `on`, `0`) | a log line or a page body |
| file names, sizes and dates | the sending machine's address |
| token fingerprints (`44ed27f9874d`) | a raw token, a plan id or a plan link |
| the switch state | the console's login address |
| your own words on how a page reads | the "private link" line of a plan page |

The copy's own public address (the one typed at the start) is **not** a secret.
Everything else in the "never paste" column is.

No box in this sitting uses a `]` in a path. If you ever add a path with `]` to
a `curl` command, use `curl -g`; curl otherwise treats the bracket as a glob.

---

# Appendix A — T-043 acceptance criteria (as written in the packet, TASK-024)

- **AC1** — Before the deploy: check-drift shows main at TASK-023's merge with
  only this packet's merges since Base-sha; every task's Swahili reading is
  recorded; and the copy still runs 1756d3c, showing nobody updated it during the
  hold (Q-177). The sitting record states that I-001's 8-day run with day 0
  2026-12-11 is void (Q-176) and that a new I-001 day 0 follows this deploy, and
  it gives the deploy end time. After komy's deploy: the copy runs that commit;
  the plan count of the old shape is 0; a made-up old link recorded before the
  deploy answers the "expired" page; and every value submitted in the sitting is
  made up. [VER-014; hosted test copy; tolerance exact; evidence owner tester,
  data-owner for the inspection.] Boxes: L1, L2, K1 to K10, K13 to K23, L4, L5,
  B13.
- **AC2** — komy reads, by name only, the copy's environment: no Claude key and no
  picture key holds a value, and the stand-in is on. A made-up submit makes no
  outbound connection to any AI service, as the copy's records show. [VER-205;
  tolerance 0 outbound AI connections; evidence owner data-owner, tester
  records.] Boxes: K4, K5, K24, K25, K28.
- **AC3** — After made-up submits, opens, mistyped and deleted links with markers
  of at least 16 random characters, a search of the journal, the database log and
  the front door's output finds no marker, token or answer. [VER-201; tolerance 0
  matches; evidence owner tester.] Boxes: L6, K26 to K31.
- **AC4** — komy opens the form on his tablet in Swahili and English, submits the
  "fits" fixture and the mixed fixture, and records that the space check, budget
  check, money rows and lines and the warnings read as intended. [VER-002;
  product-owner.] Boxes: B2 to B6.
- **AC5** — komy submits the far-too-small fixture and records that the "not
  enough" top line comes first and the two fixed lines read as "do not build or
  borrow for this". [VER-031; product-owner.] Box: B7 (the page shows one costs
  line; see L2 and B7).
- **AC6** — komy submits the money-short fixture and a water-"none" fixture, and
  records that the "about X more" range and the honest-advice lines read as
  intended. [VER-025; product-owner.] Boxes: B8 to B10.
- **AC7** — At the end, komy's planner page shows the sitting's counts (requested,
  invalid inputs and the rest) and no plan. The planner switch is left on (v018,
  confirmed with Q-176), checked by opening the form. [VER-022; tolerance exact
  counts; evidence owner tester.] Boxes: K32, B11, K33, B12.

# Appendix B — TASK-024 contract fields (from the packet)

**Migration:** run the release's migrations on both databases as the existing
schema owner, as the runbooks at Base-sha describe, after a platform backup.
**Rollout:** one guided sitting; the planner left on at the end (v018, Q-176). The
lead then hands the deploy end time to I-001 for its new day 0.
**Rollback:** the switch off at once (komy, guided); redeploying 1756d3c is
possible but brings back refusals, so the path is forward.
**Observability:** the deploy end time, image ids, plan count before and after,
and komy's page after the sitting, recorded in the evidence.
**Documentation:** evidence/I002-TASK-024/ in claude30 (guide and sitting record);
no repository change.
