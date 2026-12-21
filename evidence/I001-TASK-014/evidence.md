# I-001 TASK-014 (T-031) — day-0 evidence

Task: `.agent-pipeline/tasks/T-031.md` (I-001 TASK-014, SLICE-002).
Packet: I-001 handoff v025, `.discovery/I-001/baselines/handoff/v025/artifacts/07-execution-handoff.md`,
TASK-014.
Sitting: 2026-12-10. Relay record: `evidence/I001-TASK-014/sitting.md`.
Guide: `evidence/I001-TASK-014/guide.md`. Program:
`evidence/I001-TASK-014/day0-inventory.py` (as fixed, sha256 `184417a23384…`,
532 lines). Screenshots: `D0-*.png` in this folder.

**Redaction.** No value, password, key, token, log line, plan content or real
internet address is recorded here. The made-up markers (documentation-range
addresses) are safe. The sending address was not captured; the copy's address
and the relay record's proxy note are not repeated. The key file is recorded by
path, size and mode only; its contents were never read or printed. The
screenshots kept are the sitting's `D0-*.png`; the AC4 ones have no account
details, and no console login line is reproduced.

## Verdicts

| AC | Verdict | One-line basis |
| --- | --- | --- |
| AC1 | **PASS** | commit/clean reflog, container and image baseline, names/hashes, planner on, check, timer, oldest dates and alert baseline all as required |
| AC2 | **PASS WITH NOTE** | full inventory and key swap done, but the old key was removed before the cut-off and redone, and the first inventory run hit a program name clash fixed by the lead |
| AC3 | **PASS WITH NOTE** | db window 84 lines, LOG 84 and 0 of ERROR/WARNING/STATEMENT/DETAIL; the known line is recorded as length 162, with the 934-character STATEMENT line beside it explained |
| AC4 | **PASS** | backups Off, no snapshot listed, no snapshot in the run-to-cut-off window; the Activity entry is a deleted earlier snapshot |

The lead's 2026-12-10 close says AC1-AC4 PASS. These are the tester's readings of
the same record; the lead records the ledger.

---

## AC1 — before-checks

**Verdict: PASS.**

Exact evidence from `sitting.md`:

- `sitting.md:3` — Step 1: `2026-12-10T10:39:48Z` (1796899188); time zone
  `Etc/UTC (+0000)`.
- `sitting.md:4` — Step 2: HEAD `8c5f96020960c0ad9e9f309ce403512e22b3e5a1`,
  branch `main`, clean; reflog newest `2026-12-10 07:33:37 +0000` pull
  fast-forward (`8c5f960`), previous `b7fd1c8` (2026-12-09 15:53:15), then
  `1edc74c`, `ead8dee`, `5f8cca0`; **nothing after 07:34:32Z**.
- `sitting.md:5` — Step 3a: worker and web created `2026-12-10 07:33:57`, db
  `07:33:46` (healthy), caddy `2026-12-08 14:55:35`; `container lines 4 (no
  one-off)`. All at or before 07:34:32Z.
- `sitting.md:6` — Step 3b (F-060): app image `nakuru-platform:local`
  `sha256:990c99d1f359` (created 07:33:57); db `postgres:16`
  `sha256:3950ad7c3148` (07:33:46); caddy `caddy:2` `sha256:4851e54a46b2`
  (2026-12-08T14:55:35). All at or before 07:34:32Z.
- `sitting.md:7` — Step 3c: image creation times `sha256:3950ad7c3148`
  `2026-11-18T21:30:43Z`; `sha256:4851e54a46b2` `2026-11-05T19:37:08Z`;
  `sha256:990c99d1f359` `2026-12-10T07:33:42Z`.
