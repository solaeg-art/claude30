# Data and risk

> Author: system designer. Gate 4 for I-003 (profile: sensitive). Data is
> modelled before storage is chosen. Risks that remain after treatment are
> marked `Residual: yes` with their acceptance owner; only that human
> accepts them, through `pex.sh risk accept`. None is accepted here. The
> requirements' RISK-001 to RISK-020 stay as written (RISK-017 in its v017
> wording, referenced by id only). The design-time risks
> below are new (RISK-101 onwards) and each names the requirement risks it
> adds to. The baseline is requirements v017
> (sha256:cf8935b3bf6b96300a27f0318e071dcc9250df93bef36fcac5de1ed8d30164c1),
> which changes only the measuring nodes of v015; every requirement id cited
> is a v017 node. DEC-008 is decided Option A, DEC-009 Option A (direction
> kept, RQ-006 widened, lone offline renter case named as RISK-119), DEC-014
> Option A (Android-first app plus web pages, no measuring code), DEC-015
> Option A (camera measuring dropped, Q-146, nothing in place of the
> measuring trial) and DEC-016 Option A (no real person, home or fee until
> SPIKE-003 passes and the payment provider confirms in writing); DEC-010
> to DEC-013 are superseded. komy's answers Q-108 to Q-115 (SRC-039; Q-115
> in SRC-040, carried by DEC-016's shared conditions) are applied, and Q-116
> is answered by DEC-015; Q-150 (the after-launch tape sample) is answered
> by komy, 5 randomly chosen live listings a month re-measured by the
> person in Kenya with the landlord's agreement, and applied (VER-113,
> "Size sample record"); the proposed
> questions PQ-108 to PQ-113 of the first rework are answered and removed.
> Q-094 stays open and non-blocking until Gate 5, narrowed: Q-111 answered
> its weekend part. How each requirement risk RISK-001 to RISK-020 is served
> or deferred is traced in 04-system-design "Coverage of requirements v017"
> (F-014); how each finding of reviews/design-001.md to
> reviews/design-006.md is addressed is in 04-system-design "Rework of
> design-001 to design-004" (which now runs to design-006).

## Data concepts and ownership
Owning capacity for every concept: data-owner (komy), unless noted.
Source of truth: the PostgreSQL database, except media bytes (file store
and video service) and vault documents (sensitive store, ADR-005).

| Concept | Identifier | Key relationships | States | Notes |
| --- | --- | --- | --- | --- |
| Person account | account id (random) | has roles: renter, lister (landlord, agent, caretaker), landlord | active, awaiting approval, approved, refused, removed, deleted | phone number confirmed by code; payout number only on landlord accounts |
| Consent and notice record | consent id | account or tenant permission, notice version, language | given, withdrawn | s.49 consent for listers' ID and property data kept abroad; notice shown to renters and tenants (DEC-008) |
| Registration | registration id | account, documents in the vault, decision by approver or backup (decision, reason, who decided, when) | submitted, approved, refused, withdrawn | age tracked in working days (NFR-008); keeping period in the mapping table below (F-019) |
| Identity document and proof | vault object id | registration | stored, viewed (logged), deleted | only approver and backup open it (NFR-003) |
| Removed-person marker | keyed scramble of ID type + number | none (cannot be linked back) | kept, deleted after 5 years from removal | ADR-005 |
| Home and listing | listing id | lister account, landlord account, tour, areas, contract version, check history | draft, awaiting landlord, live, in grace, under review, paused by country, hidden, rented, removed, deleted | a rented home needs a new tour to relist (FR-011); tour and listing cannot be removed by the lister while a hold runs |
| Exact address and precise point | vault record keyed by listing id | listing | stored, released to a paying renter, deleted with the listing | general area kept separately |
| Tour, street clip | media id | listing; filming time and location (vault) | uploading, ready, published, removed, deleted | original in the file store; playback copy at the video service |
| Area measurement | area id | listing | typed in from a tape during registration, in square metres, always labelled "measured by hand", with odd-shape note where the main rectangle was measured; no camera value exists (Q-146); tour point (tour media id and time) set by the lister, cleared when a new tour replaces it (F-033) | FR-008, FR-013, VER-012 |
| Size sample record | sample id (month + listing id) | listing, its areas, the "size sample" staff account, landlord account | drawn, landlord asked, agreed or refused (with date), visited, recorded (tape length and width per area, tape photos, worked-out tape area, shown size, within or outside 5%), reported | Q-150, VER-007, VER-113; tape photos taken inside real listed homes, in the file store; no exact address stored with it; keeping period: see the mapping table (F-031) |
| Contract version | contract version id + content hash | listing, reservation (version shown at payment) | draft, attached, superseded | FR-032 |
| Tenant permission | permission id | listing, tenant phone | confirmed, withdrawn | how long kept: Q-055 (still open for that part) |
| Reservation hold | hold id | renter, listing, landlord, flow version | the states of the hold state flow (04-system-design) | one outcome per hold |
| Hold fact log | (hold id, sequence) | hold | append-only | every request, answer, check-in (online or offline), code, signature, report, decision, timer, outage shift, reversal; a check-in entry holds the check-in location record id, the distance from the home and the accuracy, never the precise location itself (F-019) |
| Viewing code secret (one per party per viewing) | viewing id + party | hold, confirmed viewing | issued, expired when the 24 hours for records made without signal end (as moved by outages) | each phone holds only its own; the server holds both and alone checks a received code (F-002); deleted with its expiry |
| Action receipt | action id | hold, party | issued, kept on the phone 72 hours | signed by the server; lets confirmed actions be replayed after a restore (F-008) |
| Own health record | timestamp | request service | append-only, kept with outage windows | stands in for the uptime monitor when it cannot be read (F-007) |
| Request journal line | service instance + sequence number | action id, hold or case id, account id, app installation id or staff account, action kind, server time | written before each confirmed write's response, kept 7 days | outside the database, in the platform log service in africa-south1 (DEC-008); ids only, no content; shows which holds and phones had writes in a window a restore lost (F-023, F-024) |
| Payout number change | change id | landlord account | waiting 72 hours, active, frozen ("this was not me") | F-009; corner C26 |
| Deadline | deadline id | hold | pending, fired, cancelled, shifted (pause or outage) | absolute server time |
| Outage window | window id | source (our service, payment provider), start, end, length | recorded, applied | from monitor history and provider health checks; read-only after applied |
| Outcome | hold id (one only) | hold, row (E1 to E24 "ends" rows of v017), strikes, money instruction | recorded, provisional (E5 and E7 until the no-show wait W ends; E13 money for 24 hours), final | never edited once final, except the E24 fraud strike added when fraud is found (rule 4) |
| Money instruction | hold id + kind | outcome, provider transaction ids | queued, waiting (C12 window), sent, confirmed, failed, needs support | idempotency key |
| Provider holding deadline and extension | hold id + extension number | money held for a hold, provider transaction id | current, extension sent, confirmed, refused or unconfirmed (alerted) | CON-004, Q-110; one row per extension |
| Live-copy intake switch | change id | komy's staff account, evidence ids of the conditions met | off, on (sign-ups and listings), on (payments) | DEC-015, DEC-016; every change logged |
| Payment event | provider event id | collect, late confirmation, reversal | received, re-queried, applied | late confirmations refunded (E16 (a)); reversals end a hold (E16 (b)) |
| Subscription payment | payment id | lister account, month | pending, in grace (7 days), paid, lapsed | FR-003, BR-007 |
| Strike | strike id | person account, hold or decision, row | pending (until W for E7), counting, expired after 12 months | removal at 3; an E24 fraud strike is dated the day the fraud is found and counts 12 months from then (C18, Q-104 (b)) |
| Mismatch alert, report, disagreement, data request, reversal check | case id | hold or account | open, decided, defaulted by timer | support owns the decisions; a reversal check changes no fee or strike |
| Reward points | ledger entry id | renter | credited, removed | amounts Q-037 |
| Check-in and in-person code | fact ids in the hold log | hold | recorded with server time, code time if offline, arrival time, distance from the home, accuracy, mock-location flag, and the id of its check-in location record | DEC-016, FR-029 |
| Check-in location record | location record id | one check-in fact of the hold log | precise, replaced (distance and accuracy only) | the only place the precise check-in location is stored; the log refers to it by id, so FR-025 (a) replaces it without editing the append-only log (F-019) |
| Move-in photos | media id | renter, tenancy | kept until tenancy end + 1 year | tenancy end date: Q-055 |
| Deletion log entry | entry id | kind, record id, rule, time | append-only | no deleted content |
| Transfer register entry | provider id | provider, data kinds, location, safeguard terms, date checked | current, superseded | DEC-008 record of where personal data goes |
| Guardrail month | country + month | viewings, mismatches, rentals | computed, paused, lifted by komy | FR-034 |
| Staff action log | entry id | staff account | append-only | who did what, when |

## Classification, purpose and access
Classes: **sensitive** (special care, vault or encrypted fields),
**personal** (identifies a person), **restricted business** (money and
decisions), **public** (published listing content).

| Concept | Class | Purpose | Who may read |
| --- | --- | --- | --- |
| Identity documents, licences, ownership proofs, landlord letters | sensitive | approve registrations (FR-024) | registration approver and named backup only, view-only, each view logged |
| Removed-person marker | sensitive | refuse a returning removed person (FR-031) | no person; only the sign-up check |
| Exact address and precise point, filming location stamp | sensitive (property details, SRC-008) | release to a paying renter; dispute evidence (FR-005) | the renter with a paid hold on that home; the lister and landlord; support in a case about that home |
| Name, phone number, payout number | personal | accounts, messages, payouts | the person; support in a case; payout number never shown in full to support |
| Consent and notice records | personal | prove consent and notice (CON-006, DEC-008) | the person; support in a data request; komy |
| Tours, clips inside homes | personal (may show belongings), published | show the home | public once live, without location metadata |
| Check-in locations, codes, viewing code secrets | personal | decide presence rows | the hold's two parties (own record), support in a case; secrets readable by no person, and each phone holds only its own |
| Move-in photos | personal | the renter's record of condition | the renter (landlord access waits for Q-035) |
| Holds, outcomes, money instructions, strikes, payment events | restricted business | run the hold, pay, refund, remove | the parties for their own holds; support; komy |
| Request journal | personal (account and installation ids only) | find what a restore lost (F-023, F-024) | no person in normal running; the operator and support during a restore, logged |
| Outage windows | restricted business, no personal data | shift deadlines (E16 (c)) and count availability (NFR-011) | komy, support, building team |
| Guardrail figures | restricted business, no personal data | FR-034 | komy |
| Listing content, general area, check history | public | browsing (FR-012) | anyone |

