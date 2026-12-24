# Data and risk

> Author: system designer. Gate 4 for I-003 (profile: sensitive). Data is
> modelled before storage is chosen. Risks that remain after treatment are
> marked `Residual: yes` with their acceptance owner; only that human
> accepts them, through `pex.sh risk accept`. None is accepted here. The
> requirements' RISK-001 to RISK-020 stay as written; the design-time risks
> below are new (RISK-101 onwards) and each names the requirement risks it
> adds to. The baseline is requirements v013
> (sha256:dfe1fc0720445ac79c088f43e23a09d73e357bcffd3bbbc3d395a4b164d03855);
> every requirement id cited is a v013 node. DEC-008 is decided Option A and
> DEC-009 Option A (direction kept, amendment carried into design, RQ-006
> widened, lone offline renter case named as RISK-119). Q-094 is open and
> non-blocking until Gate 5.

## Data concepts and ownership
Owning capacity for every concept: data-owner (komy), unless noted.
Source of truth: the PostgreSQL database, except media bytes (file store
and video service) and vault documents (sensitive store, ADR-005).

| Concept | Identifier | Key relationships | States | Notes |
| --- | --- | --- | --- | --- |
| Person account | account id (random) | has roles: renter, lister (landlord, agent, caretaker), landlord | active, awaiting approval, approved, refused, removed, deleted | phone number confirmed by code; payout number only on landlord accounts |
| Consent and notice record | consent id | account or tenant permission, notice version, language | given, withdrawn | s.49 consent for listers' ID and property data kept abroad; notice shown to renters and tenants (DEC-008) |
| Registration | registration id | account, documents in the vault, decision by approver or backup | submitted, approved, refused, withdrawn | age tracked in working days (NFR-008) |
| Identity document and proof | vault object id | registration | stored, viewed (logged), deleted | only approver and backup open it (NFR-003) |
| Removed-person marker | keyed scramble of ID type + number | none (cannot be linked back) | kept, deleted after 5 years from removal | ADR-005 |
| Home and listing | listing id | lister account, landlord account, tour, areas, contract version, check history | draft, awaiting landlord, live, in grace, under review, paused by country, hidden, rented, removed, deleted | a rented home needs a new tour to relist (FR-011); tour and listing cannot be removed by the lister while a hold runs |
| Exact address and precise point | vault record keyed by listing id | listing | stored, released to a paying renter, deleted with the listing | general area kept separately |
| Tour, street clip | media id | listing; filming time and location (vault) | uploading, ready, published, removed, deleted | original in the file store; playback copy at the video service |
| Area measurement | area id | listing | camera, measured by hand, with odd-shape note | FR-013 |
| Contract version | contract version id + content hash | listing, reservation (version shown at payment) | draft, attached, superseded | FR-032 |
| Tenant permission | permission id | listing, tenant phone | confirmed, withdrawn | how long kept: Q-055 (still open for that part) |
| Reservation hold | hold id | renter, listing, landlord, flow version | the states of the hold state flow (04-system-design) | one outcome per hold |
| Hold fact log | (hold id, sequence) | hold | append-only | every request, answer, check-in (online or offline), code, signature, report, decision, timer, outage shift, reversal |
| Viewing secret | viewing id | hold, confirmed viewing | issued, expired when the 24 hours for records made without signal end (as moved by outages) | makes the offline time-based codes; deleted with its expiry |
| Deadline | deadline id | hold | pending, fired, cancelled, shifted (pause or outage) | absolute server time |
| Outage window | window id | source (our service, payment provider), start, end, length | recorded, applied | from monitor history and provider health checks; read-only after applied |
| Outcome | hold id (one only) | hold, row (E1 to E24 "ends" rows of v013), strikes, money instruction | recorded, provisional (E5 and E7 until the no-show wait W ends; E13 money for 24 hours), final | never edited once final, except the E24 fraud strike added when fraud is found (rule 4) |
| Money instruction | hold id + kind | outcome, provider transaction ids | queued, waiting (C12 window), sent, confirmed, failed, needs support | idempotency key |
| Payment event | provider event id | collect, late confirmation, reversal | received, re-queried, applied | late confirmations refunded (E16 (a)); reversals end a hold (E16 (b)) |
| Subscription payment | payment id | lister account, month | pending, in grace (7 days), paid, lapsed | FR-003, BR-007 |
| Strike | strike id | person account, hold or decision, row | pending (until W for E7), counting, expired after 12 months | removal at 3; an E24 fraud strike is dated when the fraud is found (C18) |
| Mismatch alert, report, disagreement, data request, reversal check | case id | hold or account | open, decided, defaulted by timer | support owns the decisions; a reversal check changes no fee or strike |
| Reward points | ledger entry id | renter | credited, removed | amounts Q-037 |
| Check-in and in-person code | fact ids in the hold log | hold | recorded with server time, code time if offline, arrival time, location, accuracy, mock-location flag | DEC-006, FR-029 |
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
| Check-in locations, codes, viewing secrets | personal | decide presence rows | the hold's two parties (own record), support in a case; secrets readable by no person |
| Move-in photos | personal | the renter's record of condition | the renter (landlord access waits for Q-035) |
| Holds, outcomes, money instructions, strikes, payment events | restricted business | run the hold, pay, refund, remove | the parties for their own holds; support; komy |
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
  then copied to the video service; areas from the measuring module (with a
  "camera" or "measured by hand" label); check-in location from the phone's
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
- Recovery from a lost period: holds are rebuilt from the provider's
  records and the restored fact log; the restore time is recorded as an
  outage window, so hold deadlines inside it move later (E16 (c)); any hold
  whose state cannot be proved goes to "needs support" and its timers do
  not fire until a person checks it.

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
| Phone app sign-in | account takeover by SIM swap or code theft, then redirecting a payout or approving a listing | device-bound sessions; code re-asked for sensitive actions; payout number change needs the approver's check and a 72-hour wait during which no payout goes to the new number (RISK-103) |
| Phone app actions | tampering with times (phone clock) or locations | server time decides; offline records count only by the other party's time-based code; location with accuracy and mock flag (DEC-006, RISK-104, RISK-115) |
| Offline record to server | replaying an old code, guessing a code, sending a record made elsewhere | codes tied to one viewing and a short time step, issued from a per-viewing secret; a small number of tries per viewing; location still checked; delivery only within 24 hours (RISK-115) |
| Staff website | a support member opens IDs; staff account takeover | IDs only for approver and backup; second factor; every view logged and reviewed by komy |
| Vault | bulk theft of IDs; brute force of the ID marker | separate bucket and keys; view-only, no download; marker keyed with a secret held in the secret service (RISK-106) |
| Webhooks | forged "payment confirmed" or "reversed" | signature check and re-query before acting |
| Uptime monitor | a forged or wrong outage window that moves deadlines | signed history read by the server; windows under 2 minutes ignored; every window shown to komy; windows cannot be edited after applied (RISK-114) |
| Payment instructions | double payout, payout to an agent | idempotency key; payee must be the landlord account's verified number (FR-028, ADR-003) |
| Build and release | a malicious or broken build shipped | builds from the repository only; store account with second factor; release by komy |
| Cloud console | takeover of komy's cloud account | second factor; building team only in the test copy; live access granted and logged |
| Denial of service | floods of requests or reservations | managed rate limits; reservations need a paid fee |
| Repudiation | a party denies acting | every fact in the append-only log with server time, code time and actor |

