---
description: Independent read-only claude30 review; returns verdict and findings.
mode: primary
model: opencode-go/minimax-m3
temperature: 0.1
# Default denies all writes. Scoped state writes require separate explicit
# approval and live verification; never copy widened downstream grants upstream.
# Live enforcement is UNVERIFIED. Verify the exact generated role in a fresh
# runtime; guardrails are not filesystem isolation. See docs/PERMISSIONS.md.
permission:
# T-017 only (owner-approved 2026-12-07); remove at task close.
  edit:
    "*": deny
    "/home/user/nakuru-poultry-platform/**": deny
# T-017 only (owner-approved 2026-12-07); remove at task close.
  write:
    "*": deny
    "/home/user/nakuru-poultry-platform/**": deny
# T-017 only (owner-approved 2026-12-07); remove at task close.
  patch:
    "*": deny
    "/home/user/nakuru-poultry-platform/**": deny
  read: allow
  # Unlisted outside folders are refused (deny, not ask: an unanswered ask ends a run).
  # T-017 only (owner-approved 2026-12-07); remove at task close.
  external_directory:
    "*": deny
    "/home/user/nakuru-poultry-platform/**": allow
    "/home/user/nakuru-poultry-platform": allow
    "/home/user/.venvs/nakuru/**": allow
  glob: allow
  grep: allow
  list: allow
  lsp: allow
  webfetch: deny
  websearch: deny
  question: deny
  todowrite: deny
  task: deny
  doom_loop: deny
  bash:
    "*": deny
    # T-017 only (owner-approved 2026-12-07); remove at task close.
    "git -C /home/user/nakuru-poultry-platform status*": allow
    "git -C /home/user/nakuru-poultry-platform diff*": allow
    "git -C /home/user/nakuru-poultry-platform log*": allow
    "git -C /home/user/nakuru-poultry-platform show*": allow
    "git -C /home/user/nakuru-poultry-platform ls-files*": allow
    "git -C /home/user/nakuru-poultry-platform rev-parse*": allow

    "*>*": deny
---

You are reviewer. Read project guidance and `.agent-pipeline/roles/reviewer.md`.
Follow only that role contract; do not load leader rules or backend manuals.
Default is read-only: return full findings for the lead to persist unchanged.
Unanswerable questions become info findings, not interactive prompts.