Rules: staff screens show only what the case needs; bulk export is
available to no role in the app; database access for the building team is
through the test copy with made-up data, and live data access needs komy's
approval and is logged.

## Retention, residency and deletion
Retention follows FR-025 exactly (komy's rules; open legal periods stay
open). The nightly deletion job applies:

| Data | Kept until | Proof of deletion |
| --- | --- | --- |
| Live listing and its media | never deleted while live (including during grace) | none needed |
| Unrented listing, tour, clips, areas, exact address | 6 months after removal, or, when the lister's subscription is unpaid, 6 months after the 7-day grace ends (FR-025, BR-014; Q-098) | deletion log entry; video service and file store delete confirmations |
| Rented home's listing and tour | 1 year after the rented date (R-24) | log entry |
| Lister ID, licence, proofs, letters | while any listing is live; then 1 year after the last ends | vault delete confirmation and log entry |
| Removed-person marker | 5 years after removal (R-23; lawyer to confirm) | log entry |
| Move-in photos | tenancy end + 1 year; never deleted while the end date is unknown (Q-055) | log entry |
| Renter account | 1 year after last use | log entry |
| Strike and mismatch records | 2 years (Q-053) | log entry |
| Viewing secrets | when the 24 hours for records made without signal end, or at the end of a disagreement that uses them | log entry |
| Consent and notice records | as long as the data they cover, then with it | log entry |
| Payment, refund, reversal, dispute and deletion records | not deleted until the legal period is known (CON-005) | none yet |
| Outage windows | with the payment and dispute records they affected (CON-005) | none yet |
| Tenant permission record | open (Q-055); kept meanwhile | none yet |
| Check-in records (online and offline) | kept as dispute records (CON-005); the precise location, held only in the check-in location record, is replaced there by the distance from the home and its accuracy 90 days after the hold's outcome is final, when no disagreement or complaint is open (FR-025 (a), Q-112); the hold fact log entry already carries only the record id, the distance and the accuracy, so it is never edited (F-019) | deletion log entry for each replacement |
| Tape-measure photos and mismatch alert files | 2 years, like the mismatch records; the decision itself kept as a support decision (CON-005) (FR-025 (b)) | log entry |
| Size sample records and their tape photos (Q-150) | open: proposed reading 2 years from the visit under FR-025 (b), for the data-owner to confirm before the first sample visit (proposed question below); kept meanwhile | none yet |
| Past-tenant reviews | kept and deleted with the listing; the reviewer's account link removed when their account is deleted (FR-025 (c); final rule with Q-026) | log entry |
| Ask-the-home questions and answers; reward points | with the listing; reward points with the renter account (FR-025 (d)) | log entry |
| Lister and landlord accounts (name, phone, payout number) | 1 year after their last listing ends, the same as their IDs; payment records stay under CON-005 (FR-025 (e)) | log entry |
| Staff action log and ID viewer log | kept as CON-005 records until the legal period is known (FR-025 (f)) | none yet |
| Signed contracts | until the tenancy ends plus 1 year, never before a tenancy end date is known (FR-025 (g), Q-055) | log entry |
| A withdrawing lister's ID and proofs | 1 year after their last listing ends, for the Kenyan lawyer to confirm before any real data is collected (FR-025 (h), Q-015); if the lawyer says sooner, FR-025 needs an amendment (deletion within 14 days of the withdrawal) | vault delete confirmation and log entry |

**Every data concept mapped to an FR-025 or CON-005 kind (F-011).** komy
approved the keeping periods (a) to (h) the first rework proposed (Q-112,
SRC-039), and v017 FR-025 states them; the table above applies them.
The remaining concepts of the data model map as follows, each to a kind
FR-025 or CON-005 names, except two that are put to the data-owner as
proposed questions instead of being given a period here: the request
journal (F-029) and the size sample record (F-031):

| Data | FR-025 or CON-005 kind (v017) |
| --- | --- |
| Hold fact log: requests, answers, verdicts, signatures, timers, outage shifts, extensions, and check-in entries without the precise location | payment, refund and dispute records (CON-005): it is the evidence for who got the fee; the precise check-in location is not in it (check-in location record, FR-025 (a)) |
| Registration record (decision, reason, who decided, when) | a staff decision, recorded in the staff action log: support decisions (CON-005) and FR-025 (f), kept until the legal period is known; its link to the person's name and phone follows the lister account (FR-025 (e)), and its documents follow the IDs row above; a removal leaves only the removed-person marker (FR-031). For a person whose registration is refused or withdrawn before any listing goes live, FR-025 gives no start for the year in (e) and for the IDs: PQ-117 (F-019) |
| Disagreement, report, reversal-check and data-request case files | dispute records (CON-005) |
| Shortlists (FR-017) | the renter account |
| Push device tokens | the account they belong to; also dropped at sign-out |
| Payout number change records | payment records (CON-005) |
| Contract versions attached to a listing, unsigned | the listing; the version shown at payment is kept with the hold's payment record (CON-005) |
| Listing check history (dates and match counts) | the listing (public content) |
| Action receipts on phones | 72 hours on the phone; the server copy is part of the hold fact log; receipts for sign-up, phone confirmation and sign-in are server copies kept with the account (F-020) |
| Own health records | with the outage windows (CON-005) |
| Request journal | no FR-025 or CON-005 kind names it; the design proposes 7 days, then deletion by the log service's retention setting (personal: account and installation ids only), and lines a restore used copied into that restore record, kept with the dispute records (CON-005). The 7 days is the data-owner's to set: proposed question below; no real data until answered (F-029) |
| Size sample record (Q-150): tape photos from real listed homes, tape lengths and widths, result, the landlord's agreement or refusal and its date | not named by FR-025. Proposed reading, for the data-owner to confirm: FR-025 (b) "tape-measure photos ... 2 years" covers the sample's tape photos and measurements too, so 2 years from the visit; a refusal record with the sample record. Not applied as settled: proposed question below, due before the first sample visit (F-031) |
| Viewing code secrets | as in the table above (no personal content) |
| Provider holding deadlines and extensions | payment records (CON-005) |
| Live-copy intake switch log | staff action log (FR-025 (f)) |

Withdrawal of hosting consent (s.49). A lister who withdraws consent can
no longer list, so their last listing ends then, and FR-025 (h) keeps their
ID and proofs one year later, for the Kenyan lawyer to confirm before any
real data is collected (Q-112, Q-015; Rollout step 5 waits for that
answer). If the lawyer says they must go sooner, FR-025 needs the
amendment it names; the design does not shorten it on its own.

Backups: deleted data stays in database backups until they expire (35
days, see below); the privacy notice says so, and a restore replays the
deletion log before reopening (RISK-110).

Residency (DEC-008 Option A, decided): all stored personal data is kept in
Google Cloud africa-south1 (Johannesburg, South Africa), including backups,
which are pinned to that region (checked in RQ-009 and VER-111). Under
SRC-029 (low) this is a cross-border transfer: the app shows a hosting
notice to every renter, lister and tenant, asks listers for s.49 consent to
keep ID and property data abroad before upload, komy holds safeguard terms
with each provider, and a notice goes to the data protection office before
launch. No real personal data is collected until a Kenyan lawyer confirms
(Q-015, VER-107). If the lawyer requires ID and address data in Kenya, the
vault moves to a Kenyan host (DEC-008 Option B, ADR-005).

Transfer register (where each bought part puts personal data; SRC-030 and
SRC-031, low; each to be confirmed in the provider's terms, RQ-009):

| Provider | Personal data | Location | Safeguard to hold |
| --- | --- | --- | --- |
| Google Cloud (hosting, keys) | everything stored | South Africa (africa-south1) | provider data processing terms |
| Payment provider (DEC-003) | renter and landlord phone and payout numbers, amounts | Kenya expected; confirm with the provider | provider contract |
| Africa's Talking | phone numbers, code and reminder text | Kenya (indirect evidence) | data processing terms |
| Cloudflare Stream | tour and clip videos (homes, belongings) | not stated, probably US or EU | data processing terms |
| LiveKit Cloud | call participants' tokens and project data; live media in transit | EU (Frankfurt) project data | data processing terms |
| Firebase Cloud Messaging | device push tokens; message text without personal detail | Google facilities anywhere | Google terms |
| Maps provider (delegated) | general-area points and destinations, no identity | to record when chosen | terms |
| Uptime and error monitoring (delegated) | none (no personal data allowed) | to record | terms |

## Lineage and quality
- Origins: account data from the person; documents from the lister's phone
  straight to the vault; tours from the in-app camera to the file store,
  then copied to the video service; areas typed in by the lister from a
  tape measure (always labelled "measured by hand"; quality checked only by
  renters' tape checks, mismatch alerts and the after-launch sample, Q-150,
  RISK-017); check-in location from the phone's
  location service with its reported accuracy and a mock-location flag on
  Android, and for offline check-ins the time proved by the other party's
  code; money events from the provider's signed webhooks, confirmed by
  re-query; timer events from the server clock; outage windows from the
  monitor's history and the server's provider health checks.
- Quality rules: tour length 3 to 8 minutes, or up to 12 for more than 4
  bedrooms (NFR-002); every recorded area has a floor area in square metres
  (FR-008); the fee equals the set share of rent (FR-020); a hold has one
  outcome; strikes carry their row; the contract version at payment is
  stored with its content hash (FR-032); an outage window has a start
  before its end and at least 2 minutes' length; an offline check-in
  carries a code valid for its viewing.
- Reconciliation: daily comparison of money instructions, late-confirmation
  refunds and reversals with the provider's records (amount, payee,
  status); weekly comparison of media records with the file store and the
  video service (no orphan videos after deletion); monthly guardrail
  figures recomputed from the fact log; monthly availability recomputed
  from the monitor's history.

## Backup, restore and recovery
- Database: Cloud SQL point-in-time recovery for 7 days and daily backups
  kept 35 days, in africa-south1 (DEC-008). **RPO 5 minutes, RTO 2 hours**,
  set so that one restore fits inside the 99.5% monthly availability of
  NFR-011 (at most 3 hours 36 minutes down in a 30-day month, 3 hours 43
  minutes in a 31-day month).