- `sitting.md:9` — Step 4: `switch on: True`.
- `sitting.md:10` — Step 5: `.env` 7 names each 1, 8 lines; `app.env` 23 names
  each 1 (the 21 of 2026-12-08 plus `GUNICORN_CMD_ARGS` and
  `NAKURU_PLANNER_PUBLIC`), 25 lines; `.env` sha256
  `a3d5c3b5a7a0828f03d794174fd88b203e8df5a865ee1d4e8349f21e4f62ffe1`;
  `app.env` first 22 lines sha256
  `8ce4e836ae2c43b09bb9880bc5c8d54e064a4dad796d562f8d93eea669303d5e` (both
  carried values match); `GUNICORN_CMD_ARGS` 1; `NAKURU_PLANNER_PUBLIC` 1; no
  value shown.
- `sitting.md:11` — Step 6: check-logs journal oldest **1 day 19 h**; text logs
  oldest **4 days 10 h**; daily run **0 days 3 h ago**; journald for db, web,
  worker, caddy; firewall logging off; last runs `2026-12-10 04:00` finished
  (oldest 1 d 9 h, timer 00:30:02, no alert), `2026-12-09 04:00`,
  `2026-12-08 17:55`; containers Up (db healthy); `MaxRetentionSec=5day`,
  `MaxFileSec=1day`.
- `sitting.md:12` — Step 6b: journal oldest `2026-12-08T14:54:27Z`; syslog
  `2026-12-10T00:00:10`; syslog.1 `2026-12-09T00:00:06`; syslog.2.gz
  `2026-12-08T17:14:44`; syslog.3.gz `2026-12-06T00:00:12`; kern.log
  `2026-12-10T06:19:37`; kern.log.1 `2026-12-09T06:23:47`; kern.log.2.gz
  `2026-12-06T00:00:24`; ufw.log.1 `2026-12-06T00:00:24`; **all 2026-12-04 or
  later** (journal 1 d 20 h; text oldest 4 d 10 h at the check).
- `sitting.md:13` — Step 7: timer enabled, active, success; last
  `2026-12-10 00:30:02 UTC` (10 h ago), next `2026-12-11 00:30:00 UTC`.
- `sitting.md:14` — Step 8: alert baseline `count 1`:
  `2026-12-08T17:22:27.430357+00:00 log_age` (the day-0 test alert). The lead's
  check-drift I-001 was clean (HEAD = Base-sha 8c5f960).

AC1 is met: the commit and no later move, container/image baseline, entry names
and carried hashes, planner on, the one-command check and limit, the 6-day
oldest-entry rule, the timer, and the day-8 alert baseline are all recorded.
F-060's image-id route is present (the three prefixes and creation times).

---

## AC2 — the scripted run and the day-0 inventory

**Verdict: PASS WITH NOTE.** Both notes are deviations that were resolved; no
criterion is failed.

Exact evidence from `sitting.md`:

- `sitting.md:16` — Part B: run start `2026-12-10T10:53:15Z` (1796899995).
  Statuses: `/` 200, `/learn/sw/` 200, `/learn/en/` 200, `/signin/` 200,
  `/test-phones/` 200, `/planner/en/` 200, `/planner/sw/` 200, the three
  `/x/<doc address>-<run id>` 404, `/x/[run id]/` 404; all with the run id in
  path or query and user-agent, `X-Mark` with the IPv6 doc address. The
  `tls_probe` (plain HTTP to 443) exit 0 (an answer came back); ports 21, 25,
  8080 exit 7 (could not connect). Nothing submitted, no plan opened. Lead's
  last request `2026-12-10T10:53:21Z` (1796900001). Note: the cloud session's
  requests leave through its proxy, so the address the copy sees is the proxy's
  egress, not the machine's own.
- `sitting.md:17` — run end (server clock) `2026-12-10T10:54:54Z` (1796900094);
  cut-off `2026-12-10T11:04:54Z` (1796900694); **before 21:00Z**. komy waited;
  nothing sent during the wait.
- `sitting.md:18` — **Deviation 10.1:** komy ran old-key removal at about
  `10:58Z`, before the `11:04:54Z` cut-off (no request was sent; nothing reached
  the copy). The lead had 10.1 and 10.2 run again after the cut-off, so the new
  key was made after the cut-off as the guide requires.
