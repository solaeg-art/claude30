# T-013 tester pass 4 — hosted run notes (blocked before baseline)

No secret value, sign-in code or test-phones password is recorded here. This
note records the UTC times and the blocker so the lead can match komy's
`/tmp/spike004-count.log` read-out and the server log window.

## What ran

- **Secret-check (AC3 no/wrong-secret sub-check): PASS.**
  - Command: `hosted_timing.py --base-url https://139-59-189-18.sslip.io --mode secret-check --out ../logs/T-013/tester-4/secret_check_run.json`
  - UTC start: `2026-12-05T16:52:01.654736+00:00`
  - UTC end:   `2026-12-05T16:52:03.291924+00:00`
  - Exit 0. `unknown`, `no_secret` and `wrong_secret` all HTTP 404 with the
    same decoded body; `no_secret_matches_unknown` and
    `wrong_secret_matches_unknown` both true; `pass: true`.
  - Meta: `secret_check_run.meta.json`; result: `secret_check_run.json`.
  - An earlier run at `2026-12-05T16:50:36Z` (file `secret_check.json`) gave
    the same result.
- **Baseline and hold: NOT RUN.** No attempt was started. The helper sign-in
  needs a sign-in code from `/test-phones/`, and that page cannot be unlocked
  in this session (see the blocker below). No hold windows, held requests,
  busy answers or per-page timed counts exist for this pass.

## Blocker: the session's test-phones password is not the hosted one

- The cloud-session value `NAKURU_TEST_PHONES_PASSWORD` is **14 bytes**, with no
  leading/trailing whitespace and no quotes.
- Hosted staging refuses a test-phones password shorter than 16 bytes at
  start-up (`config/settings/hosted_staging.py:33-34`), so a 14-byte value
  cannot be the hosted copy's password.
- Unlocking `/test-phones/` with that value returns HTTP 403 with
  "That password is not right." (wrong password), not a CSRF failure, once the
  HTTPS request carries the Origin/Referer headers. The page remains locked,
  so no phone block and no code can be read.
- The password diagnostic is `probe_password.py`; it prints only length and
  whitespace/quote flags, never the value. Output: `len=14 len_strip=14`,
  `leading_ws=False trailing_ws=False`, `status=403 wrong_password=True
  still_locked=True`.
- No method was switched (for example, asking komy to read or relay a code is
  not allowed) and no attempt was counted. This is a test-harness/credential
  blocker (S8-style stop), not a SPIKE-004 "no".

## Separate HTTPS finding for the next pass

The tester-1 `hosted_common.Session` sends no `Origin`/`Referer` header. On the
hosted HTTPS copy, its POSTs (test-phones unlock, `/signin/`,
`/signin/code/`) get HTTP 403 CSRF. A copy of the client that adds
`Origin: <base>` (and `Referer` for non-GET) gets past the CSRF check; the
test-phones page then correctly rejects the wrong password. This is a client
header issue, not a spike defect. The tester-1 scripts were not modified;
`run_hosted_script.py` in this folder is a wrapper that adds the headers and
then calls a tester-1 script's `main()`. It was validated by running the
secret-check through it, and the same header patch got the test-phones unlock
POST past CSRF to the password check (`probe_phones.py`). The
baseline/hold/load/burst scripts will need this wrapper or an equivalent header
fix when the host is HTTPS.

## Evidence paths

- `secret_check_run.json`, `secret_check_run.meta.json`
- `secret_check.json` (earlier run)
- `secret_check_runner.json` (wrapper validation run)
- `probe_password.py` (no values printed)
- `probe_phones.py` (read-only; page stayed locked)
- `run_hosted_script.py` (Origin/Referer wrapper; tester-1 scripts untouched)
- `run_secret_check.py` (UTC start/end recorder for the pre-existing script)