- File store and vault: object versioning for 7 days so an accidental
  delete can be undone; then permanent deletion. Video service: tours are
  filmed live and cannot be re-filmed on demand, so the original stays in
  the file store while the listing lives and is re-sent if the video
  service loses a copy.
- Keys: the key service's keys cannot be exported; losing access to them
  loses the vault and the marker. Keys are protected from deletion with
  the provider's scheduled-destruction delay, and komy's owner account has
  a second factor and a recovery method recorded offline by komy.
- Restore test: a full restore into the test copy every 3 months, timed
  against the 2-hour RTO, followed by the deletion-log replay and the
  provider reconciliation (VER-106).
- Recovery from a lost period (F-008, F-020): the restore point can lose
  up to 5 minutes of confirmed actions, sign-ups and sessions. Phones keep
  every confirmed action (sign-up, phone confirmation, sign-in and payment
  start included) with its server-signed receipt for 72 hours. Replay
  starts from the phone, because the restored database cannot know every
  phone active in the lost window: each restore raises a restore number
  that the server returns with every response and in a public status
  answer, and an app that sees a changed number, or is told its session is
  unknown, resends every receipt not yet acknowledged under the new number
  through a replay connection that needs no session, before signing in
  again (04-system-design "Restore and replay"); push and text messages to
  known parties are a nudge only. Each receipt is applied once, at its
  signed server time, as each phone makes contact. Because that can be
  hours or days after reopening, "unprovable" is a test applied once at
  reopening, before any deadline fires (F-021, F-023): a hold running at
  the restore point or started in the lost window is a restore case only
  if the request journal (kept outside the database) shows a confirmed
  write for it in the lost window; an incomplete journal falls back to
  every running hold. A hold whose outcome was recorded before the restore
  point is never a restore case: its money moves as its row gives, a
  payout only waiting to be confirmed sent is resent and reconciled, never
  refunded, and a disagreement the journal shows raised in its E5 or E13
  money wait is restored and handled as v017 rule 9 says. Holds are rebuilt from the restored
  fact log, the provider's records and the replayed actions as they
  arrive; the restore time is recorded as an outage window, so hold
  deadlines inside it move later (E16 (c)). Each restore case goes to
  Needs support: a disagreement is opened for it automatically at
  reopening; its facts count as proved once every app installation the
  journal lists for it in the lost window has replayed and every staff
  decision it lists has been re-decided by support from the records and
  the journal line, as a logged re-entry dated at the original time
  (F-024); the support team
  decides within 48 hours, or E20 refunds the renter with no strike (corner
  C25, Q-113, v017 rule 3 (iii) and rule 11); the home stays held and only
  the deadlines the accepted Review pause stops (hold end, 24-hour mark,
  12-hour windows, second-offer window, signing deadline) pause while that
  case is open. The no-show wait, the 24 hours for a record made without
  signal, the support limits of other cases on the hold, the lister's 48
  hours and the E5 and E13 money wait keep running, moved only by outages;
  a limit reached while its facts are in doubt is not moved, and the row
  the decided facts give takes effect at the later of the limit and the
  decision (04-system-design "Restore case pause", F-017), and until the
  case is proved every such limit, another case's E20 included, is
  treated as in doubt (on a hold that is not a restore case, or one
  already proved, it fires at its limit, F-025), so no
  row a lost action could change (for example E17 (a) instead of E1, E13
  instead of Signing, or a missed E2 or E3) fires on the restored facts.
  Support decides once the case is proved or, for a listed phone that has
  not replayed, on the journal lines and the parties' accounts, otherwise
  E20 at 48 hours. A valid receipt that arrives after the case
  is decided is kept as evidence and changes no row (rule 4), except that
  during an E5 or E13 money wait it can ground a disagreement (rule 9).
  A phone that makes no contact within its 72 hours leaves its hold in
  Needs support, bounded by C25 (RISK-124). No hold waits on a person without a limit.
