# Data and risk

> Author: system designer. Data is modelled before storage. Risks that remain
> after treatment are marked `Residual: yes` and must be accepted or refused
> by the named human capacity through `pex.sh risk accept` before design
> approval; agents never accept risk. Governing decisions: DEC-001 to
> DEC-010 (decided). Requirement risks RISK-001 to RISK-019 keep their Gate 2
> treatments; the risks below are new at design time.

## Data concepts and ownership
| Concept | Identifier | Relationships and states | Source of truth | Owning capacity |
| --- | --- | --- | --- | --- |
| Item (article, lesson, video entry) | random id | kind; English and Swahili title and text (light marks, DEC-010), or for a video: YouTube video id, title, description, language; placement (blog, academy, both); states: draft, approved, withdrawn; approval cleared by any edit | Platform database | product-owner |
| Picture | random id | belongs to one item; re-encoded bytes, format, width, height, byte size; no original kept | Platform database (DEC-007) | data-owner |
| Approval record | random id | one per approval of an item or a tip's web approval; four confirmations, time, komy's account id; superseded by the next approval; cleared by edit | Platform database | product-owner |
| Tip web approval | random id | links one existing SMS tip; stores the tip's change time at approval; states: web-approved, cleared (tip changed), withdrawn; the tip's SMS approval is never touched (DEC-002) | Platform database | product-owner |
| Daily count | page key + day | page key is a list page, an item, or the privacy note; day in Africa/Nairobi; a number only | Platform database (DEC-003) | data-owner |
| Launch-day setting | single record per copy | unset or a date; changed only by komy, audited (DEC-009) | Platform database of each copy | product-owner |
| Fixed wordings catalogue | key + language | link wordings, video note, privacy note, labels, in English and Swahili (DEC-008) | Code | product-owner |
| Supplier names (read, not stored) | existing party id | current supplier parties' organisation and contact names; read at approval, shown to komy only | Existing parties records | data-owner |
| Audit events | existing | content actions write existing event-log entries with record ids only | Existing event log | data-owner |

## Classification, purpose and access
| Concept | Classification | Purpose | Access |
| --- | --- | --- | --- |
| Published items and their pictures | Public | Reading | Anyone, after approval and, on production, from launch day |
| Drafts, withdrawn items, approval records | Internal | Writing and accountability | komy only, through the back office |
| Pictures of recognisable people | Personal data (CON-004), published only with agreement confirmed (FR-015) | Illustration | Public once approved; komy otherwise |
| Supplier names | Possibly personal data (CON-004) | Approval check | Shown to komy at approval; never published or copied into content tables |
| Daily counts | Anonymous aggregate, not personal data | Success target | komy in the back office |
| Reader addresses | Personal data | None stored by the platform; only transient in memory to serve the request | Not written to any log we control (DEC-005) |

## Retention, residency and deletion
- Items, pictures, approval records, tip web approvals: kept while the
  pages run; komy can delete a picture or draft; withdrawn items are kept
  for the record. Deleting a picture removes its row at once; it then
  remains only in database backups for up to the existing 30-day backup
  window (RISK-105).
- Daily counts: kept for the life of the pages (anonymous).
- Reader addresses: written nowhere we control (DEC-005, ADR-005); every log
  store we control keeps at most 6 days as a backstop; proof is VER-002's
  day-8 inspection and VER-104's build test. The hosting company's own logs
  follow its period, disclosed in the privacy note (FR-014, VER-016).
- Residency: wherever the platform database runs; "Kenya for production"
  (SRC-031); the host itself is not chosen here (CON-006).
- Audit events: existing retention rules of the event log.

## Lineage and quality
- Content comes only from komy's typing or upload in the back office; real
  content enters production only from launch day (Q-055).
- Quality rules enforced at approval: both languages present (FR-007), no
  current supplier name in title, texts or link text (FR-016), four
  confirmations (FR-005), page weight within budget (VER-102); edits clear
  approval (FR-004).
- Pictures are derived from the upload by re-encoding; the original is never
  kept, so no metadata lineage survives (FR-015).
- Tip texts are read from the existing tips table; the web copy is derived at
  display time by removing the exact stop line; a tip change clears the web
  approval (DEC-002).
- Counts are derived from served requests only; robot and komy requests are
  excluded; reconciliation: VER-011's scripted visits.

## Backup, restore and recovery
All new data lives in the existing platform database (DEC-007), so the
existing backups (recovery point 1 hour, 30-day window, recovery time 12
hours; targets, production drill waiting for LP-11) and the quarterly
restore drill cover it (SRC-032, SRC-045). The drill is extended to check
items, pictures, approval records, tip web approvals, counts and the
launch-day setting after restore (VER-015). Counts and approvals made after
the restore point are lost with the rest of the platform's data (komy
re-approves; missing count hours are a known gap). The database holds no
reader address, so no backup can keep one beyond 7 days (NFR-005); server
disk snapshots that copy log files must also be kept 7 days or less or
exclude logs (ADR-005).

