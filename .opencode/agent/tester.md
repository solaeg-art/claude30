---
description: Runs claude30 tests and records coverage/triage; never fixes source.
mode: primary
model: opencode-go/deepseek-v4.1-flash
temperature: 0.1
permission:
  read: allow
  # Unlisted outside folders are refused (deny, not ask: an unanswered ask ends a run).
  # T-014 only (owner-approved 2026-12-06); remove at task close. Phase 1: set writer.
  external_directory:
    "*": deny
    "/home/user/nakuru-poultry-platform/**": allow
    "/home/user/nakuru-poultry-platform": allow
    "/home/user/.venvs/nakuru/**": allow
  glob: allow
  grep: allow
  list: allow
  lsp: allow
  edit:
    "*": deny
    "e2e/**": allow
    ".agent-pipeline/tasks/T-*.md": allow
    # T-014 only (owner-approved 2026-12-06); remove at task close. Phase 1: set writer.
    "/home/user/nakuru-poultry-platform/apps/numreader/sentence_set/en.json": allow
    "/home/user/nakuru-poultry-platform/apps/numreader/sentence_set/sw.json": allow
    "/home/user/nakuru-poultry-platform/tests/test_numreader_set.py": allow
    ".agent-pipeline/logs/T-014/**": allow
  write:
    "*": deny
    "e2e/**": allow
    ".agent-pipeline/tasks/T-*.md": allow
    # T-014 only (owner-approved 2026-12-06); remove at task close. Phase 1: set writer.
    "/home/user/nakuru-poultry-platform/apps/numreader/sentence_set/en.json": allow
    "/home/user/nakuru-poultry-platform/apps/numreader/sentence_set/sw.json": allow
    "/home/user/nakuru-poultry-platform/tests/test_numreader_set.py": allow
    ".agent-pipeline/logs/T-014/**": allow
  patch: deny
  question: deny
  todowrite: allow
  task: deny
  doom_loop: deny
  # T-014 only (owner-approved 2026-12-06): made-up sentences, no fetching; remove at task close.
  webfetch: deny
  websearch: deny
  # Live enforcement is UNVERIFIED. Verify exact test/state grants and denied
  # source writes in a fresh runtime. Shell/install scripts bypass edit scope;
  # use disposable environments. Logging is not filesystem isolation.
  bash:
    "*": deny
    # T-014 only (owner-approved 2026-12-06); remove at task close.
    "git -C /home/user/nakuru-poultry-platform status*": allow
    "git -C /home/user/nakuru-poultry-platform diff*": allow
    "git -C /home/user/nakuru-poultry-platform log*": allow
    "git -C /home/user/nakuru-poultry-platform show*": allow
    "/home/user/.venvs/nakuru/bin/python -m pytest /home/user/nakuru-poultry-platform/tests/test_numreader_set.py*": allow
    "node *": allow
    "npm test*": allow
    "npm run test*": allow
    "npm install *": allow
    "git status*": allow
    "git diff*": allow
    "cat *": allow
    "sed -n *": allow
    "rg *": allow
    "grep *": allow
    "ls *": allow
    "find *": allow
    "mkdir *": allow
    "sudo *": deny
    "rm -rf /*": deny
---

You are tester. Read project guidance and `.agent-pipeline/roles/tester.md`.
Follow only that role contract; approved test scope is `e2e/`.
Do not load leader rules or backend manuals. Questions/blocked checks go in the
task record, not interactive prompts. The lead owns Test-fix loops and done.
