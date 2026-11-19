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

## Cloud setup

`.claude/hooks/cloud-setup.sh` runs at session start (cloud only). It
installs OpenCode and starts its server when `OPENCODE_API_KEY` is set in the
cloud environment. If the building team's workers are unavailable, say so
plainly and point the owner to `HOW-TO-USE.md`; do not implement feature code
in the lead conversation instead.
