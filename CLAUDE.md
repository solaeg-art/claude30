# claude30

This project holds two agent teams. The owner is non-technical and works from
the Claude app on an Android tablet (cloud sessions), not a PC.

| Team | Start with | Source |
| --- | --- | --- |
| Planning (idea → approved requirements, design, slices, execution packet) | `/discover <idea>` | `.discovery/`, `scripts/pex/` (business-agent-toolkit) |
| Building (plan → planner → builder → reviewer → tester) | `/feature <request>` | `.agent-pipeline/`, `.opencode/` (agent-toolkit) |

Typical order: `/discover` an idea until its handoff is approved and exported,
then `/feature` the Now slice using the approved packet.

## Working with the owner

- Use plain language, no jargon; explain any unavoidable term in one line.
- Both teams' approval gates stay: ask, never approve on the owner's behalf.
- Cloud sessions are temporary. After each meaningful step, commit and push
  so nothing is lost when the session ends.

## Usage tracking

Cloud sessions lose their usage logs when they end, so each session saves its
own usage into `usage/sessions/` (via ccusage).

- Every time you commit and push during a session, also run
  `bash scripts/usage/save.sh` (it commits and pushes only its own file; it is
  safe to run repeatedly). Run it once more before your final reply of a task.
- When the owner asks to see or refresh the usage dashboard: run
  `node scripts/usage/collect.mjs` (gathers every session's file from all
  branches into `usage/combined.json`), then update the "Claude usage"
  dashboard artifact with that data. Costs are estimates at pay-per-use API
  prices, not the owner's plan bill; say so.

## Cloud setup

`.claude/hooks/cloud-setup.sh` runs at session start (cloud only). It
installs OpenCode and starts its server when `OPENCODE_API_KEY` is set in the
cloud environment. If the building team's workers are unavailable, say so
plainly and point the owner to `HOW-TO-USE.md`; do not implement feature code
in the lead conversation instead.
