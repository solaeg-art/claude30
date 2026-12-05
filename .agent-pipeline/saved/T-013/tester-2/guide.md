# SPIKE-004 hosted sitting — guide for komy

This guide is read one step at a time. **Do not run several steps at once.**
After each step, paste back only what the step asks for.

Steps 1 to 3 were done and recorded on 2026-11-27 (server commit
`caa931d839459d1e98657627053669b0752766c0`, clean). Nothing on the server has
changed since. The lead will start you at **Step 4**.

Plain-language rule for this whole sitting:

- **Never paste a password, a secret, or the contents of `app.env` into the
  chat.** The guide only ever asks you to paste *names*, *counts*,
  *fingerprints*, *commit identifiers*, and *log lines*.
- If a command shows something you do not understand, stop and tell the lead;
  do not copy it.
- Made-up people, made-up numbers, made-up orders only. If you see anything
  that looks real, stop and tell the lead before going on.
- **Put-back (step 15) is always the last step, even if the test fails or you
  have to stop early.** If you have to stop early, do put-back first.

The lead fills in the places marked **LEAD:** before this is sent to you.

---

## What the lead must fill in (LEAD:)

| Item | Value |
| --- | --- |
| The site address | `https://139-59-189-18.sslip.io` (check it is still this) |
| The platform folder on the droplet | `/root/nakuru-poultry-platform` (= `~/nakuru-poultry-platform` as root; from docs/runbooks/droplet-deploy.md) |
| The spike branch and exact commit | Branch `t-013-spike004`. Exact commit: `ca0a38f69f8d66b1793931d96c695b6d94a0450e` (lead checked: its added lines equal the reviewed builder-2 patch, F-1/F-2 fix included; it was pushed after review pass 2). |
| How the spike commit reaches the server | `git fetch https://github.com/solaeg-art/kenya-poultry t-013-spike004` (the repository is public; no token) |
| The made-up helper phone for the timed order pages | `+254799200101` (made up in step 4) |
| The timed sign-in phone (a made-up number with **no account**) | `+254799320001` (made up, no account, so it never gets a live code) |
| The load's sign-in phone prefix (made-up numbers with **no accounts**) | `+2547993100` (the tester adds `00`–`15`, giving `+254799310000`–`+254799310015` — all unknown, so no code and no sign-in limit is touched) |
| The reserved burst accounts | 20 made-up helper-role accounts, phones `+254799400001`–`+254799400020`. **They must already exist as accounts** (the burst script asks each for a sign-in code). **[ask lead]** confirm the count/list and whether they already exist; if they must be created, see step 4b. |
| The fixture phones made in step 4 (made up, not secret) | supplier `+254799200102`; pickup agrovet `+254799200103`; farmer `+254799200104` |
| The name of the cloud-session value for the waiting secret | `SPIKE004_SECRET` — already set; its fingerprint matches `/root/spike004-secret`; never paste it |
| The name of the cloud-session value for the test-phones password | `NAKURU_TEST_PHONES_PASSWORD` — already set; never paste it |
| Who removes the cloud-session values at the end | komy, guided by the lead (only `SPIKE004_SECRET`; the test-phones password stays) |

---

## Part A — before anything is changed

### Step 1. Open the server screen and find the platform folder

*(Already done and recorded. Kept here for reference.)*

On the DigitalOcean page for the droplet, tap **Console**. It logs you in as
`root`. Then type:

```
cd ~/nakuru-poultry-platform
git rev-parse HEAD
git status --short
```

What you should see: one long commit identifier, and nothing after
`git status --short` (a clean folder).

**Paste back:** the commit identifier and "clean" (or the lines you see).

### Step 2. Record the before-state (this is the value put-back must match)

*(Already done and recorded. Kept here for reference.)*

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

*(Already done and recorded. Kept here for reference.)*

On the tablet:
1. Open `https://<site address>/` and read the banner. It should say this is a
   pilot test copy with made-up data only.
2. Open `https://<site address>/test-phones/`, enter the test-phones password,
   and look at the phone list. Every number should be a made-up test number.
3. Look at the groups and parties you can see in the back office if you are
   signed in.

**Paste back:** a sentence such as "Banner says made-up data only; the names
and numbers I saw are made-up; kinds seen: made-up groups, farmers, orders,
phones." Do **not** paste any personal data. If anything looks real, stop and
tell the lead.

### Step 4. Make the made-up helper, group and open order (the fixtures AC1 needs)

This step makes the smallest set of made-up records the timed pages need. Use
**only** the names and numbers below.

Why each record is needed (one line each, from the platform code):
- a **pickup agrovet** party: a group cannot be created without a party holding
  the pickup-agrovet role;
