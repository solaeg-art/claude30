---
description: Runs claude30 tests and records coverage/triage; never fixes source.
mode: primary
model: opencode-go/deepseek-v4.1-flash
temperature: 0.1
permission:
  read: allow
  # Unlisted outside folders are refused (deny, not ask: an unanswered ask ends a run).
  # T-010 only (owner-approved 2026-12-04 "Tester, these tasks only"); remove at task close.
  external_directory:
    "*": deny
    "/home/user/nakuru-poultry-platform/**": allow
    "/home/user/nakuru-poultry-platform": allow
    "/home/user/bin/*": allow
  glob: allow
  grep: allow
  list: allow
  lsp: allow
  # T-008 AC2 only (owner-approved 2026-12-04 "Tester, this task only"); remove at task close.
  edit:
    "*": deny
    "e2e/**": allow
    ".agent-pipeline/tasks/T-*.md": allow
    ".agent-pipeline/logs/T-008/ac2/**": allow
    ".agent-pipeline/logs/T-010/**": allow
  write:
    "*": deny
    "e2e/**": allow
    ".agent-pipeline/tasks/T-*.md": allow
    ".agent-pipeline/logs/T-008/ac2/**": allow
    ".agent-pipeline/logs/T-010/**": allow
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
    "env -u https_proxy -u HTTPS_PROXY -u http_proxy -u HTTP_PROXY node .agent-pipeline/logs/T-008/ac2/*": allow
    # T-010 only (owner-approved 2026-12-04); remove at task close.
    "/home/user/bin/nakuru-test*": allow
    "git -C /home/user/nakuru-poultry-platform status*": allow
    "git -C /home/user/nakuru-poultry-platform diff*": allow
    "git -C /home/user/nakuru-poultry-platform log*": allow
    "git -C /home/user/nakuru-poultry-platform show*": allow
    "env -u https_proxy -u HTTPS_PROXY -u http_proxy -u HTTP_PROXY node .agent-pipeline/logs/T-010/*": allow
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
