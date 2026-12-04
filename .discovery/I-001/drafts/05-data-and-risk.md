# Data and risk

> Author: system designer. Design pass 007 (review design-006) adds RISK-111,
> the accepted overhang (Q-088, SRC-055), with figures updated for komy's
> Q-089 answer (labels on one line, SRC-056); pass 008 (review design-007)
> notes that the 51-pixel figure comes from an injected style and adds the
> build's real-overhang report. Design pass 006 (requirements v017) added
> RISK-110 for the shared signed-in bar and menu layout change (ADR-014);
> every other risk keeps its wording. Design pass 004 changed only VER-101's F-055
> wording for requirements v013 (tablet promise dropped; see "Applying
> requirements v013" in `04-system-design.md`); every risk, including
> RISK-104, keeps its v003 wording. Pass 003 reworked review design-002 and
> applied the decided DEC-011.
> Data is modelled before storage. Risks that remain after treatment are
> marked `Residual: yes` and must be accepted or refused by the named human
> capacity through `pex.sh risk accept` before design approval; agents never
> accept risk. Governing decisions: DEC-001 to DEC-013 (decided; DEC-012
> decided by komy as product-owner on 2026-12-04, Option A: DEC-001 to
> DEC-010 stand after the NFR-002 change; DEC-013 decided by komy as
> product-owner on 2026-12-04, Option A ("Keep all, Learn as built"):
> DEC-001 to DEC-012 stand, ADR-014 applies Q-085, the Learn tab stays as
> built). Gate 2
> risks RISK-001 to RISK-019 keep their treatments; the risks below are new
> at design time. komy's answers Q-070 to Q-073 are applied (SRC-046), except Q-070's production hiding, which DEC-011 decided against;
> repository facts behind the F-010 rules are SRC-047. Production hiding was
> proposed as DEC-011; komy decided Option B (no hiding, 2026-11-29), so this
> file follows Option B: nothing on production waits for launch day,
> and the residual part is RISK-109.

## Data concepts and ownership
| Concept | Identifier | Relationships and states | Source of truth | Owning capacity |
| --- | --- | --- | --- | --- |
| Item (article, lesson, video entry) | random id | kind; placement; English and Swahili titles and texts (DEC-010 marks), or video id, title, description, language; content fingerprint over everything readers see (pictures included, Q-071); withdrawn flag; published when an approval's fingerprint equals the current one and it is not withdrawn | Platform database | product-owner |
| Picture | random id | belongs to one item; re-encoded bytes, format, size, caption per language; no original kept | Platform database (DEC-007) | data-owner |
| Approval record | random id | one per approval of an item; four confirmations, fingerprint approved, time, komy's account id | Platform database | product-owner |
| Web-tip approval | random id | links one existing SMS tip; four confirmations; fingerprint of the tip's two texts at approval; withdrawn flag; shown only while the fingerprint still matches (DEC-002) | Platform database | product-owner |
| Daily count | page key + day | page key is a list, an item or the privacy note; Africa/Nairobi day; a number only | Platform database (DEC-003) | data-owner |
| Launch-day setting | one record per copy | unset or a date; komy only, audited (DEC-009); drives the link wording only, on every copy, production included; it hides and shows nothing (DEC-011 Option B) | Each copy's database | product-owner |
| Reader hold | one record per copy | off or on; switched on by the operator's restore command, released by komy in the back office, audited (ADR-012) | Each copy's database | product-owner |
| Recorded launch date for seeds | code constant | empty until launch; filled by a release after launch (ADR-009) | Code | product-owner |
| Fixed wordings catalogue | key + language | link wordings, video note, privacy note, labels (DEC-008); approved by komy as one list in chat before launch, recorded (Q-072) | Code | product-owner |
| Supplier names (read, not stored) | existing party id | current supplier parties' organisation and contact names; read at approval, shown to komy only | Existing parties records | data-owner |
| Audit events and notices | existing | content actions write events with record ids; item withdrawals, web-tip withdrawals, picture deletions and approval-clearing edits also send komy a notice through the existing alert function (email at once; SMS queued for the next send job, SRC-047), after commit, with action, item code, title and time | Existing event log; komy's mailbox and phone | data-owner |

## Classification, purpose and access
| Concept | Classification | Purpose | Access |
| --- | --- | --- | --- |
| Published items and their pictures | Public | Reading | Anyone; pictures only under the "Picture access" rule |
| Drafts, withdrawn or cleared items, their pictures, approval records | Internal | Writing and accountability | komy only |
| Pictures of recognisable people | Personal data (CON-004), public only after a consent confirmation that covered the picture (FR-015, fingerprint) | Illustration | As above |
| Supplier names | Possibly personal data (CON-004) | Approval check | komy at approval; never published or copied into content tables |
| Daily counts | Anonymous aggregate | Success target | komy |
| Reader addresses | Personal data | None stored by the platform | Only transiently in memory and in time-limited logs (ADR-005) |

## Retention, residency and deletion
- Items, pictures, approval records, web-tip approvals: kept while the
  pages run; komy can delete drafts and pictures; withdrawn items are kept
  for the record. A deleted picture remains in database backups for up to
  the existing 30-day window (RISK-105).
- Daily counts: kept for the life of the pages.
- Reader addresses: not written on purpose by anything we control; every
  log store we control is time-limited so that nothing in it is older than
  6 days (ADR-005: journald for container output, 5-day journal retention
  with daily files and a daily vacuum, firewall logging off, daily rotation
  of any text log files, snapshots 7 days or less). Proof: VER-104 (the
  limit is configured and the oldest-entry status is within 6 days) and
  VER-002's day-8 inspection. The hosting company's own logs follow its own
  period, disclosed in the privacy note (FR-014, VER-016).
- Residency: wherever the platform database runs; "Kenya for production"
  (SRC-031); the host is not chosen here (CON-006).
- Audit events: existing event-log retention.

## Lineage and quality
- Content comes only from komy's typing or upload in the back office; real
  content enters production only at launch (Q-055). Because production has
  no go-public step (DEC-011 Option B), Q-055 is the only control that keeps
  content off production's public pages before launch (RISK-109).
- Item approval rules: fingerprint unchanged since the approval page was
  opened; both languages for written items (FR-007); supplier check on the
  fields listed in "Approval and publication" (FR-016); four confirmations
  (FR-005); page weight within budget (VER-102).
- Web-tip approval rules (F-001): both web texts non-empty; supplier check
  on both web texts as shown; four confirmations; tip-text fingerprint
  unchanged since the page was opened.
- Pictures are derived by re-encoding; the original is never stored, so no
  metadata survives (FR-015).
- Web-tip texts are derived at display time by removing the exact stop line;
  a change of either tip text clears the web approval through the
  fingerprint (DEC-002).
- Counts come from served requests only; robots and komy excluded;
  reconciliation by VER-011's scripted visits.

## Backup, restore and recovery
All new data lives in the existing platform database (DEC-007), covered by
the existing backups (recovery point 1 hour, 30-day window, recovery time
12 hours; targets, production drill waiting for LP-11) and the quarterly
restore drill (SRC-032, SRC-045). The drill is extended to check items,
pictures, approvals, web-tip approvals, counts and the launch-day setting
after restore (VER-015). A restore loses everything after the restore
point, including withdrawals, approval clearings, web-tip withdrawals and
picture deletions, which could make a withdrawn item public again (F-008).
Treatment (ADR-012): each of those actions sends komy a notice by email and
SMS (Flow 7 in `04-system-design.md`). In the restore shell step the
operator switches on the reader hold before the web process starts. komy
then re-applies every withdrawal and deletion noticed after the restore
point. For a lost approval-clearing edit, komy withdraws the item or makes
the edit again. komy then releases the hold (VER-107). Residual part:
RISK-108. The database holds no reader address, so
no database backup keeps one (NFR-005); server disk snapshots that copy log
files are kept 7 days or less or not used (ADR-005).

## Migration and reconciliation
No existing data moves. New tables by additive migrations; the tips table
is not altered (CON-001). Real content is entered by hand at launch
(Q-055). Reconciliation: after launch-day entry komy reviews each item's
public page (VER-004). After a restore: the re-application step above.
Irreversible: none; reversing migrations deletes new data, so a backup is
taken first.

## Database selection
Access patterns: small reads of published items per page view; one upsert
per counted view; rare writes by komy; picture bytes per picture request;
strong consistency so edits and withdrawals take effect on the next
request. Chosen: the existing PostgreSQL database (governing DEC-007 for
pictures, DEC-003 for counts, DEC-001 for content). Alternatives compared:
a file or object store for pictures (DEC-007 Option B; rejected: separate
backup and restore step, can disagree with the database after a restore,
needs a storage provider on a host not yet chosen); a separate database for
counts (rejected: second backup, no benefit at this volume). Migration and
exit cost: pictures export to files or object storage with a one-off script
(about a day); content tables export to any later tool with similar effort.

## Threat analysis
| Asset | Threat | Entry point | Control |
| --- | --- | --- | --- |
| Publishing power | Account takeover (RISK-015) | TB-B | Existing phone code plus authenticator; komy-only checks; refusals logged |
| Publishing integrity | An unseen change approved (second tab, race) | TB-B | Approval bound to the fingerprint shown (F-011) |
| Readers' browsers | Script injected through content | Item text, link addresses | Renderer escapes everything except the agreed marks; links limited to http and https; no script in the reader layout (ADR-010) |
| Web process | Crafted image or memory exhaustion | TB-C | 15 MB cap in the upload handler, pixel caps, reduced-size decoding, format allow-list, komy-only uploads, Pillow kept current (RISK-103) |
| Unpublished content and pictures | Enumeration or direct picture addresses | TB-A | Random ids; "Picture access" rule; everything not published answers like a missing address (VER-106) |
| Readers' privacy | Cookies or records naming a signed-in reader | TB-A | Reader layout without forms or CSRF token; reader views write no session, event or access entry (F-010); tests (SPIKE-004, VER-002) |
| Readers' privacy | Player loads before tap | TB-D | Nothing from YouTube in the first page (ADR-004, VER-014) |
| Readers' privacy | Logs keep addresses beyond 7 days | Logs | Time-limited retention (ADR-005), VER-104, day-8 inspection (VER-002) |
| Withdrawal | Restore republishes withdrawn items | Restore | Reader hold, notices by email and SMS, re-application step (ADR-012, VER-107, RISK-108) |
| Availability | Flood of requests | TB-A | Existing front door; headroom; one upsert per view |

## Abuse cases
| Abuse | Control |
| --- | --- |
| Inflating the visit count with scripted browser-like requests | Accepted in RISK-005 (Gate 2); robot list removes honest robots |
| Learning which article a reader read through an outside link | No referrer (FR-013) |
| Naming a supplier in a web tip, a caption or a link address | Supplier check on those fields (F-001) |
| Naming a supplier with a spelling variant | komy's confirmation (FR-005); RISK-008 stays |
| Adding a person's picture to an already approved item | Picture changes alter the fingerprint and clear approval (Q-071); never public without a covering confirmation |
| Reaching a withdrawn person's picture by its address | "Picture access" rule (VER-106) |
| Sending "TIPS OFF" from the web | The stop line is not shown (ADR-002) |

## Privacy
Personal data stays within CON-004's list: pictures of people who agreed;
reader addresses only transiently and in time-limited logs, and in the
host's own logs; komy's existing account; supplier names read at approval.
The pages store no reader address and no record of who read what (BR-002;
F-010 rules). Agreement is recorded only as komy's confirmation on the
approval record, covering the pictures in the approved fingerprint; no name
of the person pictured is stored (Q-050 remains open with the data-owner).
A person who withdraws agreement asks komy by the existing route; komy
deletes the picture at once (backups keep it up to 30 days, RISK-105).
Whether the platform's rights-request and breach procedures formally cover
these pages stays open as Q-051 (non-blocking, data-owner).

## Compliance
Not applicable: the initiative's data handling policy lists no compliance
frameworks (MANIFEST "Compliance-frameworks: none"). The privacy promises
come from the approved requirements; a legal check of the privacy note
would be a specialist consultation the lead can request.

## Failure modes
| Failure | Detection | Impact | Recovery |
| --- | --- | --- | --- |
| Counter writes fail | Warning log line; zero-count day marked on the counts page (F-012) | Days missing for the target | Fix and redeploy; komy judges on counted days |
| YouTube refuses embeds | VER-014, komy's check | Videos do not play | Superseding DEC for link-out |
| Journal retention stops working | Daily job alerts komy (email and SMS) when the oldest entry is over 6 days or the status file is missing or stale; heartbeat alert if the job stops; day-8 inspection | 7-day promise broken (RISK-013) | Building team fixes the timer or settings and vacuums; record under the breach runbook if needed |
| Pillow flaw announced | Dependency advisories | Upload path, komy-only | Update the dependency |
| Launch-day setting missing or wrong | VER-103 wording check per copy | Wrong link wording only | komy or the copy's operator sets it |
| Item approved or tip web-approved on production before launch | VER-110 recorded check before and on launch day; any visit to the production reader pages | Content public before launch; BR-001's "before launch, no real article is visible anywhere" broken (RISK-109) | komy withdraws it at once; the next request no longer shows it (FR-006) |
| Restore republishes withdrawn items | Restore runbook: reader hold on before the web process starts | Without the hold, a harmful item would be public again | Re-application from notices, then release (VER-107) |
| Sign-in codes stop (RISK-019) | komy cannot sign in | Publishing and withdrawal wait | FR-017 guide |

## Play step and VER-011 (F-015)
Every page opening counts once, reloads included (FR-010); nothing
recognises a returning reader. The play step is a second request for a page
already counted, so it adds nothing (Q-070). RISK-005 is therefore unchanged by videos. VER-011's
scripted expectation: one count per page opening; play steps add nothing.

## RISK-101 - YouTube changes or refuses the privacy-enhanced embed
Owning-gate: 4
Links: FR-011, FR-012
Verification: VER-014
Statement: YouTube reportedly refuses embeds that send no referrer (SRC-044, low); the iframe therefore sends the site origin after the tap; storage by the nocookie player after play is unverified; YouTube may change embed rules again and stop videos playing.
Likelihood: medium
Impact: medium
Treatment: reduce: origin-only referrer on the iframe only, tested in SPIKE-001; fallback is DEC-004 Option C through a superseding DEC
Acceptance-owner: risk-owner
Residual: yes

## RISK-102 - A log store we control keeps reader addresses beyond 7 days
Owning-gate: 4
Links: BR-002, CON-006
Verification: VER-002, VER-104
Statement: Caddy and gunicorn runtime and error output can carry client addresses even without access logs (SRC-025), so the 7-day promise rests on time-limited retention; the journal settings or the daily vacuum could stop working, or the unknown production host may not offer time-limited retention of application output.
Likelihood: medium
Impact: medium
Treatment: reduce: journald log driver; journal kept 5 days; a daily timer rotates the active files and then vacuums, so quiet copies are covered; firewall logging off; a daily worker job reads the oldest-entry status and alerts komy through the existing alert channel, and the heartbeat alerts if that job stops (VER-104); day-8 inspection; a host without time-limited deletion of our own application logs and an age signal cannot be chosen (Q-073). Note for the data-owner: DEC-005 Option A was chosen on the premise that the promise holds even if deletion fails. Error output can carry addresses, so that premise no longer holds. The promise now depends on the deletion timer, as DEC-005 Option B would have, and this residual risk is accepted knowing that (ADR-005)
Acceptance-owner: risk-owner
Residual: yes

## RISK-103 - A crafted image exploits the image library or exhausts memory
Owning-gate: 4
Links: FR-015
Verification: VER-002
Statement: Image libraries have had flaws triggered by crafted files, and large images can exhaust a worker's memory; the upload path is the platform's first parser of binary files.
Likelihood: low
Impact: medium
Treatment: reduce: komy-only uploads, 15 MB cap in the upload handler, pixel caps, reduced-size decoding, format allow-list, dependency kept current; SPIKE-002 measures peak memory
Acceptance-owner: risk-owner
Residual: yes

## RISK-104 - The launch-day setting is wrong or missing on a copy
Owning-gate: 4
Links: FR-009
Verification: VER-103
Statement: Each running copy needs the setting; after launch, a running test copy that nobody updates keeps showing "Group buying coming soon" until its operator sets the date, breaking FR-009's "every copy"; rebuilt copies are covered once the recorded launch date is released.
Likelihood: medium
Impact: low
Treatment: reduce: seeds leave it unset before launch; on launch day komy sets production, which changes only the link wording there (DEC-011 Option B: it hides and shows nothing); within a day the building team releases the recorded launch date for seeds, and the operator of each running test copy sets it (komy from the tablet where komy can sign in); VER-103 checks each copy after launch
Acceptance-owner: risk-owner
Residual: yes

## RISK-105 - A deleted picture of a person stays in backups for up to 30 days
Owning-gate: 4
Links: FR-015, BR-002
Verification: VER-015
Statement: If a pictured person withdraws agreement, komy deletes the picture at once, but point-in-time backups keep it for up to the 30-day window and a restore could bring it back.
Likelihood: low
Impact: low
Treatment: reduce: the deletion sends komy a notice by email and SMS, and the post-restore step re-applies it under the reader hold (ADR-012, VER-107); otherwise accept
Acceptance-owner: risk-owner
Residual: yes

## RISK-106 - The SMS stop line still shows on a web tip
Owning-gate: 4
Links: FR-008
Verification: VER-008
Statement: The stop line is removed only on an exact match; a variant ending would show on the web.
Likelihood: low
Impact: low
Treatment: reduce: the existing tip rule refuses SMS approval unless the text ends with the exact line (SRC-020); komy sees the web text before web approval
Acceptance-owner: risk-owner
Residual: no

## RISK-107 - A cookie or a record naming a reader leaks through shared code
Owning-gate: 4
Links: FR-003, BR-002
Verification: VER-002
Statement: Shared middleware, the signed-in layout's forms, a message, a role check that logs a refusal, or an event call could set a cookie on a reader response or store a record linking a party to a page read.
Likelihood: medium
Impact: medium
Treatment: reduce: reader layout without forms or CSRF token; reader views make no session writes, no policy role checks and no event calls (F-010); automated tests on every reader address, signed out and signed in (SPIKE-004, VER-002)
Acceptance-owner: risk-owner
Residual: no

## RISK-108 - A restore makes a withdrawn item public again
Owning-gate: 4
Links: FR-006, BR-003
Verification: VER-107
Statement: A restore to up to 1 hour earlier undoes item withdrawals, web-tip withdrawals, picture deletions and approval-clearing edits made after the restore point. Under the reader hold nothing is public until komy releases it, but if a notice is missed (email failed and SMS lost) or komy releases the hold too early, a wrong or harmful item is public again.
Likelihood: low
Impact: medium
Treatment: reduce: a notice for each of the four actions, sent by email at once and as a queued SMS that the next send job delivers (SRC-047), after commit; the reader hold is switched on in the restore shell step before the web process starts; komy re-applies the actions, reviews the list of approvals made after the restore point, then releases the hold; drill check (VER-107)
Acceptance-owner: risk-owner
Residual: yes

## RISK-109 - An early approval on production publishes content before launch
Owning-gate: 4
Links: BR-001, FR-004, FR-001, FR-002, FR-008
Verification: VER-110
Statement: Under DEC-011 Option B production has no go-public step: the reader pages, pictures, "Learn" link and menu tab are public as soon as production runs, and an approval publishes at once. If komy enters and approves an item on production before launch, for example while practising, or web-approves one of production's real SMS tips, it is public on production before launch day, breaking BR-001's "before launch, no real article is visible anywhere" and FR-004's "before launch no real item exists or appears". Practice content may also be unfinished. Only Q-055 (real content is written on komy's own device and entered only at launch) prevents it; no technical control does.
Likelihood: low
Impact: medium
Treatment: reduce (proposal for the risk-owner): (1) Q-055 stays the rule: nothing is entered, approved or web-approved on production before launch day; (2) all practice happens on a test copy, which shows made-up items only (FR-004, CON-004); (3) the before-launch steps (Rollout in `04-system-design.md`) say this in plain words; (4) VER-110: before launch and again on launch day, before komy enters the real items, a recorded check that production has no published item and no web-approved tip; (5) if anything is found, komy withdraws it at once and the next request no longer shows it (FR-006, every page sent with no-store). Not adopted: any production hiding or go-public control, because DEC-011 decided against it; reintroducing one would need a superseding DEC from the product-owner. A content back-office reminder on production before launch day ("anything you approve here is public at once") would reduce likelihood further, but it is a product behaviour not in the requirements, so it is offered as a question to the product-owner, not designed in. The remaining part, an early approval between checks, is residual
Acceptance-owner: risk-owner
Residual: yes

