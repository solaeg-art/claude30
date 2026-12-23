# Data and risk

> Author: system designer. Gate 4 for I-003 (profile: sensitive). Data is
> modelled before storage is chosen. Risks that remain after treatment are
> marked `Residual: yes` with their acceptance owner; only that human
> accepts them, through `pex.sh risk accept`. The requirements' RISK-001 to
> RISK-020 stay as written; the design-time risks below are new (RISK-101
> onwards) and each names the requirement risks it adds to.

## Data concepts and ownership
Owning capacity for every concept: data-owner (komy), unless noted.
Source of truth: the PostgreSQL database, except media bytes (file store
and video service) and vault documents (sensitive store, ADR-005).

| Concept | Identifier | Key relationships | States | Notes |
| --- | --- | --- | --- | --- |
| Person account | account id (random) | has roles: renter, lister (landlord, agent, caretaker), landlord | active, awaiting approval, approved, refused, removed, deleted | phone number confirmed by code; payout number only on landlord accounts |
| Registration | registration id | account, documents in the vault, decision by approver or backup | submitted, approved, refused, withdrawn | age tracked in working days (NFR-008) |
| Identity document and proof | vault object id | registration | stored, viewed (logged), deleted | only approver and backup open it (NFR-003) |
| Removed-person marker | keyed scramble of ID type + number | none (cannot be linked back) | kept, deleted after 5 years from removal | ADR-005 |
| Home and listing | listing id | lister account, landlord account, tour, areas, contract version, check history | draft, awaiting landlord, live, under review, paused by country, hidden, rented, removed, deleted | a rented home needs a new tour to relist (FR-011) |
| Exact address and precise point | vault record keyed by listing id | listing | stored, released to a paying renter, deleted with the listing | general area kept separately |
| Tour, street clip | media id | listing; filming time and location (server-side) | uploading, ready, published, removed, deleted | metadata stripped before playback |
| Area measurement | area id | listing | camera, measured by hand, with odd-shape note | FR-013 |
| Contract version | contract version id + content hash | listing, reservation (version shown at payment) | draft, attached, superseded | FR-032 |
| Tenant permission | permission id | listing, tenant phone | confirmed, withdrawn | how long kept: Q-055 |
| Reservation hold | hold id | renter, listing, landlord, flow version | the states of the hold state flow (04-system-design) | one outcome per hold |
| Hold fact log | (hold id, sequence) | hold | append-only | every request, answer, check-in, signature, report, decision, timer |
| Deadline | deadline id | hold | pending, fired, cancelled, shifted | absolute server time |
| Outcome | hold id (one only) | hold, row E1 to E23, strikes, money instruction | recorded, final (after the corner C12 window) | never edited (rule 4) |
| Money instruction | hold id + kind | outcome, provider transaction ids | queued, sent, confirmed, failed, needs support | idempotency key |
| Subscription payment | payment id | lister account, month | pending, paid, failed | FR-003 |
| Strike | strike id | person account, hold or decision, row | counting, expired after 12 months | removal at 3 |
| Mismatch alert, report, disagreement, data request | case id | hold or account | open, decided, defaulted by timer | support owns the decisions |
| Reward points | ledger entry id | renter | credited, removed | amounts Q-037 |
| Check-in and in-person code | fact ids in the hold log | hold | recorded with time, location, accuracy, mock-location flag | DEC-006 |
| Move-in photos | media id | renter, tenancy | kept until tenancy end + 1 year | tenancy end date: Q-055 |
| Deletion log entry | entry id | kind, record id, rule, time | append-only | no deleted content |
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
| Tours, clips inside homes | personal (may show belongings), published | show the home | public once live, without location metadata |
| Check-in locations and codes | personal | decide presence rows | the hold's two parties (own record), support in a case |
| Move-in photos | personal | the renter's record of condition | the renter (landlord access waits for Q-035) |
| Holds, outcomes, money instructions, strikes | restricted business | run the hold, pay, refund, remove | the parties for their own holds; support; komy |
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
| Live listing and its media | never deleted while live | none needed |
| Unrented listing, tour, clips, areas, exact address | 6 months after removal or unpaid | deletion log entry; video service delete confirmation |
| Rented home's listing and tour | 1 year after the rented date (R-24) | log entry |
| Lister ID, licence, proofs, letters | while any listing is live; then 1 year after the last ends | vault delete confirmation and log entry |
| Removed-person marker | 5 years after removal (R-23; lawyer to confirm) | log entry |
| Move-in photos | tenancy end + 1 year; never deleted while the end date is unknown (Q-055) | log entry |
| Renter account | 1 year after last use | log entry |
| Strike and mismatch records | 2 years (R-16 pending Q-055) | log entry |
| Payment, refund, dispute and deletion records | not deleted until the legal period is known (CON-005) | none yet |
| Tenant permission record | open (Q-055); kept meanwhile | none yet |