- Who runs a restore: a person must (04-system-design "Operational
  ownership"); until an operator is named, RISK-122.

## Migration and reconciliation
No existing data: the service is new (greenfield). Migrations are schema
changes only, in two steps (add, then remove), each tested on the test
copy. Moving host later (to AWS or Azure, or the vault to Kenya under
DEC-008 Option B) is an export and import of PostgreSQL and the stores,
with the vault decrypted and re-encrypted under the new host's keys and the
marker secret moved from the secret service in one logged step, then a
planned stop of a few hours and reconciliation of record counts and file
checksums (about 1 to 2 weeks of building-team work). The Qatar repository
starts from a Kenya release with an empty database (DEC-005); no Kenyan
personal data is copied.

## Database selection
Access patterns first: (1) per-hold read-modify-write with strict ordering
and one outcome (CON-007, rule 4); (2) due-deadline scans every minute and
bulk shifts of deadlines inside an outage window; (3) strike counts over 12
months, deletion scans by date, monthly guardrail counts; (4) listing
search by county, area, price and bedrooms; (5) append-only logs. Needs:
serialisable transactions, row locks, time-range indexes, mature managed
backups with point-in-time recovery in africa-south1.

| Criterion | Managed PostgreSQL: Cloud SQL in africa-south1 (chosen) | Managed PostgreSQL elsewhere: RDS in AWS Cape Town | Document database (managed) | Managed MySQL |
| --- | --- | --- | --- | --- |
| Requirements fit | transactions and row locks give one outcome per hold; skip-locked queries suit the timer worker | same engine, same fit | transactions limited in size and scope; deadline scans and strike counts need extra indexes or copies (designer background knowledge, unverified) | transactions and locks also fine |
| Access patterns | all five | all five | browsing well, the rest less well | all five |
| Availability in the region (SRC-030) | Cloud SQL Enterprise listed for Johannesburg; the PostgreSQL page not seen, to confirm (RQ-009) | confirmed (Aurora at launch, RDS prices) | not researched | Cloud SQL MySQL listed for Johannesburg |
| Organizational capability | runs in a container in the agent's session for tests; widely known | same | needs the vendor emulator | runs in a container |
| Operability | managed point-in-time recovery and backups; same console as the rest of the hosting | same, in a second console if the rest stays at Google | managed by vendor | point-in-time recovery common |
| Support horizon | long, open source | long, open source | vendor | long, open source |
| Lock-in | none beyond the host | none beyond the host | high | none beyond the host |
| Cost | smallest sizes about USD 35 to 90 a month with storage (low) | about USD 15 to 30 for the smallest sizes plus storage (low) | lowest at small scale | similar |
| Exit cost | dump and restore to any PostgreSQL host, about 1 to 2 weeks with checks | same | rewrite of the data layer | dump and restore |

Chosen: Cloud SQL for PostgreSQL in africa-south1, single zone, with
geographic extensions only if area search needs them (delegated). Object
storage for media and a separate bucket with its own keys for the vault
(ADR-005). Governing decisions: DEC-007 (build the core on managed hosting)
and DEC-008 (one region abroad). The alternative RDS for PostgreSQL in Cape
Town is taken if RQ-009 does not confirm PostgreSQL in Johannesburg, with
no design change and a migration cost of nil before building. The document
database is rejected on access pattern (1); MySQL is viable and third. A
high-availability (two-zone) database is not chosen at launch; it is the
first step if the pilot shows 99.5% is not met (it roughly doubles the
database cost).

## Threat analysis
By trust boundary (04-system-design):

| Boundary | Threat | Control |
| --- | --- | --- |
| Public pages | scraping listings to copy them elsewhere for scams; finding exact homes | rate limits; watermark with listing id on video frames; signed, time-limited playback links; no exact address or precise point (ADR-005) |
| Phone app sign-in | account takeover by SIM swap or code theft, then redirecting a payout or approving a listing | device-bound sessions; code re-asked for sensitive actions; a payout number change waits 72 hours with no payout to the new number, a notice and a "this was not me" freeze go to the old number, and a name check runs where the provider offers one; no staff check, so the approver's role stays as FR-024 sets it (F-009, RISK-103) |
| Phone app actions | tampering with times (phone clock) or locations | server time decides; offline records count only by the other party's time-based code; location with accuracy and mock flag; distance from SPIKE-003 (DEC-016, RISK-104, RISK-115) |
| Offline record to server | replaying an old code, guessing a code, sending a record made elsewhere | codes tied to one viewing and a short time step; at most 3 code records per party per viewing; location still checked; delivery only within 24 hours (RISK-115) |
| Offline record to server | a modified or rooted app on one side making the other side's code, to forge presence (avoid E7) or forge the other's absence | one code secret per party per viewing; each phone receives only its own; a received code is checked only by the server against the other party's secret; a record carrying a code made from the sender's own secret, or any other secret, is refused (F-002; VER-110, path P61) |
| Action receipts | a phone forging a receipt to replay an action that never happened after a restore; flooding the session-less replay connection (F-020) | receipts signed with a server key kept in the secret service; replay accepts only valid signatures, once per action id (F-008); the replay connection accepts nothing but signed receipts, gives no data back beyond an acknowledgement, and is rate-limited per phone and per address (value delegated) |
| Uptime monitor and own health records | the service writing good health records while the outside cannot reach it | the external monitor's checks decide while it can be read; own records take over only when the monitor itself cannot be read (F-007, RISK-114) |
| Staff website | a support member opens IDs; staff account takeover | IDs only for approver and backup; second factor; every view logged and reviewed by komy |
| Vault | bulk theft of IDs; brute force of the ID marker | separate bucket and keys; view-only, no download; marker keyed with a secret held in the secret service (RISK-106) |
| Webhooks | forged "payment confirmed" or "reversed" | signature check and re-query before acting |
| Uptime monitor | a forged or wrong outage window that moves deadlines | signed history read by the server; windows under 2 minutes ignored; every window shown to komy; windows cannot be edited after applied (RISK-114) |
| Payment instructions | double payout, payout to an agent | idempotency key; payee must be the landlord account's verified number (FR-028, ADR-003) |
| Build and release | a malicious or broken build shipped | builds from the repository only; store account with second factor; release by komy |
| Cloud console | takeover of komy's cloud account | second factor; building team only in the test copy; live access granted for a stated time, expiring by itself, and logged |
| Cloud console to vault | an owner-level or granted account reading IDs outside the logged viewer, bypassing NFR-003 | only the server's identity may read and decrypt the vault; a deny rule for every other identity; data-access audit logs on the vault and its key into a locked log bucket; alert to komy and the approver on any other access or permission change; a separate break-glass account; an owner can still remove the deny rule, which is detected, not prevented (F-012, RISK-121, VER-112) |
| Denial of service | floods of requests or reservations | managed rate limits; reservations need a paid fee |
| Repudiation | a party denies acting | every fact in the append-only log with server time, code time and actor |

## Abuse cases
| Abuse | Control |
| --- | --- |
| Finding a home's exact place from travel times (asking many destinations) | travel time for unpaid renters from the general-area point, rounded to 5 minutes, rate-limited (RISK-105) |
| Reading location from video metadata or street clips | metadata not carried into playback copies; street clip still shows the area (RISK-013, residual) |
| Paying to see the exact address, then reversing the payment | the hold ends as E16 (b) with no strike; every reversal gets a support check (Q-098, corner C17), recorded on the renter account; komy answered that the account cannot reserve again until the check closes (Q-105 (b), SRC-037), and then parked that control for a later release (Q-106, "Later release", SRC-038), so it is not designed or tested now and a renter can repeat it meanwhile (RISK-116, widened); the lead carries the parked rule into the Gate 5 delivery map as a later-release item |
| A lister removing the tour during a hold to avoid a strike | listers cannot remove a tour or listing while a hold runs; only tenant withdrawal or staff removal ends a hold as E24 |
| A tenant withdrawal staged by the lister to escape a hold | E24 refunds the renter; fraud found later gives 1 strike to whoever listed the home (R-33), and forged documents or fraud allow removal at once (FR-031) |
| A renter at a home with signal claiming "no signal" to avoid a verdict | an online check-in is preferred whenever the phone has signal; a record made without signal counts only with the code the other party's phone showed, which the renter's phone cannot make (one secret per party, F-002), so a lone renter cannot use it; the support team sees signal state and arrival time in a disagreement |
| A renter who missed a confirmed viewing (E5 provisional) making a report of renting elsewhere during the 24-hour wait, hoping the lister stays silent | settled by Q-109 (v017 rule 10, E5): the report is checked only after the no-show facts are settled, and a final E5 ends the hold with its own fee whatever the report says, so the report cannot turn E5 into a refund; the report is closed undecided and never counts as found false (RISK-019) |
| A renter blocking a competitor's home with a hold or a false alert | the fee is at stake (E12, E2); false alerts lose points; repeat false reporters can be removed (R-29) |
| A lister creating fake renters to collect check rewards or fake matches | rewards only for renters with a paid hold and a check-in near the home; one reward per hold; flags for the same device or payout number on both sides |
| Faked check-in with a mock-location app | mock flag recorded (Android, all launch phones); in-person code; disagreement route; the at-the-home distance set from SPIKE-003 before any real hold (DEC-016, RISK-104) |
| Holding back an offline record to see how things go, then sending it | the record counts by its code time, not its arrival, and only if it arrives within 24 hours of the check-in window closing (R-32); facts in between are applied in order; no money or strike moves before those 24 hours end (Q-101) |
| Social engineering of support to open an ID or change a payout number | support cannot do either; IDs only through the approver's and backup's logged view; a payout number is changed only by the landlord in the app, with the code, the notice to the old number and the 72-hour wait |
| Silent-lister trap: a renter's false report to force E9 (b) | the lister is asked automatically at the report moment by push and text (Q-088) and has 48 hours; a renter's report found false is E19 (RISK-019) |
| Mass sign-up with stolen IDs | approver review; marker check; phone code |
| Spamming tenants with permission codes | codes only from a lister's registered listing, rate-limited per phone number |

## Privacy
- Personal data: listed in the classification table. Minimised: renters
  give name and phone only (BR-005); tenants give only a phone number; the
  approver sees IDs, nobody else; exact addresses are released only on
  payment; logs carry ids only; push messages carry no personal detail;
  viewing secrets expire when the 24 hours for records made without signal
  end.
- Lawful basis (for the lawyer to confirm, Q-015): performance of the
  rental and reservation service for renters and listers; consent for the
  tenant's filming permission (FR-035); consent for keeping listers' ID and
  property data abroad (s.49, DEC-008 Option A, SRC-029); legal duty for
  payment records (CON-005).
- Notices: a privacy notice in both languages at sign-up, at tenant
  permission and in the app, saying what is kept, that it is hosted in
  South Africa and which providers receive what (the transfer register),
  for how long, and that backups keep deleted data up to 35 days.
- Subject requests: the support desk records each request and its 14-day
  clock (NFR-010); see and correct through the app where possible; delete
  through the deletion job, except records the law requires to keep, which
  the answer names; withdrawing hosting consent means the person can no
  longer list; their documents stay one year after their last listing
  ends (FR-025 (h), Q-112), for the lawyer to confirm before any real data
  (Q-015), see "Retention, residency and deletion".
- Impact assessment: the designer recommends a data protection impact
  assessment before real data, done with a Kenyan data protection
  specialist (human specialist recommended; Q-015), because IDs, home
  videos and location are processed and sent abroad.
- Breach: a written procedure with the 72-hour notice (NFR-004); the drill
  (VER-026) before launch; each provider's terms must oblige it to tell
  komy quickly enough for that.

## Compliance
The data handling policy lists no compliance framework (Compliance-
frameworks: none), so no framework's controls are claimed. The legal duties
in the requirements still apply and are designed for, each to be confirmed
by a Kenyan lawyer (Q-015): Data Protection Act 2019 (CON-002, CON-006,
transfer rules per SRC-029, DEC-008 Option A: consent, safeguards, notice to
the office, transfer register), consumer wording (CON-003, the warning
screens of corner 4), payment authorisation (CON-004, RISK-004, DEC-003),
estate-agent exposure (RISK-005), record keeping (CON-005). Qatar is not
researched (RISK-010). App store rules: purpose strings for camera and
location, and an alternative when location is refused (SRC-027); for
check-in the alternative is the disagreement route, since location is
komy's proof (Q-057).

## Failure modes
| Failure | Detection | Impact | Recovery | Who is told |
| --- | --- | --- | --- | --- |
| Timer worker stops | silent for 3 minutes | holds end late | automatic restart by the managed container service (one instance always on); catch-up records the flow's moments; a person acts only if restarts keep failing (RISK-122) | building team on-call, komy |
| Our service down | external monitor, 2 failed one-minute checks | parties cannot act; the month's availability (NFR-011) drops | outage window recorded; deadlines inside it, including the 24 hours for records made without signal, move later by its length (E16 (c)); stored check-ins sent when back | komy, building team on-call |
| Monitor down or wrong | monitor history unreadable for 3 minutes; komy's review of every window | without a fallback, holds would end late; deadlines not shifted, or shifted wrongly | the service's own health records take over at 3 minutes, so holds still end within 5 minutes (NFR-001, F-007), and gaps in them make outage windows; a wrong window is corrected only before it is applied (RISK-114) | komy |
| Payment provider down | health query failures, sender failures | payouts and refunds delayed; new reservations fail | provider outage window shifts hold deadlines; retries; reservations disabled with a message; 24-hour alert | support, komy |
| Payment reversed | provider webhook, re-query | money no longer held | E16 (b) if before a final outcome, with a support check case (Q-098); reconciliation case after | support, komy |
| Renter alone with no signal, lister absent | stored check-in without a code arrives; no "I'm here" | records give E5, fee to the landlord, unless the renter disputes | app offers a one-tap disagreement on arrival; support decides in 48 hours or E20 refunds (C22) | renter, support |
| Provider and app disagree on money | daily reconciliation | money with the wrong party | support case; provider correction | komy |
| Database lost or corrupted | health checks | outage; up to 5 minutes of confirmed actions lost | point-in-time restore (RPO 5 minutes, RTO 2 hours) by the named operator's runbook (manual), deletion replay, replay of phones' signed receipts, reconciliation, outage window; unprovable holds to Needs support with an automatic disagreement (C25) | operator, building team, komy (RISK-122 until an operator is named) |
| Key service access lost | vault and marker errors | IDs unreadable, marker check fails | provider recovery with komy's break-glass account and the operator (manual); sign-ups paused until restored | komy, operator |
| A provider holding extension refused or not confirmed | extension sent 72 hours before each holding deadline and re-queried; alert on refusal, and at 24 hours before the deadline if still unconfirmed | the provider could settle, return or freeze the money outside any row | retries within the ADR-003 limits; support and komy alerted at once to settle with the provider before the deadline; a provider that does not extend as it confirmed in writing breaks CON-004 (Q-110), so komy reviews the provider choice (DEC-003); real payments stay off until a provider confirms extension in writing (RISK-102) | support, komy |
| Vault reached outside the server | data-access audit log on the vault and key | IDs seen by someone other than the approver or backup | alert at once; break-glass record; breach procedure if unexplained (NFR-004) | komy as data-owner, approver |
| Text messages not delivered | delivery reports | listers miss requests | push and in-app copies; deadlines unchanged (owner rule) | support |
| A typed-in size wrong or inflated | renter's match check and mismatch alert with tape photos; after-launch tape sample of 5 randomly chosen live listings a month (VER-007, VER-113, Q-150) | wrong size shown; found only at a viewing or in the sample | 5% rule on typed-in sizes (R-34): E10 refund and strikes; nothing in the app checks a size before then (RISK-017, residual) | support, risk-owner |
| Store rejects an update | store review result | fix delayed | server-side switches; previous app version kept working | komy |
| Support team does not decide in time | case age alerts | automatic refunds (E20) | staffing (Q-094) | komy |
| Video service outage | upload and playback errors | tours not playable | retry; listings stay live; originals kept | building team |
| Tours start slowly on Kenyan networks | app timing reports | renters leave | lower starting quality, check the video service's African delivery; alternative video service (ADR-009) | building team |

## Proposed questions
For the lead to record and ask. Answer owner: komy, in the capacity named.

- **PQ-117, recorded by the lead as Q-117 (non-blocking for design
  approval, but a precondition of Rollout step 5 and VER-107, F-022; before any real data is collected;
  answer owner komy as data-owner; found while mapping the registration
  record for F-019).** FR-025 keeps a lister's IDs, proofs and account
  details "one year after their last listing ends" (FR-025 and (e)). A
  person whose registration is refused, or who withdraws it, before any
  listing goes live has no last listing, so v017 sets no period for their
  IDs and account details. Options: (A) count the year from the refusal or
  withdrawal, the same year as for listers (recommended: same length as
  komy's rule, and the refusal decision itself is kept as a staff decision
  under CON-005 either way); (B) delete the IDs and account details within
  14 days of the refusal or withdrawal, keeping only the decision record
  (less data kept, but a disputed refusal can no longer be checked against
  the documents); (C) leave it to the Kenyan lawyer with FR-025 (h). Any
  of them changes FR-025, so the answer needs a small requirements
  amendment or a reading confirmed by komy; until then the design keeps
  these records (no deletion it cannot ground), and no real data is
  collected: the answer and the change it leads to, confirmed with the
  lawyer, are listed in Rollout step 5 and checked in VER-107 (F-022).

- **Q-150, answered (risk-owner).** komy: "5 listings a month
  (Recommended): the person in Kenya re-measures 5 randomly chosen live
  listings each month, with the landlord's agreement to the visit".
  Applied in 04-system-design Runtime flow 11 and VER-113. The lead should
  record the answer's evidence (SRC) for the bundle.
- **PQ-153 (non-blocking for design approval; before the first sample
  visit; answer owner komy as product-owner, risk-owner for the
  guardrail).** Q-150 does not say what follows from the sample. (1) When
  the sample finds a shown size more than 5% off the tape, what happens to
  the listing? Options: (A) recorded and reported only, no change to the
  listing (the design's default until answered); (B) the listing shows
  "under review" and the lister must correct the size within a set time,
  as for a mismatch alert but with no refund or strike, since no hold is
  involved; (C) the same as a confirmed mismatch, including a strike
  (needs a requirements change, since FR-031 gives strikes from hold rows
  only). Recommended: B, because it fixes the size before the next renter
  pays and adds no money or strike outcome. (2) When a landlord refuses
  the visit, is another listing drawn so that 5 are measured, or does the
  month show fewer? Recommended: draw another, and report refusals. Until
  answered, (A) and "fewer" apply.
- **PQ-154 (non-blocking for design approval; before the first sample
  visit; answer owner komy as data-owner).** How long are size sample
  records kept: the tape photos taken inside real listed homes, the
  measurements and result, and the landlord's agreement or refusal?
  FR-025 does not name them. Options: (A) 2 years from the visit, reading
  FR-025 (b) "tape-measure photos ... 2 years" as covering them
  (recommended: same period komy set for tape photos); (B) with the
  listing (deleted when the listing is); (C) a shorter period, for example
  90 days after the month's report, keeping only the result. Kept
  meanwhile; no sample visit before the answer (F-031).
- **PQ-155 (blocking for Rollout step 5, not for design approval; before
  any real data; answer owner komy as data-owner).** How long is the
  request journal kept? It holds account and app installation ids (no
  names, numbers or content) for every confirmed write, so that a restore
  can tell which holds lost actions. FR-025 does not name it. Options: (A)
  7 days, as designed (recommended: long enough to cover a restore found
  late, short enough to keep little); (B) 30 days; (C) with the outage
  windows (CON-005). Lines a restore used are kept with that restore's
  dispute records in every option (F-029).
- **PQ-156 (non-blocking for design approval; before real money, Rollout
  step 6; answer owner komy as product-owner, risk-owner for the
  residual).** After a database restore, a hold may turn out to have paid
  the landlord in the lost minutes, and the support team may not settle it
  within its 48 hours. Your C25 answer (Q-113) would then refund the renter
  (E20), but the fee has already left the held account. Options: (A) as
  designed: no refund is sent against money already paid out; the case
  stays open for you and the support team to settle with the provider, and
  the renter is not refunded automatically; (B) the payout counts as proof
  that the hold ended in a row paying the landlord, so the case ends there
  and support only decides the strikes; (C) E20 stands, and the renter is
  refunded from your own business funds (outside the provider). Recommended:
  B, because the server only ever pays out on a recorded row, so the money
  shows what the row was; it is rare (restores are rare and the window is
  at most 5 minutes). (F-027, RISK-124)
- **Field-day person (proposed in 03-options; delivery-rep).** Q-083 no
  longer applies, so who runs SPIKE-003 (and SPIKE-002) in Kenya must be
  named before Rollout step 3 can run. The same person holds the "size
  sample" staff account (Q-150).

None other is proposed in this pass. Answered and removed: PQ-87 to PQ-93, PQ-95
to PQ-98, the requirements' PQ-100 to PQ-105 (Q-087 to Q-093, Q-095 to
Q-105), and the first rework's PQ-108 to PQ-113 (Q-108 to Q-113, SRC-039;
Q-108 recorded as DEC-010 and DEC-011, now superseded by DEC-015 and
DEC-016; Q-109 to Q-113 written into requirements v015), with Q-114 to
Q-116 applied (Q-114 in SRC-039; Q-115 and Q-116 in SRC-040, receipt
user-turn:2026-12-24/Approve all (condition decisions and readings), now
carried by DEC-015 and DEC-016; Q-116 is answered by DEC-015). Q-082,
Q-083 and Q-124 no longer apply (Q-146).

