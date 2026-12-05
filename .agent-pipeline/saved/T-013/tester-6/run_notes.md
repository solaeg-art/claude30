# T-013 tester passes 6 and 7 — hosted measurement run notes

No secret value, test-phones password or sign-in code is recorded here. The
tester scripts read `SPIKE004_SECRET` and `NAKURU_TEST_PHONES_PASSWORD` from
the environment **by name only**; only their presence and byte length were
checked (32 and 24 bytes). Every request went to
`https://139-59-189-18.sslip.io` (the one granted address); nothing was run on
the server.

## Environment note (does not change the tested scripts)

This fresh container has no `/home/user/.venvs/nakuru` virtualenv, so the
tester-1 scripts (stdlib only) were run with the system `python3` through two
small launchers written under this evidence folder: `py.js` (runs
`/usr/bin/python3` with the same environment) and `run_record.js` (same, and
writes the UTC start/end meta JSON). Every POSTing script was still called
through `tester-4/run_hosted_script.py` (Origin/Referer for the HTTPS CSRF).
The tester-1 scripts were not edited. Proxy settings from the container were
inherited, so the HTTPS timings include the proxy, as the task expects.

`SPIKE004_SECRET` present (32 bytes); `NAKURU_TEST_PHONES_PASSWORD` present
(24 bytes). Neither value is printed anywhere below.

## Pass 6 timeline (UTC)

| Window (UTC) | What |
| --- | --- |
| 17:38:06.614 – 17:38:08.252 | AC3 secret-check (no/wrong secret vs unknown address) |
| 17:38:13.066 – 17:39:13.489 | real-secret path, one 60 s stand-in request |
| 17:39:17.456 – 17:39:41.254 | baseline run 1 — **INVALID** (helper sign-in 400; stale SMS code) |
| 17:40:09 – 17:40:11 | read-only phones probe (message timestamps only) |
| 17:41:27 – 17:41:29 | read-only phones probe |
| 17:41:46.825 – 17:42:13.215 | **baseline run 2 (valid, AC1)** |
| 17:43:17 – 17:43:19 | read-only phones probe |
| 17:43:25.498 – 17:53:40.084 | **hold run, 10 rounds (AC2/AC3)** |
| 17:55:00.142 – 17:58:08.559 | load, concurrent (AC4(c)) |
| 17:58:13.761 – 18:15:45.029 | load, sequential (AC4(c)) |
| 18:15:48.031 – 18:15:48.144 | load, compare (AC4(c)) |
| after 18:15:48 | bursts started; stdout printed bursts 01–03; wrapper time limit stopped it before `bursts.json` was written (pass 6 partial) |

## Pass 7 timeline (UTC)

| Window (UTC) | What |
| --- | --- |
| 18:24:46.856 – 18:24:52.593 | pre-warm: request a fresh sign-in code for each of the 5 burst accounts (no code read/printed) |
| 18:26:26.965 – 18:27:09.916 | **5 sign-in-code bursts (AC4(c)) — all pass** |

The server was unchanged between passes 6 and 7 (spike commit, nothing
waiting). No process was left running after the pass-6 stop (`pgrep` for
python3/node was empty before pass 7 started).

## Commands and results

All Python commands are shown without the outer `node ...py.js` launcher.
`.../tester-1/scripts/...` and `.../tester-4/...` are under
`.agent-pipeline/logs/T-013/`; outputs are in `.agent-pipeline/logs/T-013/tester-6/`.

### 1. AC3 secret-check

```
run_record.js secret_check.meta.json \
  tester-4/run_hosted_script.py tester-1/scripts/hosted_timing.py \
  --base-url https://139-59-189-18.sslip.io --mode secret-check \
  --out tester-6/secret_check.json
```

Result: PASS. `/spike004-nope/`, `/spike004-wait/` without the secret, and
`/spike004-wait/` with a wrong secret all returned **404 with the identical
decoded body** (`no_secret_matches_unknown=true`,
`wrong_secret_matches_unknown=true`).