## RISK-110 - A page outside VER-005's sample has a control under the bottom menu or a wider bar
Owning-gate: 4
Links: BR-001, CON-001, NFR-002
Verification: VER-005
Statement: The bottom menu now also shows at tablet widths for every role (ADR-014, Q-085), on pages that until now showed top tabs there. The shared room-below rule keeps the last control clear on ordinary pages, but a signed-in page with its own fixed, sticky or floating element, or an unusually tall bar at some width between the three checked widths, could leave a control under the menu or the bar wider than the screen. VER-005 checks only a named sample of pages at 320, 768 and 1280 pixels (CON-001 (f) states this limit), so such a page for helper, supplier or pickup agrovet could go unnoticed.
Likelihood: low
Impact: low
Treatment: reduce: one shared-layout room-below rule, sized to the menu's full height including the safe-area inset, so every page gets it; switch-over width chosen so the top tabs show only where every role's bar fits; VER-005's sample includes one form-ending page per role scrolled to the bottom, compared with caa931d8; the residual part, an unsampled page with its own fixed element, remains
Acceptance-owner: risk-owner
Residual: yes

## RISK-111 - komy's and helper's top bar runs past its row on wide screens
Owning-gate: 4
Links: BR-001, CON-001
Verification: VER-005
Statement: With the Learn tab added and every top-bar label kept on one line as at caa931d8 (Q-089), komy's top bar content ends about 51 pixels past the bar's 64rem inner row at 1280 pixels (at about 1203 pixels, against the row's 1152 edge) and helper's 30 pixels (SRC-056, SRC-055). At caa931d8, before the tab, every role's content fitted inside that row from 1024 pixels (SRC-055). At 0fcc222 as built, komy's overhang was 13 pixels only because its "Back office" label wrapped onto two lines (SRC-056). The bar is still within the screen at 1280 pixels and wider: no sideways scroll, no label on two lines, nothing hidden. It is a visible change on computers from the pre-initiative layout, beyond the added tab itself.
Likelihood: high
Impact: low
Treatment: accept (komy's Q-088 answer, "Accept the small overhang", and Q-089 answer, "Keep it on one line", which accepts komy's overhang growing to about 51 pixels at 1280): counted as part of adding the Learn tab and recorded as a known cosmetic issue, with no other change on computers beyond keeping labels on one line. Screens narrower than the switch-over width (at least about 1126 pixels) get the bottom menu (ADR-014). VER-005 counts the overhang as part of the allowed new-tab difference at 1280 pixels and expects every label on one line, as at caa931d8. The 51-pixel figure came from a style injected in the browser on a demo copy, not a code change (SRC-056), so the build measures and reports every role's real overhang at 1280 pixels; if it is larger than what komy accepted (about 51 pixels for komy, 30 for helper), the build stops and the question returns through the lead to the product-owner (ADR-014). The acceptance itself is still to be recorded by the risk-owner at design approval with pex.sh risk accept
Acceptance-owner: risk-owner
Residual: yes

## VER-101 - Swahili "coming soon" wording on every copy (F-055)
Owning-gate: 4
Links: FR-009
Method: automated test that, before the launch-day setting's date, every reader page in Swahili shows the group-buying link as "Ununuzi wa pamoja unakuja hivi karibuni", and from that date "Jiunge na ununuzi wa pamoja"; English "Group buying coming soon" and "Join group buying" likewise; carries review finding F-055; requirements v013 now names both Swahili wordings in VER-013 (F-055, F-056), and VER-101 stays as the design's check that each copy follows the launch-day setting in both languages
Environment: test environment
Evidence-owner: tester (building team); product-owner for the wording

## VER-102 - Approval refuses an item page over the weight budget
Owning-gate: 4
Links: NFR-001
Method: automated test that approval of an item whose page (HTML plus pictures, per language) would exceed 100 KB is refused with the figure shown, and that an item within budget can be approved
Environment: test environment
Evidence-owner: tester (building team)

## VER-103 - Launch-day setting drives the wording on every copy
Owning-gate: 4
Links: FR-009, BR-001
Method: automated test with a controlled clock: unset or a future date shows the coming-soon wordings; from the date, the Join wordings; only komy can change the setting and each change writes an event; the seed leaves it unset while the recorded launch date is empty and sets it from that date once released; after launch, a recorded check on each running copy that it shows the Join wordings; and, run with production settings in the test environment, that the setting changes only the wording: published reader pages and pictures, the "Learn" link and every signed-in role's menu tab are served the same whether the setting is unset, in the future or reached (DEC-011 Option B, ADR-013, F-021). It no longer checks any production hiding
Environment: test environment; each running copy after launch
Evidence-owner: tester (building team); product-owner for the after-launch check on production

## VER-104 - Log retention we control is time-limited and configured
Owning-gate: 4
Links: CON-006
Method: build test that the deploy files set the journald log driver for every service, that the host setup installs the journal drop-in (5-day retention, daily files) and the daily timer that rotates the active journal files and then vacuums, and that the status file is mounted read-only into the worker, that firewall logging is switched off, and that no access log or client-address field is configured in Caddy, gunicorn or Django logging; setup check on each copy we run that the oldest-entry status is within 6 days; SPIKE-003's inventory, including Caddy and gunicorn error output, recorded as evidence; automated test that the daily job raises the existing alert when the oldest entry is over 6 days and when the status file is missing or more than 2 days old
Environment: continuous test run on the execution repository; each copy's setup
Evidence-owner: tester (building team); data-owner for production

## VER-105 - List pages stay within the page budget
Owning-gate: 4
Links: NFR-001
Method: automated measurement of the blog list and academy list pages with more than 10 published items whose titles and summaries are at their maximum lengths, in both languages: 10 entries per page, no pictures, each page under 100 KB
Environment: test copy with made-up items
Evidence-owner: tester (building team)

## VER-106 - Pictures are reachable only while their item is published
Owning-gate: 4
Links: FR-004, FR-015
Method: automated test that a picture address answers like a missing address for a draft item, a withdrawn item, an item whose approval was cleared, a deleted picture, a picture not in the item's approved fingerprint and an unknown id, and returns the picture for a published item; with no cookie set
Environment: test environment
Evidence-owner: tester (building team)

## VER-107 - Restore re-applies withdrawals and deletions
Owning-gate: 4
Links: FR-006
Method: restore drill extension: after the restore point, withdraw an item, make an approval-clearing edit, withdraw a web tip and delete a picture; check that each produced a notice by email and a queued SMS; withdraw two items within the same minute and check that two notices (two emails, two queued SMS) were produced, none skipped; make the email fail and check that the change stays in place, "notice email not sent" is shown, and the SMS is still queued (F-027); restore and switch on the reader hold before starting the web process; check that reader pages and pictures answer "temporarily unavailable" and nothing is counted while the hold is on; re-apply the four actions as the runbook says, release the hold, and check that none of them is public
Environment: restore drill throwaway databases with made-up data
Evidence-owner: tester (building team)

## VER-108 - Approval binds to what komy saw
Owning-gate: 4
Links: FR-004, FR-005
Method: automated test that approval is refused when the item's fingerprint changed after the approval page was opened; that any text, video field or placement change takes an approved item off the public pages; that adding, replacing or removing a picture does too (Q-071); and that changing a tip's text clears its web approval while an SMS approval action does not
Environment: test environment
Evidence-owner: tester (building team)

## VER-109 - Fixed reader wordings match the list komy approved
Owning-gate: 4
Links: FR-009, FR-012, FR-014
Method: before launch the developer sends komy every catalogue wording in English and Swahili as one versioned list; komy's approval in chat is recorded with the list's version (Q-072); an automated test compares the catalogue with the approved list and fails on any difference
Environment: test environment; the approval record
Evidence-owner: product-owner for the approval; tester (building team) for the comparison

## VER-110 - Production publishes nothing before launch
Owning-gate: 4
Links: BR-001, FR-004
Method: recorded check, before launch (once production runs, and at each release to production before launch) and again on launch day before komy enters the real items: the content back office on production lists no approved item and no web-approved tip, and the production blog and academy lists are empty; the result, with the date, is recorded as evidence; anything found is withdrawn at once (RISK-109)
Environment: production, before launch and on launch day
Evidence-owner: product-owner