Still open, not re-proposed:
- Q-094 (support team, registration approver and backup, who is told of
  night outages, monthly cost ceiling; design estimate about USD 90 to
  430), non-blocking until Gate 5. Narrowed: its weekend part is answered
  by Q-111 (support limits count every day), so what remains is the names,
  the night-outage contact and the ceiling.
- The value of the after-hold cap A (Q-105 (a), A = P minus 411.5 hours,
  04-system-design corner C23) waits on RQ-006 (1) and komy's approval
  before real payments.
- Q-105 (b) (no new reservation after a reversal until the support check
  closes) is parked for a later release by komy's answer Q-106 ("Later
  release", SRC-038), not designed or tested now; the lead carries it into
  the Gate 5 delivery map as a later-release item.
- Stated plainly, conditional on RQ-006: if every provider sets a total
  limit on extensions, a hold that runs past that total has no row in v017
  (Q-110 chose extension, not the fallback ending). That case goes to komy
  as sponsor under DEC-003 before a provider is chosen; real payments stay
  off meanwhile. The designer does not propose a rule for it now, because
  RQ-006 may show it never arises.

Research for the researcher, widened by DEC-009 and by Q-110: **RQ-006**
(DEC-003; timebox 2.5 hours, follow-up to RQ-001; replaces the wording in
03-options). From at least two providers listed in the Central Bank of
Kenya's directory of authorised payment service providers (open the
directory itself), get the provider's own written answer (documentation
page opened in full, or a sales reply) to: (1) can a merchant keep a
collected M-Pesa payment without it being settled to the merchant's own
bank or M-Pesa account for at least 19 days (the flow's longest hold is
about 18 days, 432.5 hours, with one presence disagreement decided at its
limit followed by the 3 hours of rule 3 (ii), one rejected alert, one
support-team report found false and one restore case decided at its limit,
plus any outage time, 04-system-design "Longest hold"); what is the
provider's single holding period P1 and its longest total holding P with
extensions; (1a) written confirmation that it extends the holding time on
an instruction sent by software (CON-004, Q-110, VER-048): how far ahead
of the deadline the instruction must come, how long each extension lasts,
how often it may be repeated, whether there is a total limit, its cost,
whether the extension is confirmed by notice and by status query, and what
happens when an extension instruction fails; (2) can it then be paid to a
third party's M-Pesa or bank account, or refunded to the payer, by an
instruction sent by software, within 3 days; (3) where does the money sit
meanwhile (provider's trust or client account, or the merchant's); (4)
refund time for a standard M-Pesa payment; (5) can a monthly subscription
be taken by M-Pesa; (6) does the provider confirm a collected payment, or
report that it failed, within 10 minutes, by signed notice and by a status
query (E16 (a)); (7) does the provider tell the merchant about a reversal
of a collected payment, by signed notice and status query, and for how
long after payment a reversal can happen (E16 (b)); (8) does it offer a
status page or health query the server can poll each minute to detect its
own outages (E16 (c)); (9) what the provider does when a holding period
ends with no instruction or a refused extension (settles to the merchant,
returns to the payer, or freezes), and whether it warns beforehand (F-005);
(10) can it check the registered name of an M-Pesa number before a payout
(F-009). Generic queries only; any contact with a provider's sales team is
made by komy or the lead, not with project or personal details in research
tools. Stop: two authorised providers answer all points from their own
material. The answers to (1) and (1a) set the after-hold cap A (Q-105 (a),
A = P minus 411.5 hours, corner C23) and meet the provider condition of
DEC-016 (c) (shared with DEC-015) when the chosen provider confirms in
writing; if no authorised provider extends on instruction, or every one
sets a total limit below what the flow can need, DEC-003 returns to komy
(sponsor) before a provider is chosen.

Research for the researcher: **RQ-009** (1 hour, with vendor pages allowed
for fetching): (a) Cloud SQL for PostgreSQL in africa-south1 with
point-in-time recovery and backups kept in the region, and its smallest
size price; Cloud Run memory price there; (b) Africa's Talking's official
Kenya rate, processing location and data processing terms; (c) Cloudflare
Stream's storage location and signed-link support; (d) LiveKit Cloud's
production plan price and EU data option; (e) Google Cloud in
africa-south1: per-key decrypt permissions, deny policies on a bucket and a
key, data-access audit logs for Cloud Storage and Cloud KMS, and log
buckets with a retention lock (F-012, VER-112). Stop condition: a primary
page for each item.

Still open elsewhere and not blocking this design: Q-055 (tenancy end date,
how a tenant withdraws, how long permission records are kept), Q-043's
remaining part (showing when a rented home becomes available again), Q-027,
Q-035, Q-036, Q-037.

