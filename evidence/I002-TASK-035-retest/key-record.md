# TASK-035 re-test (T-062) key record (no key value anywhere; times only)

Written by the lead from komy's own words. Never paste a key here.

| Event | Who | Date and time | Note |
| --- | --- | --- | --- |
| Spike key created in the Anthropic console, spend limit USD 15 | komy | | |
| Key added to the cloud environment as the variable SPIKE011_ANTHROPIC_KEY | komy | | |
| Probe request (key accepted) | lead | 2026-12-16 about 20:53Z | HTTP 200; 1 step 1 request, USD 0.0183 |
| Run finished (160 of 160 requests) | lead | 2026-12-16 about 21:09Z | 160 recorded; USD 3.9976 + probe USD 0.0183 |
| Key deleted in the Anthropic console | komy | 2026-12-16, reported at about 21:12Z | komy: "Key deleted" (exact time not given; lead recorded the time of komy's message) |
| Variable SPIKE011_ANTHROPIC_KEY removed from the cloud environment | komy | 2026-12-16, reported at about 21:12Z | komy: "Variable removed" (this session keeps its start-up copy until it ends; new sessions will not have it) |
| String search (key form, and the variable's actual value, not printed) over run output, logs, report, records | lead (script scan) + tester (key-form regex) | 2026-12-16 about 21:10Z (lead scan) | script scan with the variable set: 0 files over the evidence folder, run state and T-062.md; tester pending |
| Hosted test copy settings read by name: no Claude key | komy | 2026-12-16 about 21:30Z | komy ran a names-only count on the Droplet over deploy/server .env and app.env for ANTHROPIC, CLAUDE, PLANNER_AI: all zeros; komy: "no Claude key there" |
| komy read the report (AC4) | komy | 2026-12-16 about 21:31Z | komy: "I read the report" |
