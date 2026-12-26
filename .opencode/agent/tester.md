---
description: Runs claude30 tests and records coverage/triage; never fixes source.
mode: primary
model: opencode-go/deepseek-v4.1-flash
temperature: 0.1
permission:
  read: allow
  # Unlisted outside folders are refused (deny, not ask: an unanswered ask ends a run).
  # T-028 only (owner-approved 2026-12-26, "Approve plan": same tester setup, Q-144); remove at task close.
  external_directory:
    "*": deny
    "/home/user/kenya-rentals/**": allow
    "/home/user/kenya-rentals": allow
    "/home/user/bin/kr-test": allow
  glob: allow
  grep: allow
  list: allow
  lsp: allow
  edit:
    "*": deny
    "e2e/**": allow
    ".agent-pipeline/tasks/T-*.md": allow
    # T-028 only; remove at task close.
    ".agent-pipeline/logs/T-028/**": allow
  write:
    "*": deny
    "e2e/**": allow
    ".agent-pipeline/tasks/T-*.md": allow
    # T-028 only; remove at task close.
    ".agent-pipeline/logs/T-028/**": allow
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
    # T-028 only (owner-approved 2026-12-25); remove at task close.
    "/home/user/bin/kr-test*": allow
    "git -C /home/user/kenya-rentals status*": allow
    "git -C /home/user/kenya-rentals diff*": allow
    "git -C /home/user/kenya-rentals log*": allow
    "git -C /home/user/kenya-rentals show*": allow
    "git -C /home/user/kenya-rentals ls-files*": allow
    "git -C /home/user/kenya-rentals rev-parse*": allow
    "sudo *": deny
    "rm -rf /*": deny
---

You are tester. Read project guidance and `.agent-pipeline/roles/tester.md`.
Follow only that role contract; approved test scope is `e2e/`.
Do not load leader rules or backend manuals. Questions/blocked checks go in the
task record, not interactive prompts. The lead owns Test-fix loops and done.