## RISK-101 - Hold timers fire late, twice, or on a wrong clock
Owning-gate: 4
Links: BR-008, FR-020, FR-021, NFR-001, CON-007, RISK-020
Verification: VER-101, VER-056
Statement: The timer worker stops, runs late, or two workers process the same deadline, so a hold ends at the wrong moment or in the wrong row, moving money to the wrong party.
Likelihood: low
Impact: high
Treatment: proposed reduce: server clock only, one transaction per hold change with a row lock, skip-locked deadline claims, outcomes stamped with the flow's moment not the processing moment, firing held while the service is not confirmed up, 2-minute lateness alert, path tests with a controlled clock; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-102 - Money held by the provider and the app's records disagree
Owning-gate: 4
Links: BR-008, FR-021, CON-004, RISK-004
Verification: VER-102, VER-048
Statement: A payout or refund instruction is lost, repeated, or applied differently by the provider, a late confirmation or reversal is missed, or the provider does not keep funds held as long as a hold runs (about 18 days, 432.5 hours, with one of each review and restore case, plus outage time, longer after E14 (a) or after repeated reviews), fails to extend its holding time as it confirmed in writing (Q-110), cannot confirm within 10 minutes, or does not report reversals, so a renter or landlord is paid wrongly or late.
Likelihood: medium
Impact: high
Treatment: proposed reduce: outbox with idempotency keys, re-query before acting on webhooks, automatic refund of late confirmations, E16 (b) on reversal, daily reconciliation, 24-hour alert inside the 3-day refund limit, sandbox until the lawyer confirms; provider chosen only after written confirmation (DEC-003, DEC-016) of the points of the widened RQ-006, including extension of the holding time on instruction (CON-004, Q-110, VER-048), what happens when a holding period ends or an extension fails, the 10-minute confirmation and reversal notices; the server extends 72 hours before each holding deadline with the key "hold id + extension number", confirms by re-query and alerts on refusal or no confirmation; E14 (a) bounded by the after-hold cap A = P minus 411.5 hours (Q-105 (a), corner C23); if every provider sets a total limit on extensions, the hold past it has no v017 row and goes to komy under DEC-003 before a provider is chosen, with real payments off meanwhile; what remains (a provider that fails to extend as it confirmed, or an outage longer than its margin) is the residual; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-103 - Account takeover redirects a payout or approves a listing
Owning-gate: 4
Links: FR-028, FR-021, BR-006
Verification: VER-103
Statement: Someone takes over a landlord's phone number (for example by SIM swap) and changes the payout number or approves a listing made by a scammer.
Likelihood: medium
Impact: high
Treatment: proposed reduce: device-bound sessions, code re-asked for sensitive actions, a payout number change held 72 hours with no payout to the new number, a notice and a "this was not me" freeze to the old number, a name check of the new number where the provider offers one (RQ-006 (10)); no staff check, so the approver's duties stay as FR-024 sets them; a payout due during the wait goes to the previous verified number at its row's moment (corner C26, Q-113, FR-021); remaining: a takeover that also controls the old number, or a landlord who does not see the notice for 72 hours; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-104 - Check-in faked with a mock-location app or a wrong location
Owning-gate: 4
Links: FR-029, BR-008, RISK-018
Verification: VER-104, VER-044
Statement: A renter or lister taps check-in from elsewhere using a location-faking app, or the phone reports a wrong place, so E5, E7 or E13 moves the fee to the wrong party.
Likelihood: medium
Impact: medium
Treatment: proposed reduce: location with accuracy and the Android mock flag recorded (all launch phones are Android, CON-008), distance from SPIKE-003, set before any real hold (DEC-016), in-person code as evidence, the 24-hour wait before money moves (Q-090) with the disagreement route; iPhones, added later, give no mock flag; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-105 - A home's exact place is worked out before payment
Owning-gate: 4
Links: FR-026, FR-015, BR-014, RISK-013
Verification: VER-105, VER-035
Statement: Travel times from many destinations, video metadata, or the street clip let someone find an occupied home's exact place without paying.
Likelihood: medium
Impact: medium
Treatment: proposed reduce: travel time from the general-area point, rounded and rate-limited; metadata not carried into playback copies; exact point only in the vault; the street clip can still show the area, which stays a residual of RISK-013; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-106 - ID documents or the ID marker exposed
Owning-gate: 4
Links: FR-025, FR-024, BR-014, NFR-003, RISK-007
Verification: VER-025, VER-041
Statement: The vault is breached, an approver's account is taken over, or the secret behind the removed-person marker leaks, which would let ID numbers be recovered by trying all numbers.
Likelihood: low
Impact: high
Treatment: proposed reduce: separate vault bucket and keys, view-only access for two named people with second factor and logged views, marker made with a secret held in the secret service and moved only in one logged step during a host move; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-107 - Hosting abroad found unlawful or needing more than notice
Owning-gate: 4
Links: BR-014, FR-025, CON-002, CON-006, RISK-006, RISK-009
Verification: VER-027, VER-107
Statement: Keeping data in South Africa (DEC-008 Option A) needs a prior approval, consent from renters and tenants as well as listers, or safeguards the providers' terms do not give, or the lawyer finds ID and property data must stay in Kenya, forcing a move before or after launch (SRC-029, low).
Likelihood: medium
Impact: medium
Treatment: proposed reduce: portable storage (standard PostgreSQL and object storage), vault movable alone (ADR-005), consent and notice screens, transfer register with provider terms, notice to the office before launch, no real data before the lawyer check; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-108 - Releases depend on the store, and phone apps cannot be rolled back
Owning-gate: 4
Links: FR-005, FR-013, BR-009
Verification: VER-108
Statement: A Google Play rejection or an account problem delays a fix; a faulty filming or size-entry version stays on phones until the next release. When iPhone is added, the hosted build service and Apple's review add the same dependency.
Likelihood: medium
Impact: medium
Treatment: proposed reduce: a server switch for filming (no measuring switch, since sizes are always typed in, Q-146), support for the previous app version, forced update for unsafe versions; for iPhone later, a self-hosted Mac build as the fallback route; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-109 - Support time limits missed because nobody is staffed
Owning-gate: 4
Links: BR-008, FR-022, NFR-007, NFR-008, NFR-009, RISK-011
Verification: VER-107, VER-052
Statement: With the support team, approver and backup unnamed (Q-094), alerts, reports and disagreements pass their limits, so renters are refunded automatically (E20) and landlords lose fees they would have kept, and registrations wait past 2 working days.
Likelihood: high
Impact: medium
Treatment: proposed reduce: countdown screens and alerts at 50% and 75% of each limit, limits on elapsed time every day, weekends and nights included, as komy confirmed (Q-111) and v017 states, komy alerted at 20 hours on alerts, the support team named before real data (Rollout step 5, VER-107), the pilot measures workload (VER-033); acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-110 - Deleted personal data survives in backups or comes back after a restore
Owning-gate: 4
Links: FR-025, BR-014
Verification: VER-106
Statement: Deleted data remains in backups for up to 35 days and a restore could bring it back.
Likelihood: medium
Impact: low
Treatment: proposed reduce: backups expire at 35 days, stated in the privacy notice; the deletion log is replayed after every restore before reopening; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

RISK-111 (the native measuring module is costly to keep working across
phones) is withdrawn after Q-146: no measuring module exists (DEC-014,
DEC-015). The id is not reused.

RISK-017 (typed-in room sizes may be wrong or inflated) is defined in
requirements v017 and stays as written there (Residual: yes, acceptance
owner risk-owner); how this design serves it is traced in 04-system-design
"Coverage of requirements v017" (RISK-017 row). Design note: DEC-015
Option A adds no control and this design adds none beyond the
after-launch sample that VER-007 already names, now sized by Q-150 (5
randomly chosen live listings a month, VER-113); the 2026-12-24 acceptance
covered the v015 wording only, so the risk-owner's acceptance of the v017
wording is still needed.

## RISK-112 - A rule change or rollback changes a running hold
Owning-gate: 4
Links: BR-008, FR-021, CON-007
Verification: VER-101
Statement: A new release changes the hold flow while holds are running, so a hold started under one rule ends under another.
Likelihood: low
Impact: high
Treatment: proposed avoid: each hold records its flow version and finishes on it; old versions stay in the code until no hold uses them; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: no

## RISK-113 - Bought parts keep personal data in places not yet confirmed
Owning-gate: 4
Links: BR-014, CON-002, CON-006, RISK-006
Verification: VER-111, VER-107
Statement: The video service's storage location, the text-message company's processing location and the push service's locations are known only indirectly (SRC-031, low), so the transfer register or the notices could be wrong, or a provider's terms could lack the safeguards DEC-008 needs.
Likelihood: medium
Impact: medium
Treatment: proposed reduce: RQ-009 reads each provider's own terms; transfer register kept current; tours are already public once live and push messages carry no personal detail; each part can be swapped through its adapter, and video originals stay in our file store; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-114 - Outage windows are wrong and move deadlines wrongly
Owning-gate: 4
Links: NFR-001, NFR-011, BR-008, FR-021, CON-007
Verification: VER-110, VER-057
Statement: The uptime monitor reports a false outage, misses a real one, or is itself down, so hold deadlines move when they should not, or do not move when a party could not act, changing who gets a fee (E16 (c)), and the month's availability figure (NFR-011) is wrong.
Likelihood: low
Impact: medium
Treatment: proposed reduce: two consecutive failed one-minute checks needed, windows under 2 minutes ignored, the service's own health records every 30 seconds taking over after 3 minutes when the monitor cannot be read (so holds still end within 5 minutes, F-007), the monitor's checks deciding whenever it can be read, firing held without a fresh good check, every window shown to komy, the automatic disagreement for viewings inside an outage (C21); acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-115 - Offline check-ins are misused or arrive too late
Owning-gate: 4
Links: FR-029, BR-008, RISK-018
Verification: VER-110, VER-044
Statement: A code is guessed or replayed, a record made away from the home is sent later, one party's tampered app tries to make the other party's code, or a genuine offline record arrives after the 24 hours of R-32 and does not count. (The renter alone with no signal and no lister is RISK-119.)
Likelihood: medium
Impact: medium
Treatment: proposed reduce: one code secret per party per viewing, each phone holding only its own and the server alone checking a received code, so neither side can make the other's code (F-002); codes tied to one viewing and a short time step, at most 3 code records per party per viewing, location still checked, delivery within 24 hours of the check-in window closing (moved by outages) with background retry and a visible deadline on the phone, no money or strike before those 24 hours end (Q-101), automatic disagreement when the viewing falls in a recorded outage; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-116 - A renter reverses the payment after seeing the exact address
Owning-gate: 4
Links: FR-026, FR-021, BR-014, RISK-013
Verification: VER-102
Statement: A renter pays, receives the exact address, then reverses the payment; the hold ends with no fee to the landlord and no strike (E16 (b)), so the address is obtained for free; while Q-105 (b) is parked (Q-106, SRC-038), the same renter can do this again and again on other homes, because nothing stops a new reservation before the support check closes.
Likelihood: medium
Impact: medium
Treatment: proposed reduce: every reversal gets a support check (Q-098) recorded on the account, closed within 48 hours (corner C17); komy's answer that the account cannot reserve again until the check closes (Q-105 (b), SRC-037) is not a treatment in this release: komy parked it for a later release (Q-106, "Later release", SRC-038), and the lead carries it into the Gate 5 delivery map as a later-release item; in the meantime a renter can reverse, reserve again and reverse again, each time obtaining an exact address for free, with only the support check recording the repeats; this widened exposure is what the risk-owner is asked to accept or not; the address is released only after the provider confirms; RQ-006 (7) asks how long after payment a reversal can happen; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-117 - Running cost is uncertain and has no ceiling yet
Owning-gate: 4
Links: BR-007, OUTCOME-001, RISK-011
Verification: VER-111
Statement: The monthly estimate (about USD 90 to 430) rests on search snippets (SRC-030, SRC-031, low) and excludes payment fees and maps; with no ceiling set (Q-094), costs could exceed what komy is willing to pay before anyone notices.
Likelihood: medium
Impact: medium
Treatment: proposed reduce: RQ-009 re-checks prices, a monthly cost signal alerts komy above USD 450 until the ceiling is set, cheapest viable parts chosen (Kenyan text messages, free push and call allowances); acceptance is the sponsor's decision
Acceptance-owner: sponsor
Residual: yes

