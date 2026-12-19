# Claude usage tracking

Cloud sessions delete their usage logs when they end. To keep a history, each
session saves its own numbers here, using [ccusage](https://ccusage.com).

- `sessions/` — one file per cloud session (written by `scripts/usage/save.sh`).
- `combined.json`, `daily.csv`, `models.csv`, `sessions.csv` — every session
  combined, from all branches (written by `scripts/usage/collect.mjs`).
  The "Claude usage" dashboard is built from the CSV files.

Costs are estimates at Anthropic's pay-per-use API prices, not a plan bill.

To refresh the dashboard, ask Claude: "refresh my usage dashboard".
