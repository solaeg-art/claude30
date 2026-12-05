# T-013 tester pass 3 — 5 burst accounts: fairness check

Preparation only. No hosted request, no server change, no task-record edit, no
secret value read or written. This is not evidence for any acceptance
criterion.

## Verdict

**NOT FAIR for 5 accounts reused 4 times each with the scripts as they stand.**
The platform side is fine (one live code per account, no per-account request
limit), but the burst client can read the *previous* burst's code SMS from the
test-phones page, because the page keeps 24 hours of messages and
`read_code()` returns the first code it finds without waiting for a message
newer than its own request. With any reuse, a burst can therefore test a stale
code (and a late worker send can leave a different live row mid-burst). The
oracle is then timing-dependent rather than a check of a fresh code.

**Minimum fair with the current scripts: 20 distinct accounts, one per burst.**
Five accounts would become fair only with a small script change that records
the newest message before `POST /signin/` and waits for a newer one before
reading the code. No argument-only change can fix it.

## 1. Fresh, single live code?

### Platform/database side: yes, but only at SMS-send time

- `apps/parties/auth.py:27-43` — `start_signin()` only calls
  `outbox.queue_template(..., code=(OneTimeCode.PURPOSE_SIGNIN, account.id))`.
  It does **not** create or replace the code row at request time, and it has no
  per-account or per-number request limit.
- `apps/sms/outbox.py:28-54`, `:57-64` — the request is a queued outbox row.
  The worker sends it later.
- `apps/sms/outbox.py:81-146`, code creation at `:112-115` — the code is issued
  by `codes.issue(...)` at send time.
- `apps/core/codes.py:15-27` — `issue()` deletes every earlier row for the same
  purpose and owner, then creates exactly one row. So when the new SMS is sent,
  older codes are invalidated and the account has one live code.
- `apps/core/models.py:128-143` — the attempt counter and expiry live on that
  one `OneTimeCode` row.
- `apps/core/codes.py:37-54` — `check()` consumes the row on a correct code and
  deletes it after 5 wrong attempts (`MAX_ATTEMPTS = 5`, `:12`). A new `issue()`
  deletes the old row, so old attempts do not carry into a new code.
- No other sign-in request limit exists: a search of `apps/` and `config/` for
  rate-limit/throttle terms finds only `MAX_ATTEMPTS = 5` at
  `apps/core/codes.py:12,48`. The test-phones page's 20-wrong-password limit
  (`apps/testphones/views.py:21,45-55`) is for the unlock password, not sign-in
  codes, and the scripts unlock once with the correct password.
- Sign-in sessions do not carry: each burst makes a fresh `C.Session`
  (`hosted_bursts.py:108`), and the accepted odd exact-count burst logs in only
  its own throwaway session. An earlier session cannot change a later burst.

So 4 uses do **not** trip a per-account request limit, and each new sent code
resets the attempts.

### Burst-client side: no, a reused account can read an old code

- `apps/testphones/inbox.py:18`, `:31-42` — every SMS body is kept for 24 hours
  and appended; consuming/deleting the `OneTimeCode` does not remove the SMS
  text from the test-phones page.
- `.agent-pipeline/logs/T-013/tester-1/scripts/hosted_common.py:173-194` —
  `parse_code_from_phones()` returns the first 6-digit code in the **newest**
  message for that phone.
- `hosted_common.py:197-216` — `read_code()` returns as soon as any code is
  found; it has no “wait for a message newer than this request” marker.
- `hosted_bursts.py:107-172` — `run_burst()` does `POST /signin/`, then
  `read_code(...)` immediately. If the worker has not yet sent this request's
  SMS, the newest message is the previous burst's code SMS, so the burst uses
  that old code as its “right” code.

Consequences for a reused account:

- **Limit burst** (`hosted_bursts.py:123-137`): the oracle can pass for the
  wrong reason (the code row is absent or was created later), or fail if a late
  issue leaves a live row and the stale code is not it.
- **Exact-count odd burst** (`hosted_bursts.py:144-154`): it expects the right
  code to be accepted (302). A stale right code is usually 400, so the oracle
  fails; if the new SMS happened to land first, it passes. That makes the
  result timing-dependent.
- **Exact-count even burst** (`hosted_bursts.py:155-166`): it can pass against
  a stale code, but then it is not testing the intended fresh code.
- A **late code row** can also be issued after the burst's checks and stay live
  into the next burst. The next request only replaces it when its own SMS is
  sent, not when the request is made.

So the platform’s “replace on issue” guarantee is real, but the script does not
reliably obtain the code from *this* request when the same phone has earlier SMS
history.

## 2. Do the bursts run one after another?

Yes. `hosted_bursts.py:197-211` runs one `run_burst()` at a time in a plain
loop; the next burst starts only after the previous one finishes. The
simultaneous send of wrong codes inside one burst (`:53-76`) is the intended
configuration (iii) concurrency and belongs to one account/code, not to two
bursts. With 5 phones, an account recurs every 5 bursts, never in two bursts at
once.

The added page load uses the fixture helper phone (`--helper-phone`), not the
burst phones, so it does not overlap the burst accounts either. The only way to
break this ordering is to start a second burst process or point the load at the
burst phones; do not do either.

## 3. Minimum that is fair

With the current `hosted_bursts.py` + `hosted_common.py`, the minimum is
**20 distinct accounts** (one per burst): an account used for the first time has
no earlier code SMS, so `read_code()` waits for its own new message. Any reuse
(including 10 accounts twice) is unsafe for the same reason.

If the owner wants 5, the script needs a code change (not an argument change):
before `POST /signin/`, record the newest message marker for the phone (for
example its timestamp or count); after `POST /signin/`, wait until a newer
message appears and parse that code. That would make 5 reusable accounts fair.
It needs a local dry-run, which is not possible in this pass because no local
copy is running.

## 4. Files

Because the verdict is NOT FAIR, the requested 5-account `burst-phones.txt` and
five-party `step4b.md` are **not** written. The pass-2
`.agent-pipeline/logs/T-013/tester-2/burst-phones.txt` already holds the
20-account fair list. No script argument change fixes the reuse issue; the
choice is 20 distinct accounts with the current script, or a small script change
plus dry-run to use 5.

The spike branch's Base-sha `3d70a84` has the same sign-in semantics for this
question (`apps/core/codes.py`: `issue()` replaces, `check()` is the locked
5-attempt version; `apps/parties/auth.py`: no request limit), so deploying the
spike does not change the verdict.

One separate caveat: the simultaneous wrong-code oracles need the locked
`check()` that the spike branch has. At `caa931d` the `check()` has no
transaction/`select_for_update`, so simultaneous wrong codes can race the
attempt counter and the 5-try limit may not hold exactly. The bursts must
therefore run on the spike commit (Base-sha `3d70a84` plus the spike files),
not on `caa931d`; this is independent of the 5-vs-20 account question.