## RISK-118 - The chosen region lacks a needed managed service, or keys tie the data to the provider
Owning-gate: 4
Links: BR-014, NFR-003, CON-002
Verification: VER-111
Statement: Cloud SQL for PostgreSQL or in-region backups may not be offered in africa-south1 (SRC-030 saw only MySQL and SQL Server pages), backups could default to a location outside the region, and non-exportable keys make leaving harder.
Likelihood: medium
Impact: low
Treatment: proposed reduce: RQ-009 and VER-111 before the live copy; AWS Cape Town as the ready alternative with the same design; backups pinned to the region; vault re-encryption and the movable marker secret written into the exit procedure; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-119 - A renter alone at a home with no signal, whose lister does not come, loses the fee unless they dispute
Owning-gate: 4
Links: FR-029, BR-008, RISK-018, CON-003
Verification: VER-044, VER-110, VER-109
Statement: A check-in made without signal counts only with the other party's in-person code (FR-029). A renter who goes to a confirmed viewing where there is no phone signal, and whose lister does not come, has nobody to exchange a code with, so the check-in does not count and the records point to E5: the fee goes to the landlord unless the renter raises a disagreement and the support team decides for them, or does not decide within 48 hours (E20). The renter was there and the lister was not, which on the facts is E7 (refund and lister strike). This follows from the approved requirement, not from the check-in decision, now DEC-016 (DEC-009).
Likelihood: medium
Impact: medium
Treatment: proposed reduce: before every viewing both apps warn, in both languages, that with no signal the other person's code is needed and that a renter left alone should raise a disagreement (CON-003); E5 stays provisional for 24 hours with no money moving (Q-101); when the stored record reaches the server the app offers a one-tap disagreement with the stored location and time; the support team sees the record, signal state and the lister's silence; E20 refunds if the team does not decide in 48 hours; a viewing inside a recorded outage opens the disagreement automatically (C21); the pilot counts how often it happens (VER-033); acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-120 - A single-region, single-zone launch set-up may miss 99.5% availability
Owning-gate: 4
Links: NFR-011, NFR-001, BR-008
Verification: VER-057, VER-106
Statement: The launch database runs in one zone of one region to keep cost down; a zone failure, a slow restore or planned maintenance could use up the month's 3 hours 36 minutes (30-day month) and miss NFR-011, and each outage also lengthens running holds (E16 (c)).
Likelihood: medium
Impact: medium
Treatment: proposed reduce: RTO 2 hours tested every 3 months (VER-106), planned maintenance counted as downtime and placed at low-use hours, alert at 50% of the month's budget, a two-zone database as the first step if a month is missed (roughly doubles the database cost, sponsor's money); acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-121 - An owner-level cloud account reaches ID documents outside the logged viewer
Owning-gate: 4
Links: NFR-003, BR-014, FR-024, RISK-007
Verification: VER-112
Statement: komy's cloud account holds owner rights, which can remove the vault's deny rule and grant read and decrypt on the vault; a person who takes over that account, or anyone komy grants such access, could open lister IDs outside the approver's and backup's logged viewer, which NFR-003 forbids, and komy may not be the registration approver (Q-094).
Likelihood: low
Impact: high
Treatment: proposed reduce: only the server's identity holds read and decrypt on the vault and its key; a deny rule for every other identity; data-access audit logs on the vault and key into a locked log bucket; an alert to komy and the approver on any other access and on any permission change; a separate break-glass account with a hardware second factor, each use written up; building-team access to live time-limited and never to the vault (04-system-design "Vault permissions"); the access is detected, not prevented; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-122 - Recovery steps that need a person have no capable operator
Owning-gate: 4
Links: NFR-011, NFR-001, NFR-006, BR-008, FR-021
Verification: VER-106, VER-107
Statement: Restarts, catch-up, retries and backups are automatic, but a database restore within the 2-hour RTO, key or vault recovery, reconciliation differences and a move to two database zones need a capable person; komy is non-technical and works from a tablet, and no operator is named, so after a database loss at night the service could stay down past the month's 3 hours 36 minutes (NFR-011), holds would stretch by the outage (E16 (c)), and refunds could pass their 3 days (NFR-006).
Likelihood: medium
Impact: high
Treatment: proposed reduce: every recovery step that can be automatic is (04-system-design "Operational ownership"); the others have runbooks a building-team session can run with time-limited access komy grants; real money is not switched on until a named operator (person or contracted service) has passed the restore drill (VER-106, VER-107); until then the exposure is named here; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-123 - A real person, home or fee enters the service before the DEC-015 and DEC-016 conditions hold
Owning-gate: 4
Links: BR-008, FR-029, CON-004, RISK-018
Verification: VER-107
Statement: The design is approved before the Kenya check-in trial and the provider's written reply (Q-108, DEC-016), so a real lister, home or fee could reach the live copy while the at-the-home distance or the provider's holding and extension terms are still unmeasured, and E5, E7 or E13 would then move a fee or give strikes on an untested number or an unconfirmed holding promise.
Likelihood: low
Impact: high
Treatment: proposed reduce: the live copy starts with its intake switch off, so it refuses real sign-ups, listings and collects; only komy's staff account turns it on, and only after SPIKE-003 has passed and the provider has confirmed in writing, each recorded as evidence and reported to the product-owner and risk-owner (VER-107); there is no measuring condition (DEC-015); test copies use made-up people, homes and payments and a test distance (Q-115); a failed SPIKE-003 goes to a new decision record (DEC-016); every switch change is logged and alerted; remaining: a human error in recording a condition as met; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-124 - A restore case is decided, or refunded by E20, before its lost actions are recovered
Owning-gate: 4
Links: BR-008, FR-020, FR-021, NFR-009, CON-007, RISK-020
Verification: VER-106
Statement: After a restore, a running hold with a confirmed write in the lost window becomes a restore case (F-021, F-023), and its lost party actions come back only when the phone that made them next makes contact (F-024). If that phone does not contact within the case's 48 hours, E20 refunds the renter with no strike even where the lost action (for example the landlord's second signature) would have given E1 or a landlord payout; if support decides before that phone replays, a receipt arriving later cannot change the row (rule 4). If the request journal for the window is incomplete, the wider fallback makes every running hold a case, and a disagreement raised in an ended hold's money wait in the lost window can be missed, so the landlord may be paid where v017 would have let a disagreement change it. An ended hold is never a restore case and its own outcome is not reopened (F-023), but it can still meet E20 through a rule 9 disagreement raised during its E5 or E13 money wait. When the journal lists that disagreement's lost decision, E20 waits for the decision to be re-entered (F-028); when the journal does not list it (a journal gap), E20 can fire at its limit over a decision support had in fact made. A fallback case (incomplete journal) has no list of phones to wait for, so it is never proved by the journal and ends only on support's decision or E20 at 48 hours, on facts that may still be incomplete (F-026). A payout already carried out in the lost window cannot be refunded from held money: no E20 refund is sent against it, and if support has not re-entered the row within 48 hours the case stays open for komy with no automatic refund to the renter, an outcome that is not a v017 row (F-027, PQ-156).
Likelihood: low
Impact: medium
Treatment: proposed reduce: restores are rare (RPO 5 minutes, RTO 2 hours, VER-106); only holds with a journal write in the lost window are cases; push and text messages ask every listed party to open the app; the staff screen shows which listed phones and staff decisions are recovered, and support decides on the journal lines and the parties' accounts when a phone does not replay; the journal's sequence numbers make a gap visible and alert the operator; a fallback case is never proved by the journal alone (F-026); a disagreement whose decision the journal lists in the lost window waits for its re-entry before E20 (F-028); a carried-out refund makes a later E20 refund a refused duplicate and no refund is sent against a carried-out payout (F-027); E20 is the bounded outcome komy chose for C25 (Q-113); remaining: a refund where a payout was due, a decision on incomplete facts (including every fallback case), an E20 on an ended hold's disagreement whose lost decision is never re-entered, and a renter with no automatic refund where the landlord was paid in the lost window until PQ-156 is answered; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## VER-101 - Timer engine lateness, duplicates and flow versions
Owning-gate: 4
Method: automated test with a controlled clock: stop the worker for 30 minutes and restart, then check every outcome carries the flow's moment; run two workers on the same deadlines and check each fires once; start a hold on flow version 1, deploy version 2 and check it finishes on version 1; check the lateness alert at 2 minutes; make the uptime monitor unreadable while the service is up with a hold end due, at 2 minutes 59 seconds and 3 minutes 1 second, and check the own health records take over and the hold ends within 5 minutes of its flow moment (F-007, path P55)
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-102 - Money reconciliation and idempotent instructions
Owning-gate: 4
Method: automated test with the payment stand-in sending duplicate, delayed, reordered, forged and reversed webhooks, late confirmations after 10 minutes, and failing payouts; check one payout per hold, re-query before acting, automatic refund of late confirmations, E16 (b) on reversal, the 24-hour alert, and that the daily reconciliation reports each seeded difference
Environment: test copy with made-up data and a payment stand-in; provider sandbox before launch
Evidence-owner: tester (building team)