Backups: deleted data stays in database backups until they expire (35
days, see below); the privacy notice says so, and a restore replays the
deletion log before reopening (RISK-110).

Residency: not decided. SRC-029 (low) reads Kenyan law as allowing hosting
outside Kenya with one of the section 48 grounds, consent plus safeguards
for sensitive data (s.49), and a notice to the data protection office; the
in-Kenya copy rule appears not to apply. DEC-008 (data-owner) chooses among
one region abroad, a split with sensitive data in Kenya, or all in Kenya;
the lawyer check (Q-015) stays open. The bought parts (video, text
messages, live calls) are placed under the same rule.

## Lineage and quality
- Origins: account data from the person; documents from the lister's phone
  straight to the vault; tours and areas from the in-app camera and the
  measuring module (with a "camera" or "measured by hand" label); check-in
  location from the phone's location service with its reported accuracy and
  a mock-location flag on Android; money events from the provider's signed
  webhooks, confirmed by re-query; timer events from the server clock.
- Quality rules: tour length 3 to 8 minutes, or up to 12 for more than 4
  bedrooms (NFR-002); every recorded area has a floor area in square metres
  (FR-008); the fee equals the set share of rent (FR-020); a hold has one
  outcome; strikes carry their row; the contract version at payment is
  stored with its content hash (FR-032).
- Reconciliation: daily comparison of money instructions with the
  provider's records (amount, payee, status); weekly comparison of media
  records with the video service (no orphan videos left after deletion);
  monthly guardrail figures recomputed from the fact log.

## Backup, restore and recovery
- Database: managed point-in-time recovery for 7 days and daily snapshots
  kept 35 days, in the same location as the data (DEC-008). **RPO 5
  minutes, RTO 4 hours** (designer proposal; Q-029 asks komy for allowed
  downtime).
- File store and vault: versioning for 7 days so an accidental delete can
  be undone; then permanent deletion. Video service: re-upload is not
  possible (tours are filmed live), so the original file is kept in the file
  store while the listing lives.
- Restore test: a full restore into the test copy every 3 months, timed
  against the RTO, followed by the deletion-log replay and the provider
  reconciliation (VER-106).
- Recovery from a lost period: holds are rebuilt from the provider's
  records and the restored fact log; any hold whose state cannot be proved
  goes to "needs support" and its timers do not fire until a person checks
  it.

## Migration and reconciliation
No existing data: the service is new (greenfield). Migrations are schema
changes only, in two steps (add, then remove), each tested on the test
copy. Moving host later (DEC-008 reversal) is an export and import of
PostgreSQL and the stores with a planned stop of a few hours, followed by
reconciliation of record counts and file checksums. The Qatar repository
starts from a Kenya release with an empty database (DEC-005); no Kenyan
personal data is copied.

## Database selection
Access patterns first: (1) per-hold read-modify-write with strict ordering
and one outcome (CON-007, rule 4); (2) due-deadline scans every minute;
(3) strike counts over 12 months, deletion scans by date, monthly guardrail
counts; (4) listing search by county, area, price and bedrooms; (5)
append-only logs. Needs: serialisable transactions, row locks, time-range
indexes, mature managed backups with point-in-time recovery.

| Criterion | Managed PostgreSQL (chosen) | Document database (managed) | Managed MySQL |
| --- | --- | --- | --- |
| Requirements fit | transactions and row locks give one outcome per hold; skip-locked queries suit the timer worker | transactions limited in size and scope; deadline scans and strike counts need extra indexes or copies (designer background knowledge, unverified) | transactions and locks also fine |
| Access patterns | all five | browsing well, the rest less well | all five |
| Organizational capability | runs in a container in the agent's session for tests; widely known | needs the vendor emulator | runs in a container |
| Operability | point-in-time recovery offered by every large cloud | managed by vendor | point-in-time recovery common |
| Support horizon | long, open source | vendor | long, open source |
| Lock-in | none beyond the host | high | none beyond the host |
| Cost | small instance is enough for the estimated load | lowest at small scale | similar |
| Exit cost | dump and restore to any PostgreSQL host, about 1 to 2 weeks with checks | rewrite of the data layer | dump and restore |

