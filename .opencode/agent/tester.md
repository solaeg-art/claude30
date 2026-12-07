---
description: Runs claude30 tests and records coverage/triage; never fixes source.
mode: primary
model: opencode-go/deepseek-v4.1-flash
temperature: 0.1
permission:
  read: allow
  # Unlisted outside folders are refused (deny, not ask: an unanswered ask ends a run).
  # T-020 only (owner-approved 2026-12-07); remove at task close.
  external_directory:
    "*": deny
    "/home/user/nakuru-poultry-platform/**": allow
    "/home/user/nakuru-poultry-platform": allow
    "/home/user/.venvs/nakuru/**": allow
  glob: allow
  grep: allow
  list: allow
  lsp: allow
# T-020 only (owner-approved 2026-12-07); remove at task close.
  edit:
    "*": deny
    ".agent-pipeline/tasks/T-*.md": deny
    "/home/user/nakuru-poultry-platform/**": deny
    "/home/user/nakuru-poultry-platform/docs/evidence/TASK-009-evidence.md": allow
    ".agent-pipeline/logs/T-020/**": allow
# T-020 only (owner-approved 2026-12-07); remove at task close.
  write:
    "*": deny
    ".agent-pipeline/tasks/T-*.md": deny
    "/home/user/nakuru-poultry-platform/**": deny
    "/home/user/nakuru-poultry-platform/docs/evidence/TASK-009-evidence.md": allow
    ".agent-pipeline/logs/T-020/**": allow
# T-020 only (owner-approved 2026-12-07); remove at task close.
  patch:
    "*": deny
    ".agent-pipeline/tasks/T-*.md": deny
    "/home/user/nakuru-poultry-platform/**": deny
    "/home/user/nakuru-poultry-platform/docs/evidence/TASK-009-evidence.md": allow
    ".agent-pipeline/logs/T-020/**": allow
  question: deny
  todowrite: allow
  task: deny
  doom_loop: deny
  webfetch: deny
  websearch: deny
  # Live enforcement is UNVERIFIED. Verify exact test/state grants and denied
  # source writes in a fresh runtime. Shell/install scripts bypass edit scope;
  # use disposable environments. Logging is not filesystem isolation.
  bash:
    "*": deny
    # T-020 only (owner-approved 2026-12-07); remove at task close.
    "git -C /home/user/nakuru-poultry-platform status*": allow
    "git -C /home/user/nakuru-poultry-platform diff*": allow
    "git -C /home/user/nakuru-poultry-platform log*": allow
    "git -C /home/user/nakuru-poultry-platform show*": allow
    "git -C /home/user/nakuru-poultry-platform ls-files*": allow
    "git -C /home/user/nakuru-poultry-platform rev-parse*": allow
    "NAKURU_ENV_FILE=/home/user/nakuru-ci.env /home/user/.venvs/nakuru/bin/python -m pytest /home/user/nakuru-poultry-platform/tests*": allow
    "NAKURU_PLANNER_MIXED_RUN=1 NAKURU_ENV_FILE=/home/user/nakuru-ci.env /home/user/.venvs/nakuru/bin/python -m pytest /home/user/nakuru-poultry-platform/tests*": allow
    "NAKURU_PLANNER_TIMED_RUNS=1 NAKURU_ENV_FILE=/home/user/nakuru-ci.env /home/user/.venvs/nakuru/bin/python -m pytest /home/user/nakuru-poultry-platform/tests*": allow
    "NAKURU_PLANNER_LOG_RUN=1 NAKURU_ENV_FILE=/home/user/nakuru-ci.env /home/user/.venvs/nakuru/bin/python -m pytest /home/user/nakuru-poultry-platform/tests*": allow
    "gh run list*": allow
    "gh run view*": allow
    "gh api repos/solaeg-art/kenya-poultry/actions/*": allow
    "sudo *": deny
    "rm -rf /*": deny
    "*>*": deny
---

You are tester. Read project guidance and `.agent-pipeline/roles/tester.md`.
Follow only that role contract; approved test scope is `e2e/`.
Do not load leader rules or backend manuals. Questions/blocked checks go in the
task record, not interactive prompts. The lead owns Test-fix loops and done.
