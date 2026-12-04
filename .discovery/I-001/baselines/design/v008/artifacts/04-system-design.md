# System design

> Author: system designer. Design pass 007 reworks review design-006 (F-030,
> F-031) and applies komy's Q-089 answer (SRC-056); see "Rework of review design-006" at the end. Design pass 008 reworks review design-007 (F-032). Design pass 006: design v005 updated only for
> requirements v017, whose CON-001 now allows the shared signed-in top bar
> and menu layout to change so pages fit 320 and 768 pixels (see "Applying
> requirements v017" at the end; governing DEC-013, decided). Pass 005
> reworked review design-004; pass 004 applied requirements v013, where komy
> dropped the tablet promise (see "Applying requirements v013"); pass 003 reworked review
> design-002 (F-017 to F-022) and applied the decided DEC-011 (see "Rework of
> review design-001", "Rework of review design-002" and "Applying DEC-011").
> Follows approved requirements v017
> (sha256:dadaef86f87ffa1ed02f386fc4929e2fc80b8f21eaae9cb8d9adc7654c969259)
> and the decided records DEC-001 to DEC-013. DEC-013 was decided by komy
> as product-owner on 2026-12-04, Option A ("Keep all, Learn as built"):
> DEC-001 to DEC-012 stand, ADR-014 applies Q-085, and the Learn tab stays
> as TASK-005 built it. DEC-012 was decided by komy
> as product-owner on 2026-12-04, Option A ("Keep them all"): DEC-001 to
> DEC-010 stand as decided after the NFR-002 change, so pass 004 changes no
> decision, ADR choice or risk. It never fills a human
> decision. Repository facts are from the execution repository at base SHA
> caa931d839459d1e98657627053669b0752766c0 (SRC-025, SRC-045, SRC-050,
> SRC-052, SRC-053 and the
> designer's own `git show` reads). Diagrams: mermaid. ADRs are in the `adr/`
> folder beside this file. No production host is chosen (CON-006); the
> design states what any host must provide.
>
> Names: "reader pages" are the new public blog and academy pages;
> "content back office" is the new part of komy's back office; "item" is a
> blog article, written lesson or training video entry; "web tip" is an SMS
> tip approved for the web.
>
> **komy's answers to the design-001 open points (Q-070 to Q-073, evidence
> SRC-046, medium, with receipt and capacity; design-002 F-017).** Q-070 (F-004, F-015): komy first asked that production hide the
> reader pages until komy sets the launch-day setting, as a safety net. That
> go-public control is a product decision, so it was proposed as DEC-011
> (product-owner). komy decided Option B on 2026-11-29 ("DEC-011 B. No
> hiding. The pages are public as soon as the platform is."): no copy,
> production included, hides the reader pages, pictures, the "Learn" link or
> the menu tab, and the Q-070 safety net is not built. This design follows
> Option B (ADR-013); the launch-day setting drives the link wording only
> (DEC-009, ADR-009). What remains is RISK-109 in `05-data-and-risk.md`.
> Also from Q-070: a tap on play is not counted as another visit. Every page opening still
> counts once, reloads included (FR-010). Q-071 (F-003): adding, replacing or removing a
> picture, or changing a video, clears approval. Q-072 (F-013): before
> launch the developer sends komy all fixed reader wordings, English and
> Swahili, as one list; komy approves in chat and the approval is recorded.
> Q-073: a production host must allow time-limited deletion of our own
> application logs, or it cannot be chosen.

## System context
Actors: readers in Kenya who are not signed in; signed-in parties (helper,
supplier, pickup agrovet); komy (sole writer, approver and operator);
search-engine robots. External systems: YouTube (reached only by the
reader's browser after a tap, CON-005); outside websites linked from content
(reached only by the reader's browser, with no referring page, FR-013); the
SMS aggregator that delivers komy's sign-in code and the existing alert
channels (unchanged); the hosting company (unknown, CON-006). The boundary
is the existing platform: one website, one database, one container image
(DEC-001, ADR-001).

```mermaid
flowchart LR
  R[Reader, not signed in] -->|HTTPS, no cookie set| P
  S[Signed-in party] -->|HTTPS, existing sign-in cookie| P
  K[komy, normal web browser on any device] -->|phone code + authenticator| P
  B[Search-engine robot] -->|HTTPS, not counted| P
  subgraph P[Existing platform - one website]
    LP[Reader pages /learn/sw/ and /learn/en/]
    CB[Content back office, komy only]
    EX[Existing pages, SMS tips, group buying - unchanged]
    DB[(PostgreSQL - existing database)]
    LP --> DB
    CB --> DB
    EX --> DB
  end
  CB -.->|existing alert email: withdrawals and deletions| KM[komy's mailbox]
  R -.->|only after tapping play| YT[YouTube privacy-enhanced player]
  R -.->|outside link, no referrer| OW[Outside websites]
  H[Hosting company - unknown] --- P
```

## Containers and boundaries
No new deployable unit. Existing units keep their roles: Caddy front door,
the `web` process (gunicorn, Django), the `worker` process, PostgreSQL.

| Unit | New responsibility | Owner |
| --- | --- | --- |
| New content module (a new Django app inside the platform, separate from the existing academy app, ADR-001) | Items, pictures, approvals, web-tip approvals, daily counts, launch-day setting, reader pages, content back-office pages, text renderer, picture processing | Building team builds; komy operates |
| Existing academy app (SMS tips) | None: read-only use of tip texts; its tables, rules and tests stay unchanged (CON-001, ADR-002) | Unchanged |
| Existing parties app | None: supplier names are read through a read-only query of supplier parties (see "Existing logging and access rules") | Unchanged |
| Existing web app | A new tab in the main menu for every signed-in role, a "Learn" link in the public front page's section bar, and the small-screen layout of the shared signed-in top bar and menu (CON-001 exceptions, Q-052, Q-053, Q-085; ADR-014, "Signed-in top bar and menu on small screens"); on every copy, production included, both show as soon as the copy runs the release that adds them, with no launch-day condition (DEC-011 Option B, ADR-013, F-021) | Building team |
| Deploy files and host settings | Time-limited log retention (ADR-005), allowed by Q-054 | Building team; komy as operator |

## Integrations and public contracts
| Contract | Shape | Owner | Versioning |
| --- | --- | --- | --- |
| Reader page addresses | `/learn/sw/` and `/learn/en/` roots; paginated blog list and academy list, item page, privacy note, each per language; "Learn" and the menu tab open `/learn/sw/` (Q-069, ADR-008) | Building team | Public; a later scheme change keeps redirects |
| Play step | The item page address with a play marker; renders the YouTube iframe (ADR-004) | Building team | Internal |
| YouTube embed | `https://www.youtube-nocookie.com/embed/<video id>` iframe, only on the play step, with an iframe-only referrer policy that sends the site origin (SRC-044, ADR-004); nothing from YouTube appears before the tap | Building team; YouTube owns the player | SPIKE-001, RISK-101 |
| Outside links | `rel="noopener noreferrer"`; page-level `Referrer-Policy: same-origin` stays the Django default (SRC-045), so outside sites get no referring page (FR-013) | Building team | n/a |
| Picture addresses | Random picture id per published picture; served only under the rule in "Picture access" | Building team | Internal |
| Supplier names | Read-only query of current supplier parties' organisation and contact names, used only at approval, shown only to komy (FR-005, FR-016, CON-004) | Building team | Internal |
| Tip texts | Read-only access to existing tip records' English and Swahili texts (FR-008, ADR-002) | Building team | Internal; tips table not altered |

## Deployment
Same image and process layout on every copy (local, staging, test, hosted
staging, production). New tables arrive by additive migrations run as the
schema owner (existing step). One new runtime dependency: Pillow (DEC-006,
ADR-006). The launch-day setting is per copy and drives the link wording
only (ADR-009); nothing is hidden or shown by environment (DEC-011,
ADR-013).

Log retention (ADR-005), required on every copy we set up and as a
condition for any production host:
- Container output (web, worker, Caddy, database): the Docker `journald` log
  driver for every service, so container output goes to the host's journal,
  where age-based deletion exists. Docker's `json-file` and `local` drivers
  rotate by size only and are not used.
- Host journal: a journald drop-in with time-based file rotation (one file
  per day) and a maximum retention of 5 days, plus a daily timer that
  first rotates the active journal files, so they become archived files that
  the vacuum can delete even on a quiet copy, then vacuums entries older
  than 5 days. Nothing in the journal is then older than 6 days. After each
  run the timer writes the age of the oldest remaining entry and the time of
  the run to a status file.
- Ongoing check (F-019): the status file is mounted read-only into the
  worker container. A daily job in the new content module reads it and
  raises the existing alert to komy (email and SMS) if the oldest entry is
  older than 6 days, or if the file is missing or more than 2 days old,
  which means the timer stopped. The job is added to the worker's job list,
  so the existing heartbeat check also alerts if the job itself stops
  running. Owner: komy as operator receives the alert. The building team
  fixes the cause.
- Firewall: firewall logging switched off on hosts we set up; any remaining
  kernel lines go to the journal and fall under the same limit; text log
  files under `/var/log` that could receive them are rotated daily, keeping
  5.
- Server disk snapshots, if the host offers them: kept 7 days or less, or
  not used (database backups are separate).
- A production host that cannot provide time-limited deletion of our own
  application logs, with an age signal the ongoing check can read, does not meet CON-006 and cannot be chosen (Q-073); its own logs (network, load balancer) are disclosed (FR-014).
Test copies hold made-up content only (CON-004).

## Trust boundaries
| Crossing | Who crosses | Authentication and authorisation | Control |
| --- | --- | --- | --- |
| TB-A Internet to reader pages and pictures | Anyone | None (BR-001) | Read-only GET; only published items and their pictures are returned; anything else answers exactly like a missing address; no input field (FR-003); no cookie (ADR-001, VER-002) |
| TB-B Internet to content back office | komy only | Existing back-office sign-in: phone code plus authenticator, komy role, 12-hour session (SRC-036); policy module's komy check, refusals logged (BR-003) | Existing CSRF protection; uploads only here |
| TB-C Upload to picture processing | komy's uploaded file (untrusted bytes) | Behind TB-B | Size cap, pixel caps, format allow-list, in-memory handling, original never stored (ADR-006) |
| TB-D Reader's browser to YouTube | Reader, after a tap | YouTube's own | FR-012 note; nothing before the tap (NFR-004) |
| TB-E Platform to hosting company | Network traffic | Host's own | Disclosed in the privacy note (FR-014, VER-016) |
| TB-F Content module to parties and tips data | Server code | Read-only queries | Supplier names read only at approval, never stored with the item, never shown to readers |

## Existing logging and access rules (F-010)
From the repository at caa931d8 (evidence SRC-047, medium; design-002 F-017):
- Event-log and access-log entries are created only by the audit module's
  two writers. Access entries are created by the policy module on a refused
  action and by one refusal in the evening checks; financing reads would
  also be access-logged, but none exist. Event entries are created only by
  explicit `audit.event` calls on state changes. No middleware creates
  either per request. The privacy deletion and retention code also changes
  or deletes existing entries, but it creates none, so it cannot add a
  record of a page read (SRC-047). The session middleware
  updates a signed-in user's last-seen time in the session row, which holds
  no page address.
- Reader views therefore must not call the policy module's role checks
  (which log refusals) and must not write events. With that rule, a
  signed-in party opening a reader page leaves no event-log or access-log
  entry and no record of the page; this is tested (VER-002, NFR-003:
  0 records linking a party to a page read). Content back-office actions are
  komy's and are logged as events with record ids only, as tips are.
- The `unscoped_reads` build check covers only models with the guarded
  manager. Supplier (party) records are outside that check (SRC-047), so a
  read-only query of supplier parties in the new module's service code
  does not trip it, and no build check changes (CON-001). Because no build
  check guards this read, the design limits it by rule: it runs only in the
  content module's approval service, behind the komy check. Review and the
  scoped-read tests of the new module confirm this.
  The policy module's header (`apps/core/policy.py` lines 15-16 at
  caa931d8; SRC-050, medium, with the designer's `git show` read at caa931d8
  showing the same text) states the rule: "komy: as
  controller, reads every record in the back office; nothing is hidden from
  komy (financing reads would be access-logged; none exist)". Current
  behaviour matches it: only refusals are access-logged (SRC-047 claim 2).
  So komy's reading of supplier names at approval needs no access-log entry
  under the existing rules. The
  query runs in the service layer behind the komy check, not in a reader
  view.

## Runtime flows
1. **Reader opens a page.** GET `/learn/sw/...`. The view loads published
   items only (see "Approval and publication") and renders with the reader
   layout, which contains no form and no `csrf_token`. The response sets no
   cookie: no session write, no CSRF token, no message. Lists are
   paginated (see "Page weight of lists").
2. **Reader plays a video.** The item page shows title, description, the
   FR-012 note in the page language and a play button that is an ordinary
   link to the play step. The play step renders the same page with the
   privacy-enhanced iframe (autoplay requested; a second tap inside the
   player may be needed). Nothing from YouTube is named before this step.
3. **komy writes and approves an item.** komy creates an item with both
   language texts (DEC-010 marks), pictures (Flow 5) and/or a YouTube video
   id with title, description and language, and a placement (blog,
   academy). The approval page shows the content rule, the
   no-building-measurements limit, the no-group-buying-supplier limit, the
   current supplier names, the page weight and the item's rendered page,
   and carries the item's content fingerprint as shown. Approval completes
   only if: all four confirmations are ticked; both language texts are
   present for written items; the supplier check (below) finds no name;
   the page weight check passes (VER-102); and the fingerprint sent equals
   the item's current fingerprint, otherwise it is refused with "the item
   changed since you opened it" (F-011). The approval record stores the
   confirmations, the fingerprint, the time and komy's account id; an event
   is written.
4. **Counting.** See ADR-003. Counted: GETs (not HEAD) of reader list pages,
   item pages and the privacy note, whose user agent is not on the robot
   list, from a session whose role is not komy. Every page opening counts
   once, reloads included (FR-010); nothing recognises a returning reader.
   The play step is a second request for a page already counted, so it adds
   nothing (Q-070). One counter row per page key and Africa/Nairobi
   day, language-neutral, one upsert. A failed counter write is logged as a
   warning naming only the page key (no reader data) and does not fail the
   page (F-012).
5. **Picture upload.** komy uploads a photo in the content back office. The
   upload view keeps the file in memory only (see ADR-006: a per-view upload
   handler with a 15 MB cap; the shared upload settings are not changed).
   The file is checked (format allow-list JPEG and PNG, declared size at
   most 50 megapixels for JPEG and 12 megapixels for PNG), decoded with
   JPEG reduced-size decoding where the format allows, orientation applied,
   written as a new file from the pixels only, resized and compressed
   toward the per-picture budget, and only the result is stored (ADR-006,
   ADR-007). Any failure refuses the upload with a plain message.
6. **Web tip approval (F-001).** komy opens an SMS tip's web page in the
   content back office and sees the web text exactly as readers will (each
   language with its exact stop line removed, ADR-002), the rules, the
   supplier names and the tip's text fingerprint. Approval completes only
   if: both web texts are non-empty; the supplier check finds no name in
   either web text; the four confirmations are ticked; and the fingerprint
   sent equals the current fingerprint of the tip's two texts. The
   web-approval record stores the fingerprint; the web tip is shown only
   while the tip's current texts still produce that fingerprint, so any text
   change clears it and non-text saves (for example SMS approval actions)
   do not.
7. **Withdrawal, deletion and clearing notices (F-008, F-018).** The next
   request no longer returns a withdrawn or deleted thing (every page is
   sent with no-store). One trigger list is used everywhere (Observability,
   RISK-108, VER-107). These actions each send komy a notice: withdrawing an
   item, withdrawing a web tip, deleting a picture, and an edit that clears
   an approved item's approval. The notice carries the kind of action, the
   item's short code and title, and the time. It holds no personal data.
   The notice is sent after the change is committed, using the platform's
   existing alert function, which emails komy at once and queues an SMS to
   komy. **No de-duplication:** every notice is sent with no de-duplication
   key and no window. The existing function skips an alert only when both a
   key and a window are given (`apps/core/alerts.py` lines 15-24 at
   caa931d8; SRC-050, medium, confirmed by the designer's read), so two notices close together, even for the
   same item, are both sent. Each notice also names its action, item code and
   time, so no two are identical. The SMS is only queued: it leaves with the worker's next SMS send
   job, about once a minute, then under the existing SMS retry rules
   (SRC-047). A restore that happens before that job runs loses the queued
   SMS, so for very recent actions the email is the only copy.
   If the email fails, the change stands, since a withdrawal must never be
   undone by a mail problem. **The SMS is still queued when the email
   fails.** The existing function sends the email before it queues the SMS,
   so an email error raised there would stop the SMS (`apps/core/alerts.py`
   lines 25-29 at caa931d8; SRC-050). The content module's notice step therefore
   catches the email failure and queues the SMS through the existing outbox
   itself, with the same kind and message, without changing the shared alert
   function (CON-001). komy then sees "notice email not sent" in the back
   office, and the SMS carries the record to komy's phone, outside the
   database. A tip text changed in the SMS tips area sends no notice,
   because that area stays unchanged (CON-001). After a restore the tip text
   and its web approval go back together, to a version komy had approved.
8. **Launch day.** komy sets the launch-day setting on a copy (ADR-009).
   Before that day the link reads "Group buying coming soon" /
   "Ununuzi wa pamoja unakuja hivi karibuni"; from that day "Join group
   buying" / "Jiunge na ununuzi wa pamoja" (FR-009). The setting changes
   nothing else (DEC-011 Option B, ADR-013): on every copy, production
   included, the reader pages, published pictures, the "Learn" link and the
   menu tab are served whether the setting is set or not. If production
   runs before launch day, its visitors and signed-in parties see the
   "Learn" link, the tab and empty lists with the coming-soon wording;
   anything komy approved there would be public at once (RISK-109).

```mermaid
sequenceDiagram
  participant K as komy (web browser)
  participant W as web process
  participant D as database
  K->>W: approve (4 confirmations, fingerprint as shown)
  W->>D: lock item; read fingerprint, supplier names, pictures
  W->>W: fingerprint unchanged? both texts? no supplier name? weight within budget?
  alt all checks pass
    W->>D: approval record with fingerprint + event (one transaction)
    W-->>K: approved
  else any check fails
    W-->>K: not approved, reasons listed
  end
```

## Approval and publication
- **Content fingerprint.** Each item carries a fingerprint computed from
  everything a reader sees: kind, placement, both titles and texts, video
  id, video title, description and language, and the list of its pictures (ids and a hash of each picture's bytes)
  and their captions. It is recomputed in the same transaction as any
  change to the item or its pictures.
- **Published** means: an approval record exists whose fingerprint equals
  the item's current fingerprint and the item is not withdrawn. There is no
  separate go-public step on any copy, production included (DEC-011 Option
  B, ADR-013): approval publishes at once, so before launch nothing is
  entered or approved on production (Q-055, RISK-109). "Edit
  clears approval" (FR-004) is exactly "the fingerprint changed"; adding,
  replacing or removing a picture, or changing any video field or the
  placement, is an edit (Q-071), so no picture is ever public without a
  consent confirmation that covered it (FR-015).
- **Supplier check fields (F-001).** The check runs on: articles and
  lessons, both titles, both texts including link text and the host name of
  each link address, and picture captions; video entries, title,
  description and the link host if any (what the video says aloud is
  covered by komy's watched confirmation, FR-016); web tips, both web texts
  as shown. Matching is case-insensitive on the organisation and contact
  name of every supplier party that has not ended.
- **List summaries (F-022).** komy does not write a separate summary. Each
  list entry's summary is made from the item's own reader-visible text, in
  the page language. Articles and lessons use their text, video entries
  their description, web tips their web text. The marks are removed, link
  text is kept, link addresses and picture references are dropped, and the
  result is cut at a word boundary to at most 200 characters. The summary
  is therefore covered by the fingerprint, the supplier check and the
  both-languages rule through the text it comes from, and an edit to the
  text changes it.
- **Web tip list title and date (F-029).** A web tip's list entry never
  shows the tip's existing `title` field, which is a single, one-language
  internal name (`apps/academy/models.py` line 17 at caa931d8; SRC-050,
  medium, confirmed by the designer's read) that the supplier check and the both-languages rule do not read.
  Its list title is the start of the web text in the page language, made
  the same way as the summary (marks removed, cut at a word boundary to at
  most 120 characters). The title, the web-tip page heading and the summary
  therefore all come from the two web texts that the tip fingerprint, the
  supplier check and the both-languages rule cover. Its date is the time of
  its current web approval (the web-approval record), which is not reader
  text.
- **Both languages.** Written items need English and Swahili titles and
  texts (FR-007); video entries need one language label; web tips need
  both web texts non-empty.

## Picture access (F-009)
A picture is returned to a reader only if it belongs to an item that is
published at that moment and the picture was part of the item when it was last approved (ADR-011);
every other picture address (draft, withdrawn, approval cleared, deleted,
held after a restore, unknown id) answers exactly like a
missing address. komy sees all pictures through a komy-only back-office
address. Verified by VER-106.

## Page weight of lists (F-006)
Blog and academy lists show 10 entries per page, text only: title (at most
120 characters; for web tips, see "Web tip list title and date"), a
summary (at most 200 characters), language label and date; no pictures; older entries on further pages linked by "older" and
"newer". This bounds a list page at well under 100 KB regardless of the
number of items (VER-105). Item pages are bounded by the approval-time
weight check (VER-102).

## Failure, retry, idempotency and consistency
| Flow | Failure | Behaviour |
| --- | --- | --- |
| Reader page | Database unavailable | Error page; nothing counted; reader retries |
| Counting | Counter write fails | Page still served; warning logged with the page key only; no retry; the counts page marks days with zero counts (F-012) |
| Approval | A check fails, the item changed since the page was opened, or two approvals race | One transaction with the item row locked; fingerprint mismatch refuses; a second identical approval is a no-op |
| Edit after approval | — | Fingerprint changes in the same transaction; readers see the old version until commit, then nothing |
| Picture upload | Corrupt, too large, too many pixels, unsupported | Refused; nothing stored; komy re-uploads |
| Play step | YouTube refuses or unreachable | YouTube's own error in the player; written content still shows (RISK-012) |
| Launch-day setting | Missing or wrong on a copy | Wrong link wording on that copy; nothing is hidden or shown by it (DEC-011, RISK-104) |
| Early approval on production | komy enters and approves an item, or web-approves an SMS tip, on production before launch | Public at once, like any approval (DEC-011 Option B); komy withdraws it and the next request no longer shows it (FR-006); RISK-109, VER-110 |
| Tip texts changed after web approval | — | Fingerprint differs, web tip not shown; no write into the tips table |
| Restore | Withdrawals, clearings and deletions after the restore point are lost | Reader hold and re-application step below (ADR-012); RISK-108 |

## Observability
| Signal | Tied to | Owner | Alert |
| --- | --- | --- | --- |
| Daily counts per page and month totals, with zero-count days marked | FR-010, VER-011 | komy; sponsor reads the target | None; komy reads monthly |
| Warning log line on a failed counter write (page key only) | FR-010 (F-012) | Building team; komy as operator | Visible in the error log; the day is marked on the counts page |
| Application error log (no client address on purpose; time-limited retention) | NFR-003, CON-006 | Building team | Existing |
| Journal oldest-entry age and last timer run (status file) | CON-006, RISK-102, VER-104 | komy receives; building team fixes | Daily job raises the existing alert (email and SMS) if the oldest entry is over 6 days or the file is missing or over 2 days old; heartbeat alert if the job stops; setup check |
| Notice (existing alert: email at once; SMS queued, sent by the next send job) on each item withdrawal, web-tip withdrawal, picture deletion and approval-clearing edit (Flow 7) | FR-006, RISK-108, VER-107 | komy | Informational; "notice email not sent" shown in the back office on email failure |
| Day-8 log inspection after scripted visits | CON-006, NFR-003, VER-002 | Tester | Fails the release |
| Approval-time page weight figure | NFR-001, VER-102 | komy | Approval refused if over budget |

## Capacity
Target 100 page visits a month (OUTCOME-001). Headroom: 10,000 reader page
views a day on the existing two gunicorn workers; each view is a few indexed
reads plus one upsert. Content: up to 500 items and 1,000 pictures of at
most 60 KB, about 60 MB in the database. Counter rows: under 200,000 over
five years. Upload memory: at most 15 MB held per upload plus decoding; with
reduced-size JPEG decoding and the PNG cap, peak memory per upload is
expected under 100 MB, and only komy uploads, so at most one at a time in
practice; the host needs at least 1 GB of memory for the web container
(SPIKE-002 measures the real peak). Scaling trigger: median reader page
time over 500 ms, or picture rows over 1 GB; then revisit DEC-007.

## Rollout
Slices are planned at Gate 5. Proposed order: (1) content module, written
items, approval with fingerprint, confirmations and supplier check, reader
pages with pagination, languages, privacy note, counting, launch-day
setting, menu tab and "Learn" link, log retention settings; (2) pictures;
(3) videos (after SPIKE-001); (4) web tips. Test copies show made-up items
only. Before launch: the sign-in recovery guide (FR-017) is delivered and
practised once (VER-017); VER-016 finds the host's log period; komy
approves the fixed wordings as one list in chat (Q-072). Releases reach
production like any other copy: the "Learn" link, the tab and the (empty)
reader pages are public on production from the release that adds them
(DEC-011 Option B). Until launch day nothing is entered, approved or
web-approved on production; komy practises on a test copy only (Q-055,
RISK-109), and VER-110 records that production publishes nothing. On launch
day komy sets the launch-day setting on production, then enters and
approves the real items prepared on komy's own device (Q-055).

**Publishing check in a normal web browser (NFR-002, VER-007).** komy no
longer checks publishing by hand on a tablet (SRC-048; Q-083, SRC-049).
The building team's tester runs VER-007 as an automated run in a standard
web browser at 320, 768 and 1280 pixels wide, on a test copy with made-up
items only (CON-004, D15), before the slices that carry the publishing
steps are accepted. A made-up komy signs in with a phone code read from the
SMS stand-in that test copies already use and that never contacts a real
network (`apps/sms/standin.py` and the demo phone page at caa931d8,
designer's `git show` read), and an authenticator code from the made-up
komy's test authenticator; it then writes an item with a made-up picture,
adds a made-up video, web-approves a made-up tip, approves and withdraws an
item, and reads the visit counts. Nothing device-specific is designed for
this: the content back office is server-rendered plain forms with no
script framework and a normal file field for pictures (ADR-001, ADR-006,
ADR-010), so no app, plug-in or installation is needed; each
step is complete only when every control it uses is visible and within
the screen width and its pages need no sideways scrolling (NFR-002 as in
requirements v017). The browser tool is the tester's
and is not added to the platform's runtime image, so CON-001 and VER-005
are unaffected. No hand run by komy on any device is part of VER-007; the
recovery-guide practice (VER-017) is separate, once, by komy on any device.

## Rollback
Code: redeploy the previous image; new tables stay unused. Removing the
"Learn" link and tab hides the feature without data loss. Schema: additive
migrations; reversing them drops content, so take a backup first; content is
otherwise restorable within the existing 1-hour recovery point (NFR-005).
Log settings revert independently. Time to roll back code: under 1 hour.

**After a database restore (F-008, F-018, ADR-012).** A restore to an
earlier point also undoes item withdrawals, web-tip withdrawals, picture
deletions and approval-clearing edits made after that point, so a
withdrawn item could be public again. The steps, in an order that can
actually run:
1. In the existing restore shell step, before the web process starts, the
   operator switches on the reader hold with one command. While the hold
   is on, every reader page and picture on that copy answers "temporarily
   unavailable", nothing is counted, and the "Learn" link and menu tab stay
   as they are.
2. The web process starts. komy signs in to the content back office, which
   works normally during the hold.
3. komy goes through the notices (email or SMS) sent after the restore
   point. Each withdrawal and deletion is done again. For an
   approval-clearing edit, the edit itself was lost and the older approved
   version is back: komy either withdraws that item or makes the edit again,
   which clears its approval again. The back office also lists every item
   and web tip approved after the restore point, to help komy check.
4. komy releases the hold from the back office (audited). Reader pages come
   back.
While the hold is on, readers see "temporarily unavailable" for as long as
komy needs, inside the existing 12-hour recovery time. The extended restore
drill runs these steps (VER-015, VER-107). Residual part: RISK-108.

## Operational ownership
komy runs the pages as part of running the platform (Q-052): writing,
approval, withdrawal, launch-day setting on production and, after launch,
on each test copy komy can sign in to (ADR-009), monthly count reading,
the post-restore re-application and hold release, receiving log-age alerts. The building team owns code, tests
(including VER-007's automated browser run), deploy-file and host log settings, the recovery guide (FR-017), the
day-8 inspection, and releases carrying approved wordings and the host
period. Cost owner: sponsor; added running cost is negligible.

## Signed-in top bar and menu on small screens (CON-001, Q-085)
Requirements v017 allows the shared signed-in top bar and main menu layout
to change, bounded by CON-001 (a) to (f); ADR-014 records the design.
- **Today (caa931d8).** Both menus are built from one per-role list: top
  tabs from 760 pixels, a fixed bottom menu below that, with 6.5rem of room
  below the content while the bottom menu shows (SRC-052). The top bar
  already ran past the screen at 320 pixels for every role and at 768
  pixels for komy, helper and supplier; the Learn tab widened komy's
  768-pixel bar from 942 to 1037 pixels (SRC-053); the other roles are
  measured below (SRC-055).
- **Measured widths (SRC-055).** The lead measured every role's bar at
  760 to 1440 pixels on caa931d8 and on 0fcc222.
  - At caa931d8 every bar fits inside its 64rem row from 1024 pixels.
  - With the Learn tab as built, komy's bar content ends 13 pixels and
    helper's 30 pixels past that row at 1100 to 1440 pixels. There is still
    no sideways scroll.
  - Label check (SRC-056): at 0fcc222 komy's "Back office" tab label wraps
    onto two lines at 1024 and 1280 pixels, making komy's bar taller. At
    caa931d8 every label of every role is on one line; no other label
    wraps. With that label on one line, komy's bar ends about 51 pixels
    past the row at 1280 (at about 1203 pixels, still on screen).
  - The row is centred, so a bar's right edge on screen is half the screen
    width plus 512 plus its overhang past the row (SRC-056 corrects
    SRC-055's figures). On screen, komy's bar fits from about 1126 pixels
    with its label on one line (about 1050 as built), and helper's from
    about 1084. Supplier's fits from 1000, and pickup's at every width from
    760 (SRC-055).
- **"Fits".** The bar's content is within the screen width: no sideways
  scrolling, nothing cut off, and no label on two lines. It does not mean
  within the 64rem row.
- **Change (komy's Q-085, Q-088 and Q-089 answers).**
  - The existing bottom menu is used below a switch-over width. That width
    is at least the widest role's measured need, now about 1126 pixels for
    komy with its "Back office" label on one line (SRC-056), and at most
    1280 pixels.
  - Those widths were measured with no vertical scrollbar taking page
    width. On many computer browsers a normal vertical scrollbar (about 17
    pixels) takes page width on any page taller than the window, so the
    condition must hold with one: in effect the lower bound is the widest
    measured need plus the scrollbar width, about 1143 pixels.
  - The building team re-checks this as a measured condition: every role's
    bar fits the screen, with every label on one line, at the chosen width
    and at 1280 pixels, measured on a page tall enough to scroll with a
    classic vertical scrollbar taking page width; and the bottom menu shows
    at 768 pixels. Any sideways scrolling in that check is a failure.
  - The 51-pixel figure came from a style injected in the browser on a demo
    copy, not a code change (SRC-056). The build measures and reports every
    role's real overhang at 1280 pixels.
  - At 1280 pixels and wider the bar and tabs stay as built at 0fcc222
    (caa931d8 plus the Learn tab) with one change only: every top-bar label
    stays on one line, as at caa931d8 (Q-089). That leaves komy's bar about
    51 pixels and helper's 30 pixels past the 64rem row at 1280, still on
    screen. komy accepted that overhang as part of adding the Learn tab, a
    known cosmetic issue, with no other change on computers (Q-088, Q-089,
    RISK-111).
  - At phone widths the top bar is tightened by layout only, so the name
    chip and "Sign out" fit within 320 pixels; no text changes.
- **Options not taken.** Q-085 also offered "Let the menu wrap" (keep the
  top menu and let it flow onto a second line); komy declined it (SRC-051).
  CON-001 did not rule it out. DEC-013's "only one viable layout" wording is
  superseded on this point by ADR-014; its decision stands.
- **If the conditions cannot be met.** This covers four cases: no
  switch-over width up to 1280 pixels where every role's bar fits the
  screen with a vertical scrollbar taking page width (any sideways
  scrolling in the re-check triggers this); a bar that does not fit the
  screen at 1280 pixels; keeping 1280 pixels as built needing any change
  other than keeping every label on one line; or a measured overhang at
  1280 pixels larger than what komy accepted (about 51 pixels for komy,
  30 for helper; Q-088, Q-089, RISK-111). In each case the building team
  stops and the question goes back through the lead to the product-owner.
  The builder does not change the tab or the 1280-pixel layout. The
  fallbacks for the product-owner are the Learn tab's details (DEC-013
  Option B ground), the declined wrapping option, or a Gate 2 reopen of
  CON-001 (c).
- **Room below the content.** Wherever the bottom menu shows, the content
  area keeps at least the menu's full height, including the safe-area inset,
  of room below it, so the last control on every page can be scrolled clear
  of the fixed menu (CON-001 (f)). This is one shared-layout rule, so it
  covers every signed-in page, not only VER-005's sample; pages with their
  own fixed or floating elements are the remaining gap (RISK-110).
- **What stays.** The one per-role list keeps every pre-initiative item,
  order, visible label, icon and destination by construction (CON-001 (d)).
  Only the shared base layout and styles change; no page body, text, front
  page, pre-code sign-in page or existing test changes (CON-001 (e)).
- **The Learn tab (CON-001 (d) leaves it to the design).** It stays as
  TASK-005 built it at 0fcc222 (SRC-052): label "Learn", the "doc" icon,
  last in every role's menu, address /learn/sw/ (Q-069, ADR-008), the same
  name as the front page's "Learn" link (Q-053).
- **Checking it (VER-005).** The tester runs two copies side by side, the
  candidate and caa931d8, with made-up data and one made-up account per
  role. VER-005 compares the same page at the same width on both, on its
  named sample, at 320, 768 and 1280 pixels. caa931d8 has no "Learn" item
  and no content pages; the comparison allows only those differences and
  the bar and menu layout. At 1280 pixels the allowed difference is the
  Learn tab and its overhang (RISK-111), with every label on one line as at
  caa931d8 (Q-089).
- **The written-items list on phones (Q-086).** It shows each article as a
  card in the new content back office, which CON-001 already allows. The
  card layout is delegated to implementation, within VER-007.

## Fixed wordings and the privacy note's host period (F-013)
Reader wordings (link wordings, FR-012 video note, FR-014 privacy note,
labels) live in the two-language catalogue in code (DEC-008). Approval
(Q-072): before launch the developer sends komy every catalogue wording,
English and Swahili, as one list; komy approves in chat; the lead records
the approval with the list's version; the release ships exactly that list,
and a test compares the catalogue with it (VER-109). A later wording change
repeats the step. The path for the host's log
period is: VER-016's result (before launch) is written into the catalogue in
a release, shown to komy on a test copy, and live on production from that
release; until then the catalogue carries Q-061's plain sentence, which is
true whatever the host's period is.

## Stack selection
The platform's stack is fixed and reused: Django 5.2, PostgreSQL 16,
server-rendered pages without a script framework (SRC-005, SRC-045;
governing DEC-001, which compared and rejected a CMS package alternative
and Django's built-in admin). Two stack choices were open; both are
compared against the drivers in `03-options.md`.

**Image library for re-encoding (governing DEC-006).**

| Criterion | Pillow (chosen) | pyvips (alternative) | ImageMagick via subprocess (alternative) |
| --- | --- | --- | --- |
| Requirements fit | Re-encode drops metadata; resize and quality for NFR-001; orientation; reduced-size JPEG decoding bounds memory | Same, lower memory by streaming | Same |
| Organizational capability | Most common Python image library | Less familiar | Shell calls, harder to test |
| Operability | Ready-made wheels for the slim Python image, no system packages | Needs the libvips system library | Needs the ImageMagick package and its policy file |
| Support horizon | Actively maintained, regular security releases | Maintained | Maintained, frequent advisories |
| Lock-in | Low: one wrapper function | Low | Low |
| Cost | Free; one dependency | Free; larger image | Free; largest image |
| Exit path | Replace the wrapper; stored pictures stay valid; exit cost under a day | same | same |

**Text renderer for the light marks (governing DEC-010).**

| Criterion | Own small renderer (chosen) | markdown-it-py with raw HTML off (alternative) |
| --- | --- | --- |
| Requirements fit | Exactly the agreed marks; every outside link gets `rel="noopener noreferrer"`; everything else escaped | Full Markdown; extra syntax; link attributes need a plugin |
| Organizational capability | Small, fully tested code | Library knowledge |
| Operability | No dependency to update | One dependency |
| Support horizon | Ours | Maintained |
| Lock-in | None: text stays plain | Low |
| Cost | Small build | Small integration |
| Exit path | Swap for the library later; the marks are a Markdown subset, so migration cost is near zero | same |

## Delegated to implementation
Delegated by the architect capacity (komy) through DEC-001 and DEC-010, to
the building team, within the ADRs:
- Model, field, app and template names; migration layout; how the menu tab
  and "Learn" link are added. Existing templates and styles change only for
  the menu tab, the front page's "Learn" link and the shared signed-in top
  bar and menu layout within CON-001 (a) to (f) and ADR-014.
- The bottom menu's exact switch-over width, at least the widest role's
  measured need (about 1126 pixels, komy with its label on one line,
  SRC-056) plus a vertical scrollbar's width (about 1143 pixels in all) and
  at most 1280 pixels, re-measured in the build for every role with a
  classic vertical scrollbar taking page width, reporting the real overhang
  at 1280; and the phone top bar's
  tightening, within ADR-014. If the measured conditions fail, the build
  stops and returns to the product-owner (see "If the conditions cannot be
  met").
- How VER-005's running copy of caa931d8 is set up, as long as it holds
  made-up data only and is never production.
- The robot word list (ADR-003), kept in one place with a test.
- Maximum picture width, quality settings and per-picture budget, as long
  as VER-102, VER-105 and VER-006 pass.
- The play-step marker, the fingerprint's hash function, the pagination
  marker.
- Reader page layout and styling within NFR-001.
- Content back-office layout, as long as VER-007 passes at 320, 768 and
  1280 pixels; on phone widths the written-items list shows each article
  as a card with its details and links stacked (komy's Q-086 answer,
  SRC-051).
- The browser-automation tool for VER-007 and where its run lives, as long
  as it uses a standard web browser on a test copy with made-up data and
  adds nothing to the platform's runtime image.
- Back-office labels and error messages (reader-facing wordings are approved by komy, Q-072).
- Whole-word or substring supplier matching, as long as VER-012's examples
  are refused.

## Spikes carried
| Spike | Timebox | Governs |
| --- | --- | --- |
| SPIKE-001 YouTube embed with origin-only iframe referrer on Android Chrome; 0 YouTube requests before the tap; what the nocookie player stores after play (SRC-044 low) | 2 hours | ADR-004; if it fails, DEC-004 Option C needs a superseding DEC decided by the data-owner |
| SPIKE-002 Pillow re-encode of a tablet photo: no metadata left; page within 100 KB; under 5 s; peak memory per upload measured against the 100 MB expectation, through the in-memory upload handler | 3 hours | ADR-006, Capacity |
| SPIKE-003 Log inventory on the hosted test copy with made-up addresses: which stores hold an address on day 0, explicitly including Caddy runtime and error output (for example failed secure-connection handshakes), gunicorn error output, Django, the kernel and firewall lines and the journal; that on a quiet copy with almost no traffic the daily rotate-then-vacuum timer removes them by day 6; and that the daily job alerts when the timer is stopped | 4 hours over 8 days | ADR-005, VER-104 |
| SPIKE-004 Zero `Set-Cookie` headers on reader responses through the existing middleware, signed out and signed in as a party (only the existing session cookie refresh allowed) | 1 hour | ADR-001, ADR-008 |

## Notes
- F-055 (review requirements-011, low): VER-013 did not check the Swahili
  "coming soon" wording. VER-101 in `05-data-and-risk.md` added it.
  Requirements v013 now names both Swahili wordings in VER-013 (F-055,
  F-056); VER-101 stays as the design's check that each copy follows the
  launch-day setting in both languages.

## Rework of review design-001
| Finding | What changed |
| --- | --- |
| F-001 | Flow 6 now refuses web approval when either web text names a supplier or is empty; "Approval and publication" lists the fields the supplier check reads per kind; Lineage and quality updated; ADR-002 |
| F-002 | ADR-005 makes time-limited retention the load-bearing control: journald log driver for every container, journal kept 5 days with daily files and a daily vacuum timer, firewall logging off, snapshots 7 days or less; "no address written" is a secondary aim, not a claim; VER-104 checks the age limit is configured and the status file; SPIKE-003 covers Caddy and gunicorn error output; RISK-102 restated |
| F-003 | Content fingerprint defines "edit"; picture and video changes clear approval (komy, Q-071); VER-108 |
| F-004 | komy decided production hides reader pages and pictures until the launch-day setting is set and reached (Q-070); ADR-009 states how production is identified (existing environment setting from the deploy settings); VER-103. Pass 003: replaced by DEC-011 Option B (no hiding); see "Applying DEC-011" |
| F-005 | ADR-009 states the rule per phase (seed unset before launch; after launch the date is recorded in code for seeds and set on each running copy); RISK-104 and VER-103 updated |
| F-006 | Lists paginated at 10 text-only entries; VER-105 |
| F-007 | ADR-006: a per-view in-memory upload handler with a 15 MB cap, shared settings unchanged; pixel caps and memory expectation stated; SPIKE-002 measures |
| F-008 | Alert email on each withdrawal or deletion; restore runbook step; VER-107; RISK-108 |
| F-009 | "Picture access" rule; VER-106 |
| F-010 | "Existing logging and access rules" states the repository facts and the rules for reader views and the supplier read |
| F-011 | Approval carries the fingerprint shown and is refused if it changed; web tips use a fingerprint of both texts instead of the change time |
| F-012 | Warning log on counter-write failure; zero-count days marked |
| F-013 | komy approves all fixed wordings as one list in chat before launch, recorded (Q-072); VER-109; the host-period path is stated |
| F-014 | ADR-007 records why no-store is kept for pictures |
| F-015 | komy decided the play step is not counted (Q-070); VER-011 expectation stated in `05-data-and-risk.md` |
| F-016 | ADR path corrected; menu change described as behaviour; size estimate removed |

## Rework of review design-002
| Finding | What changed |
| --- | --- |
| F-017 | Production hiding was proposed as DEC-011 (product-owner; recommendation Option A), not taken from Q-070 as if it were a decision; komy decided Option B (no hiding) on 2026-11-29; DEC-009 is not superseded, because its wording rule is unchanged and DEC-011 adds to it; the researcher records Q-070 to Q-073 and the F-010 repository facts as evidence |
| F-018 | Reader hold set in the restore shell step, then komy re-applies and releases from the back office (ADR-012); one trigger list for notices; sent after commit through the existing alert function (email now, SMS queued for the next send job, SRC-047); an email failure never undoes the change; lost clearings handled by withdrawing or editing again |
| F-019 | The timer rotates the active journal files before vacuuming; the status file is read daily by a worker job that alerts komy through the existing alert channel, and the heartbeat covers the job itself; ADR-005 tells the data-owner that DEC-005 Option A's premise changed; SPIKE-003 checks a quiet copy |
| F-020 | Flow 4 and ADR-003: every page opening counts once, reloads included; the play step adds nothing |
| F-021 | The "Learn" link and menu tab follow the same rule as the pages: under DEC-011 Option B nothing is hidden, so on every copy, production included, they show with the pages and never lead to "not found"; VER-103 checks that production settings hide nothing (ADR-013) |
| F-022 | List summaries are made from the item's own text, description or web text, so the fingerprint, supplier check and both-languages rule cover them |

## Applying DEC-011 (pass 003)
| Where | What changed |
| --- | --- |
| Header, Containers, Deployment, Flow 8 | No production hiding: pages, pictures, "Learn" link and tab are served on every copy, production included; the launch-day setting drives the link wording only |
| Approval and publication, Picture access | "Published" and the picture rule no longer have a production launch-day condition |
| Failure table, Rollout | Early approval on production is public at once; nothing is entered or approved on production before launch (Q-055); VER-110 |
| ADR-009, new ADR-013 | ADR-009 keeps the setting for wording only; ADR-013, governed by DEC-011, records that no go-public control exists |
| `05-data-and-risk.md` | Launch-day setting concept, RISK-104 and VER-103 lose the production hiding part; new RISK-109 (early approval on production publishes before launch; only Q-055 prevents it) and VER-110 |

## Applying requirements v013 (pass 004)
Requirements v013 replaced v011 after komy dropped the tablet promise
(SRC-048, SRC-049). Only the places below changed; every decision, ADR
choice, data rule and residual risk of v003 stands.

| Where | What changed |
| --- | --- |
| Header | Follows requirements v013 |
| System context diagram, approval sequence diagram | komy is drawn using a normal web browser on any device, not a tablet |
| Rollout | New paragraph "Publishing check in a normal web browser": VER-007 is the tester's automated browser run at 320, 768 and 1280 pixels on a test copy, sign-in through the existing SMS stand-in; no hand check by komy |
| Operational ownership | The building team owns VER-007's automated run |
| Delegated to implementation | Content back-office layout within VER-007's three widths; the browser-automation tool, kept out of the runtime image |
| Notes | F-055: VER-013 now names both Swahili wordings; VER-101 stays |
| ADR-004, ADR-010 | "on the tablet" and "tablet text areas" replaced by Android Chrome and plain text areas in a normal web browser |
| `03-options.md` | Inputs, D14, SPIKE-001 and the F-055 note |
| `05-data-and-risk.md` | VER-101's F-055 wording only |
| Not changed on purpose | RISK-104 and ADR-009 say komy sets the launch-day setting "from the tablet": that describes komy's situation, as the brief and RISK-019 still do, and the setting is a back-office action that works in any normal web browser. RISK-104 is kept word for word so its accepted wording stands. SPIKE-002's "tablet photo" is a test input, not a promise |

## Rework of review design-004 (pass 005)
F-027, F-028 and F-029 restate design-003's F-023, F-024 and F-025, which the reviewer withdrew only to restate them; all four are fixed here.
| Finding | What changed |
| --- | --- |
| F-027 (was F-023) | Flow 7: every notice is sent with no de-duplication key or window, so the existing alert function never skips one (alerts.py lines 15-24 at caa931d8; SRC-050 and the designer's read); because that function emails before it queues the SMS (lines 25-29; SRC-050), the content module catches an email failure and queues the SMS itself through the existing outbox, with the shared function unchanged (CON-001); ADR-012 says the same; VER-107 now checks two notices within a minute and the SMS after an email failure. RISK-108's wording is unchanged, because its treatment already promises a notice by email and a queued SMS for each action |
| F-028 (was F-024) | "Existing logging and access rules" quotes the rule from the policy module's header (policy.py lines 15-16 at caa931d8; SRC-050 and the designer's `git show` read) and notes that current behaviour (SRC-047 claim 2) matches it |
| F-029 (was F-025) | New "Web tip list title and date": the title comes from the start of the web text in the page language (never the tip's one-language internal `title` field, SRC-050), so the fingerprint, supplier check and both-languages rule cover it; the date is the current web approval's time; "Page weight of lists" points to it |
| F-026 | The headers of this file and `05-data-and-risk.md` list DEC-001 to DEC-012 as decided and state DEC-012's decision (Option A, komy, product-owner, 2026-12-04); `03-options.md` shows DEC-012 as decided |

## Applying requirements v017 (pass 006)
Requirements v017 replaced v013 after komy added a bounded CON-001
exception for the shared signed-in top bar and menu layout (SRC-051 to
SRC-054). Only the places below changed. DEC-013, decided by komy as
product-owner on 2026-12-04 (Option A, "Keep all, Learn as built"), keeps
DEC-001 to DEC-012 and lets the design apply Q-085 and keep the Learn tab
as built.

| Where | What changed |
| --- | --- |
| Header | Follows requirements v017; DEC-013 (decided, Option A, komy, 2026-12-04) governs ADR-014; SRC-052 and SRC-053 added |
| Containers, "Existing web app" | Adds the small-screen bar and menu layout as a CON-001 exception |
| New section "Signed-in top bar and menu on small screens" | Q-085 approach: bottom menu up to a tablet-and-up switch-over width chosen at implementation, 1280 pixels as at caa931d8, tighter phone top bar, room below the content so the fixed menu never covers a control; the Learn tab kept as TASK-005 built it; VER-005 run against a caa931d8 copy; Q-086 cards |
| New ADR-014 | Records that layout, governed by DEC-013 |
| Rollout, VER-007 paragraph | "Complete step" as in v017 NFR-002: every control visible and within the screen width, no sideways scrolling |
| Delegated to implementation | "Only those two existing pages change" replaced by the CON-001 (a) to (f) bounds; switch-over width and phone bar tightening; the caa931d8 comparison copy; Q-086 cards within the content back-office layout |
| `05-data-and-risk.md` | New RISK-110 (residual, risk-owner): a page outside VER-005's sample with its own fixed or floating element could have a control under the bottom menu |
| `03-options.md` | Inputs, D1 and DEC-013 |

## Rework of review design-006 (pass 007)
| Finding | What changed |
| --- | --- |
| F-030 | Measured, not assumed: SRC-055 (lead, every role at 760 to 1440 pixels on caa931d8 and 0fcc222). "Fits" is defined as within the screen: no sideways scroll, nothing cut off or wrapped. The switch-over width is at least the widest role's measured need (about 1070 pixels at pass 007; corrected to about 1126 under Q-089 below) and at most 1280, a condition the build re-checks for every role. At 1280 pixels and wider the bar stays as built at 0fcc222 (caa931d8 plus Learn), including komy's and helper's 13- and 30-pixel overhang (komy's now about 51 under Q-089) past the 64rem row, which komy accepted as part of adding the tab (Q-088); new residual RISK-111 for the risk-owner. If the conditions cannot be met, the build stops and the question returns to the product-owner. Changed: ADR-014, "Signed-in top bar and menu on small screens", "Delegated to implementation", `05-data-and-risk.md` RISK-111 |
| F-031 | ADR-014 and the small-screen section record "Let the menu wrap" as offered in Q-085 and declined by komy (SRC-051), not ruled out by CON-001; DEC-013's "only one viable layout" wording is superseded on that point by ADR-014 (DEC-013 is not edited; its decision stands) |
| Q-089 / SRC-056 | Label check: at 0fcc222 komy's "Back office" label wraps onto two lines at 1024 and 1280 pixels (one line at caa931d8; no other label wraps). komy chose "Keep it on one line" (Q-089). At 1280 pixels and wider the only change from 0fcc222 is that every top-bar label stays on one line; komy's bar then ends about 51 pixels past the row at 1280 (about 1203 pixels, on screen), helper's stays 30. Screen-fit widths corrected for the centred row (content right = half the width + 512 + overhang): komy about 1126 with one-line label, helper about 1084, komy as built about 1050, replacing "about 1053 / about 1070"; the switch-over width is at least about 1126 and at most 1280, re-measured at build. "Fits" (within the screen, no sideways scroll, nothing cut, no label on two lines) now holds at 1280. Stop condition narrowed to "any change other than keeping every label on one line". Changed: ADR-014, "Signed-in top bar and menu on small screens", "Delegated to implementation", `05-data-and-risk.md` RISK-111 |

## Rework of review design-007 (pass 008)
| Finding | What changed |
| --- | --- |
| F-032 | The screen-fit widths (about 1126 komy with one-line label, about 1084 helper) were measured with no vertical scrollbar taking page width. The switch-over condition must now hold with a normal vertical scrollbar (about 17 pixels): the build re-checks every role at the chosen width on a page tall enough to scroll with a classic scrollbar taking page width, which in effect raises the lower bound to about 1143 pixels, still at most 1280. Any sideways scrolling in that re-check is a failure and triggers the stop route back to the product-owner. Changed: ADR-014 Decision, "Signed-in top bar and menu on small screens" (Change, If the conditions cannot be met), "Delegated to implementation" |
| Pass notes | Stale "unmeasured (SRC-053)" sentence in "Today (caa931d8)" replaced by a pointer to SRC-055. The 51-pixel komy figure is recorded as coming from a browser-injected style on a demo copy (SRC-056); the build measures and reports every role's real overhang at 1280, and an overhang larger than komy accepted (about 51 komy, 30 helper; Q-088, Q-089) is a new stop case returning to the product-owner. Changed: ADR-014, the small-screen section, "Delegated to implementation", `05-data-and-risk.md` RISK-111 |