### 2. Real-secret path (one stand-in request)

```
run_record.js real_secret_wait.meta.json \
  tester-4/run_hosted_script.py tester-1/scripts/hosted_timing.py \
  --base-url https://139-59-189-18.sslip.io --mode wait \
  --out tester-6/real_secret_wait.json
```

Result: PASS. `status=200`, body contains `SPIKE-004 DONE`, `elapsed_s=60.337`.

### 3. AC1 baseline

Run 1 (invalid, kept as evidence):

```
---mode baseline --rounds 10 --helper-phone +254799200101 \
  --signin-phone +254799320001 --out tester-6/baseline.json
```

Result: **pass=false**, invalid. Helper sign-in returned **400** at
`/signin/code/`, so no order page was discovered; 30 timed requests (3 per
round) only, max 0.981 s, all statuses 200. Cause: the hosted SMS arrives about
a minute after the request, and the delivered `read_code()` used the newest
message already on the phones page (an old 15:17 UTC code), not the code
requested by this run. This is a test-client timing issue on a reused account,
not a spike defect. It was not counted as a valid baseline.

Run 2 (valid, AC1):

```
---mode baseline --rounds 10 --helper-phone +254799200101 \
  --signin-phone +254799320001 --out tester-6/baseline_run2.json
```

Result: **PASS**. Helper sign-in 302; order path
`/orders/c9545131-5895-4893-911f-99f82479e5b6/`; 10 rounds × 4 requests = **40
timed requests**: 10 × GET `/signin/`, 10 × POST `/signin/` phone step (made-up
`+254799320001`, no account), 10 × GET `/orders/`, 10 × GET the order page as
the made-up signed-in helper. All statuses were the normal ones (all 200); max
**0.986 s**, median 0.447 s — every time under 2.0 s.

The valid baseline ended 17:42:13; the loaded run started 17:43:25 (about 72 s
later). The gap was the test harness waiting for the fresh SMS so the helper
could sign in; the baseline was still the no-load measurement made right
before the loaded run. Recorded for the lead's attempt-rule judgement.

### 4. AC2 / AC3 hold run (10 rounds, one helper sign-in reused)

```
---mode hold --hold-rounds 10 --hold-grace 5.0 \
  --helper-phone +254799200101 --signin-phone +254799320001 \
  --out tester-6/holds.json
```

Result: **PASS, 10/10 rounds**. Helper sign-in 302; order path as above.

Every round: 4 held requests all HTTP **200** with `SPIKE-004 DONE`, held
**60.342–60.750 s** (inside 58–65 s); fifth request HTTP **503** with body
`SPIKE-004 BUSY`, answer time **0.531–0.720 s** (all under 2 s); the 4 timed
requests (GET `/signin/`, POST phone step, GET `/orders/`, GET the order page)
all HTTP **200**, max **0.974 s** (all under 2 s), finished 7.4–8.0 s after the
first held request, i.e. inside the 50 s window.

Per-round start/end are derived from the invocation UTC end and the script's
monotonic offsets (±2 s; the server read-out has 5 s resolution):

| Round | first held sent (UTC) | fifth busy at (UTC) | held range (s) | timed max (s) |
| --- | --- | --- | --- | --- |
| 1 | 17:43:29.9 | ~17:43:35.5 | 60.342–60.606 | 0.974 |
| 2 | 17:44:31.0 | ~17:44:36.6 | 60.453–60.523 | 0.893 |
| 3 | 17:45:31.9 | ~17:45:37.5 | 60.437–60.683 | 0.699 |
| 4 | 17:46:33.0 | ~17:46:38.6 | 60.443–60.661 | 0.745 |
| 5 | 17:47:34.1 | ~17:47:39.8 | 60.441–60.476 | 0.823 |
| 6 | 17:48:35.0 | ~17:48:40.6 | 60.444–60.688 | 0.719 |
| 7 | 17:49:36.0 | ~17:49:41.7 | 60.421–60.518 | 0.790 |
| 8 | 17:50:36.9 | ~17:50:42.5 | 60.439–60.750 | 0.742 |
| 9 | 17:51:37.8 | ~17:51:43.4 | 60.520–60.584 | 0.706 |
| 10 | 17:52:38.8 | ~17:52:44.4 | 60.437–60.711 | 0.736 |

