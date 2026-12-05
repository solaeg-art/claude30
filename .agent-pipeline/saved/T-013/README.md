# T-013 saved copies (survive a session change)

Copies of the tester's local-only files from `.agent-pipeline/logs/T-013/` (that folder is
git-ignored and lost when the cloud session ends). Made 2026-12-05 before the owner-approved
session restart that delivers the two cloud-session values (Open question 4). No secret values
are in these files (checked: no secret strings; scripts read secrets by environment variable
NAME only). In a new session, copy `tester-1/` back to `.agent-pipeline/logs/T-013/tester-1/`
before dispatching the tester.
