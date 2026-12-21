# TASK-035 re-test 2 (T-065) key record (no key value anywhere; times only)

Written by the lead from komy's own words. Never paste a key here.

| Event | Who | Date and time | Note |
| --- | --- | --- | --- |
| Offline gate (AC2) result | lead (from senior-dev-1 output) | 2026-12-17 | PASS; re-run by the lead on the rebuilt copy 2026-12-17 04:00 UTC, output same as `offline-check-output.txt` |
| Spike key (NEW) created in the Anthropic console, spend limit USD 15 | komy | 2026-12-17 (time not given) | komy said "Key added" in the previous session |
| Key added to the cloud environment as the variable SPIKE011_ANTHROPIC_KEY | komy | 2026-12-17 (time not given) | as above |
| Variable seen by name in the lead's session | lead | 2026-12-17 04:00 UTC | name only, never the value (new session) |
| komy says "go" (per-run key and spend approval) | komy | 2026-12-17 04:30 UTC | in chat, new session |
| Probe request (key accepted) | lead | 2026-12-17 (just after "go") | HTTP 200; USD 0.0135; probe reply refused by the check (content:number) |
| Early stop (first 8 step 2 replies all refused for one reason): pause, komy asked, komy's answer | lead / komy | — | did not happen: the first 8 step 2 refusals had different reasons |
| Run finished (160 of 160 requests) | lead | 2026-12-17 (two batches, no stop) | USD 3.7093 for the 160, plus USD 0.0135 probe = USD 3.7228 |
| Key deleted in the Anthropic console | komy | 2026-12-17 (told the lead by 19:00 UTC) | komy said "Key and variable removed" |
| Variable SPIKE011_ANTHROPIC_KEY removed from the cloud environment | komy | 2026-12-17 (told the lead by 19:00 UTC) | as above; this running session still holds its start-up copy until it ends, and no further request uses it |
| String search (key form, and the variable's actual value, not printed) over run output, logs, report, records | lead (script scan) + tester (key-form regex) | 2026-12-17 | script scan over this folder and /home/user/spike-011b/state: 0 files with a key-form string or the variable's value (value not printed); tester-2 key-form regex over this folder and T-065.md: 0 hits |
| Hosted test copy settings read by name: no Claude key | komy | 2026-12-17 (told the lead after 19:00 UTC) | komy: "No key" |
| komy read the report (AC7) | komy | 2026-12-17 (told the lead after 19:00 UTC) | komy: "report read" |