So each round holds a 4-count window of about 60 s separated by a few seconds;
komy's `/tmp/spike004-count-2.log` (5 s cadence, started 17:30:17 UTC) should
show `4` throughout each row's held range and `0` between rounds. The client
saw no 5xx, no timeout and no error in any hold; the server-side log reading is
still komy's step 12.

### 5. AC4(c) page load

Concurrent:

```
---mode concurrent --clients 16 --helper-clients 8 --rounds 10 --sleep 0.55 \
  --helper-phone +254799200101 --signin-phone-prefix +2547993100 \
  --out tester-6/load_concurrent.json
```

Result: **PASS**. 2080 requests, 16 clients, **154.044 s** (over 2 minutes),
`status_counts={"200": 1920, "400": 160}`, **zero 5xx**, zero errors.

Sequential:

```
---mode sequential --clients 16 --helper-clients 8 --rounds 10 --sleep 0 \
  --helper-phone +254799200101 --signin-phone-prefix +2547993100 \
  --out tester-6/load_sequential.json
```

Result: **PASS**. Same 2080 requests one at a time, **1020.875 s**,
`status_counts={"200": 1920, "400": 160}`, zero 5xx, zero errors.

Compare:

```
---mode compare --compare-with tester-6/load_sequential.json \
  --current tester-6/load_concurrent.json --out tester-6/load_compare.json
```

Result: **PASS**. 2080 keys compared, **0 mismatches**, zero 5xx in both runs.

The **160 HTTP 400** answers are the deliberately wrong sign-in codes: one
`POST /signin/code/` per client per round (16 × 10 = 160), which the platform
correctly refuses; they are the same in both runs. Sequential used
`--sleep 0` (the concurrent run used the script default 0.55 s) so the
comparison could fit this sitting; the oracle is per-request status equality
and zero 5xx, so pacing does not change it. This is the only load-parameter
deviation and is recorded here for the lead.

### 6. Pass-6 partial bursts (the stopped run)

Command (same plan; aborted):

```
---mode simultaneous --limit-bursts 2 --exact-bursts 3 \
  --phones-file ../logs/T-013/burst-phones-5.txt \
  --out tester-6/bursts.json
```

As far as I can tell from the captured stdout, **bursts 01, 02 and 03
completed and each reported `oracle=pass`** (limit +254799400001, limit
+254799400002, exact +254799400003), then the wrapper time limit stopped the
command while it was on burst 04. No `bursts.json` was written. Burst 04
(`exact`, +254799400004) requests its code before printing, so a sign-in-code
request for +254799400004 may have gone out; no burst-04 code attempts appear
in the captured output. Nothing was left running.

### 7. Pass-7 bursts (AC4(c))

Because the delivered `read_code()` picks the newest message and hosted SMS is
about a minute behind, a reused account would read its previous code. Before
the bursts I requested one fresh code for each of the five reserved accounts
(`prewarm_bursts.py`, requests only, no code read/printed/stored) and waited
90 s; this makes the fresh, unused code the newest message when each burst
runs. All five account requests returned 200 (`prewarm_bursts.meta.json`).

```
run_record.js bursts_pass7.meta.json \
  tester-4/run_hosted_script.py tester-1/scripts/hosted_bursts.py \
  --base-url https://139-59-189-18.sslip.io --mode simultaneous \
  --limit-bursts 2 --exact-bursts 3 \
  --phones-file ../logs/T-013/burst-phones-5.txt \
  --out tester-6/bursts_pass7.json
```