Chosen: managed PostgreSQL, with geographic extensions only if area search
needs them (delegated). Object storage for media and a separate encrypted
store for the vault (ADR-005). Governing decision: DEC-007 (build the core
on managed hosting); location by DEC-008 once decided. The alternative of a
document database is rejected on access pattern (1); MySQL is viable and
second.

## Threat analysis
By trust boundary (04-system-design):

| Boundary | Threat | Control |
| --- | --- | --- |
| Public pages | scraping listings to copy them elsewhere for scams; finding exact homes | rate limits; watermark with listing id on video frames; no exact address or precise point (ADR-005) |
| Phone app sign-in | account takeover by SIM swap or code theft, then redirecting a payout or approving a listing | device-bound sessions; code re-asked for sensitive actions; payout number change needs the approver's check and a 72-hour wait during which no payout goes to the new number (RISK-103) |
| Phone app actions | tampering with times (phone clock) or locations | server time decides; location with accuracy and mock flag; in-person code as evidence (DEC-006, RISK-104) |
| Staff website | a support member opens IDs; staff account takeover | IDs only for approver and backup; second factor; every view logged and reviewed by komy |
| Vault | bulk theft of IDs; brute force of the ID marker | separate keys; view-only, no download; marker keyed with a secret held in the key service (RISK-106) |
| Webhooks | forged "payment confirmed" | signature check and re-query before acting |
| Payment instructions | double payout, payout to an agent | idempotency key; payee must be the landlord account's verified number (FR-028, ADR-003) |
| Build and release | a malicious or broken build shipped | builds from the repository only; store accounts with second factor; release by komy |
| Denial of service | floods of requests or reservations | managed rate limits; reservations need a paid fee |
| Repudiation | a party denies acting | every fact in the append-only log with server time and actor |

## Abuse cases
| Abuse | Control |
| --- | --- |
| Finding a home's exact place from travel times (asking many destinations) | travel time for unpaid renters from the general-area point, rounded to 5 minutes, rate-limited (RISK-105) |
| Reading location from video metadata or street clips | metadata stripped; street clip still shows the area (RISK-013, residual) |
| A renter blocking a competitor's home with a hold or a false alert | the fee is at stake (E12, E2); false alerts lose points; repeat false reporters can be removed (R-29) |
| A lister creating fake renters to collect check rewards or fake matches | rewards only for renters with a paid hold and a check-in near the home; one reward per hold; flags for the same device or payout number on both sides |
| Faked check-in with a mock-location app | mock flag recorded; in-person code; disagreement route (RISK-104) |
| Social engineering of support to open an ID or change a payout number | support cannot do either; approver and backup only, with the logged view and the 72-hour wait |
| Silent-lister trap: a renter's false report to force E9 (b) | the lister is asked at once by push and text (corner 3) and has 48 hours; renter's report found false is E19 (RISK-019) |
| Mass sign-up with stolen IDs | approver review; marker check; phone code |
| Spamming tenants with permission codes | codes only from a lister's registered listing, rate-limited per phone number |

## Privacy
- Personal data: listed in the classification table. Minimised: renters
  give name and phone only (BR-005); tenants give only a phone number; the
  approver sees IDs, nobody else; exact addresses are released only on
  payment; logs carry ids only.
- Lawful basis (for the lawyer to confirm, Q-015): performance of the
  rental and reservation service for renters and listers; consent for the
  tenant's filming permission (FR-035); consent for transfer of sensitive
  data abroad if DEC-008 Option A is chosen (s.49, SRC-029); legal duty for
  payment records (CON-005).
- Notices: a privacy notice in both languages at sign-up and in the app,
  saying what is kept, where it is hosted, for how long, and that backups
  keep deleted data up to 35 days.
- Subject requests: the support desk records each request and its 14-day
  clock (NFR-010); see and correct through the app where possible; delete
  through the deletion job, except records the law requires to keep, which
  the answer names.