- `sitting.md:19` — Step 10 after the cut-off: old key gone; new key
  `/root/.nakuru-mark-hmac` **64 bytes, mode 600, owner root, changed
  `2026-12-10 11:08:10 +0000`**.
- `sitting.md:20` — **Deviation (program):** first Step 12 run (program
  `8c8da6cbf873`, 532 lines, arrived whole) ran twice (`11:16:46Z`,
  `11:18:48Z`), each stopped in section (c) with
  `TypeError: 'int' object is not callable` at line 496 (main's local `oldest`
  shadowed the `oldest()` function). Sections before it: key present (600, 64
  bytes); journal 460468/460490 entries, run id 4, docs 0,
  `[REDACTED] lines with run id 3`; journal oldest `2026-12-08T14:54:27Z`
  (1 d 20 h); kernel 812 lines 0/0; firewall 0; per container (journal by name)
  worker 0, web run id 4 docs 0 `[REDACTED]+run id 3`, db 0, caddy 0; all four
  journald; json-file/local files 0.
- `sitting.md:21` — **Lead fix:** main's variable renamed `joldest` (3 lines);
  program now `184417a23384…`, 532 lines; local dry run completes to `done.`;
  guide heredoc updated and byte-identical. komy re-applied the same rename on
  the server with one `sed` line and checked the new sha before rerunning.
- `sitting.md:22` — Step 12 run 2 (rename applied on the server; program
  `184417a23384`, 532 lines): ran to `done.` at `11:27:59Z`. **(a)** journal
  460543 entries, **run id 4, docs 0, `[REDACTED] lines with run id 3`**
  (I-002's planner/log filter redacted the documentation addresses in the three
  `/x/<doc>-<run id>` lines); journal oldest `2026-12-08T14:54:27Z` (1 d 20 h).
  Kernel 812 lines 0/0; firewall lines in the journal 0. Per container (journal
  by name): web run id 4, docs 0, `[REDACTED]+run id 3`; worker, db, caddy 0
  (journal total authoritative). **(b)** all four journald; json-file/local log
  files with content 0. **(c)** text logs: kern.log (oldest
  `2026-12-10T06:19:37Z`) 0/0; kern.log.1 (`2026-12-09T06:23:47Z`) 0/0;
  kern.log.2.gz (`2026-12-06T00:00:24Z`) 0/0; syslog (`2026-12-10T00:00:10Z`,
  21898332 bytes) run id 4, docs 0; syslog.1 (`2026-12-09T00:00:06Z`) 0/0;
  syslog.2.gz (`2026-12-08T17:14:44Z`) 0/0; syslog.3.gz
  (`2026-12-06T00:00:12Z`) 0/0; ufw.log.1 (`2026-12-06T00:00:24Z`) 0/0; all
  within 6 days. Other `/var/log` files: **0 of 49** hold a marker. **Sending
  address: `not applicable: not captured`** (komy's rule). Day 0 =
  `2026-12-10` (Etc/UTC; run end 10:54:54Z, cut-off 11:04:54Z, both before
  21:00Z; Nairobi date also 2026-12-10). Program removed.

The marker set for the run was (guide; program header): run id
`DAY0-6b1e4f9a2c7d8350` (sha256-12 `cac8e9e862d0`); DOC1 `192.0.2.147`
(`4a794abd7350`); DOC2 `198.51.100.73` (`50f76f5175d0`); DOC3
`203.0.113.219` (`fb92761e1264`); DOC4 `2001:db8::5e7a:9c31`
(`a52ae7085db1`). The sitting records the journal/syslog run-id count 4, docs 0
and the three redacted lines; the raw marker values are made-up and safe.

**Note 1 (early key step, `sitting.md:18`).** The old key was removed before the
cut-off and the swap was redone after it. No request was sent in the wait, the
new key exists (64 bytes, 600, root), and the final state is the packet's. The
guide now warns at Step 10 not to run any part of it before the cut-off.

**Note 2 (program name clash, `sitting.md:20-21`).** The first inventory runs
failed on a Python name shadowing, not on the copy. The lead's one-rename fix
is applied to the program and guide; the rerun completed. The partial first-run
output (460468/460490 entries) is not the evidence; the 11:27:59 run is.

The per-container zeros are accepted under AC2's tolerance because the journal
total is printed beside them and is authoritative; the web container shows the
run id 4. The sending-address result is "not applicable: not captured", as
komy's rule allows (no line carrying both the run id and an address; the proxy
egress note is recorded in the sitting, never the address).