## Migration and reconciliation
No existing data moves. New tables are added by additive migrations; the
existing tips table is not altered (CON-001). Real content is entered by
hand at launch from komy's own device (Q-055); nothing is imported.
Reconciliation: after launch-day entry komy reviews each item's public page
(VER-004 manual review). Irreversible: none; reversing the migrations deletes
new data, so a backup is taken first.

## Database selection
Access patterns: small reads of published items per page view; one upsert
per counted view; rare writes by komy; picture bytes read per picture
request; strong consistency needed so edits and withdrawals take effect on
the next request. Chosen: the existing PostgreSQL database (governing
DEC-007 for pictures, DEC-003 for counts, DEC-001 for content).
Alternatives compared: a file or object store for pictures (DEC-007 Option
B; rejected: needs a separate backup and restore step, can disagree with the
database after a restore, and needs a storage provider on a host not yet
chosen); a separate database for counts (rejected: second backup, no
benefit at this volume). Migration and exit cost: pictures can be exported
from the database to files or object storage with a one-off script (about a
day of work); content tables export to any later tool with the same effort.

## Threat analysis
| Asset | Threat | Entry point | Control |
| --- | --- | --- | --- |
| Publishing power | Account takeover (RISK-015) | TB-B | Existing phone code plus authenticator; komy-only policy checks; refusals logged |
| Readers' browsers | Script injected through content | Item text, link addresses | Renderer escapes everything except the agreed marks; links limited to http and https; the reader layout carries no script (ADR-010) |
| Web process | Crafted image (decompression bomb, parser flaw) | TB-C | Upload size cap, pixel cap, format allow-list, only komy can upload, Pillow kept current (RISK-103) |
| Unpublished content | Enumeration of item ids | TB-A | Random ids; unpublished and missing ids give the same "not found" |
| Readers' privacy | Cookies or identifiers set on reader responses | TB-A | Reader layout has no form and no CSRF token; no session writes; tests on every reader response (SPIKE-004, VER-002) |
| Readers' privacy | Player loads before tap | TB-D | No YouTube address in the first page at all (ADR-004, VER-014) |
| Readers' privacy | Logs keep addresses | Logs | ADR-005; VER-104; day-8 inspection (VER-002) |
| Availability | Flood of requests | TB-A | Existing front door; capacity headroom; counting is one statement |

## Abuse cases
| Abuse | Control |
| --- | --- |
| Inflating the visit count with scripted requests that look like browsers | Accepted in RISK-005 (Gate 2); robot list removes honest robots |
| Using an outside link to learn which article a reader read | No referrer sent (FR-013) |
| Getting a supplier promoted by writing its name slightly differently | komy's confirmation and watching (FR-005); RISK-008 stays |
| Using a picture to publish a person without agreement | Confirmation at approval (FR-005); RISK-017 stays |
| Reporting a fake "TIPS OFF" from the web | The stop line is not shown on the web (ADR-002) |
| Leaving a copy on old wording to mislead testers | Launch-day setting check in each copy's setup (VER-103) |

## Privacy
Personal data involved stays within CON-004's list: pictures of people who
agreed; reader addresses only transiently and in the host's own logs;
komy's existing account; supplier names read at approval. The pages store
no reader address and no record of who read what (BR-002). Agreement is
recorded only as komy's confirmation on the approval record; no name of the
person pictured is stored (within CON-004; Q-050 remains open with the
data-owner). Subject requests: a person who withdraws agreement asks komy by
the existing route; komy deletes the picture at once (backups keep it up to
30 days, RISK-105); whether the platform's rights-request and breach
procedures formally cover these pages stays open as Q-051 (non-blocking,
data-owner). The privacy note (FR-014) states the 7-day limit, no cookies
for readers not signed in, YouTube's own cookies after a tap, and the
host's period or Q-061's sentence.

## Compliance
Not applicable: the initiative's data handling policy lists no compliance
frameworks (MANIFEST "Compliance-frameworks: none"). The privacy promises
above come from the approved requirements, not from a named framework; if the
data-owner wants a legal check of the privacy note, that is a specialist
consultation the lead can request.

## Failure modes
| Failure | Detection | Impact | Recovery |
| --- | --- | --- | --- |
| Counting stops | Counts flat in the back office | Days missing for the target | Fix and redeploy; komy judges on counted days |
| YouTube refuses embeds | VER-014, komy's check, reader reports | Videos do not play | Superseding DEC for link-out (DEC-004 Option C) |
| A log store starts keeping addresses | Day-8 inspection, VER-104 | Promise broken (RISK-013) | Fix setting; delete the files; record under the breach runbook if needed |
| Pillow flaw announced | Dependency advisories | Upload path exposed to komy's files only | Update the dependency |
| Launch-day setting not set | Wording check per copy (VER-103) | Wrong wording; production pages hidden | komy sets it from the tablet |
| Sign-in codes stop (RISK-019) | komy cannot sign in | Publishing and withdrawal wait | FR-017 guide |

