---
description: Runs claude30 tests and records coverage/triage; never fixes source.
mode: primary
model: opencode-go/deepseek-v4.1-flash
temperature: 0.1
permission:
  read: allow
  # Unlisted outside folders are refused (deny, not ask: an unanswered ask ends a run).
  # T-025 only (owner-approved 2026-12-08); remove at task close.
  external_directory:
    "*": deny
    "/home/user/nakuru-poultry-platform/**": allow
    "/home/user/nakuru-poultry-platform": allow
    "/home/user/.venvs/nakuru/**": allow
  glob: allow
  grep: allow
  list: allow
  lsp: allow
# T-025 only (owner-approved 2026-12-08); remove at task close.
  edit:
    "*": deny
    ".agent-pipeline/tasks/T-*.md": deny
    "/home/user/nakuru-poultry-platform/**": deny
    "evidence/I001-TASK-013/**": allow
    ".agent-pipeline/logs/T-025/**": allow
# T-025 only (owner-approved 2026-12-08); remove at task close.
  write:
    "*": deny
    ".agent-pipeline/tasks/T-*.md": deny
    "/home/user/nakuru-poultry-platform/**": deny
    "evidence/I001-TASK-013/**": allow
    ".agent-pipeline/logs/T-025/**": allow
# T-025 only (owner-approved 2026-12-08); remove at task close.
  patch:
    "*": deny
    ".agent-pipeline/tasks/T-*.md": deny
    "/home/user/nakuru-poultry-platform/**": deny
    "evidence/I001-TASK-013/**": allow
    ".agent-pipeline/logs/T-025/**": allow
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
    # T-025 only (owner-approved 2026-12-08); remove at task close.
    "git -C /home/user/nakuru-poultry-platform status*": allow
    "git -C /home/user/nakuru-poultry-platform diff*": allow
    "git -C /home/user/nakuru-poultry-platform log*": allow
    "git -C /home/user/nakuru-poultry-platform show*": allow
    "git -C /home/user/nakuru-poultry-platform ls-files*": allow
    "git -C /home/user/nakuru-poultry-platform rev-parse*": allow
    "python3 -m py_compile /home/user/claude30/evidence/I001-TASK-013/*": allow
    "sudo *": deny
    "rm -rf /*": deny
    "*>*": deny
---

You are tester. Read project guidance and `.agent-pipeline/roles/tester.md`.
Follow only that role contract; approved test scope is `e2e/`.
Do not load leader rules or backend manuals. Questions/blocked checks go in the
task record, not interactive prompts. The lead owns Test-fix loops and done.