---

## AC3 — the db container's lines and the known earlier line

**Verdict: PASS WITH NOTE** — the note is the known line's length.

Exact evidence from `sitting.md:22`:

- `AC3 db container journal 07:34:32Z..11:04:54Z: 84 lines, LOG 84, FATAL 0,
  PANIC 0, ERROR 0, WARNING 0, STATEMENT 0, DETAIL 0, other 0, day-0 markers 0.`
  The expected 0 ERROR, WARNING, STATEMENT and DETAIL lines is met; the LOG
  count is recorded without any line content.
- Known pre-fix line: `/var/log/syslog.1`, date `2026-12-09T10:23:37`, tag
  `0cfb38edafb5[3801]`, **length 162**. The program reports the **first** line
  with that date and tag, the shorter ERROR line of the same failed insert; the
  **934-character STATEMENT line** found by I-002's search sits beside it. Both
  are known earlier content, **not day-0 markers**, and both age out with
  rotation. This is why the length reads 162 here and 934 in I-002's search.
- The db window starts at `1796888072` = `2026-12-10T07:34:32Z` and ends at the
  cut-off `1796900694`; the known line (2026-12-09) is outside the window and is
  not counted as a db STATEMENT.

The evidence records the required kinds and counts with no line content, and
the known line by file, date, tag and length. The 162/934 difference is a
recording detail, not a failure: the 934 STATEMENT line is identified and
explained, and neither line is treated as a day-0 marker. The S6 trigger is tied
to counted db lines (none) and the known line.

---

## AC4 — snapshots and backups

**Verdict: PASS.**

Exact evidence from `sitting.md:23`:

- Step 16: Backups & Snapshots tab: **automated backups not set up (Off); no
  snapshot listed**. Activity tab: `Snapshot, 1 day ago` (the day-0 snapshot
  komy deleted after the 2026-12-08 window) and `Create, 18 days ago`; **nothing
  in the run-to-cut-off window** (run start 2026-12-10T10:53:15Z, cut-off
  2026-12-10T11:04:54Z).

The 7-day rule is met (backups not used; no retained snapshot), and 0 snapshots
were made in the run-to-cut-off window. The Activity entries are historical
actions, not retained snapshots; the 2026-12-08 snapshot was deleted at komy's
decision. No account details are in the kept screenshots.

---

## Deviations, all of them

1. **Old-key removal before the cut-off (`sitting.md:18`).** komy ran 10.1 at
   about `10:58Z`, before the `11:04:54Z` cut-off. No request was sent and
   nothing reached the copy. The lead had 10.1/10.2 rerun after the cut-off;
   the new key is `2026-12-10 11:08:10 +0000`, 64 bytes, mode 600, root. Final
   state matches the packet. The guide's Step 10 now warns not to start it
   early.
2. **Program name clash (`sitting.md:20-21`).** The first inventory runs
   (`11:16:46Z`, `11:18:48Z`) stopped at `TypeError: 'int' object is not
   callable`, line 496: main's `oldest` variable shadowed `oldest()`. The lead
   renamed it `joldest` (3 lines); the program is now `184417a23384…`, 532
   lines; the guide heredoc was updated and verified byte-identical; komy
   applied the rename on the server and reran. The first-run partial output is
   not the evidence.
