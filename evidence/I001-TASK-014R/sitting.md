# I-001 TASK-014 re-run (T-035) — sitting record

Relayed by the lead, 2026-12-11 (Nairobi). komy runs the console and browser boxes; the lead sends the scripted visits from the cloud
session. Guide: evidence/I001-TASK-014R/guide.md (program day0-inventory.py sha256 e11f4d0f5e81…, 544 lines).

## Before you start (lead)

- 2026-12-11T02:25Z: pex check-drift I-001 clean (HEAD matches Base-sha 1756d3c); GitHub main 1756d3c5e3c9eb47913f6513d4eab1c386cfd8ad.
- komy: "ok, ready".

## Part A — before-checks (AC1)

- Step 1: 2026-12-11T02:26:07Z (1796955967); Time zone Etc/UTC (UTC, +0000).
- Step 2: HEAD 1756d3c5e3c9eb47913f6513d4eab1c386cfd8ad; branch main; clean; newest reflog move 2026-12-10 16:01:41 +0000 (pull
  --ff-only, fast-forward to 1756d3c), previous 07:33:37 (8c5f960); nothing after 16:07:41Z.
- Step 3a: worker 2026-12-10 16:01:54 Up 10 h; web 16:01:54 Up 10 h; db 2026-12-10 07:33:46 Up 19 h (healthy); caddy 2026-12-08
  14:55:35 Up 2 days; container lines 4.
- Step 3b: worker id db11fba12bea, nakuru-platform:local sha256:dfa4fa5c1911, created 2026-12-10T16:01:54.676Z; web id 5b84371a9500,
  sha256:dfa4fa5c1911, created 16:01:54.543Z; db id cf9011434b0b, postgres:16 sha256:3950ad7c3148, created 2026-12-10T07:33:46.154Z;
  caddy id 9bbdfb8a3ded, caddy:2 sha256:4851e54a46b2, created 2026-12-08T14:55:35.949Z.
- Step 3c: sha256:3950ad7c3148 created 2026-11-18T21:30:43Z; sha256:4851e54a46b2 2026-11-05T19:37:08Z; sha256:dfa4fa5c1911 (new app
  image, baseline for day 8) 2026-12-10T16:01:46Z. Old app image 990c99d1f359 no longer in use. All as expected.