- Impact assessment: the designer recommends a data protection impact
  assessment before real data, done with a Kenyan data protection
  specialist (human specialist recommended; Q-015), because IDs, home
  videos and location are processed at scale.
- Breach: a written procedure with the 72-hour notice (NFR-004); the drill
  (VER-026) before launch.

## Compliance
The data handling policy lists no compliance framework (Compliance-
frameworks: none), so no framework's controls are claimed. The legal duties
in the requirements still apply and are designed for, each to be confirmed
by a Kenyan lawyer (Q-015): Data Protection Act 2019 (CON-002, CON-006,
transfer rules per SRC-029, DEC-008), consumer wording (CON-003, the
warning screens of corner 4), payment authorisation (CON-004, RISK-004,
DEC-003), estate-agent exposure (RISK-005), record keeping (CON-005).
Qatar is not researched (RISK-010). App store rules: purpose strings for
camera and location, and an alternative when location is refused (SRC-027);
for check-in the alternative is the disagreement route, since location is
komy's proof (Q-057).

## Failure modes
| Failure | Detection | Impact | Recovery | Who is told |
| --- | --- | --- | --- | --- |
| Timer worker stops | silent for 3 minutes | holds end late | restart; catch-up records the flow's moments | building team on-call, komy |
| Payment provider down | sender failures, provider status | payouts and refunds delayed; new reservations fail | retries; reservations disabled with a message; 24-hour alert | support, komy |
| Provider and app disagree on money | daily reconciliation | money with the wrong party | support case; provider correction | komy |
| Database lost or corrupted | health checks | outage | point-in-time restore (RPO 5 minutes, RTO 4 hours), deletion replay, reconciliation | building team, komy |
| Text messages not delivered | delivery reports | listers miss requests | push and in-app copies; deadlines unchanged (owner rule) | support |
| Measuring module wrong on a phone model | mismatch reports about size; spike results | wrong sizes shown | server switch to hand measurement for that model | building team |
| Store rejects an update | store review result | fix delayed | server-side switches; previous app version kept working | komy |
| Support team does not decide in time | case age alerts | automatic refunds (E20) | staffing (Q-012) | komy |
| Video service outage | upload and playback errors | listings without tours playable | retry; listings stay live | building team |
| Our service down during a hold deadline | uptime monitor | a party could not act in time | open: Q-043 | komy |

## Proposed questions
For the lead to record and ask. Answer owner: komy, in the capacity named.

| Id | Question | Class | Answer owner | Why it matters |
| --- | --- | --- | --- | --- |
| PQ-87 | DEC-008: where may personal data be hosted (one region abroad with consent, safeguards and a notice to the office; ID and address data kept in Kenya; or everything in Kenya)? | blocking (before design approval) | data-owner | stores, backups, consent screens and providers depend on it |
| PQ-88 | Q-080 corner 3: may the app ask the lister automatically, on the support team's behalf, the moment a report is made (so a silent lister always gets the E9 (b) strike)? | blocking (before design approval) | product-owner | decides whether a silent lister gets a strike |
| PQ-89 | Q-080 corner 5: while a report is checked, is signing paused (a refund is possible if the report is true or the check runs late), or does a completed signing end the hold and close the report? | blocking (before design approval) | product-owner | decides who gets the fee on a signed deal |
| PQ-90 | New corner C12: should money wait 24 hours after a row decided from check-in records, so a disagreement can still change it (landlord paid up to 24 hours later than "at once")? | blocking (before design approval) | product-owner | changes when the landlord is paid; without it, a later disagreement cannot move money |
| PQ-91 | Q-080, other corners: do you accept the viewing buffer of 3 hours and the answers to corners 1, 2, 4, 6 to 10 and C11, C14 to C16 as written in 04-system-design? | non-blocking (before design approval) | architect | settles timing without changing money or strikes |
| PQ-92 | Q-055 parts the flow needs now: R-20 (a mismatch alert not decided in 24 hours refunds the renter?), what happens to a hold when the tour is removed, and whether E15 also applies when the agent or caretaker who listed is removed | blocking (before design approval for those paths; they stay out of the build until answered) | product-owner | three hold paths have no outcome (C13, C18, C19) |
| PQ-93 | Q-043 proposed answers: (a) a payment not confirmed within 10 minutes is shown as failed and a late confirmation is refunded automatically; (b) a payment reversed during a hold sends the hold to the support team, which ends it as a refund with no strike; (c) when our service or the payment provider is down, every hold deadline falling inside the outage moves later by the outage time (a new extension, so only with your agreement); (d) a lister subscription has 7 days' grace before listings stop | blocking for path P50; non-blocking otherwise | product-owner | E16 and the subscription grace stay out of the build until answered |
| PQ-94 | Q-012 specifics: who is the support team, the registration approver and the backup; do the 24-hour, 48-hour and 3-day limits run on weekends; who is told when the site is down at night; and what monthly ceiling for hosting, text messages, video and builds? | non-blocking (before slicing) | sponsor | missed limits refund renters automatically; costs need an owner |
| PQ-95 | Q-029 proposed targets: the app available 99.5% of each month; a tour starts playing within 5 seconds on a typical 4G phone; uploads resume after a lost signal; should a check-in made without signal, sent later with the in-person code, count? | non-blocking (before design approval) | product-owner | sets recovery time, upload design and the check-in rule |
| PQ-96 | Q-085: iPhone at launch, or Android first? | non-blocking (before design approval) | product-owner | iPhone adds the Apple account, the hosted build service and iPhone test phones; the design supports both |

