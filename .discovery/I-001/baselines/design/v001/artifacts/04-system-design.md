# System design

> Author: system designer. Design follows approved requirements v011
> (sha256:859793a829779da58821b376ce561aa6c9ff2b7013b50011ee227adb26a72814)
> and the decided records DEC-001 to DEC-010 (all decided by komy,
> 2026-11-28). It never fills a human decision. Repository facts are from the
> execution repository at base SHA caa931d839459d1e98657627053669b0752766c0
> (SRC-045, and the designer's own `git show` reads). Diagrams: mermaid. ADRs
> are in `drafts/adr/`. No production host is chosen: CON-006 keeps it
> `unknown`; the design states what any host must provide.
>
> Names used below: "reader pages" are the new public blog and academy pages;
> "content back office" is the new part of komy's back office; "item" is a
> blog article, written lesson, training video entry, or web-approved tip.

## System context
Actors: readers in Kenya who are not signed in; signed-in parties (helper,
supplier, pickup agrovet); komy (sole writer, approver and operator);
search-engine robots. External systems: YouTube (video host, reached only by
the reader's browser after a tap, CON-005); outside websites linked from
content (reached only by the reader's browser, with no referring page,
FR-013); the SMS aggregator that delivers komy's sign-in code (existing,
unchanged); the hosting company (unknown, CON-006). The boundary is the
existing platform: one website, one database, one container image
(DEC-001, ADR-001).

```mermaid
flowchart LR
  R[Reader, not signed in] -->|HTTPS, no cookie set| P
  S[Signed-in party] -->|HTTPS, existing sign-in cookie| P
  K[komy on tablet] -->|phone code + authenticator| P
  B[Search-engine robot] -->|HTTPS, not counted| P
  subgraph P[Existing platform - one website]
    LP[Reader pages /learn/sw/ and /learn/en/]
    CB[Content back office under /komy/]
    EX[Existing pages, SMS tips, group buying - unchanged]
    DB[(PostgreSQL - existing database)]
    LP --> DB
    CB --> DB
    EX --> DB
  end
  R -.->|only after tapping play| YT[YouTube privacy-enhanced player]
  R -.->|outside link, no referrer| OW[Outside websites]
  H[Hosting company - unknown] --- P
```

## Containers and boundaries
No new deployable unit. The existing units keep their roles (compose.yaml at
caa931d8): Caddy front door, the `web` process (gunicorn, Django), the
`worker` process, PostgreSQL.

| Unit | New responsibility | Owner |
| --- | --- | --- |
| New content module (a new Django app inside the platform, separate from the existing academy app, ADR-001) | Items, pictures, web approvals of tips, approval confirmations, daily counts, launch-day setting, reader pages, content back-office pages, text renderer, picture processing | Building team builds; komy operates |
| Existing academy app (SMS tips) | None: read-only use of tip texts and their "changed" time; its tables, rules and tests stay unchanged (CON-001, ADR-002) | Unchanged |
| Existing parties app | None: a read-only service call returns current group-buying supplier names for the approval check (FR-016) | Unchanged except one read function if none exists; build check `unscoped_reads` must keep passing |
| Existing web app | One new menu tab in `_nav.html` for every signed-in role; one "Learn" link in the front page's section bar (CON-001 exceptions, Q-052, Q-053) | Building team |
| Deploy files and host settings | Log settings change allowed by Q-054 (ADR-005) | Building team; komy as operator |

## Integrations and public contracts
| Contract | Shape | Owner | Versioning |
| --- | --- | --- | --- |
| Reader page addresses | `/learn/sw/` and `/learn/en/` roots; blog list, academy list, item page per language, privacy note per language; "Learn" opens `/learn/sw/` (Q-069, ADR-008) | Building team | Public addresses; a later scheme change keeps redirects |
| Play step | The item page address with a play marker; it renders the YouTube iframe (ADR-004) | Building team | Internal; may change |
| YouTube embed | `https://www.youtube-nocookie.com/embed/<video id>` iframe, loaded only on the play step; the iframe carries its own referrer policy that sends the site origin only (SRC-044, ADR-004); no YouTube thumbnail, script or address appears before the tap | Building team; YouTube owns the player | YouTube may change embed rules: SPIKE-001, RISK-101 |
| Outside links | Rendered with `rel="noopener noreferrer"`; page-level `Referrer-Policy: same-origin` stays the Django default (SRC-045), so outside sites get no referring page (FR-013) | Building team | n/a |
| Supplier names | Read-only call into the parties app returning names of current supplier parties (organisation and contact name), used only at approval and shown only to komy (FR-005, FR-016, CON-004) | Building team | Internal |
| Tip texts | Read-only access to existing tip records and their `updated_at` (FR-008, ADR-002) | Building team | Internal; the tips table is not altered |

## Deployment
Same container image and process layout on every copy (local, staging,
test, hosted staging, production). New tables arrive by ordinary additive
migrations run as the schema owner (existing step). One new runtime
dependency: Pillow, for picture re-encoding (DEC-006, ADR-006, Stack
selection). Requirements on any host that runs a copy (production host
unknown, CON-006): the database restore covers the new tables (they are in
the same database); container output retained 6 days or less; firewall
logging off, or its files kept 6 days or less; server disk snapshots, if
any, kept 7 days or less or excluding log files (ADR-005). Test copies hold
made-up content only (CON-004, ADR-003 of the platform).

## Trust boundaries
| Crossing | Who crosses | Authentication and authorisation | Control |
| --- | --- | --- | --- |
| TB-A Internet to reader pages | Anyone | None needed (BR-001) | Read-only GET pages; only published items are queried; unpublished ids answer exactly like missing ones; no input field (FR-003); no cookie set (ADR-001 rule, VER-002) |
| TB-B Internet to content back office | komy only | Existing back-office sign-in: phone code plus authenticator, komy role, 12-hour session (SRC-036); every action through the policy module's komy check, refusals logged (BR-003) | Existing CSRF protection on forms; uploads accepted only here |
| TB-C Upload to picture processing | komy's uploaded file (untrusted bytes) | Behind TB-B | Size cap, pixel cap, format allow-list, re-encode in memory, original never stored (ADR-006) |
| TB-D Reader's browser to YouTube | Reader, after a tap | YouTube's own | Note above the player (FR-012); nothing sent before the tap (NFR-004) |
| TB-E Platform to hosting company | Network traffic | Host's own | Disclosed in the privacy note (FR-014, VER-016) |
| TB-F Content module to parties and tips data | Server code | Service functions only | Supplier names read only at approval, never stored with the item, never rendered to readers |

## Runtime flows
1. **Reader opens a page.** GET `/learn/sw/...`. The view loads published
   items only (approved, not withdrawn, approval newer than the last edit)
   and renders with the reader layout, which contains no form and no
   `csrf_token`. If the request is counted (Flow 4) the day's counter is
   added to. The response sets no cookie (the session stays empty, no CSRF
   token is created, no message is added).
2. **Reader plays a video.** The item page shows title, description, the
   FR-012 note in the page language and a play button that is an ordinary
   link to the play step. The play step renders the same page with the
   privacy-enhanced iframe (autoplay requested; the reader may need a second
   tap inside the player). Nothing from YouTube is named before this step.
3. **komy writes and approves an item.** komy signs in, creates an item
   with both language texts (DEC-010 marks), adds pictures (Flow 5) and/or a
   YouTube video id with title, description and language. On "approve" the
   page shows the content rule, the no-building-measurements limit, the
   no-group-buying-supplier limit and the current supplier names in full;
   approval completes only with all four confirmations, both texts present
   (written items), no supplier name found in title, texts or link text,
   and the page weight check passing (VER-102). The approval record stores
   the confirmations, time and komy's account id; an audit event is
   written. Any later edit clears the approval and confirmations.
4. **Counting.** Counted: GET requests to reader list pages, item pages,
   the play step and the privacy note, where the user agent is not
   recognised as a robot, the request is not HEAD, and the session's role
   is not komy. One counter row per page key per day (Africa/Nairobi day),
   language-neutral; the row is created or incremented in one statement.
   Nothing else about the request is stored or logged (ADR-003).
5. **Picture upload.** komy uploads a photo in the content back office. The
   web process checks size (at most 15 MB) and pixel count, opens it with
   Pillow, applies orientation, drops every metadata block by writing a new
   file from the pixels only, resizes to the configured maximum width and
   compresses toward the per-picture byte budget, and stores only the
   result in the database (ADR-006, ADR-007). The upload is refused with a
   plain message on any failure.
6. **Tip approved for the web.** komy opens an approved SMS tip's web page
   in the content back office, sees the web rendering (the exact stop line
   for each language removed at display time, ADR-002), the rules and the
   supplier names, and confirms the four confirmations. The web-approval
   record stores the tip's `updated_at` at approval; if the tip changes
   later, the web approval is treated as cleared.
7. **Withdrawal.** komy withdraws an item or a tip's web approval; the next
   request no longer returns it (no cache: the platform sends no-store on
   every page).
8. **Launch day.** komy sets the launch-day setting on a copy (ADR-009).
   Before that day the link reads "Group buying coming soon" /
   "Ununuzi wa pamoja unakuja hivi karibuni"; from that day "Join group
   buying" / "Jiunge na ununuzi wa pamoja" (FR-009). On production only,
   reader pages answer "not found" until the launch day is set and reached,
   so nothing entered early is public before launch (BR-001).

```mermaid
sequenceDiagram
  participant K as komy (tablet)
  participant W as web process
  participant D as database
  K->>W: approve item (4 confirmations)
  W->>D: read item, supplier names, pictures
  W->>W: both texts? supplier names? weight under budget?
  alt all checks pass
    W->>D: approval record + audit event (one transaction)
    W-->>K: approved
  else a check fails
    W-->>K: not approved, reasons listed
  end
```

## Failure, retry, idempotency and consistency
| Flow | Failure | Behaviour |
| --- | --- | --- |
| Reader page | Database unavailable | Error page; nothing counted; reader retries (existing exception row) |
| Counting | Counter write fails | The page is still served; that view is not counted (FR-010 exception "counting fails for a day"); the write is one upsert statement on a unique (page key, day) pair, so concurrent readers never create duplicates; no retry |
| Approval | Any check fails or two approvals race | One database transaction with the item row locked (the tips pattern); a second identical approval is a no-op; nothing is half-approved |
| Edit after approval | — | Edit and approval clearing in one transaction; readers see the old version until commit, then nothing (strong consistency, single database) |
| Picture upload | Corrupt, too large, unsupported format, decompression bomb | Refused with a plain message; nothing stored; komy re-uploads (idempotent: a new picture row each time, unused pictures removable) |
| Play step | YouTube refuses or is unreachable | The player shows YouTube's own error; written content still shows; komy withdraws or replaces (RISK-012) |
| Launch-day setting | Not set on a copy | Copy shows "coming soon"; on production, reader pages stay hidden (RISK-104) |
| Tip changed after web approval | — | Web approval treated as cleared at read time by comparing the stored `updated_at`; no write into the tips table |

## Observability
| Signal | Tied to | Owner | Alert |
| --- | --- | --- | --- |
| Daily counts per page and month totals in the content back office | FR-010, VER-011, OUTCOME target | komy (sponsor reads the target) | None; komy reads monthly |
| Application error log (no client address, ADR-005) | NFR-003 | Building team; komy as operator | Existing error handling |
| Existing heartbeat and uptime checks | Availability | komy | Existing alerts |
| Day-8 log inspection after scripted visits | CON-006, NFR-003, VER-002 | Tester | Fails the release |
| Build test: no log format we control includes the client address | CON-006, VER-104 | Building team | Fails the build |
| Approval-time page weight figure shown to komy | NFR-001, VER-102 | komy | Approval refused if over budget |

## Capacity
Target 100 page visits a month (OUTCOME-001). Design headroom: 10,000 reader
page views a day on the existing two gunicorn workers, each view a handful of
indexed reads plus one counter upsert. Content: up to 500 items and 1,000
pictures of at most 60 KB each, about 60 MB in the database, well within the
existing PostgreSQL. Counter table: one row per counted page per day, under
200,000 rows over five years. Scaling trigger: median reader page time over
500 ms on the host, or picture rows over 1 GB; then revisit DEC-007.

## Rollout
Slices are planned at Gate 5. Order proposed: (1) content module, written
items, approval with confirmations and supplier check, reader pages,
languages, privacy note, counting, launch-day setting, menu tab and "Learn"
link; (2) pictures (Pillow, ADR-006); (3) videos (after SPIKE-001); (4) tips
on the web. Test copies show made-up items only. On production, nothing is
public until komy sets launch day (Flow 8); komy then enters the real items
prepared on komy's own device (Q-055) and approves them. Before launch: the
sign-in recovery guide (FR-017) is delivered and practised once (VER-017);
VER-016 finds the host's log period for the privacy note.

## Rollback
Code: redeploy the previous image; the new tables stay and are unused.
Removing the "Learn" link and tab hides the feature without data loss.
Schema: migrations are additive; reversing them drops content, pictures and
counts, so take a database backup first; content is otherwise restorable
within the existing 1-hour recovery point (NFR-005). Time to roll back: under
1 hour for code, matching the existing update runbook. Log settings
(ADR-005) revert independently.

## Operational ownership
komy runs the pages as part of running the platform (Q-052): writing,
approval, withdrawal, launch-day setting on production, monthly count
reading, privacy note period (with VER-016). The building team owns code,
tests, deploy-file changes, the recovery guide (FR-017) and the day-8 log
inspection. Cost owner: sponsor; added running cost is negligible (no new
service; slightly larger database and backups). Support path: as today,
readers ask komy (Q-017).

## Stack selection
The platform's stack is fixed and reused: Django 5.2, PostgreSQL 16,
server-rendered pages with no script framework (SRC-005, SRC-045; governing
DEC-001, which rejected a CMS package alternative and Django's built-in admin
as alternatives). Only two stack choices are still open; both are compared
below against the drivers in `03-options.md`.

**Image library for re-encoding (governing DEC-006).**

| Criterion | Pillow (chosen) | pyvips (alternative) | ImageMagick via subprocess (alternative) |
| --- | --- | --- | --- |
| Requirements fit | Re-encode drops metadata; resize and quality control for NFR-001; orientation fix | Same, faster on large images | Same |
| Organizational capability | Most common Python image library; easy for the building team | Less familiar | Shell calls, harder to test |
| Operability | Ready-made wheels for the slim Python image, no system packages | Needs the libvips system library in the image | Needs ImageMagick system package and its policy file |
| Support horizon | Actively maintained, regular security releases | Maintained | Maintained, frequent security advisories |
| Lock-in | Low: one function wraps it | Low | Low |
| Cost | Free; one dependency | Free; image grows | Free; image grows most |
| Exit path | Replace the one wrapper function; stored pictures stay valid; exit cost under a day | same | same |

**Text renderer for the light marks (governing DEC-010).**

| Criterion | Own small renderer (chosen) | markdown-it-py with raw HTML off (alternative) |
| --- | --- | --- |
| Requirements fit | Exactly the agreed marks (paragraphs, headings, lists, links, picture references); every link gets `rel="noopener noreferrer"`; everything else escaped | Full Markdown; extra syntax komy does not need; link attributes via a plugin |
| Organizational capability | About 150 lines with tests | Library knowledge |
| Operability | No dependency to update | One dependency |
| Support horizon | Ours | Maintained |
| Lock-in | None: text stays plain | Low |
| Cost | Small build | Small integration |
| Exit path | Swap for the library later; the marks are a Markdown subset, so migration cost is near zero | same |

## Delegated to implementation
Delegated by the architect capacity (komy) through DEC-001 and DEC-010, to
the building team, within the ADRs:
- Model and field names, the app's name, migration layout, template names.
- Exact robot word list for user agents (ADR-003), kept in one place with a test.
- Exact maximum picture width, quality settings and per-picture budget, as
  long as VER-102 and VER-006 pass.
- The exact play-step marker in the address.
- Layout and styling of reader pages within NFR-001.
- Wording of back-office labels and error messages (reader-facing wordings
  are komy's at approval: FR-012, FR-014).
- Whether the supplier match is on whole words or substrings, as long as
  VER-012's examples are refused.

## Spikes carried
| Spike | Timebox | Governs |
| --- | --- | --- |
| SPIKE-001 YouTube embed with origin-only iframe referrer on Android Chrome; 0 YouTube requests before the tap; what the nocookie player stores after play (SRC-044 low) | 2 hours | ADR-004; if it fails, the fallback is DEC-004 Option C, which needs a superseding DEC decided by the data-owner |
| SPIKE-002 Pillow re-encode of a tablet photo: no metadata left, page under 100 KB, under 5 s | 3 hours | ADR-006 |
| SPIKE-003 Log inventory on the hosted test copy with made-up addresses, day 0 and day 7 | 4 hours over 8 days | ADR-005 |
| SPIKE-004 Zero `Set-Cookie` headers on reader responses through the existing middleware | 1 hour | ADR-001, ADR-008 |

## Notes
- F-055 (review requirements-011, low): VER-013 does not check the Swahili
  "coming soon" wording. VER-101 in `05-data-and-risk.md` adds that check;
  the approved requirements are not edited.
