# T-013 tester pass 1 — scripts and evidence

Everything here is the tester's work for T-013. Nothing here changes the
platform repository. This pass is LOCAL ONLY; the hosted run is prepared but
not executed.

The task record (`../../tasks/T-013.md`) is the authority. The local rehearsal
is **not evidence for any AC**; it exists so komy's hosted time is not spent
on a defect that can be found locally.

## Secret handling

- The waiting-address secret is read from the environment variable
  `SPIKE004_SECRET` by name only.
- The test-phones password is read from `NAKURU_TEST_PHONES_PASSWORD` by name
  only.
- The local rehearsal generates a throwaway `secrets.token_hex(16)` (32 hex
  characters = 128 bits), writes it to `/tmp/spike004-rehearsal-secret` with
  mode 0600, and deletes it at the end. It is never printed, logged or written
  into evidence.
- Sign-in codes are never written to evidence.

## Local rehearsal (scripts)

| Script | What it does |
| --- | --- |
| `rehearsal_ctl.py` | Starts/stops gunicorn from the platform as working directory (`start-switch`, `start-switch-nodebug`, `start-noswitch`, `start-noswitch-nodebug`, `failfast`, `status`, `stop`, `cleanup`). Generates the throwaway secret. |
| `rehearsal_http.py` | 127.0.0.1 HTTP helper: reads the secret from the file, gzip-decodes, parses the access-log pid. |
| `rehearse_hold.py` | Item 2: 4 real 60 s holds across 2 workers, `limit.count` = 4, fifth = 503 BUSY < 2 s, ordinary pages quick. |
| `rehearse_secret.py` | Item 3: no/wrong secret equals an unknown address. Run with label `demo` (DEBUG=True artifact) and `debugfalse` (hosted shape). |
| `rehearse_kill.py` | Item 4: kill one worker (never the master); the replacement starts; slots are reclaimed and new holds reach 4 with the fifth busy (F-1). |
| `rehearse_noswitch.py` | Item 6: switch absent = the waiting path is just an unknown address; `/health/` ok. |
| `check_worker_class.py` | Item 1: the resolved start configuration selects `spike004.worker.Spike004ThreadWorker`; 2 worker pids; health ok. |
| `summarize_rehearsal.py` | Combines the item JSON files into `../rehearsal/summary.json`. |
| `diag_db.py` | Credential-free probe: does the demo database accept `NAKURU_PROCESS=<role>`, and how many synthetic accounts are seeded (counts only). It showed the local env file has owner credentials only. |

Local rehearsal result (2026-12-05): **all items pass**. See
`../rehearsal/summary.json` and `../rehearsal/item*.json`. Two local-only
deviations are recorded there: the copy ran `NAKURU_PROCESS=owner` (the
prepared env file has owner credentials only; T-012 recorded the same), and
the demo `DEBUG=True` technical 404 echoes the requested path — under
`DEBUG=False` (the hosted shape) the no/wrong-secret bodies are byte-identical.

## Hosted-sitting scripts

These take the base URL as an argument and read the secrets from the
environment by name only. They are dry-run locally but NOT run against the
internet in this pass.

| Script | Use |
| --- | --- |
| `hosted_common.py` | Shared HTTPS client: cookie jar, CSRF, gzip decoding, sign-in pages, phone-page code reading. |
| `hosted_timing.py` | AC1/AC2/AC3 timing client: `--mode baseline|hold|wait|secret-check`; timed requests one at a time; the hold window opens with the fifth's busy answer. |
| `hosted_load.py` | AC4 page load: the T-012 page mix and oracle (`sequential`, `concurrent`, `compare`); zero 5xx and the same status per request. |
| `hosted_bursts.py` | AC5 (iii) sign-in-code bursts: `limit` and `exact` oracles over HTTP (no DB access needed); codes never written. |
| `gzip_proxy.py` | Local stand-in for Caddy's gzip: listens on 127.0.0.1:18012 and forwards to the rehearsal copy on 127.0.0.1:18011. |
| `dryrun_checks.py` | Runs all the above against the local copy through the gzip proxy, then a DEBUG=False secret-check. |

Hosted examples (the base URL and the two environment variables are set by the
lead / cloud session; no values on the command line):

```
python hosted_timing.py --base-url https://<address> --mode baseline --out baseline.json
python hosted_timing.py --base-url https://<address> --mode hold --hold-rounds 3 \
    --hold-grace 20 --helper-phone <made-up helper> --out holds.json
python hosted_load.py --base-url https://<address> --mode sequential --out seq.json
python hosted_load.py --base-url https://<address> --mode concurrent --out conc.json
python hosted_load.py --base-url https://<address> --mode compare \
    --compare-with seq.json --current conc.json --out cmp.json
python hosted_bursts.py --base-url https://<address> --mode simultaneous \
    --limit-bursts 10 --exact-bursts 10 --phones-file phones.txt --out bursts.json
```

`--hold-grace` is the pause between the 4 holds and the fifth request; during
it komy reads `limit.count` (F-8, F-14). The hosted copy's front door
compresses with gzip; every script decodes gzip before checking the
`SPIKE-004 BUSY` / `SPIKE-004 DONE` markers (F-9).

## Dry-run result (local, 2026-12-05)

`dryrun_checks.py` result: **all passed** — baseline, one 60 s hold window,
sequential + concurrent + compare load, limit + exact bursts, and the
DEBUG=False secret-check, all through the gzip proxy. The gzip proof recorded
`Content-Encoding: gzip` and a decoded body. Evidence under
`../evidence/dryrun/` (`summary.json`, per-run JSON, captured stdout).

## Evidence layout

```
../rehearsal/    local rehearsal JSON + gunicorn logs + summary.json
../evidence/dryrun/  hosted-script dry-run JSON, stdout, summary.json
guide.md         draft step-by-step guide for komy (LEAD: markers)
scripts/         the scripts above
```

The platform repository stayed at branch `t-013-spike004`, commit `ca0a38f`,
clean; nothing was edited, staged, committed or checked out there.