## Abuse cases
| Abuse | Control |
| --- | --- |
| Finding a home's exact place from travel times (asking many destinations) | travel time for unpaid renters from the general-area point, rounded to 5 minutes, rate-limited (RISK-105) |
| Reading location from video metadata or street clips | metadata not carried into playback copies; street clip still shows the area (RISK-013, residual) |
| Paying to see the exact address, then reversing the payment | the hold ends as E16 (b) with no strike; every reversal gets a support check (Q-098, corner C17), recorded on the renter account; whether the account may reserve again before that check closes is PQ-105 (b) (RISK-116) |
| A lister removing the tour during a hold to avoid a strike | listers cannot remove a tour or listing while a hold runs; only tenant withdrawal or staff removal ends a hold as E24 |
| A tenant withdrawal staged by the lister to escape a hold | E24 refunds the renter; fraud found later gives 1 strike to whoever listed the home (R-33), and forged documents or fraud allow removal at once (FR-031) |
| A renter at a home with signal claiming "no signal" to avoid a verdict | an online check-in is preferred whenever the phone has signal; a record made without signal counts only with the other party's code, so a lone renter cannot use it; the support team sees signal state and arrival time in a disagreement |
| A renter blocking a competitor's home with a hold or a false alert | the fee is at stake (E12, E2); false alerts lose points; repeat false reporters can be removed (R-29) |
| A lister creating fake renters to collect check rewards or fake matches | rewards only for renters with a paid hold and a check-in near the home; one reward per hold; flags for the same device or payout number on both sides |
| Faked check-in with a mock-location app | mock flag recorded (Android, all launch phones); in-person code; disagreement route (RISK-104) |
| Holding back an offline record to see how things go, then sending it | the record counts by its code time, not its arrival, and only if it arrives within 24 hours of the check-in window closing (R-32); facts in between are applied in order; no money or strike moves before those 24 hours end (Q-101) |
| Social engineering of support to open an ID or change a payout number | support cannot do either; approver and backup only, with the logged view and the 72-hour wait |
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
  longer list, and their documents are deleted on the normal schedule.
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
| Timer worker stops | silent for 3 minutes | holds end late | restart; catch-up records the flow's moments | building team on-call, komy |
| Our service down | external monitor, 2 failed one-minute checks | parties cannot act; the month's availability (NFR-011) drops | outage window recorded; deadlines inside it, including the 24 hours for records made without signal, move later by its length (E16 (c)); stored check-ins sent when back | komy, building team on-call |
| Monitor down or wrong | monitor history unreadable for 15 minutes; komy's review of every window | deadlines not shifted, or shifted wrongly | worker resumes on its own health check; a wrong window is corrected only before it is applied (RISK-114) | komy |
| Payment provider down | health query failures, sender failures | payouts and refunds delayed; new reservations fail | provider outage window shifts hold deadlines; retries; reservations disabled with a message; 24-hour alert | support, komy |
| Payment reversed | provider webhook, re-query | money no longer held | E16 (b) if before a final outcome, with a support check case (Q-098); reconciliation case after | support, komy |
| Renter alone with no signal, lister absent | stored check-in without a code arrives; no "I'm here" | records give E5, fee to the landlord, unless the renter disputes | app offers a one-tap disagreement on arrival; support decides in 48 hours or E20 refunds (C22) | renter, support |
| Provider and app disagree on money | daily reconciliation | money with the wrong party | support case; provider correction | komy |
| Database lost or corrupted | health checks | outage | point-in-time restore (RPO 5 minutes, RTO 2 hours), deletion replay, reconciliation, outage window | building team, komy |
| Key service access lost | vault and marker errors | IDs unreadable, marker check fails | provider recovery with komy's owner account; sign-ups paused until restored | komy |
| Text messages not delivered | delivery reports | listers miss requests | push and in-app copies; deadlines unchanged (owner rule) | support |
| Measuring module wrong on a phone model | mismatch reports about size; spike results | wrong sizes shown | server switch to hand measurement for that model | building team |
| Store rejects an update | store review result | fix delayed | server-side switches; previous app version kept working | komy |
| Support team does not decide in time | case age alerts | automatic refunds (E20) | staffing (Q-094) | komy |
| Video service outage | upload and playback errors | tours not playable | retry; listings stay live; originals kept | building team |
| Tours start slowly on Kenyan networks | app timing reports | renters leave | lower starting quality, check the video service's African delivery; alternative video service (ADR-009) | building team |