Research for the researcher: **RQ-007** (1.5 hours): for the large cloud
providers and at least one Kenyan host, which regions offer managed
containers, managed PostgreSQL with point-in-time recovery, object storage
and a key service, and the monthly price for the sizes in "Capacity".
**RQ-008** (1 hour): where text-message, video, live-call and push
providers that serve Kenya process data, and their prices.

## RISK-101 - Hold timers fire late, twice, or on a wrong clock
Owning-gate: 4
Links: BR-008, FR-020, FR-021, NFR-001, CON-007, RISK-020
Verification: VER-101, VER-056
Statement: The timer worker stops, runs late, or two workers process the same deadline, so a hold ends at the wrong moment or in the wrong row, moving money to the wrong party.
Likelihood: low
Impact: high
Treatment: proposed reduce: server clock only, one transaction per hold change with a row lock, skip-locked deadline claims, outcomes stamped with the flow's moment not the processing moment, 2-minute lateness alert, path tests with a controlled clock; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-102 - Money held by the provider and the app's records disagree
Owning-gate: 4
Links: BR-008, FR-021, CON-004, RISK-004
Verification: VER-102, VER-048
Statement: A payout or refund instruction is lost, repeated, or applied differently by the provider, or the provider cannot hold funds as DEC-003 needs, so a renter or landlord is paid wrongly or late.
Likelihood: medium
Impact: high
Treatment: proposed reduce: outbox with idempotency keys, re-query before acting on webhooks, daily reconciliation, 24-hour alert inside the 3-day refund limit, sandbox until the lawyer confirms; provider chosen only after written confirmation (DEC-003); acceptance is the risk-owner's decision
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
Treatment: proposed reduce: location with accuracy and Android mock flag recorded, distance from SPIKE-003 (DEC-006), in-person code as evidence, disagreement route with the corner C12 wait before money moves; iPhone gives no mock flag; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-105 - A home's exact place is worked out before payment
Owning-gate: 4
Links: FR-026, FR-015, BR-014, RISK-013
Verification: VER-105, VER-035
Statement: Travel times from many destinations, video metadata, or the street clip let someone find an occupied home's exact place without paying.
Likelihood: medium
Impact: medium
Treatment: proposed reduce: travel time from the general-area point, rounded and rate-limited; metadata stripped; exact point only in the vault; the street clip can still show the area, which stays a residual of RISK-013; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-106 - ID documents or the ID marker exposed
Owning-gate: 4
Links: FR-025, FR-024, BR-014, NFR-003, RISK-007
Verification: VER-025, VER-041
Statement: The vault is breached, an approver's account is taken over, or the key behind the removed-person marker leaks, which would let ID numbers be recovered by trying all numbers.
Likelihood: low
Impact: high
Treatment: proposed reduce: separate vault keys, view-only access for two named people with second factor and logged views, marker made with a secret key held in the key service and never exported; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-107 - Hosting location found unlawful or needing approval
Owning-gate: 4
Links: BR-014, FR-025, CON-002, RISK-006
Verification: VER-027, VER-107
Statement: The location chosen in DEC-008 needs consent, safeguards or a notice the app does not yet have, or the lawyer finds ID and property data must stay in Kenya, forcing a move before or after launch (SRC-029, low).
Likelihood: medium
Impact: medium
Treatment: proposed reduce: portable storage (standard PostgreSQL and object storage), consent and notice screens, notice to the office before launch, no real data before the lawyer check; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-108 - Releases depend on stores and a hosted build service, and phone apps cannot be rolled back
Owning-gate: 4
Links: FR-005, FR-013, BR-009
Verification: VER-108
Statement: A store rejection, an account problem or a build-service outage delays a fix; a faulty measuring or filming version stays on phones until the next release.
Likelihood: medium
Impact: medium
Treatment: proposed reduce: server switches for measuring and filming, support for the previous app version, forced update for unsafe versions, a self-hosted Mac build as the fallback route; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-109 - Support time limits missed because nobody is staffed
Owning-gate: 4
Links: BR-008, FR-022, NFR-007, NFR-008, NFR-009, RISK-011
Verification: VER-107, VER-052
Statement: With the support team, approver and backup unnamed (Q-012), alerts, reports and disagreements pass their limits, so renters are refunded automatically (E20) and landlords lose fees they would have kept, and registrations wait past 2 working days.
Likelihood: high
Impact: medium
Treatment: proposed reduce: countdown screens and alerts at 50% and 75% of each limit, weekend cover decision (PQ-94), the pilot measures workload (VER-033); acceptance is the risk-owner's decision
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
Statement: The augmented-reality module needs native code for Android and iPhone (SRC-027); toolkit or phone updates break it, or low-cost phones common in Kenya do not support it.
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