## RISK-101 - YouTube changes or refuses the privacy-enhanced embed
Owning-gate: 4
Links: FR-011, FR-012
Verification: VER-014
Statement: YouTube reportedly refuses embeds that send no referrer (SRC-044, low); the iframe therefore sends the site origin, which tells YouTube the site before play even starts once the reader taps; youtube-nocookie storage after play is unverified; YouTube may change embed rules again and stop videos playing.
Likelihood: medium
Impact: medium
Treatment: reduce: origin-only referrer on the iframe only, tested in SPIKE-001; fallback is DEC-004 Option C through a superseding DEC
Acceptance-owner: risk-owner
Residual: yes

## RISK-102 - A log store on the unknown production host keeps reader addresses
Owning-gate: 4
Links: BR-002, CON-006
Verification: VER-002, VER-104
Statement: ADR-005 relies on no component we control writing client addresses; the production host is unknown, and its default agents, firewall or snapshot settings may write or copy addresses beyond 7 days.
Likelihood: medium
Impact: medium
Treatment: reduce: host requirements listed in Deployment, build test VER-104, day-8 inspection on the production host before launch (VER-002)
Acceptance-owner: risk-owner
Residual: yes

## RISK-103 - A crafted image exploits the image library
Owning-gate: 4
Links: FR-015
Verification: VER-002
Statement: Image libraries have had security flaws triggered by crafted files; the upload path is the first place the platform parses binary files.
Likelihood: low
Impact: medium
Treatment: reduce: only komy can upload, size and pixel caps, format allow-list, dependency kept current
Acceptance-owner: risk-owner
Residual: yes

## RISK-104 - The launch-day setting is wrong or missing on a copy
Owning-gate: 4
Links: FR-009, BR-001
Verification: VER-103
Statement: With DEC-009 Option B each copy needs the setting; a copy rebuilt or forgotten after launch shows "Group buying coming soon", breaking FR-009's "every copy"; on production, a missing setting keeps the pages hidden.
Likelihood: medium
Impact: low
Treatment: reduce: launch checklist step for production, setup step in every test-copy runbook and seed command, VER-103 check per copy
Acceptance-owner: risk-owner
Residual: yes

## RISK-105 - A deleted picture of a person stays in backups for up to 30 days
Owning-gate: 4
Links: FR-015, BR-002
Verification: VER-015
Statement: If a pictured person withdraws agreement, komy deletes the picture at once, but the existing point-in-time backups keep it for up to the 30-day window and a restore could bring it back.
Likelihood: low
Impact: low
Treatment: reduce: after any restore, komy re-checks pictures deleted after the restore point (restore runbook step); otherwise accept
Acceptance-owner: risk-owner
Residual: yes

## RISK-106 - The SMS stop line still shows on a web tip
Owning-gate: 4
Links: FR-008
Verification: VER-008
Statement: The stop line is removed only when it matches exactly; a tip with a variant ending would show it on the web.
Likelihood: low
Impact: low
Treatment: reduce: the existing tip rule already refuses SMS approval unless the text ends with the exact line (SRC-020); komy sees the web rendering before web approval
Acceptance-owner: risk-owner
Residual: no

## RISK-107 - A cookie leaks onto reader responses through shared code
Owning-gate: 4
Links: FR-003, BR-002
Verification: VER-002
Statement: Shared middleware, the signed-in layout's forms or a message added by shared code could set a session, form-protection or messages cookie on a reader response.
Likelihood: medium
Impact: medium
Treatment: reduce: reader layout without forms or CSRF token, no session writes in reader views, automated test on every reader address (SPIKE-004, VER-002)
Acceptance-owner: risk-owner
Residual: no

## VER-101 - Swahili "coming soon" wording on every copy (F-055)
Owning-gate: 4
Links: FR-009
Method: automated test that, before the launch-day setting's date, every reader page in Swahili shows the group-buying link as "Ununuzi wa pamoja unakuja hivi karibuni", and from that date as "Jiunge na ununuzi wa pamoja"; English "Group buying coming soon" and "Join group buying" likewise; carries review finding F-055, which VER-013 omits
Environment: test environment
Evidence-owner: tester (building team); product-owner for the wording

## VER-102 - Approval refuses an item page over the weight budget
Owning-gate: 4
Links: NFR-001
Method: automated test that approval of an item whose page (HTML plus pictures, per language) would exceed 100 KB is refused with the figure shown, and that an item within budget can be approved
Environment: test environment
Evidence-owner: tester (building team)

## VER-103 - Launch-day setting drives wording and production visibility
Owning-gate: 4
Links: FR-009, BR-001
Method: automated test with a controlled clock: unset or future date shows "coming soon" wordings; from the date shows "Join" wordings; with production settings, reader pages answer not found until the date; only komy can change the setting and each change writes an audit event; checklist item in every copy's setup runbook
Environment: test environment; each copy's setup
Evidence-owner: tester (building team); product-owner for production

## VER-104 - No log format we control includes the client address
Owning-gate: 4
Links: CON-006
Method: build test that the Django logging settings, the Caddyfile, the gunicorn command and the deploy files contain no access log or format field for the client address, and that container log retention and firewall logging settings in the deploy files meet ADR-005
Environment: continuous test run on the execution repository
Evidence-owner: tester (building team)