Result: **PASS, 5/5 oracles**. One distinct reserved account per burst; each
burst requested a fresh code; no code value was written.

| Burst | Kind | Account | Simultaneous wrong codes | Oracle outcome |
| --- | --- | --- | --- | --- |
| 01 | limit | +254799400001 | 20 (all 400) | right code refused (400) — pass |
| 02 | limit | +254799400002 | 20 (all 400) | right code refused (400) — pass |
| 03 | exact (odd) | +254799400003 | 4 (all 400) | right code accepted (302) — pass |
| 04 | exact (even) | +254799400004 | 4 (all 400), 5th wrong 400 | right code refused (400) — pass |
| 05 | exact (odd) | +254799400005 | 4 (all 400) | right code accepted (302) — pass |

Both exact-count outcomes (odd accepted, even refused after the 5th wrong) are
covered. This is the owner-approved 5-burst repeat (weaker evidence than the
original 20), recorded as such.

**Isolation caveat:** accounts +254799400001–003 are the same ones pass-6
bursts 01–03 already used (only these five accounts exist); +254799400004 may
have had a code request from the stopped pass-6 burst 04, and +254799400005 was
unused. The pre-warm made each account's newest message a fresh code, so each
pass-7 burst used a fresh code, but three accounts were reused across the
stopped and resumed runs. Recorded honestly for the reviewer.

## Acceptance-criteria coverage (this pass)

| AC | Covered by this pass | Status |
| --- | --- | --- |
| AC1 | Baseline run 2: 10 each of the 4 timed requests, all normal statuses, max 0.986 s | **Met** (hosted). Run 1 invalid and kept. |
| AC2 | 10 hold rounds; 4 timed requests per round inside the window, all 200, max 0.974 s | **Met** (hosted). |
| AC3 | Every round: fifth 503 BUSY in 0.53–0.72 s, 4 held 200 DONE in 60.34–60.75 s; no/wrong secret 404 identical to unknown; real secret 200 DONE 60.337 s | **Met** (hosted). |
| AC4(a) | Roles web/worker were lead-verified during the sitting (steps 6–10); not re-read by the tester | **Needs komy's step 9/12 output** to be recorded as tester evidence |
| AC4(b) | Worker loop log lines | **Needs komy's step 12 logs** |
| AC4(c) | 2080 requests × 16 clients concurrent (154 s) vs sequential; 0 mismatches, 0 5xx; 5 bursts all pass | **Tests met**; its log lines still need komy's step 12 |
| AC5 | No AI-key names / no outbound check on the copy | **Needs komy's step 14 names**; code-side review stands |
| AC6 | Put-back | **Not run by tester** — lead/komy step |
| AC7 | Spike branch adds files only | **Not re-run here** (no repository in this container); reviewer's git evidence stands |

## Still pending from komy / the server (not tester-testable here)

- Step 11: `/tmp/spike004-count-2.log` read-out matched against the hold table
  above (expect 4 per hold, 0 between).
- Step 12: server logs for the whole window (zero server error, worker timeout,
  worker restart, traceback; the no-secret and wrong-secret `Not Found` lines
  are normal; the F-15 release warning must be absent).
- Step 14: AC5 names-only settings check (`no AI key names`).
- Step 9: roles web/worker and the worker-loop lines (AC4 a/b).
- Step 15/16: put-back and after-state record (AC6), then the lead's written
  SPIKE-004 answer.

## Evidence files

`secret_check.json`, `real_secret_wait.json`, `baseline.json`,
`baseline_run2.json`, `holds.json`, `load_concurrent.json`,
`load_sequential.json`, `load_compare.json`, `bursts_pass7.json`; UTC windows in
the matching `*.meta.json`; pass-6 partial burst stdout is in this session's
tool log (no `bursts.json` was written); `prewarm_bursts.py`,
`prewarm_bursts.meta.json`; `summarize_tester6.py`; launchers `py.js`,
`run_record.js`; read-only probes `probe_phones*.meta.json`.
