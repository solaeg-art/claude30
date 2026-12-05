# SPIKE-004 hosted sitting — guide for komy (draft)

This is a draft guide for the one hosted sitting. It is written to be read one
step at a time. **Do not run several steps at once.** After each step, paste
back only what the step asks for.

Plain-language rule for this whole sitting:

- **Never paste a password, a secret, or the contents of `app.env` into the
  chat.** The guide only ever asks you to paste *names*, *counts*,
  *fingerprints*, *commit identifiers*, and *log lines*.
- If a command shows something you do not understand, stop and tell the lead;
  do not copy it.
- Made-up people, made-up numbers, made-up orders only. If you see anything
  that looks real, stop and tell the lead before going on.
- **Put-back (step 14) is always the last step, even if the test fails or you
  have to stop early.** If you have to stop early, do put-back first.

The lead will fill in the places marked **LEAD:** before this is sent to you.

---

## What the lead must fill in (LEAD:)

| Item | Value |
| --- | --- |
| The site address | `https://139-59-189-18.sslip.io` (check it is still this) |
| The platform folder on the droplet | `/root/nakuru-poultry-platform` (= `~/nakuru-poultry-platform` as root; from docs/runbooks/droplet-deploy.md) |
| The spike branch name and exact commit | branch `t-013-spike004`, commit `ca0a38f69f8d66b1793931d96c695b6d94a0450e` (checked on GitHub by the lead) |
| How the spike commit reaches the server (fetch/token) | `git fetch https://github.com/solaeg-art/kenya-poultry t-013-spike004` (the repository is public; no token) |
| The made-up helper phone for the timed order pages | `LEAD:` (made-up, not a secret) |
| A free made-up number range for the load's sign-in phone step (no live code/limit) | `LEAD:` (the tester passes it as a prefix; made-up numbers only) |
| How many reserved made-up accounts the bursts use, and their phones | `LEAD:` (the tester reads them from a file; made-up, not secrets) |
| The name of the cloud-session value for the waiting secret | `SPIKE004_SECRET` (value entered by you; never paste it) |
| The name of the cloud-session value for the test-phones password | `NAKURU_TEST_PHONES_PASSWORD` (already there; never paste it) |
| Who removes the cloud-session values at the end | `LEAD:` |

---

## Part A — before anything is changed

### Step 1. Open the server screen and find the platform folder

On the DigitalOcean page for the droplet, tap **Console**. It logs you in as
`root`. Then type (replace the folder with the LEAD value if different):

```
cd ~/nakuru-poultry-platform
git rev-parse HEAD
git status --short
```

What you should see: one long commit identifier, and nothing after
`git status --short` (a clean folder).

**Paste back:** the commit identifier and "clean" (or the lines you see).

### Step 2. Record the before-state (this is the value put-back must match)

Type these one at a time. They print **names only**, never values.

```
cd ~/nakuru-poultry-platform/deploy/server
git -C ~/nakuru-poultry-platform rev-parse HEAD
grep -oE '^[A-Za-z_][A-Za-z0-9_]*' app.env | sort
sha256sum app.env
grep -c '^GUNICORN_CMD_ARGS=' app.env
```

What it means:
- the commit identifier is the version the copy runs now;
- the list is the **names** of the settings entries in `app.env`;
- the long `sha256` line is the file's **fingerprint** (it changes if the file
  changes; it lets us prove the file is back exactly as it was);
- the last number should be `0` (the switch is not there yet).

Now record the process settings and roles:

```
docker compose top web
docker compose exec -T web sh -c 'gunicorn --print-config config.wsgi 2>/dev/null | grep -E "^(worker_class|threads|timeout) "'
docker compose exec -T web printenv NAKURU_PROCESS
docker compose exec -T worker printenv NAKURU_PROCESS
```