## Proposed questions
For the lead to record and ask. Answer owner: komy, in the capacity named.
Answered and removed: PQ-87 to PQ-93, PQ-95 to PQ-98 and the requirements'
PQ-100 to PQ-103 (Q-087 to Q-093, Q-095 to Q-103). Recorded and still open,
not re-proposed: Q-094 (support team, approver and backup, whether the
limits run on weekends, who is told of night outages, monthly cost
ceiling; design estimate about USD 90 to 430), non-blocking until Gate 5;
both weekend settings are built and the cost ceiling is marked pending.

| Id | Question | Class | Answer owner | Why it matters |
| --- | --- | --- | --- | --- |
| PQ-104 | Two timing details the v013 rules leave to the design: (a) when a record made without signal arrives late and shows both people were at the viewing, the hold carries on as a normal viewed hold until the 3-day end or, if that is sooner, until 3 hours after the record arrives, so the renter can still record a match; with no verdict by then the landlord gets the fee (E13) (corner C20); (b) fraud found behind a removed tour (E24) can be found at any time while the hold's records are kept, and the one strike to whoever listed is dated, and counts for 12 months, from the day the fraud is found (corner C18). Accept both? | blocking (before design approval) | product-owner | (a) decides whether a renter who had no signal still gets time to say "match" or the fee goes to the landlord; (b) decides when a strike counts toward removal |
| PQ-105 | (a) A lister may offer a viewing time after the hold ends, and if the renter accepts, the hold runs to that time plus 3 hours (E14 (a)); no limit on how far after is set. Once RQ-006 gives the payment company's longest holding time, should such offers be capped (for example at most 7 days after the 3-day end) so the fee is never held longer than the company allows? (b) After a reversed payment, may that renter account reserve again before the support check closes (design default: yes, the check is recorded on the account)? | non-blocking (before design approval) | product-owner | (a) a hold longer than the provider can keep has no safe ending; (b) a control against getting the exact address for free (RISK-116) |