3. **Known pre-fix line length 162 vs 934 (`sitting.md:22`).** The day-0
   program finds the shorter ERROR line (162) by date+tag; the 934-character
   STATEMENT line is beside it. Both are the same failed insert (made-up
   planner answers, I-002's), are known earlier content, are not day-0 markers,
   and age out with rotation. Recorded, not a failure.
4. **Sending address not captured (`sitting.md:16,22`).** The cloud session's
   requests leave through its proxy; no line carried both the run id and the
   address, so the result is `not applicable: not captured` (F-061/komy's rule).
   The proxy egress is noted without recording an address. No store, setting or
   capture was added.
5. **Per-container split (`sitting.md:22`).** web shows run id 4/docs 0/redacted
   3; worker, db and caddy show 0. The journal total is authoritative and is
   printed beside them, which AC2's tolerance allows. The sitting's per-container
   read is from the journal by `CONTAINER_NAME`; the zeros are the containers'
   own result, not a failed read.
6. **tls_probe exit 0; blocked ports exit 7 (`sitting.md:16`).** The plain-HTTP
   request to 443 got an answer (exit 0); ports 21/25/8080 could not connect
   (exit 7). These are recorded facts; the Caddy, kernel and firewall lines were
   exercised. Nothing submitted, no plan opened.
7. **Run end is conservative (`sitting.md:16-17`).** The lead's last request was
   `10:53:21Z`; komy recorded the run end at `10:54:54Z` (93 s later), so the
   cut-off `11:04:54Z` is later than the minimum. Nothing was sent in between.

No other deviation is recorded. The sitting's own close (`sitting.md:24`) says
AC1-AC4 PASS and names the two main deviations (early 10.1, program name clash).

---

## Day-0 facts for TASK-013 (day 8)

| Fact | Value |
| --- | --- |
| Day 0 | **2026-12-10** (Etc/UTC; Nairobi date also 2026-12-10; run end and cut-off before 21:00Z) |
| Earliest day 8 | **2026-12-18** (Africa/Nairobi) |
| Commit | `8c5f96020960c0ad9e9f309ce403512e22b3e5a1`; no later deployment; reflog newest 2026-12-10 07:33:37 |
| Run start | `2026-12-10T10:53:15Z` (1796899995) |
| Last request | `2026-12-10T10:53:21Z` (1796900001) |
| Run end | `2026-12-10T10:54:54Z` (1796900094) |
| Cut-off | `2026-12-10T11:04:54Z` (1796900694) |
| Marker run id | `DAY0-6b1e4f9a2c7d8350`; sha256-12 `cac8e9e862d0` |
| Marker docs | `192.0.2.147` (`4a794abd7350`), `198.51.100.73` (`50f76f5175d0`), `203.0.113.219` (`fb92761e1264`), `2001:db8::5e7a:9c31` (`a52ae7085db1`) |
| Sending address | **not applicable: not captured** (F-061; no line with run id + address) |
| App image | `nakuru-platform:local` `sha256:990c99d1f359`, image created `2026-12-10T07:33:42Z`; web/worker containers `07:33:57` |
| postgres image | `postgres:16` `sha256:3950ad7c3148`, created `2026-11-18T21:30:43Z`; db container `07:33:46` |
| caddy image | `caddy:2` `sha256:4851e54a46b2`, created `2026-11-05T19:37:08Z`; caddy container `2026-12-08T14:55:35` |
| Alert baseline | `count 1`: `2026-12-08T17:22:27.430357+00:00 log_age` |
| Journal oldest | `2026-12-08T14:54:27Z` (1 d 20 h at the inventory) |
| Text-log oldest | `2026-12-06T00:00:12Z` (syslog.3.gz; kern.log.2.gz and ufw.log.1 `00:00:24Z`) |
| Journal total | 460543 entries; run id 4; docs 0; `[REDACTED]` + run id 3 |
| Per container | web run id 4/docs 0/redacted 3; worker, db, caddy 0 (journal total authoritative) |
| Store (b) | all four journald; json-file/local log files with content 0 |
| Store (c) | files/oldest as in `sitting.md:22`; run id only in syslog (4); all within 6 days |
| Other `/var/log` | 0 of 49 files hold a marker |
| db journal | `2026-12-10T07:34:32Z`–`11:04:54Z`: 84 lines; LOG 84; FATAL 0; PANIC 0; ERROR 0; WARNING 0; STATEMENT 0; DETAIL 0; other 0; day-0 markers 0 |
| Known pre-fix line | `/var/log/syslog.1`, `2026-12-09T10:23:37`, tag `0cfb38edafb5[3801]`, length **162** (ERROR companion); the 934-char STATEMENT line is beside it; both age out; not a day-0 marker |
| Key file | `/root/.nakuru-mark-hmac`, 64 bytes, mode 600, root, changed `2026-12-10T11:08:10Z`; stays until TASK-013 ends |
| Snapshots/backups | Backups Off; no snapshot listed; nothing in the run-to-cut-off window; Activity has a deleted earlier snapshot and a Create action |
| Run result | day 0 set; TASK-013 on 2026-12-18 or later |

The marker set was made fresh for this run. The three `/x/<doc>-<run id>`
requests put a documentation IPv4 address and the run id in the same path, and
the planner/log filter's three `[REDACTED]` lines with the run id show that
removal; the journal's plain docs count is 0. The IPv6 DOC4 was in the `X-Mark`
header only and may appear in no store, which the 0 docs counts reflect.

---

## What the day-8 guide must change (readiness-023 F-060 to F-064)

The existing day-8 guide is `evidence/I001-TASK-013/guide.md`; it was written for
the stopped 2026-12-08 window and must be revised before 2026-12-18. These are
the required changes, as they apply from this sitting.

### F-060 — the guide's rules, not only its values

1. **Step 3 stop rule (a):** do not void the window because a container was
   created after day 0. A **recorded planner switch recreation** (same commit,
   same app image) is listed with its cause and is **not a stop**. A rebuild is
   told apart from a switch by the image ids and creation times recorded today:
   app `sha256:990c99d1f359` (image created 2026-12-10T07:33:42Z), postgres
   `sha256:3950ad7c3148`, caddy `sha256:4851e54a46b2`. A different app image or
   creation time is a rebuild; the same app image with the same commit is a
   switch recreation.
2. **Rule 2 (b):** the "made-up data only" rule must be scoped by S6. The copy
   may hold real visitors' planner plans; they are **not an I-001 stop**, and the
   day-8 sitting never opens, counts or reads them.
3. **Step 7 alert baseline (c):** the baseline moves to TASK-014's run: `count 1`
   at `2026-12-08T17:22:27.430357+00:00 log_age`. An alert after day 0 is
   recorded with its time/kind and explained; the baseline itself is not a stop.
   The day-8 guide's old 2026-12-08 expectation must be replaced.
4. **Db counts and S6 (d):** add the db container's lines by kind from
   `2026-12-10T07:34:32Z` to the cut-off, counts only (today: 84 lines, LOG 84,
   all other kinds 0), and the S6 rule: any STATEMENT/PANIC line or the known
   pre-fix line is recorded by store, date and count only; no line reading.
5. **Expected commit:** replace `ead8dee` with `8c5f96020960c0ad9e9f309ce403512e22b3e5a1`.
   Replace TASK-012's comparison record with TASK-014 AC1/AC2.
6. **Image route:** use today's image ids/creation times to distinguish a
   switch recreation from a rebuild (the day-8 guide currently uses only the
   container creation time).

### F-061 — the sending address

- An address counts as the sending address **only on an entry that also carries
  this run's run id**. Any other address is never hashed or recorded.
- Day 0 recorded **`not applicable: not captured`**: the cloud session's
  requests left through its proxy; no entry carried both the run id and the
  address. There is **no keyed prefix** to search.
- The day-8 guide's sender part is therefore **`not applicable: not captured at
  day 0`**, as komy's 2026-12-10 answer allows. The reviewed TASK-013 day-8
  script already hardcodes this; no sender prefix is expected.
- The lead sends the scripted visits from the cloud machine (the proxy's egress
  is what the copy sees); komy runs only the console steps. The day-8 guide must
  not ask komy to send them.

### F-062 — S6's observable trigger

- Tie S6's note to the **counted db lines**: any STATEMENT or PANIC line of the
  db container in the window, and the known pre-fix line. The evidence records
  only the store, entry date and count; the lead tells I-002's lead. Nobody
  reads a log line to look for planner answers.
- Scope the "made-up data only" standing rule to "except visitors' planner
  plans while the planner is public (S6)".
- Today the db counts were 0 STATEMENT/0 PANIC/0 ERROR/0 WARNING/0 DETAIL; the
  known line is the earlier content described above, not a day-0 marker.

### F-063 — path/test-pin text

- No day-8 guide change is required by this sitting. The finding is about the
  Prohibited-paths exception and the compose/test pins; it is a follow-up scope
  item, not a day-0 or day-8 value.

### F-064 — traceability and the day-0 edge

1. **Komy's stop date (a):** T-025's record dates the stop **2026-12-08**; the
   packet's 2026-12-09 wording must not be repeated. Cite T-025.
2. **Drift text (b):** the day-8 guide must not repeat the old "every path is
   inside TASK-011's allowed paths" line or omit the Q-094 boundary; use the
   packet's corrected text.
3. **Db claim (c):** say the db container is **expected** to hold 0
   ERROR/WARNING/STATEMENT/DETAIL; cite the 2026-12-09 19R (0 of each) and
   TASK-014 AC3 (0 of each). Do not state it as an absolute past-tense fact.
4. **Day 0 edge (d):** day 0 is the **Nairobi date of the cut-off**; TASK-014's
   run and cut-off were both before 21:00Z, so day 0 is 2026-12-10 and the
   earliest day 8 is **2026-12-18**. Replace the day-8 guide's 2026-12-15/16
   dates and its TASK-012 values.

### Day-8 values to replace (TASK-012 → TASK-014)

| Item | Old (TASK-012) | New (TASK-014) |
| --- | --- | --- |
| Commit | `ead8dee` | `8c5f96020960c0ad9e9f309ce403512e22b3e5a1` |
| Day-0 window | 2026-12-08T17:25:10Z–17:36:31Z | 2026-12-10T10:53:15Z–11:04:54Z (last request 10:53:21Z) |
| Run id | `DAY0-04be8429a937a83c` | `DAY0-6b1e4f9a2c7d8350` |
| Docs | 192.0.2.109, 198.51.100.192, 203.0.113.136, 2001:db8::6a6b:97f5 | 192.0.2.147, 198.51.100.73, 203.0.113.219, 2001:db8::5e7a:9c31 |
| Sending address | not captured | not applicable: not captured |
| Key file | 2026-12-08 key | new 64-byte 600 root key, changed 2026-12-10T11:08:10Z |
| Image baseline | none recorded | app 990c99d1f359; postgres 3950ad7c3148; caddy 4851e54a46b2 |
| Alert baseline | 2026-12-08 test alert | count 1, 2026-12-08T17:22:27.430357+00:00 log_age |
| Journal oldest | 2026-12-04T19:41:53Z | 2026-12-08T14:54:27Z |
| Text oldest | 2026-12-06T00:00 | 2026-12-06T00:00:12Z (and 00:00:24Z) |
| Db counts | not in the old guide | 84 lines: LOG 84, all ERROR/WARNING/STATEMENT/DETAIL 0 |
| Known line | length 934 | length 162 (ERROR companion; 934 STATEMENT beside it) |
| Snapshots | deleted shot | backups Off, no snapshot, none in window |
| Earliest day 8 | 2026-12-16 | 2026-12-18 |

The day-8 guide's inventory must also read **each container from the journal by
`CONTAINER_NAME`**, not `docker logs`; the 2026-12-08 explanation ("it missed
the error channel") is wrong for a journald-driver container. Today the journal
per container gives web run id 4 and worker/db/caddy 0, with the journal total
authoritative.

---

## Limits

- The relay record is the source; the screenshots are listed but not re-read
  into this file. The key file's contents were never read.
- The first inventory run's partial output is not used; the completed run at
  `11:27:59Z` is the evidence.
- The sending address is not recorded in any form; the proxy note in the
  sitting is not an address.
- The lead owns the AC ledger and the final outcome; these verdicts are the
  tester's reading of the sitting record.