What to look for: `top web` shows one main process and **2** worker processes
(set by the compose command's `--workers 2`); the `worker_class` line is `sync`
before the test, `threads` is `1`, `timeout` is `30`; the two role lines say
`web` and `worker`.

**Paste back:** commit identifier, the entry names (names only), the `sha256`
line, the number `0`, the `worker_class`/`threads`/`timeout` lines, the number
of processes shown by `top web` (should be 3), and the two role words.

> If the entry-name list already contains `GUNICORN_CMD_ARGS`, stop: the copy
> is not in its normal state. Tell the lead.

### Step 3. Check the copy holds made-up data only (S6)

On the tablet:
1. Open `https://<site address>/` and read the banner. It should say this is a
   pilot test copy with made-up data only.
2. Open `https://<site address>/test-phones/`, enter the test-phones password,
   and look at the phone list. Every number should be a made-up test number
   (the test numbers are in the `+254799…` range).
3. Look at the groups and parties you can see in the back office if you are
   signed in.

**Paste back:** a sentence such as "Banner says made-up data only; the names
and numbers I saw are made-up (`+254799…`); kinds seen: demo groups, demo
farmers, demo orders, demo phones." Do **not** paste any personal data. If
anything looks real, stop and tell the lead.

### Step 4. Make the made-up helper, group and order (LEAD: confirm what exists)

The timed pages need one made-up signed-in helper and one open order that
helper can see. If the lead says suitable demo data already exists, skip this
step. Otherwise, on the tablet:
1. Sign in as komy: open `/signin/`, enter komy's made-up test number, tap
   **Send code**, open `/test-phones/` with the password to read the code,
   enter it, then enter the code from komy's authenticator app.
2. Open **Groups**, create a made-up group (for example
   "Demo Group Spike004") with a made-up area and a made-up pickup agrovet.
3. Open **Parties, checks and terms**, create a made-up helper (for example
   "Demo Helper Spike004") with the made-up helper phone the lead gave you,
   role **helper**, and accept the current terms.
4. Create one open order for that group (or confirm an open order already
   exists) so the helper's order list has an order to open.

**Paste back:** the made-up helper phone, the group name, and whether an open
order exists. These are made-up names, not secrets.

### Step 5. Check `/app` has no `gunicorn.conf.py` (F-7)

```
cd ~/nakuru-poultry-platform/deploy/server
docker compose exec -T web ls /app
```

Look through the list for a file named `gunicorn.conf.py`. There should be
none. (The spike start file replaces, rather than adds to, a file with that
name, so a hand-made one would be silently skipped.)

**Paste back:** "no `gunicorn.conf.py`" or the names you see if one is there
(stop if it is).

### Step 6. Put the spike version on the server (LEAD: branch and commit)

The lead will tell you the exact branch and commit, and how to fetch it (the
repository is private, so you may be asked for the read-only token again).
Then type:

```
cd ~/nakuru-poultry-platform
git fetch origin <branch>          # LEAD: branch name
git checkout <commit>              # LEAD: exact commit identifier
git rev-parse HEAD
git status --short
```

What you should see: `git rev-parse HEAD` prints exactly the commit the lead
gave you, and `git status --short` prints nothing.

**Paste back:** the commit identifier and "clean".

Do not merge anything and do not open a pull request.

### Step 7. Generate the secret on the server and add the one switch line

Type these three lines in order. The secret is generated on the server and is
never printed by these commands.

```
cd ~/nakuru-poultry-platform/deploy/server
SECRET=$(python3 -c 'import secrets; print(secrets.token_hex(16))')
printf 'GUNICORN_CMD_ARGS="--threads 8 --timeout 120 --config spike004/gunicorn_spike.py --env SPIKE004_SECRET=%s"\n' "$SECRET" >> app.env
```

Check that exactly one switch line was added, and list the entry names again
(names only):

```
grep -c '^GUNICORN_CMD_ARGS=' app.env
grep -oE '^[A-Za-z_][A-Za-z0-9_]*' app.env | sort
```

The first command must print `1`. The list must be the same names as step 2
plus one new name, `GUNICORN_CMD_ARGS`.

Now put the same secret into the cloud-session settings yourself:
1. Type `echo "$SECRET"` **once**. It shows the secret on the server screen
   (only you can see it). Copy it.
2. In the Claude app, add it as the value named `SPIKE004_SECRET` in the
   cloud-session settings. Do **not** paste it into the chat or into any
   evidence.
3. Type `unset SECRET` so the shell no longer holds it.

**Paste back:** the number `1`, the entry names (names only), and "secret
stored in the cloud settings". **Never paste the secret itself.**

> **If the switch line is wrong, the whole site goes down on purpose (F-6).**
> The web process stops with a clear message and every page shows an error
> until the line is fixed. If that happens: do not run any test, tell the
> lead, and we fix the line. No measurement starts until `/health/` answers
> again.

### Step 8. Rebuild and restart the copy with the spike build

```
cd ~/nakuru-poultry-platform
SKIP_PULL=1 bash deploy/server/update.sh
```

This rebuilds the image, waits for the database, runs a **one-off temporary
container with the owner role** to apply database changes, then starts the web
process, the worker and the front door. The one-off owner container is normal
and is **not** an override of the web or worker roles (F-10).

Wait about a minute, then check the site. On the tablet open
`https://<site address>/health/`. It should show `{"status": "ok"}`.

**Paste back:** "update finished", the health result, and the service list
from `cd ~/nakuru-poultry-platform/deploy/server && docker compose ps` (names
and "running" only).

### Step 9. Confirm the switch is really on, and the roles are right

```
cd ~/nakuru-poultry-platform/deploy/server
docker compose exec -T web printenv NAKURU_PROCESS
docker compose exec -T worker printenv NAKURU_PROCESS
docker compose top web
docker compose exec -T web sh -c 'gunicorn --print-config config.wsgi 2>/dev/null | grep -E "^(worker_class|threads|timeout) "'
docker compose logs --since 5m worker | grep -E "=ok|=FAILED|permission denied|Traceback" | tail -n 20
```

What you should see:
- roles: `web` and `worker` (not `owner`);
- `top web`: one main process and **2** worker processes;
- `worker_class` is `spike004.worker.Spike004ThreadWorker`, `threads` is `8`,
  `timeout` is `120`;
- the worker log shows a few lines like `sms_send=ok, sms_health=ok, …` and no
  `permission denied` or `Traceback`.
  - If that last command prints nothing, run
    `docker compose exec -T worker python manage.py worker --once` and paste
    its one line; the long-running worker also writes a line about every
    minute when jobs are due.

Important: the `gunicorn --print-config` command above is filtered so it
prints only the three lines. Do **not** run it without the filter, because the
unfiltered output can show the secret.

**Paste back:** the two role words, the process count from `top web` (3), the
three settings lines, and 1–3 worker log lines (job names only).

### Step 10. Check the waiting address looks like an unknown address

On the tablet, open in the browser:

- `https://<site address>/spike004-wait/`
- `https://<site address>/spike004-nope/`

Both should show the same "Page not found" page. Do not add the secret to a
browser address; the tester handles the secret-carrying requests.

**Paste back:** "both show the same Page not found" (or a screenshot if the
lead asks).

---

## Part B — the measurement (the tester drives; you do the server checks)

### Step 11. During each hold, read the slot count (F-8, F-14)

The tester sends 4 waiting requests and then pauses before sending the fifth
(the tester sets the pause long enough for you to read and paste the count —
about 20–30 seconds). During that pause, read the count:

```
cd ~/nakuru-poultry-platform/deploy/server
docker compose exec -T web cat /tmp/spike004-state/limit.count
```

- It should print `4`.
- If it prints nothing, run it once more (the file is rewritten very briefly
  and a read can land in that moment, F-14).
- If it shows 4 but the fifth request is **not** turned away at once with a
  "busy" answer (the tester will see this), that is an anomaly: the attempt
  ends and we tell the lead (F-14).
- If it shows less than 4, wait two seconds and read again; if it is still
  less, paste what you see and stop. The four requests may not all be in
  place.

**Paste back:** the number (normally `4`). A number is not a secret.

### Step 11b. The added load and bursts (outside any hold, AC4(c))

When the tester has finished the timed attempts, they run the added page load
and the sign-in-code bursts. These must run with **nothing waiting** on the
waiting address.

1. Just before the tester starts, read the slot count once:
   `docker compose exec -T web cat /tmp/spike004-state/limit.count`
   It should show `0`. If it is empty, read once more. If it is not 0, tell the
   lead; the load must wait until the old holds have ended.
2. Do not restart or change anything while the load runs (it takes a few
   minutes). You can leave the tablet alone.
3. After the load and bursts finish, do the log reading in step 12.

The size of this repeat is Open question 6 (approved default: the T-012 page
mix at at least 2,000 requests from 16 clients over at least 2 minutes, plus
20 sign-in-code bursts). The reserved made-up phones for the bursts are the
`LEAD:` item at the top; the tester passes them to the script.

**Paste back:** the count before the load (normally `0`).

### Step 12. Read the logs after the attempt(s) (AC4)

Use the time the tester gives you as the start, or a recent window:

```
cd ~/nakuru-poultry-platform/deploy/server
docker compose logs --since 30m web worker | grep -E "ERROR|WARNING|Traceback|worker|SPIKE-004" | tail -n 60
```

Look for, and paste:
- any `ERROR` line or `Traceback` (this is a stop: tell the lead);
- any worker timeout or worker restart line (stop);
- any line containing `SPIKE-004: could not release hold slot` — this is the
  **F-15 warning**. It is not a server error and has no traceback, but it
  means one hold slot was lost (the capacity is now 3). Tell the lead; the
  attempt ends, and the web process is restarted (step 13) before a new
  attempt;
- the `Not Found: /spike004-wait/` and `Not Found: /spike004-nope/` warnings:
  these are **normal** for the no-secret and wrong-secret checks (F-9), so say
  they are normal rather than pasting them as errors;
- the busy answer (503) writes no Django log line at all.

If you are unsure about a line, paste only its first few words and ask.

**Paste back:** the relevant lines, or "no ERROR/Traceback/timeout/restart
lines; only the expected Not Found warnings".

### Step 13. If the F-15 warning appeared (or the lead asks), restart the web process

```
cd ~/nakuru-poultry-platform/deploy/server
docker compose restart web
```

Then wait until `/health/` answers again before a new attempt.

**Paste back:** "web restarted; health ok".

### Step 14. AC5 check: no AI key names in the settings (names only)

```
cd ~/nakuru-poultry-platform/deploy/server
grep -oE '^[A-Za-z_][A-Za-z0-9_]*' app.env | grep -Ei 'anthropic|openai|gemini|api_key|ai_key' || echo "no AI key names"
```

This prints **names only**, never values. It should print `no AI key names`.

**Paste back:** the result (names or "no AI key names"). If any name matches,
tell the lead and do not paste its value.

---

## Part C — put-back (always the last step)

### Step 15. Put the copy back exactly as it was (AC6)

Do this even if the test failed, and do it first if you have to stop early.

1. Write the log window to a file for the lead (optional), then go back to the
   normal version:

```
cd ~/nakuru-poultry-platform/deploy/server
docker compose logs --since 3h web worker > /tmp/spike004-logs-final.txt
cd ~/nakuru-poultry-platform
git checkout <previous commit>       # LEAD: the commit recorded in step 2
git rev-parse HEAD
```

`git rev-parse HEAD` must print the previous commit from step 2.

2. Remove the one switch line and check the file is back:

```
cd ~/nakuru-poultry-platform/deploy/server
sed -i '/^GUNICORN_CMD_ARGS=/d' app.env
grep -c '^GUNICORN_CMD_ARGS=' app.env
grep -oE '^[A-Za-z_][A-Za-z0-9_]*' app.env | sort
sha256sum app.env
```

The count must be `0`; the entry-name list must be exactly the step 2 list;
the `sha256` line must be exactly the step 2 fingerprint. If any of the three
differs, stop and tell the lead.

3. Rebuild and restart the normal version:

```
cd ~/nakuru-poultry-platform
SKIP_PULL=1 bash deploy/server/update.sh
```

The one-off owner container is normal again (F-10). Wait for
`https://<site address>/health/` to show `{"status": "ok"}`.

4. Record the after-state with the same commands as step 2 and step 9:

```
cd ~/nakuru-poultry-platform/deploy/server
git -C ~/nakuru-poultry-platform rev-parse HEAD
grep -oE '^[A-Za-z_][A-Za-z0-9_]*' app.env | sort
sha256sum app.env
docker compose top web
docker compose exec -T web sh -c 'gunicorn --print-config config.wsgi 2>/dev/null | grep -E "^(worker_class|threads|timeout) "'
docker compose exec -T web printenv NAKURU_PROCESS
docker compose exec -T worker printenv NAKURU_PROCESS
```

They must match step 2: same commit, same entry names, same fingerprint,
`worker_class` `sync`, `threads` `1`, `timeout` `30`, 2 workers, roles `web`
and `worker`.

5. Check the waiting address is gone: on the tablet open
   `https://<site address>/spike004-wait/` and
   `https://<site address>/spike004-nope/`. Both must show the same
   "Page not found". Then open `/signin/` and `/health/`; they must work
   normally.

6. Remove the `SPIKE004_SECRET` value from the cloud-session settings (the
   lead may do this for you). Do **not** remove the test-phones password.

**Paste back:** the previous commit identifier, the entry names, the `sha256`
line, the process settings, "waiting address shows Page not found", and
"cloud secret removed". **Never paste the secret or any value.**

### Step 16. Tell the lead you are done

Send one short message: "Put-back done; after-state matches before-state" plus
the code words from the paste-backs above. The lead records the result and
writes the written SPIKE-004 answer.

---

## The one-page reminder

| Always paste | Never paste |
| --- | --- |
| commit identifiers | passwords / secrets |
| setting entry **names** | setting values |
| the `sha256` fingerprint line | the contents of `app.env` |
| counts (e.g. `4`, `3`, `0`, `1`) | sign-in codes |
| role words (`web`, `worker`) | personal data or real numbers |
| filtered log lines | an unfiltered log |

If something does not look like the "what you should see" text, stop and ask
the lead. Stopping is always safe; the copy is put back first.