Research for the researcher, widened by DEC-009: **RQ-006** (DEC-003;
timebox 2.5 hours, follow-up to RQ-001; replaces the wording in
03-options). From at least two providers listed in the Central Bank of
Kenya's directory of authorised payment service providers (open the
directory itself), get the provider's own written answer (documentation
page opened in full, or a sales reply) to: (1) can a merchant keep a
collected M-Pesa payment without it being settled to the merchant's own bank
or M-Pesa account for at least 15 days (the flow's longest hold is about 14
days with one rejected alert and one support-team report found false, plus
any outage time, 04-system-design "Longest hold"), what is the provider's
longest holding period, and can a hold be extended by an instruction sent by
software; (2) can it then be paid to a third party's M-Pesa or bank account,
or refunded to the payer, by an instruction sent by software, within 3 days;
(3) where does the money sit meanwhile (provider's trust or client account,
or the merchant's); (4) refund time for a standard M-Pesa payment; (5) can a
monthly subscription be taken by M-Pesa; (6) does the provider confirm a
collected payment, or report that it failed, within 10 minutes, by signed
notice and by a status query (E16 (a)); (7) does the provider tell the
merchant about a reversal of a collected payment, by signed notice and
status query, and for how long after payment a reversal can happen (E16
(b)); (8) does it offer a status page or health query the server can poll
each minute to detect its own outages (E16 (c)). Generic queries only; any
contact with a provider's sales team is made by komy or the lead, not with
project or personal details in research tools. Stop: two authorised
providers answer all eight points from their own material. The answer to
(1) feeds PQ-105 (a); if no provider can hold that long, DEC-003 returns to
komy (sponsor) before a provider is chosen.

Research for the researcher: **RQ-009** (1 hour, with vendor pages allowed
for fetching): (a) Cloud SQL for PostgreSQL in africa-south1 with
point-in-time recovery and backups kept in the region, and its smallest
size price; Cloud Run memory price there; (b) Africa's Talking's official
Kenya rate, processing location and data processing terms; (c) Cloudflare
Stream's storage location and signed-link support; (d) LiveKit Cloud's
production plan price and EU data option. Stop condition: a primary page
for each item.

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
Statement: A payout or refund instruction is lost, repeated, or applied differently by the provider, a late confirmation or reversal is missed, or the provider cannot hold funds as long as the flow's longest hold (about 14 days plus outage time, longer after E14 (a)), cannot confirm within 10 minutes, or does not report reversals, so a renter or landlord is paid wrongly or late.
Likelihood: medium
Impact: high
Treatment: proposed reduce: outbox with idempotency keys, re-query before acting on webhooks, automatic refund of late confirmations, E16 (b) on reversal, daily reconciliation, 24-hour alert inside the 3-day refund limit, sandbox until the lawyer confirms; provider chosen only after written confirmation (DEC-003) of the eight points of the widened RQ-006, including the longest hold, the 10-minute confirmation and reversal notices; a holding limit shorter than the flow's longest hold goes to komy (PQ-105 (a)); acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-103 - Account takeover redirects a payout or approves a listing
Owning-gate: 4
Links: FR-028, FR-021, BR-006
Verification: VER-103
Statement: Someone takes over a landlord's phone number (for example by SIM swap) and changes the payout number or approves a listing made by a scammer.
Likelihood: medium
Impact: high
Treatment: proposed reduce: device-bound sessions, code re-asked for sensitive actions, payout number change checked by the approver and held 72 hours with no payout to the new number, notice to the old number; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-104 - Check-in faked with a mock-location app or a wrong location
Owning-gate: 4
Links: FR-029, BR-008, RISK-018
Verification: VER-104, VER-044
Statement: A renter or lister taps check-in from elsewhere using a location-faking app, or the phone reports a wrong place, so E5, E7 or E13 moves the fee to the wrong party.
Likelihood: medium
Impact: medium
Treatment: proposed reduce: location with accuracy and the Android mock flag recorded (all launch phones are Android, CON-008), distance from SPIKE-003 (DEC-006), in-person code as evidence, the 24-hour wait before money moves (Q-090) with the disagreement route; iPhones, added later, give no mock flag; acceptance is the risk-owner's decision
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
Statement: A Google Play rejection or an account problem delays a fix; a faulty measuring or filming version stays on phones until the next release. When iPhone is added, the hosted build service and Apple's review add the same dependency.
Likelihood: medium
Impact: medium
Treatment: proposed reduce: server switches for measuring and filming, support for the previous app version, forced update for unsafe versions; for iPhone later, a self-hosted Mac build as the fallback route; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-109 - Support time limits missed because nobody is staffed
Owning-gate: 4
Links: BR-008, FR-022, NFR-007, NFR-008, NFR-009, RISK-011
Verification: VER-107, VER-052
Statement: With the support team, approver and backup unnamed (Q-094), alerts, reports and disagreements pass their limits, so renters are refunded automatically (E20) and landlords lose fees they would have kept, and registrations wait past 2 working days.
Likelihood: high
Impact: medium
Treatment: proposed reduce: countdown screens and alerts at 50% and 75% of each limit, both weekend settings built so komy's Q-094 answer is a switch, komy alerted at 20 hours on alerts, the pilot measures workload (VER-033); acceptance is the risk-owner's decision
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

## RISK-111 - The native measuring module is costly to keep working across phones
Owning-gate: 4
Links: FR-013, BR-010, RISK-017
Verification: VER-039, VER-012
Statement: The augmented-reality module needs native code (ARCore now, ARKit with iPhone later, SRC-027); toolkit or phone updates break it, or low-cost Android phones common in Kenya do not support it.
Likelihood: medium
Impact: medium
Treatment: proposed reduce: the module only returns an area or "cannot measure"; hand measurement always available (Q-050); a server switch turns camera measuring off per phone model; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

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
Treatment: proposed reduce: two consecutive failed one-minute checks needed, windows under 2 minutes ignored, our own health check as a fallback, firing held without a fresh good check, every window shown to komy, the automatic disagreement for viewings inside an outage (C21); acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-115 - Offline check-ins are misused or arrive too late
Owning-gate: 4
Links: FR-029, BR-008, RISK-018
Verification: VER-110, VER-044
Statement: A code is guessed or replayed, a record made away from the home is sent later, or a genuine offline record arrives after the 24 hours of R-32 and does not count. (The renter alone with no signal and no lister is RISK-119.)
Likelihood: medium
Impact: medium
Treatment: proposed reduce: codes tied to one viewing and a short time step from a per-viewing secret, limited tries, location still checked, delivery within 24 hours of the check-in window closing (moved by outages) with background retry and a visible deadline on the phone, no money or strike before those 24 hours end (Q-101), automatic disagreement when the viewing falls in a recorded outage; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-116 - A renter reverses the payment after seeing the exact address
Owning-gate: 4
Links: FR-026, FR-021, BR-014, RISK-013
Verification: VER-102
Statement: A renter pays, receives the exact address, then reverses the payment; the hold ends with no fee to the landlord and no strike (E16 (b)), so the address is obtained for free.
Likelihood: medium
Impact: medium
Treatment: proposed reduce: every reversal gets a support check (Q-098) recorded on the account, closed within 48 hours (corner C17); whether the account may reserve again before the check closes is PQ-105 (b); the address is released only after the provider confirms; RQ-006 (7) asks how long after payment a reversal can happen; acceptance is the risk-owner's decision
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
Verification: VER-044, VER-110
Statement: A check-in made without signal counts only with the other party's in-person code (FR-029). A renter who goes to a confirmed viewing where there is no phone signal, and whose lister does not come, has nobody to exchange a code with, so the check-in does not count and the records point to E5: the fee goes to the landlord unless the renter raises a disagreement and the support team decides for them, or does not decide within 48 hours (E20). The renter was there and the lister was not, which on the facts is E7 (refund and lister strike). This follows from the approved requirement, not from DEC-006 (DEC-009).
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

## VER-101 - Timer engine lateness, duplicates and flow versions
Owning-gate: 4
Method: automated test with a controlled clock: stop the worker for 30 minutes and restart, then check every outcome carries the flow's moment; run two workers on the same deadlines and check each fires once; start a hold on flow version 1, deploy version 2 and check it finishes on version 1; check the lateness alert at 2 minutes
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-102 - Money reconciliation and idempotent instructions
Owning-gate: 4
Method: automated test with the payment stand-in sending duplicate, delayed, reordered, forged and reversed webhooks, late confirmations after 10 minutes, and failing payouts; check one payout per hold, re-query before acting, automatic refund of late confirmations, E16 (b) on reversal, the 24-hour alert, and that the daily reconciliation reports each seeded difference
Environment: test copy with made-up data and a payment stand-in; provider sandbox before launch
Evidence-owner: tester (building team)

## VER-103 - Payout number change is checked and held
Owning-gate: 4
Method: automated test: a landlord changes the payout number; no payout goes to the new number for 72 hours or before the approver's check; the old number is told; a session on a new device must pass the code again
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
Method: drill: restore the database to an earlier point in the test copy, time it against 2 hours, replay the deletion log and check that no deleted record returns, record the restore as an outage window and check deadlines inside it moved, then run the provider reconciliation
Environment: test copy with made-up data, every 3 months and before launch
Evidence-owner: data-owner

## VER-107 - Hosting, consent and staffing readiness before real data
Owning-gate: 4
Method: inspection before the pilot: consent and notice screens present in both languages, transfer register complete with each provider's terms, notice to the data protection office sent if required, lawyer's confirmation recorded (Q-015), support team, approver and backup named with the weekend setting chosen (Q-094)
Environment: before any real person's data is collected
Evidence-owner: data-owner

## VER-108 - Release fallbacks
Owning-gate: 4
Method: test: switch camera measuring off for one phone model from the server and check the app falls back to hand measurement without a release; run the previous app version against the current server; trigger the forced-update screen; when iPhone is added, build it once without the hosted build service
Environment: test copy on test phones
Evidence-owner: tester (building team)

## VER-109 - Field procedure for tour start, upload resume and offline check-in on Kenyan 4G
Owning-gate: 4
Method: field procedure that carries out VER-060, VER-058 and part of VER-044 (7), by the person komy has in Kenya, on at least three mid-range Android phones on a 4G connection measured at about 5 megabits per second (Q-102): 20 tour starts per phone timed by the app's report, passing when at least 9 of every 10 start within 5 seconds (NFR-012); a tour and a street clip upload interrupted by turning data off and on resume from where they stopped with no refilming and no duplicate (NFR-013); a check-in with signal off, code exchanged, sent later and counted; and a lone check-in with signal off and no code, which does not count and offers the disagreement (RISK-119)
Environment: test copy with made-up listings, on real phones in Kenya
Evidence-owner: tester (building team)

## VER-110 - Outage shifts and offline check-ins
Owning-gate: 4
Method: automated tests P53 to P55, P59 to P64, P66, P67 and P69 with a controlled clock, the monitor stand-in and the payment stand-in: deadlines inside each window move by its length, including the no-show wait and the 24-hour arrival limit, short windows are ignored, overlaps count once, the worker holds firing without a fresh good check, and the recorded windows feed the month's availability figure (VER-057); offline records count only with a valid code, location and arrival within 24 hours of the check-in window closing (23 hours 59 minutes counts, 24 hours 1 minute does not); no money or strike moves before then; no second renter can reserve during the wait; guessed and replayed codes are refused; a lone record without a code does not count and offers the disagreement
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-111 - Hosting set-up and provider terms
Owning-gate: 4
Method: inspection before the live copy: Cloud SQL for PostgreSQL in africa-south1 with point-in-time recovery, backups located in the region, vault bucket with its own keys, key deletion protection on, marker secret in the secret service, the exit procedure written; RQ-009 results recorded for each bought part's location, terms and price; monthly cost signal working
Environment: live copy before any data
Evidence-owner: data-owner
