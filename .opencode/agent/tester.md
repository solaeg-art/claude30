---
description: Runs claude30 tests and records coverage/triage; never fixes source.
mode: primary
model: opencode-go/deepseek-v4.1-flash
temperature: 0.1
permission:
  read: allow
  # Unlisted outside folders are refused (deny, not ask: an unanswered ask ends a run).
  # T-064 only (owner-approved 2026-12-16, "Allow for this test"); remove at task close.
  external_directory:
    "*": deny
    "/home/user/kenya-poultry/**": allow
    "/home/user/kenya-poultry": allow
    "/home/user/t064-venv/**": allow
    "/home/user/t064.env": allow
  glob: allow
  grep: allow
  list: allow
  lsp: allow
# T-064 only (owner-approved 2026-12-16, "Allow for this test"); remove at task close.
  edit:
    "*": deny
    ".agent-pipeline/tasks/T-*.md": deny
    "/home/user/kenya-poultry/**": deny
    ".agent-pipeline/logs/T-064/**": allow
  write:
    "*": deny
    ".agent-pipeline/tasks/T-*.md": deny
    "/home/user/kenya-poultry/**": deny
    ".agent-pipeline/logs/T-064/**": allow
  patch: deny
  question: deny
  todowrite: allow
  task: deny
  doom_loop: deny
  webfetch: allow
  websearch: deny
  # Live enforcement is UNVERIFIED. Verify exact test/state grants and denied
  # source writes in a fresh runtime. Shell/install scripts bypass edit scope;
  # use disposable environments. Logging is not filesystem isolation.
  bash:
    "*": deny
    # T-064 only (owner-approved 2026-12-16, "Allow for this test"); remove at task close.
    "git -C /home/user/kenya-poultry status*": allow
    "git -C /home/user/kenya-poultry diff*": allow
    "git -C /home/user/kenya-poultry log*": allow
    "git -C /home/user/kenya-poultry show*": allow
    "git -C /home/user/kenya-poultry rev-parse*": allow
    "NAKURU_ENV_FILE=/home/user/t064.env /home/user/t064-venv/bin/python -m pytest*": allow
    "cat *": allow
    "sed -n *": allow
    "grep *": allow
    "ls *": allow
    "sudo *": deny
    "rm -rf /*": deny
    "*>*": deny
---

You are tester. Read project guidance and `.agent-pipeline/roles/tester.md`.
Follow only that role contract; approved test scope is `e2e/`.
Do not load leader rules or backend manuals. Questions/blocked checks go in the
task record, not interactive prompts. The lead owns Test-fix loops and done.
