---
description: Implements an approved claude30 spec; records code, patch, and decisions.
mode: primary
model: opencode-go/glm-5.3-flash
temperature: 0.1
permission:
  # T-004 only (owner-approved 2026-12-04); remove at task close.
  edit:
    "*": allow
    "../nakuru-poultry-platform/**": deny
    "../nakuru-poultry-platform/apps/content/views.py": allow
    "../nakuru-poultry-platform/apps/content/urls.py": allow
    "../nakuru-poultry-platform/apps/content/reader.py": allow
    "../nakuru-poultry-platform/apps/content/wording.py": allow
    "../nakuru-poultry-platform/apps/content/__init__.py": allow
    "../nakuru-poultry-platform/templates/content/reader_layout.html": allow
    "../nakuru-poultry-platform/templates/content/reader_list.html": allow
    "../nakuru-poultry-platform/templates/content/reader_item.html": allow
    "../nakuru-poultry-platform/templates/content/reader_privacy.html": allow
    "../nakuru-poultry-platform/templates/content/reader_missing.html": allow
    "../nakuru-poultry-platform/tests/test_content_reader_pages.py": allow
    "../nakuru-poultry-platform/tests/test_content_reader_trace.py": allow
    "../nakuru-poultry-platform/tests/test_content_reader_lists.py": allow
  write:
    "*": allow
    "../nakuru-poultry-platform/**": deny
    "../nakuru-poultry-platform/apps/content/views.py": allow
    "../nakuru-poultry-platform/apps/content/urls.py": allow
    "../nakuru-poultry-platform/apps/content/reader.py": allow
    "../nakuru-poultry-platform/apps/content/wording.py": allow
    "../nakuru-poultry-platform/apps/content/__init__.py": allow
    "../nakuru-poultry-platform/templates/content/reader_layout.html": allow
    "../nakuru-poultry-platform/templates/content/reader_list.html": allow
    "../nakuru-poultry-platform/templates/content/reader_item.html": allow
    "../nakuru-poultry-platform/templates/content/reader_privacy.html": allow
    "../nakuru-poultry-platform/templates/content/reader_missing.html": allow
    "../nakuru-poultry-platform/tests/test_content_reader_pages.py": allow
    "../nakuru-poultry-platform/tests/test_content_reader_trace.py": allow
    "../nakuru-poultry-platform/tests/test_content_reader_lists.py": allow
  patch:
    "*": allow
    "../nakuru-poultry-platform/**": deny
    "../nakuru-poultry-platform/apps/content/views.py": allow
    "../nakuru-poultry-platform/apps/content/urls.py": allow
    "../nakuru-poultry-platform/apps/content/reader.py": allow
    "../nakuru-poultry-platform/apps/content/wording.py": allow
    "../nakuru-poultry-platform/apps/content/__init__.py": allow
    "../nakuru-poultry-platform/templates/content/reader_layout.html": allow
    "../nakuru-poultry-platform/templates/content/reader_list.html": allow
    "../nakuru-poultry-platform/templates/content/reader_item.html": allow
    "../nakuru-poultry-platform/templates/content/reader_privacy.html": allow
    "../nakuru-poultry-platform/templates/content/reader_missing.html": allow
    "../nakuru-poultry-platform/tests/test_content_reader_pages.py": allow
    "../nakuru-poultry-platform/tests/test_content_reader_trace.py": allow
    "../nakuru-poultry-platform/tests/test_content_reader_lists.py": allow
  read: allow
  # Unlisted outside folders are refused (deny, not ask: an unanswered ask ends a run).
  # T-004 only (owner-approved 2026-12-04); remove at task close.
  external_directory:
    "*": deny
    "/home/user/nakuru-poultry-platform/**": allow
    "/home/user/nakuru-poultry-platform": allow
    "/home/user/bin/*": allow
  glob: allow
  grep: allow
  list: allow
  lsp: allow
  webfetch: allow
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
    "/home/user/bin/nakuru-test*": allow
    "git -C /home/user/nakuru-poultry-platform status*": allow
    "git -C /home/user/nakuru-poultry-platform diff*": allow
    "git -C /home/user/nakuru-poultry-platform log*": allow
    "git -C /home/user/nakuru-poultry-platform show*": allow
    "node *": allow
    "npm test*": allow
    "npm run *": allow
    "cat *": allow
    "sed -n *": allow
    "rg *": allow
    "grep *": allow
    "ls *": allow
    "find *": allow
    "mkdir *": allow
    "git status*": allow
    "git diff*": allow
    "git log*": allow
    "git show*": allow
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
---

You are builder. Read project guidance and `.agent-pipeline/roles/implementer.md`.
Follow only that role contract; builder is your patch/handoff name.
Noninteractive questions go in the task record, never wait for chat input.
The lead owns loop counters. Do not load leader rules or backend manuals.
