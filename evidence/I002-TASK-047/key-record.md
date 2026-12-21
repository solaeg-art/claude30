# Key record (no key value ever here)

This cloud environment is the closed spike copy while komy's key is its network secret for api.openai.com (Q-223 (a)).
No building task (TASK-048 to TASK-053) starts here before the removal and deletion below are recorded.

| Event | When | Who told | Receipt |
|---|---|---|---|
| TASK-048 (T-077) | 2026-12-21T18:31:21Z | yes: after removal and deletion (reported before 18:03Z) |
| Key created in OpenAI project kenya-poultry-spike | before 2026-12-21 (previous session) | komy | handover note 2026-12-21; key never seen by any agent |
| Saved as this environment's network secret for api.openai.com | before 2026-12-21 about 16:00Z | komy | |
| Lead's one free GET /v1/models check | 2026-12-21 | lead | |
| TASK-047 run started / finished | 2026-12-21 about 17:30Z / about 17:50Z | lead | probe, ladder rounds 1-3, 12 supplementary, 1 sunburst; 44 requests in requests.jsonl; spend USD 1.56 by usage |
| Network secret removed in environment settings | reported by komy before 2026-12-21T18:03Z | komy | komy: "both removed" (user-turn:2026-12-21/both removed); lead check 18:03:28Z: proxy refuses api.openai.com (connect_rejected, host not allowed), no key sent; host deliberately not re-allowed |
| Key deleted in the OpenAI console | reported by komy before 2026-12-21T18:03Z | komy | komy: "both removed" (user-turn:2026-12-21/both removed); exact console time not given |

## Building tasks: start time against the removal time
| Task | Start time | After removal and deletion? |
|---|---|---|

## OpenAI usage page (spike project, creation to deletion) against the run's request log
(requests in requests.jsonl: 44; usage page: komy read it on 2026-12-21 after the deletion: "About USD 1.56" (user-turn:2026-12-21/About USD 1.56), matching the run's own usage total USD 1.557265; lead's one check: 1 GET /v1/models, free; other requests, expected 0: 0 — komy's usage total matches the 44 logged requests; the lead's GET /v1/models is free)

## Key-form search result (`run_spike.py scan`)
2026-12-21 after the run: 93 files scanned (evidence folder and run copy), 0 key-form strings.