## VER-101 - Timer engine lateness, duplicates and flow versions
Owning-gate: 4
Method: automated test with a controlled clock: stop the worker for 30 minutes and restart, then check every outcome carries the flow's moment; run two workers on the same deadlines and check each fires once; start a hold on flow version 1, deploy version 2 and check it finishes on version 1; check the lateness alert at 2 minutes
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-102 - Money reconciliation and idempotent instructions
Owning-gate: 4
Method: automated test with the payment stand-in sending duplicate, delayed, reordered and forged webhooks and failing payouts; check one payout per hold, re-query before acting, the 24-hour alert, and that the daily reconciliation reports each seeded difference
Environment: test copy with made-up data and a payment stand-in; provider sandbox before launch
Evidence-owner: tester (building team)

## VER-103 - Payout number change is checked and held
Owning-gate: 4
Method: automated test: a landlord changes the payout number; no payout goes to the new number for 72 hours or before the approver's check; the old number is told; a session on a new device must pass the code again
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-104 - Mock location and check-in evidence
Owning-gate: 4
Method: automated test with simulated locations and the mock flag; manual test on a real Android phone with a location-faking app; check the flag, accuracy and in-person code are stored and shown to support, and that a missing code changes no row
Environment: test copy with made-up data on test phones
Evidence-owner: tester (building team)

## VER-105 - Exact place not derivable before payment
Owning-gate: 4
Method: automated test asking travel times from 50 destinations around a test listing as an unpaid renter and checking the exact point cannot be estimated closer than the general-area size; check video files served have no location metadata; inspection of every public response field
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-106 - Restore drill with deletion replay
Owning-gate: 4
Method: drill: restore the database to an earlier point in the test copy, time it against 4 hours, replay the deletion log and check that no deleted record returns, then run the provider reconciliation
Environment: test copy with made-up data, every 3 months and before launch
Evidence-owner: data-owner

## VER-107 - Hosting, consent and staffing readiness before real data
Owning-gate: 4
Method: inspection before the pilot: DEC-008 decided, consent and notice screens present in both languages, notice to the data protection office sent if required, provider safeguard terms on file, lawyer's confirmation recorded (Q-015), support team, approver and backup named with weekend cover (PQ-94)
Environment: before any real person's data is collected
Evidence-owner: data-owner

## VER-108 - Release fallbacks
Owning-gate: 4
Method: test: switch camera measuring off for one phone model from the server and check the app falls back to hand measurement without a release; run the previous app version against the current server; trigger the forced-update screen; build the iPhone app once without the hosted build service
Environment: test copy on test phones
Evidence-owner: tester (building team)