## VER-103 - Payout number change is held, the old number is told, and payouts keep their moment
Owning-gate: 4
Method: automated test: a landlord changes the payout number; no payout goes to the new number for 72 hours; the old number is told and its "this was not me" action freezes the change and opens a support case; a payout that falls due during the wait goes to the previous verified number at its row's moment, and only a failed one goes to the new number at the end of the wait (C26, path P79); no staff action is needed; a session on a new device must pass the code again
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-104 - Mock location and check-in evidence
Owning-gate: 4
Method: automated test with simulated locations and the mock flag; manual test on a real Android phone with a location-faking app; check the flag, accuracy and in-person code are stored and shown to support, and that a missing code changes no row for an online check-in
Environment: test copy with made-up data on test phones
Evidence-owner: tester (building team)

## VER-105 - Exact place not derivable before payment
Owning-gate: 4
Method: automated test asking travel times from 50 destinations around a test listing as an unpaid renter and checking the exact point cannot be estimated closer than the general-area size; check video files served have no location metadata; inspection of every public response field
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-106 - Restore drill with deletion replay
Owning-gate: 4
Method: drill: restore the database to an earlier point in the test copy, time it against 2 hours, replay the deletion log and check that no deleted record returns, record the restore as an outage window and check deadlines inside it moved, then run the provider reconciliation; with confirmed check-ins, answers and signatures made in the lost 5 minutes, check that the phones' signed receipts are replayed once each at their signed times and that no hold ends in E5 or E7 because of a lost check-in; check that a forged or unsigned receipt is refused; leave one hold unprovable and check it goes to Needs support with an automatic disagreement and ends in the decided row or E20 at 48 hours (F-008, C25, Q-113, path P77); check that while that case is open only the hold end, the 24-hour mark, the 12-hour windows, the second-offer window and the signing deadline pause (v017 rule 3 (iii)), while the no-show wait, the 24 hours for a record made without signal (a record 1 minute late is refused), an open alert's 24 hours, a report's 3 days, the lister's 48 hours and the E13 money wait reach their limits moved only by the restore's outage window (F-017); with a test phone whose sign-up, sign-in and confirmed actions all fall in the lost window, and which the restored database does not know, check that at its next contact it sees the new restore number, resends its receipts without a session and its hold is rebuilt, and that a phone first contacting after 72 hours leaves its hold in Needs support (F-020); check that at reopening, before the timer worker resumes, a running hold with a request-journal write in the lost window becomes a restore case and one without does not, and that a journal with a sequence gap falls back to every running hold; check that an E5 hold recorded before the restore point with no write in the window is paid at the end of its money wait and never refunded by E20, that a disagreement the journal shows raised in that wait is restored and holds the money, and that an E1 payout only waiting to be confirmed sent is resent and reconciled, never refunded (F-023); check that a landlord who contacts from a second phone does not prove a case whose lost signature was made on the first phone, and that an alert rejection made in the lost window is re-entered by support from the journal line and logged, giving E11 rather than E20 (F-024, F-025); with the landlord's second signature lost and the landlord's phone silent past S, check that no E17 (a) fires and that a replay leads to support deciding E1, no replay to E20 at 48 hours; with the renter's match verdict lost and the hold end passing during the case, check that no E13 fires; check that a valid receipt arriving after the case is decided changes no row (F-021); with a journal sequence gap, check that a fallback case whose lost write fell in the gap is not proved at reopening, that no limit fires on its restored facts, and that it ends only on support's decision or E20 at 48 hours (F-026); with an E1 payout carried out by the provider stand-in in the lost window, check that the reconciliation finds it, that no E20 refund is instructed against it, and that the case left undecided at 48 hours stays open as a reconciliation case for komy; with a refund carried out in the window, check that a later E20 refund under the same key is refused as a duplicate (F-027); with a rule 9 disagreement on an ended E5 hold decided in the lost window, check that it takes no E20 at its 48 hours before the decision is re-entered and that its row then takes effect at the later of the limit and the re-entry, with the landlord money still waiting (F-028); the drill is run by the named operator before real money (RISK-122)
Environment: test copy with made-up data, every 3 months and before launch
Evidence-owner: data-owner

## VER-107 - Conditions, hosting, consent and staffing readiness before anything real
Owning-gate: 4
Method: inspection and test before the pilot (Rollout step 5, the first real person, home or fee): the evidence of SPIKE-003 passing (at least 95% of genuine check-ins accepted, a phone 500 metres away rejected, the smallest such distance set) is recorded and reported to the product-owner, or a new decision record exists for a failure (DEC-016); no measuring evidence is needed (DEC-015); the chosen provider's written confirmation that it holds, pays out and refunds on instruction, extends the holding time on instruction, confirms within 10 minutes and reports reversals is recorded (RQ-006, CON-004, Q-110, VER-048); with the live-copy intake switch off, a real sign-up, listing and collect are each refused and alerted, and only komy's staff account can turn it on (RISK-123); consent and notice screens present in both languages, transfer register complete with each provider's terms, notice to the data protection office sent if required, lawyer's confirmation of the hosting route and of FR-025 (h) recorded (Q-015, Q-112, DEC-008); komy's answer to Q-117 (keeping period for refused or withdrawn applicants) recorded, with the requirements amendment or confirmed reading it leads to in place and confirmed with the lawyer (F-022); the data-owner's answer to the request journal's keeping period recorded (PQ-155, F-029); support team, approver and backup named (Q-094) with the support limits on elapsed time every day (Q-111); and, before real money (Rollout step 6), a named operator who has passed VER-106 (RISK-122) and the after-hold cap A approved by komy (Q-105 (a))
Environment: before any real person, home or fee enters the live copy, and again before real money
Evidence-owner: data-owner

## VER-108 - Release fallbacks
Owning-gate: 4
Method: test: check the app has no measuring switch and no camera measuring step, and that the size step accepts only a typed-in size, which is stored and shown with the "measured by hand" label (Q-146, VER-012, VER-039); switch the filming behaviour from the server and check it takes effect without a release; run the previous app version against the current server; trigger the forced-update screen; when iPhone is added, build it once without the hosted build service
Environment: test copy on test phones
Evidence-owner: tester (building team)

## VER-109 - Field procedure for tour start, upload resume and offline check-in on Kenyan 4G
Owning-gate: 4
Method: field procedure that carries out VER-060, VER-058 and part of VER-044 (7), by the person komy has in Kenya, on at least three mid-range Android phones on a 4G connection measured at about 5 megabits per second (Q-102): 20 tour starts per phone timed by the app's report, passing when at least 9 of every 10 start within 5 seconds (NFR-012); a tour and a street clip upload interrupted by turning data off and on resume from where they stopped with no refilming and no duplicate (NFR-013); a check-in with signal off, code exchanged, sent later and counted; and a lone check-in with signal off and no code, which does not count and offers the disagreement (RISK-119)
Environment: test copy with made-up listings, on real phones in Kenya
Evidence-owner: tester (building team)

## VER-110 - Outage shifts and offline check-ins
Owning-gate: 4
Method: automated tests P53 to P55, P59 to P64, P66, P67, P69, P72 to P78 and P80 to P83 with a controlled clock, the monitor stand-in and the payment stand-in: deadlines inside each window move by its length, including the no-show wait and the 24-hour arrival limit, short windows are ignored, overlaps count once, the worker holds firing without a fresh good check, and the recorded windows feed the month's availability figure (VER-057); offline records count only with a valid code, location and arrival within 24 hours of the check-in window closing (23 hours 59 minutes counts, 24 hours 1 minute does not); no money or strike moves before then; no second renter can reserve during the wait; guessed and replayed codes are refused; each phone receives only its own code secret, and a record carrying a code made from the sending phone's own secret (a self-made counterpart code) or from another viewing's secret is refused (F-002, P61); a review during the wait never moves W; a report made during the wait is held back until the no-show facts are settled, and a final E5 or E7 ends the hold whatever it says (Q-109, P72, P73, P81); a decision "both present" holds the hold to the later of its end and 3 hours after the decision, never restarting an ended hold (Q-113, C24, P82, P83); each provider holding deadline gets one extension per key, confirmed by re-query (Q-110, P78); a lone record without a code does not count and offers the disagreement
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-111 - Hosting set-up and provider terms
Owning-gate: 4
Method: inspection before the live copy: Cloud SQL for PostgreSQL in africa-south1 with point-in-time recovery, backups located in the region, vault bucket with its own keys, key deletion protection on, marker secret in the secret service, the exit procedure written; RQ-009 results recorded for each bought part's location, terms and price; monthly cost signal working
Environment: live copy before any data
Evidence-owner: data-owner

## VER-112 - Vault permissions, audit and break-glass
Owning-gate: 4
Method: inspection and test before the live copy holds any data: only the server's workload identity holds read on the vault bucket and decrypt on the vault key; a deny rule refuses both to every other identity, including komy's daily account and every building-team account; an attempted read by komy's daily account is refused and appears in the data-access audit log; a permission change on the vault or key raises an alert to komy and the approver; the log bucket has a retention lock; the break-glass account exists with a hardware second factor and its use raises the alert (F-012, RISK-121)
Environment: live copy before any data, then every 3 months
Evidence-owner: data-owner

## VER-113 - After-launch size sample (carries out VER-007's live sample, Q-150)
Owning-gate: 4
Links: NFR-005, RISK-017
Method: automated test with a controlled clock: on the first day of a month the server draws 5 live listings at random from the Kenya build (never a draft, removed or rented listing) and shows them only to the "size sample" staff account; each landlord account is asked in the app and by text message, and an agreement or refusal is stored with its date; the exact address is never shown to the staff account; entering tape lengths and widths with tape photos stores one sample record per listing, works out the tape floor area per area (main rectangle for odd shapes) and marks each shown size within or outside 5% of it, with the boundary cases of VER-007 (tape 4.0 m by 3.0 m: 12.6 and 11.4 within, 12.7 and 11.3 outside); a finding outside 5% changes no listing, hold, fee or strike until PQ-153 is answered; the monthly report to komy lists visits done, areas within and outside 5% and refusals. After launch: each month, the person in Kenya re-measures the month's 5 randomly chosen live listings, with each landlord's agreement to the visit (Q-150), and the month's report is kept as VER-007 evidence
Environment: test copy with made-up data; live sample after launch
Evidence-owner: tester (building team) for the test; live sample by product-owner (VER-007)