- a **supplier** party: only a supplier session can post an input price and open
  a group order;
- a **helper** party: this is the made-up signed-in helper whose order list and
  order page are timed;
- a **product** if the catalogue has no usable one: an order must name a
  product;
- a **group** with the pickup agrovet;
- one **open order** for that group, opened by the supplier;
- one made-up **farmer** registered by the helper into that group: the code
  shows a helper only open orders of groups whose farmers have chosen that
  helper, so without this the helper would see "No orders."

Use these made-up names and numbers (never komy's number):
- helper: organisation `Spike004 Helper`, contact `Spike004 Helper Contact`,
  phone `+254799200101`, kind `helper`, role `helper`;
- supplier: organisation `Spike004 Feeds`, contact `Spike004 Supplier Contact`,
  phone `+254799200102`, kind `supplier`, role `supplier`;
- pickup agrovet: organisation `Spike004 Agrovet`, contact
  `Spike004 Agrovet Contact`, phone `+254799200103`, kind `agrovet`, role
  `pickup agrovet`;
- product (only if needed): name `Spike004 Feed`, input type `feed`, class
  `Feed`, unit `bags`;
- group: name `Spike004 Group`, area `Spike004 Area`, pickup agrovet
  `Spike004 Agrovet`;
- order: product `Spike004 Feed` (or the existing usable product from 4.7),
  group `Spike004 Group`, locked price `1000`, delivery cost `100`, delivery
  date = **today + 10 days**, minimum quantity `1`;
- farmer: name `Spike004 Farmer`, phone `+254799200104`, county `Nairobi`,
  location `Spike004`, segment `Layer`, birds per cycle `100`, language
  `English`, group `Spike004 Group`.

Never register a farmer with a party's number. Never change an existing
setting or page in this step; only create these made-up records.

#### How to read any sign-in code (used several times below)

1. On the sign-in page type the phone and tap **Send code**.
2. In a new tab open `/test-phones/`; enter the test-phones password (the value
   stored as `NAKURU_TEST_PHONES_PASSWORD` — never paste it). Tap **Open**.
3. Find the block for the phone you just used. The newest 6-digit code is in
   the newest message. If it is not there, refresh the page; the worker sends
   the SMS within about a minute (allow up to two).
4. Back on the **Enter the code** page, type the 6 digits, keep the only role
   shown, and tap **Sign in**.
5. For komy only: after the SMS code, enter the 6-digit code from komy's
   authenticator app on the `/komy/otp/` page.

Never paste a code or the test-phones password into the chat.

#### 4.1 Sign in as komy (skip if the top bar already shows `komy`)

- Open `/signin/`, phone `+254799200000`, tap **Send code**.
- Read the code as described above (komy's **sign-in** code is on
  `/test-phones/`; komy's **authenticator** code is never there).
- Enter the 6 digits, role `komy`, tap **Sign in**.
- Enter the authenticator code on `/komy/otp/` and tap **Verify**.

Expected: the **Back office** page opens.

**Paste back:** "komy signed in: yes/no".

> If the terms page later shows an error or no version, stop and tell the lead.
> The current terms are seeded by the database setup and must not be created by
> you.

#### 4.2 Look before you create

Open **Parties, checks and terms** (`/komy/parties/`), **Groups**
(`/komy/groups/`), and **Orders and guardrail** (`/komy/orders/`).

If `Spike004 Helper`, `Spike004 Feeds`, `Spike004 Agrovet`, `Spike004 Group`,
or an open `Spike004` order already exists, reuse it and skip the matching
creation below. But if a party with one of those names has a **different
phone** from the one in this guide, or `Spike004 Group` has a different pickup
agrovet, **stop and tell the lead** instead of reusing it. Otherwise continue.

**Paste back:** "existing Spike004 fixtures: none" or the names you found.

#### 4.3 Create the pickup agrovet

Open `/komy/parties/`. In **Create party**:
- Kind: `agrovet`
- Organisation: `Spike004 Agrovet`
- Contact person: `Spike004 Agrovet Contact`
- Phone: `+254799200103`
- Roles: `pickup agrovet`
- Lead farmer: `no`
- Tap **Create party**.

Expected: "Party created." and `Spike004 Agrovet` in the table.

**Paste back:** "pickup agrovet created: yes/no".

#### 4.4 Record its check

Tap `Spike004 Agrovet` in the table. In **Record checks**:
- Business registration ref: `SPIKE004-BR-AGROVET`
- Licensed agrovet record ref: `SPIKE004-LIC-AGROVET`
- Tap **Record checks**.

Expected: the page shows the checks and `Checked yes`. (For a feed order
neither check is strictly required; recording them keeps the party usable if
the only existing product is a non-prescription item.)

Do **not** sign the pickup agrovet in: no rule in this fixture path checks a
pickup party's terms for a feed order.

**Paste back:** "pickup check recorded: yes/no".

#### 4.5 Create and check the supplier

Open `/komy/parties/`. In **Create party**:
- Kind: `supplier`
- Organisation: `Spike004 Feeds`
- Contact person: `Spike004 Supplier Contact`
- Phone: `+254799200102`
- Roles: `supplier`
- Lead farmer: `no`
- Tap **Create party**.

Then tap `Spike004 Feeds` in the table and use **Record checks** with:
- Business registration ref: `SPIKE004-BR-SUPPLIER`
- Licensed agrovet record ref: `SPIKE004-LIC-SUPPLIER`
- Tap **Record checks**.

Expected: created; the page shows `Checked yes`.

**Paste back:** "supplier created and checked: yes/no".

#### 4.6 Create the helper

Open `/komy/parties/`. In **Create party**:
- Kind: `helper`
- Organisation: `Spike004 Helper`
- Contact person: `Spike004 Helper Contact`
- Phone: `+254799200101`
- Roles: `helper`
- Lead farmer: `no`
- Tap **Create party**.

Expected: `Spike004 Helper` in the table. No check is needed for a helper.

**Paste back:** "helper created: yes/no".

#### 4.7 Use an existing product, or add a feed product

Open `/config-admin/orders/product/` (Configuration; komy is already signed in
and authenticator-verified).

- If the list already has a **Feed** or **Non-prescription veterinary item**
  product, write down its name and skip the rest of this step.
- If it has no usable product, tap **Add product** and fill:
  - Name: `Spike004 Feed`
  - Input type: `feed`
  - Product class: `Feed`
  - Unit: `bags`
  - Tap **Save**.

Expected: at least one usable product is in the list.

**Paste back:** the product name you will use.

#### 4.8 Create the group

Open `/komy/groups/`. In **Create group**:
- Name: `Spike004 Group`
- Area: `Spike004 Area`
- Pickup agrovet: `Spike004 Agrovet` (the list shows only parties with the
  pickup role)
- Tap **Create group**.

Expected: `Spike004 Group` in the table with `Spike004 Agrovet` as its pickup
agrovet.

**Paste back:** "group created: yes/no; pickup agrovet: Spike004 Agrovet".

#### 4.9 Sign in as the supplier, accept the terms, post a price, open the order

1. Tap **Sign out** (top right). Open `/signin/`, phone `+254799200102`, tap
   **Send code**. Read the code as described above, choose role `supplier`,
   tap **Sign in**.
2. If the **Terms** page appears, tap **I accept these terms**. A supplier
   cannot post a price or open an order before accepting.
3. Open **Prices** (`/prices/`):
   - Input: the product from 4.7
   - Ex-depot price (KES): `1000`
   - Delivery (KES): `100`
   - Tap **Post**.
   Expected: "Price posted." and a row in the price history.
4. Open `/orders/new/`:
   - Group: `Spike004 Group`
   - Input: the same product
   - Locked unit price (KES): `1000` (must **not** be above your posted
     ex-depot price; equal is fine)
   - Delivery cost for the whole order (KES): `100`
   - Delivery date: a date **10 days from today** (the code refuses anything
     less than 9 days from today)
   - Your minimum quantity: `1`
   - Tap **Open the order**.

Expected: the order's page opens with the badge **Open** (not "held"; "held"
only happens when the locked price is above the posted price).

**Paste back:** "supplier signed in: yes/no; terms accepted: yes/no; price
posted: yes/no; order open: yes/no".

> If the page says group buying for this product class is switched off, stop
> and tell the lead. Do not change a switch yourself.

#### 4.10 Sign in as the helper, accept the terms, register one made-up farmer

1. Tap **Sign out**. Open `/signin/`, phone `+254799200101`, tap **Send code**.
   Read the code as described above, choose role `helper`, tap **Sign in**.
2. If the **Terms** page appears, tap **I accept these terms**. A helper
   cannot register a farmer or open the order list before accepting.
3. Tap **Register a farmer** (or open `/farmers/register/`) and fill:
   - Name: `Spike004 Farmer`
   - Farmer's phone: `+254799200104`
   - County: `Nairobi`
   - Location: `Spike004`
   - Segment: `Layer`
   - Birds per cycle: `100`
   - Language: `English`
   - Group: `Spike004 Group`
   - Tap **Send code and notice to the farmer**.
   Expected: the page says the code and notice were sent and the farmer must
   reply from their own phone. **Do not reply for the farmer.** The farmer can
   stay unregistered; this registration is what links the helper to the group,
   so the open order becomes visible to the helper.

**Paste back:** "helper signed in: yes/no; terms accepted: yes/no; farmer
registered: yes/no".

#### 4.11 Confirm the timed pages work for the helper

Still signed in as the helper:
1. Open `/orders/`. Expected: at least one row for a `Spike004` open order
   in `Spike004 Group`.
2. Tap that row. Expected: the order's page opens with the **Open** badge.

**Paste back:** "helper sees the open order: yes/no; order page opens: yes/no".

> If the order list says "No orders." or the order page is not found, stop and
> tell the lead: the timed request would fail.

Finally, tap **Sign out**. The tester signs the helper in from its own program;
the tablet session is not used for the timing.

### Step 4b. Only if the lead asks: make the reserved burst accounts

The added load's sign-in bursts need **existing** made-up accounts. If the lead
says they do not already exist, make 20 helper parties the same way as 4.6:

| # | Organisation | Contact | Phone | Kind | Role |
| --- | --- | --- | --- | --- | --- |
| 01 | `Spike004 Burst 01` | `Spike004 Burst Contact 01` | `+254799400001` | helper | helper |
| 02 | `Spike004 Burst 02` | `Spike004 Burst Contact 02` | `+254799400002` | helper | helper |
| … | … | … | … | … | … |
| 20 | `Spike004 Burst 20` | `Spike004 Burst Contact 20` | `+254799400020` | helper | helper |

Use Lead farmer `no`. No check and no terms acceptance are needed for a burst
account: the burst only asks it for a sign-in code and tries wrong codes. Each
account must be active. The tester reads the 20 phones from a file.

**Paste back:** the number created (for example `20`) and "no duplicates".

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

### Step 6. Put the spike version on the server

The reviewed spike code is commit `ca0a38f69f8d66b1793931d96c695b6d94a0450e`
(lead-checked: it holds the F-1/F-2 fix).

```
cd ~/nakuru-poultry-platform
git fetch https://github.com/solaeg-art/kenya-poultry t-013-spike004
git checkout ca0a38f69f8d66b1793931d96c695b6d94a0450e
git rev-parse HEAD
git status --short
```

What you should see: `git rev-parse HEAD` prints exactly the commit the lead
gave you, and `git status --short` prints nothing.

**Paste back:** the commit identifier and "clean".

Do not merge anything and do not open a pull request.

### Step 7. Add the one switch line using the secret already on the server

The secret already exists in the root-only file `/root/spike004-secret`. Its
fingerprint matches the cloud-session value `SPIKE004_SECRET` that the tester's
program reads. **Do not generate a new secret, do not print this one, and do
not store it in the cloud settings again — that is already done.**

Type these lines one at a time. None of them prints the secret.

```
cd ~/nakuru-poultry-platform/deploy/server
test -s /root/spike004-secret && echo "secret file present"
wc -c < /root/spike004-secret
grep -Eq '^[0-9a-fA-F]{32,}$' /root/spike004-secret && echo "secret format ok"
SECRET=$(cat /root/spike004-secret)
printf 'GUNICORN_CMD_ARGS="--threads 8 --timeout 120 --config spike004/gunicorn_spike.py --env SPIKE004_SECRET=%s"\n' "$SECRET" >> app.env
unset SECRET
```

What to check:
- the first line prints `secret file present`;
- the length is **32 or more** (a count, not the value);
- the format line prints `secret format ok`;
- if any check fails, **stop** and tell the lead (do not make a new secret).

Now check that exactly one switch line was added, and list the entry names again
(names only):

```
grep -c '^GUNICORN_CMD_ARGS=' app.env
grep -oE '^[A-Za-z_][A-Za-z0-9_]*' app.env | sort
```

The first command must print `1`. The list must be the same names as step 2
plus one new name, `GUNICORN_CMD_ARGS`.

**Paste back:** "secret file present; length NN; format ok; switch count 1;"
and the entry names (names only). **Never paste the secret or any value.**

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
(the tester sets the pause to about 20 seconds — long enough for you to read
and paste the count). During that pause, read the count:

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
`LEAD:` item at the top: **each must already be an existing active helper-role
account** (the script asks each for a fresh sign-in code). The tester reads
them from a file; if the lead says they must be created, use step 4b.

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
git checkout caa931d839459d1e98657627053669b0752766c0   # the commit recorded in step 2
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

6. The `SPIKE004_SECRET` cloud-session value: ask the lead whether to remove
   it (the lead may do this for you). Do **not** remove the test-phones
   password.

**Paste back:** the previous commit identifier, the entry names, the `sha256`
line, the process settings, "waiting address shows Page not found", and
"cloud secret handled as the lead said". **Never paste the secret or any
value.**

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
