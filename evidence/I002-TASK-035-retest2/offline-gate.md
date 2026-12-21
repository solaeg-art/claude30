# T-065 AC2 offline gate (b991c23 copy; no key, no network, no request)

Result: PASS. A reply written by following the b991c23 instruction text literally is not refused by construction
(it passes `check.refusal_reason`, `check_reply` and `plans.fill` in all 24 combinations of 6 fixtures x 2 steps x 2
languages), and a reply with `{asked_total}` or `{birds_total}` is refused as `unlisted_slot` in all 24 (the wall is known).
This says nothing about what real Claude writes; the paid run measures that.

- Script: `offline-check.py` (run from `/home/user/spike-011b`); output: `offline-check-output.txt`.
- T-063's own `offline-check.py`, unchanged, run against the b991c23 copy: `offline-check-t063-rerun-output.txt`.
- Run: `env -u SPIKE011_ANTHROPIC_KEY -u ANTHROPIC_API_KEY -u ANTHROPIC_AUTH_TOKEN /home/user/spike-011b/venv/bin/python offline-check.py`
