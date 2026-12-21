# TASK-035 key record (no key value anywhere; times only)

Written by the lead from komy's own words. Never paste a key here.

| Event | Who | Date and time | Note |
| --- | --- | --- | --- |
| Spike key created in the Anthropic console, spend limit USD 15 | komy | before 2026-12-16 16:52Z | komy wrote "SAVED" at about 16:52Z (UTC); creation time not given separately |
| Key added to the cloud environment as the variable SPIKE011_ANTHROPIC_KEY (the platform refuses network secrets for Anthropic hosts) | komy | 2026-12-16 about 16:52Z | komy wrote "SAVED"; not visible to the session that was running then, so the trial continues in a new session |
| First probe request (HTTP 200, key accepted) | lead | 2026-12-16 about 16:55Z | 1 request, USD 0.0109; reply cut at 1,024 written word-pieces and refused by the check (expected finding) |
| Run finished (160 of 160 requests, USD 1.79 recorded + USD 0.01 probe) | lead | 2026-12-16 about 17:00Z | script `scan` with the variable still set: 0 files with a key-form string |
| Key deleted in the Anthropic console | komy | 2026-12-16 before 17:11Z | komy wrote "I deleted the key and removed the variable"; exact time not given |
| Variable SPIKE011_ANTHROPIC_KEY removed from the cloud environment | komy | 2026-12-16 before 17:11Z | same message; this running session still holds the old copy in memory until it ends |
| String search (key form, and the variable's actual value, not printed) over run output, logs, report, records | lead (script scan) + tester (key-form regex) | 2026-12-16 about 17:02Z and 17:15Z | result: 0 hits in both |
| Hosted test copy settings read by name: no Claude key | komy | 2026-12-16 about 17:14Z | komy wrote "no Claude key there" |
