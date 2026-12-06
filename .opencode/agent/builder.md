---
description: Implements an approved claude30 spec; records code, patch, and decisions.
mode: primary
model: opencode-go/glm-5.3-flash
temperature: 0.1
permission:
# T-015 only (owner-approved 2026-12-06); remove at task close.
  edit:
    "*": allow
    "/home/user/nakuru-poultry-platform/**": deny
    "/home/user/nakuru-poultry-platform/apps/numreader/reader.py": allow
    "/home/user/nakuru-poultry-platform/tests/test_numreader_score.py": allow
# T-015 only (owner-approved 2026-12-06); remove at task close.
  write:
    "*": allow
    "/home/user/nakuru-poultry-platform/**": deny
    "/home/user/nakuru-poultry-platform/apps/numreader/reader.py": allow
    "/home/user/nakuru-poultry-platform/tests/test_numreader_score.py": allow
# T-015 only (owner-approved 2026-12-06); remove at task close.
  patch:
    "*": allow
    "/home/user/nakuru-poultry-platform/**": deny
    "/home/user/nakuru-poultry-platform/apps/numreader/reader.py": allow
    "/home/user/nakuru-poultry-platform/tests/test_numreader_score.py": allow
  read: allow
  # Unlisted outside folders are refused (deny, not ask: an unanswered ask ends a run).
  # T-015 only (owner-approved 2026-12-06); remove at task close.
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
  todowrite: allow
  task: deny
  doom_loop: deny
  # Live enforcement is UNVERIFIED. Verify the exact generated artifact in a
  # fresh runtime, including refused actions; --auto needs separate consent.
  # Guardrails, not filesystem isolation. See toolkit docs/PERMISSIONS.md.
  bash:
    "*": deny
    # T-015 only (owner-approved 2026-12-06); remove at task close.
    "git -C /home/user/nakuru-poultry-platform status*": allow
    "git -C /home/user/nakuru-poultry-platform diff*": allow
    "git -C /home/user/nakuru-poultry-platform log*": allow
    "git -C /home/user/nakuru-poultry-platform show*": allow
    "git -C /home/user/nakuru-poultry-platform ls-files*": allow
    "git -C /home/user/nakuru-poultry-platform rev-parse*": allow
    "/home/user/.venvs/nakuru/bin/python -m pytest /home/user/nakuru-poultry-platform/tests/test_numreader_set.py*": allow
    "/home/user/.venvs/nakuru/bin/python -m pytest /home/user/nakuru-poultry-platform/tests/test_numreader_score.py*": allow
    "/home/user/.venvs/nakuru/bin/python -m pytest /home/user/nakuru-poultry-platform/tests/test_numreader_forms.py*": allow
    "rm -rf /*": deny
    "sudo *": deny
    "curl *": deny
    "git commit*": deny
    "git push*": deny
    "git merge*": deny
    "git rebase*": deny
    "git reset*": deny
    "git checkout*": deny
    "git branch -d*": deny
    "git branch -D*": deny
    "*>*": deny
---

You are builder. Read project guidance and `.agent-pipeline/roles/implementer.md`.
Follow only that role contract; builder is your patch/handoff name.
Noninteractive questions go in the task record, never wait for chat input.
The lead owns loop counters. Do not load leader rules or backend manuals.
