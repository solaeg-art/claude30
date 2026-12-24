# System design

> Author: system designer. Gate 4 for I-003, Kenya build first, from the
> approved requirements baseline v013
> (sha256:dfe1fc0720445ac79c088f43e23a09d73e357bcffd3bbbc3d395a4b164d03855,
> approved by komy as product-owner on 2026-12-24) and the decided records
> DEC-001, DEC-003, DEC-004, DEC-005, DEC-006, DEC-007, DEC-008 and DEC-009
> (DEC-002 superseded by DEC-007). DEC-008 is decided Option A: one region
> abroad with safeguards, consent and notice, a Kenyan lawyer confirming
> before any real data. DEC-009 is decided Option A: the Gate 3 direction
> stands and the v013 amendment is carried into this design, with the
> conditions listed under "Decided direction" below. The owner answers that
> v013 takes in (Q-088 to Q-093, Q-095 to Q-103, SRC-032, SRC-034 to SRC-036)
> are applied through the requirements, and every requirement id cited here
> is a node of v013. komy's design answers Q-104 and Q-105 (SRC-037) are
> applied to corners C18, C20 and C23; Q-105 (b) needs a rule v013 does not
> hold and is not designed here (corner C17). Q-094 (support staff, weekends, cost ceiling) is open and
> non-blocking until Gate 5; the design works for either weekend answer and
> the cost ceiling is marked pending. No human decision is filled here.
> Diagrams are mermaid (`.discovery/pex.config` diagram_format). ADRs are in
> `drafts/adr/`.
>
> Evidence note. Statements marked "designer background knowledge,
> unverified" are not evidence; each one is either covered by a proposed
> research question (RQ-009) or is a choice the reviewer can test by
> inspection. Numbers marked "designer estimate" are sizing guesses, not
> requirements. Vendor prices come from SRC-030 and SRC-031 (both low: search
> snippets, primary pages not opened) and must be re-checked in each vendor's
> calculator before komy commits money.

## In plain words, for komy
- **What gets built.** One Android phone app at launch (iPhone later, CON-008)
  used by renters and listers; public web pages for browsing and shared
  links; a staff website for the support team and the registration
  approver; and one server program with one database that decides every
  hold, timer, strike and payment instruction. The server's clock decides,
  never a phone's.
- **Where it runs.** Google Cloud's Johannesburg region (South Africa), the
  nearest large cloud to Kenya; no large cloud has a region in Kenya today
  (SRC-030). This follows your DEC-008 choice. If one check fails (that
  Google's managed database is offered there), the same design moves to
  Amazon's Cape Town region instead (ADR-008).
- **What is bought.** The payment company that holds fees (DEC-003), a
  Kenyan text-message company (Africa's Talking), Cloudflare Stream for tour
  videos, LiveKit for live video calls (data kept in the EU), Google's free
  push service for Android, and a maps service (to be picked by the
  building team). Each sits behind one narrow connection so it can be
  swapped (ADR-009).
- **What it may cost.** Designer estimate, low confidence: about USD 90 to
  430 a month for hosting and bought parts at launch-to-target volumes, plus
  one-time fees of about USD 125 to 160; payment fees, maps and people are
  extra. Your monthly ceiling is still open (Q-094).
- **The hold.** Your end states and time limits (requirements v013, "Hold
  end states") are one step-by-step flow ("Hold state flow" below) with one
  automated test per path. Applied: the lister is asked automatically the
  moment a report is made; both signing during a report completes the deal;
  landlord money waits 24 hours after a check-in-decided row; an alert
  undecided in 24 hours refunds (E20); a removed tour refunds (E24), and
  fraud found behind it later gives one strike only to whoever listed the
  home; removal of the listing agent or caretaker refunds (E15); a payment
  not confirmed in 10 minutes starts no hold and a late confirmation is
  refunded (E16 (a)); a reversal ends the hold with no strike and a support
  check (E16 (b)); deadlines inside an outage move later (E16 (c)); listers
  get 7 days' grace and the 6-month deletion clock starts after it; a
  check-in made without signal counts if it carries the in-person code and
  arrives within 24 hours of the check-in window closing; until those 24
  hours end, a no-show (E5 or E7) is not final, no money or strike moves,
  and the home stays held for the renter.
- **Your answers applied (Q-104, Q-105).** A renter whose late check-in
  shows both people were there keeps the home until the 3-day end or 3
  hours after the record arrives, whichever is later; a fraud strike behind a
  removed tour is dated the day the fraud is found; a lister may offer a
  viewing after the hold only up to a cap, whose number is set once the
  payment company says how long it can hold a fee (RQ-006).
- **What still needs you.** (1) The cap's number, once RQ-006 answers.
  (2) Your answer that a renter whose payment was reversed cannot reserve
  again until the support check closes is a new rule: the approved
  requirements say anyone with an account may reserve (BR-005, BR-011), so
  it needs a small requirements amendment before it can be built. One case
  stays a risk for you as risk-owner to accept or not: a renter alone at a home with no signal, whose lister does not come,
  cannot get a counting check-in, so the records point to the fee going to
  the landlord unless the renter disputes it (RISK-119).

## Decided direction (DEC-009)
DEC-009 Option A keeps DEC-001 and DEC-003 to DEC-008 as decided. Its
conditions, and where this design meets them:

| Condition (DEC-009 Option A) | Where met |
| --- | --- |
| The phone app launches on Android only, iPhone later (CON-008); DEC-001's "Android and iPhone" now reads "Android at launch" | Containers, Deployment, Rollout step 7, ADR-004; VER-059 |
| The in-person code makes a check-in made without signal count (FR-029), and a missing code still counts against no one who checked in online (DEC-006) | "Offline check-in" below, ADR-006; paths P49, P59 to P61 |
| RQ-006 asks the provider about confirming or failing a payment within 10 minutes, reversal notices, and the flow's longest hold plus outage time instead of "about 8 days" | "Longest hold" below; RQ-006 in 05-data-and-risk; ADR-003 |
| The lone offline renter case is named as a residual risk with its acceptance owner | RISK-119 (risk-owner) in 05-data-and-risk; corner C22; path P69 |
| DEC-001 is shown to komy again if SPIKE-002 (web pages on Android) passes | Rollout step 3 |

## System context
Actors: renter (browses without an account, reserves with name and phone),
lister (landlord listing their own home, or an agent or caretaker), landlord
account (approves listings made for them, signs, receives the fee), tenant
of an occupied home (confirms filming permission by phone code), support
team member, registration approver and one named backup, komy as owner (lifts
the guardrail pause, reads monthly reports). Visitors and shared-link
recipients reach only public pages.

External systems (all bought, each behind one narrow connection, DEC-007,
ADR-009): licensed payment provider (DEC-003), text-message provider
(Africa's Talking), push service (Firebase Cloud Messaging for Android;
Apple's service when iPhone is added), video storage and playback
(Cloudflare Stream), live video calls (LiveKit Cloud, EU data location),
maps and travel time (provider delegated), error and uptime monitoring
(delegated, one-minute external checks required), Google Play (Android);
the hosted iPhone build service and Apple's store only once iPhone starts
(DEC-001, CON-008), and cloud hosting in Google Cloud africa-south1 (DEC-008,
ADR-008).

The boundary: everything that decides an outcome (hold state, strikes,
removal, deletion schedule, guardrail pause, outage windows, who may open an
ID) is inside the server. Outside parties only carry messages, store or play
media, report uptime, or move money on the server's instruction.

```mermaid
flowchart LR
  R[Renter Android app] --> API
  L[Lister and landlord Android app] --> API
  T[Tenant: phone code by SMS] --> SMS
  V[Visitor browser: public pages] --> WEB
  S[Support, approver, backup: staff website] --> STAFF
  subgraph GCP[Google Cloud africa-south1, Johannesburg]
    API[App interface]
    WEB[Public pages]
    STAFF[Staff interface]
    CORE[Core: listings, holds, strikes, deletion, guardrail, outage log]
    TIMER[Timer worker]
    DB[(Cloud SQL for PostgreSQL)]
    FILES[(File store: tour originals, photos)]
    VAULT[(Sensitive store: IDs, proofs, exact addresses)]
    KMS[Key and secret service]
  end
  API --> CORE
  WEB --> CORE
  STAFF --> CORE
  TIMER --> CORE
  CORE --> DB
  CORE --> FILES
  CORE --> VAULT
  CORE --> KMS
  CORE --> PAY[Licensed payment provider, Kenya]
  PAY -. payment events .-> API
  CORE --> SMS[Africa's Talking text messages]
  CORE --> PUSH[Firebase Cloud Messaging]
  CORE --> VID[Cloudflare Stream]
  R --> VID
  R --> CALL[LiveKit Cloud, EU]
  L --> CALL
  CORE --> MAPS[Maps and travel time]
  MON[External uptime monitor] -. one-minute checks .-> API
  MON -. check history .-> CORE
  PLAY[Google Play] -. ships .-> R
```

## Containers and boundaries
| Unit | Responsibility | Owner (run) | Owner (code) |
| --- | --- | --- | --- |
| Phone app (one codebase, renter and lister roles; Android only at launch, CON-008) | Browse, reserve, request and answer viewings, check in with location and the in-person code (DEC-006), store a check-in made without signal and send it later (FR-029), record match or mismatch, sign, move-in photos; listers: guided listing, in-app-only filming, room measuring (DEC-004), contract attach, answer questions and reports | komy (store account) | building team |
| Measuring module inside the phone app | Native code using ARCore on Android (ARKit added with iPhone later, SRC-027); returns a floor area or "cannot measure", never a guess (Q-082) | building team | building team |
| Public pages | Server-rendered listing and search pages for visitors and shared links; never show an exact address or precise location (FR-026) | komy | building team |
| Staff website | Support desk (alerts, reports, disagreements, data requests, needs-support holds), registration queue and ID viewer for the approver and backup only, guardrail report and pause control for komy | komy | building team |
| Server program (modular monolith, ADR-001) | Modules: accounts and roles, listings and media records, registration, holds (state flow, ADR-002), viewings and check-in, strikes and removal, payments connection (ADR-003), notifications, deletion schedule, guardrail report, data requests, outage log, country settings (ADR-007) | komy (hosting) | building team |
| Timer worker (same program, separate always-on process) | Every minute: loads due deadlines and feeds them to the hold flow as clock events, only while the service is confirmed up (see outages); sends reminders; runs the deletion schedule nightly | komy | building team |
| Cloud SQL for PostgreSQL | Source of truth for every record except media bytes and vault documents | komy | building team |
| File store (Cloud Storage bucket) | Tour and clip originals (kept while the listing lives, the exit path for the video service), move-in photos, tape photos | komy | building team |
| Sensitive store (vault, ADR-005; separate bucket and keys) | ID copies, licences, ownership proofs, landlord letters, exact addresses, precise coordinates, filming location stamps | komy (data-owner) | building team |

Contracts between units are owned by the building team and versioned:
the phone app talks to the server through one versioned interface
(`/v1`, with the server supporting the current and previous app version,
see Rollback); the public pages and staff website are served by the server
itself, so they change together with it.

## Integrations and public contracts
| Contract | Direction and protocol | What crosses | Versioning and owner | Stand-in for tests |
| --- | --- | --- | --- | --- |
| App interface | phone app to server, HTTPS with JSON | everything the app does; never an exact address before payment, never an ID document | `/v1` path, additive changes only within a version; building team | test copy of the server |
| Payment port (ADR-003) | server to provider over HTTPS; provider to server by signed webhooks | collect (mobile-money prompt), status query, hold, pay to landlord's own account, refund, subscription charge, health query each minute; each instruction carries an idempotency key | one adapter per provider; provider chosen after RQ-006 and DEC-003's written confirmation; sponsor owns the commercial contract | payment stand-in that can succeed, fail, delay, duplicate, reverse and go down |
| Text messages (Africa's Talking, ADR-009) | server to provider, HTTPS | one-time codes, deadline reminders, the report request to a lister; registered sender name | adapter; provider swap is one module | stand-in that records messages |
| Push (Firebase Cloud Messaging, ADR-009) | server to push service, HTTPS | deadline reminders with no personal detail in the message body | adapter | stand-in |
| Media upload | phone uploads the original to the file store with a one-time resumable upload ticket from the server | tour and clip originals; resumes after lost signal from the last confirmed chunk, one ticket per media id so a resend never makes a second tour (NFR-013) | building team | local object store |
| Video (Cloudflare Stream, ADR-009) | server sends the original from the file store; playback by signed, time-limited links with adaptive streaming | tour and clip videos; location and device metadata are not carried into playback copies (the stamp is kept server-side in the vault, FR-005) | adapter; the original stays in our file store so a provider change is a re-upload | stand-in |
| Live calls (LiveKit Cloud, EU project data, ADR-009) | both phones join a room the server opens with short-lived tokens | live audio and video, not recorded until Q-027 says so | adapter | stand-in |
| Maps and travel time | server to maps service | for an unpaid renter, travel time is computed from the listing's general-area point, never the exact point (FR-015, ADR-005) | adapter; provider delegated | stand-in with fixed answers |
| Uptime monitor | monitor checks the app interface health address every minute from outside; server reads the check history | check results only, no personal data | adapter; monitor delegated | stand-in that can report failed checks |
| Store release | build pipeline to Google Play | app binaries only, no user data | komy holds the account (Google USD 25 once, SRC-027); Apple (USD 99 a year) and the hosted iPhone build service only when iPhone starts | not applicable to runtime |

Every bought part sits behind an adapter in the server, so a change of
provider touches one module (DEC-007 Option A).

## Deployment
- Environments: **local** (agent cloud Linux session: server, PostgreSQL in
  a container, all stand-ins, controlled clock), **test copy** (hosted in the
  same region, made-up data only, payment provider's sandbox, used for
  real-phone checks), **live Kenya**. Qatar gets its own copy of all three
  later, in a region chosen for Qatar then (DEC-005, ADR-007).
- Hosting (ADR-001, ADR-008): Google Cloud region africa-south1
  (Johannesburg). The server program runs as two services from one
  container image on Cloud Run: the request service (scales with load, at
  least one instance kept warm) and the timer worker (exactly one always-on
  instance). Cloud SQL for PostgreSQL, single zone, with point-in-time
  recovery and backups pinned to the same region. Cloud Storage buckets for
  the file store and the vault, in the same region. Cloud KMS keys and
  Secret Manager in the same region (SRC-030 Q8: key material stays in the
  selected region). Condition: RQ-009 confirms Cloud SQL for PostgreSQL and
  in-region backups in africa-south1; otherwise the same shape is built on
  AWS Cape Town (ADR-008).
- Network: only the server's HTTPS entry is public; the database and stores
  accept connections only from the server's identity; staff website on its
  own host name, behind sign-in with a second factor.
- Secrets (provider keys, signing keys, the ID-marker secret) live in the
  secret service, encrypted by the key service, never in the repository or
  in any artifact (data handling policy).
- Phone app: Android build on Linux in the agent session, released through
  komy's Google Play account; the launch release is Android only and every
  launch test that touches the phone app runs on Android phones (CON-008,
  VER-059). iPhone later through the hosted build service (SRC-027);
  nothing in the design blocks it (ADR-004).

## Trust boundaries
| Crossing | Who is on the far side | Authentication | Authorisation |
| --- | --- | --- | --- |
| Internet to public pages | anyone | none | read-only published listings, general area only; rate limits per address |
| Phone app to app interface | renter, lister, landlord | phone number confirmed by text-message code, then a device-bound session (refresh token tied to the install); sensitive actions (payout number change, landlord approval, signing) ask the code again | role and ownership checks on every call: a renter acts only on their own hold; the account that listed acts on its listing; only the landlord account signs and approves (FR-023, FR-028); a lister cannot remove a tour or listing while a hold on it is running |
| Phone app offline record to server | renter or lister, sent later | the same session; the record carries the other party's in-person code | counted only under the offline check-in rule below; otherwise kept as evidence |
| Staff website to staff interface | support team, approver, backup, komy | named staff accounts, password plus second factor, short sessions | support: alerts, reports, disagreements, data requests, needs-support holds; approver and backup only: registration decisions and the ID viewer (NFR-003); komy only: guardrail pause lift; every action logged with who and when |
| Server to sensitive store | server only | workload identity | ID documents released only to an approver or backup session, view-only, each view logged (ADR-005) |
| Provider webhooks to server | payment, text, video providers | provider signature checked; unknown or unsigned calls refused | a webhook can only report a fact; the server re-queries the provider before acting on money events (ADR-003) |
| Uptime monitor to server | monitor vendor | signed history read with a monitor key | can only add outage windows; a window shorter than 2 minutes is ignored; every window is shown to komy |
| Server to payment provider | provider | provider keys from the secret service | the server only instructs payouts to the landlord account's verified payout number |
| Cloud console | komy, building team on-call | Google accounts with second factor | komy holds owner rights; the building team works in the test copy; live access is granted by komy and logged |

## Runtime flows
Normal flows (each also has its failure flow in the next section):

1. **Lister registration.** Sign-up with phone code, role, ID and proof
   uploaded straight to the sensitive store; a consent screen for keeping
   ID and property data in South Africa (DEC-008, s.49 per SRC-029) comes
   before the upload; registration queue shows age in working days
   (NFR-008); approver or backup views and decides; a sign-up whose ID
   number matches a removed person's marker is refused before any upload
   (FR-025, FR-031).
2. **Listing.** Guided steps in order (FR-004); tenant permission code for
   occupied homes with the hosting notice (FR-035); in-app filming with live
   camera only, 3 to 8 or up to 12 minutes, kept inside the app's private
   storage until uploaded, never offered from the gallery (FR-005, NFR-002);
   resumable upload to the file store; measuring each area or "cannot
   measure" then hand size (FR-013); contract attached (FR-032); landlord
   approval for agent or caretaker listings (FR-028); publish only with a
   subscription in good standing or inside its 7-day grace, and no country
   pause (FR-003, FR-034, Q-093).
3. **Reserve.** Renter account (name, phone, hosting notice); full contract
   shown; the pay button sends a collect instruction; the renter sees
   "waiting for M-Pesa confirmation"; the hold starts only when the provider
   confirms the payment within 10 minutes (time T0, server clock); the exact
   address is then released to that renter (FR-026). No confirmation in 10
   minutes: shown as failed, the home stays free; a confirmation that
   arrives later is refunded automatically and starts no hold (E16 (a),
   BR-008).
4. **Hold.** The hold state flow below decides every step and end.
5. **Payment outcome.** When a row ends the hold, the server writes one
   outcome record and one money instruction in the same database
   transaction; the sender delivers it to the provider (ADR-003) at the
   moment the flow gives (for E5 and E7, when the 24-hour wait for records
   made without signal closes and the row becomes final; for E13, 24 hours
   after the hold end; corner C12). Refunds are confirmed within 3 days of
   the row being recorded, and for E7 within 3 days of it becoming final
   (NFR-006, rule 4 of "Hold end states").
6. **Support decisions.** Alert (24 hours, undecided = E20 refund),
   report (lister asked automatically at the report moment, 48 hours to
   answer, 3 days to decide), other disagreement (48 hours); each case
   shows its countdown; an undecided case reaches its default row by timer,
   not by a person (NFR-007, NFR-009). Every reversed payment opens a
   support check case (E16 (b)), see corner C17. The support clock runs
   every day or on working days only, per the country setting komy chooses
   in Q-094 (ADR-007).
7. **Subscription.** Monthly charge per lister account; unpaid at the due
   date starts 7 days' grace (listings stay live and reservable, the lister
   is reminded); at the end of grace listings stop being shown, running
   holds and signing days carry on (rule 12), and the 6-month deletion clock
   for an unrented listing starts at the end of the grace (FR-003, FR-025,
   BR-007).
8. **Deletion.** Nightly job applies FR-025 per kind of data and writes a
   deletion log with no deleted content.
9. **Guardrail.** Monthly job per country computes FR-034 figures; when the
   pause rule triggers, publishing in that country stops until komy lifts it.
10. **Outage log.** Every minute the server queries the payment provider's
    health; on recovery from any gap it reads the uptime monitor's history.
    Two or more consecutive failed one-minute checks make an outage window
    from the first failed check to the first good one (see "Outages").

## Hold state flow (CON-007)
This section is the design answer to CON-007, NFR-001, VER-055, VER-056 and
Q-080, against "Hold end states" in requirements v013. It settles timing and
precedence only; every fee, refund and strike outcome is the v013 row (E1 to
E24, including E15 for a removed agent or caretaker, E16 (a), (b) and (c),
E20 for an undecided alert and E24 for a tour removed during a hold), and
every owner time limit in the "Owner time limits" table is kept. The
requirements note that the design called E24 "TR"; this draft now uses E24.

### Clock and values
- All times are server times (UTC, shown in East Africa Time). Phones never
  decide a time.
- T0: payment confirmed by the provider within 10 minutes of the collect
  instruction. Base hold end H = T0 + 72 hours.
- The "24-hour mark" M is always the current H minus 24 hours, recomputed
  whenever H moves; a mark that has already passed stays passed.
- **Viewing buffer B = 3 hours (accepted, Q-091).** A viewing time inside
  the hold must start no later than H minus 3 hours, so the 30-minute
  check-in window closes at least 2 hours 30 minutes before the hold ends.
  A time later than H minus 3 hours counts as "after the hold would end"
  for E14.
- **After-hold cap A (Q-105 (a), corner C23).** A time offered "after the
  hold" (E14) must start no later than the base hold end T0 + 72 hours plus
  A. A is a country setting derived from the provider's longest holding
  period P confirmed in RQ-006: after an after-hold viewing at tv the flow
  can still run 243.5 hours (check-in window 0.5, no-show wait W 24, verdict
  time V 3, signing days 120, one rejected alert 24, one support-team report
  found false 72; the same steps as "Longest hold"), so A = P minus 315.5
  hours (72 + 243.5), rounded down to a whole hour. The value is not set
  until RQ-006 answers (SRC-037); test copies use a test value, and real
  payments are not switched on (Rollout step 6) until komy has approved A.
  If P is shorter than 315.5 hours, no after-hold offer fits and the case
  goes to komy with the "Longest hold" gap below.
- **Review pause (corners 6 and 9, accepted).** While a mismatch alert or a
  report of renting elsewhere is open, the hold's deadlines stop: the hold
  end, the 24-hour mark, the 12-hour answer windows, the second-offer
  window and the signing deadline do not run. When the review ends without
  ending the hold (alert rejected, E11; report made by the support team and
  found false, rule 13), every one of those deadlines moves later by the
  time the review was open. Overlapping reviews pause once.
- **No-show wait W (Q-101, Q-103; rules 3, 4 and 9).** When the 30-minute
  check-in window closes with E5 or E7 as the row the records give, W ends
  24 hours later. Until W ends the row is not final, no refund, landlord
  payment or strike happens, and the home stays held for the renter, also
  past H; a record made without signal that arrives before W ends can still
  change the row. W counts as an extension (rule 3), so the hold end in this
  state is the later of H and W.
- **Outage shift (E16 (c)).** Every hold deadline whose due time falls
  inside an outage window moves later by the length of that window. This
  covers the hold end, the 24-hour mark, the 12-hour windows, the
  check-in window end, the no-show wait W (and with it the 24 hours for a
  record made without signal to arrive), the signing deadline, the 24-hour
  wait for landlord money in E13 and the support limits (24 hours, 48
  hours, 3 days). Appointment times (a confirmed viewing time) do not move.
  Overlapping windows (our service and the payment provider together) count
  once. The 10 minutes for the provider to confirm a payment (E16 (a)) is
  not a hold deadline, since no hold exists yet: a payment started inside
  a provider outage simply fails or is refunded on late confirmation.
- H is computed, never edited: H = anchor + 24 hours if E21 was used + total
  paused time + total outage shift applied to it. The anchor is T0 + 72
  hours, or, after E14 (a), the accepted viewing time + B. While E5 or E7 is
  provisional the hold runs to the later of H and W. After a counted late
  record shows both were present, the hold runs to the later of H and the
  verdict time V, 3 hours after the record reaches the server (corner C20,
  Q-104 (a)). After a match (E23) the signing deadline S =
  match time + 5 days + paused time and outage shift after the match
  replaces H.

### Longest hold (for RQ-006 and DEC-003)
DEC-003's acknowledged figure was "about 8 days". With v013 the longest hold
the flow allows, measured from T0 to the last moment the provider must still
hold the fee, is (designer arithmetic from the owner time limits):

| Step | Hours from T0 |
| --- | --- |
| base hold end H | 72 |
| E21 used once (renter turns down the first time) | H = 96 |
| second viewing at the latest allowed time, H minus B | 93; check-in window closes 93.5 |
| lister's "I'm here" made without signal arrives at the end of W | 117.5; V = 120.5 (corner C20) |
| renter records a match at V; signing days S = match + 5 days | 240.5 (about 10 days) |
| one mismatch alert during the signing days, rejected after 24 hours (E11) | 264.5 |
| one report made by the support team, open 3 days, found false (rule 13) | 336.5 (about 14 days) |
| landlord payout or refund then sent; refund confirmed within 3 days (NFR-006) | up to about 17 days before the money has fully left the provider |

On top of this: every outage adds its length (E16 (c)); E14 (a) moves the
hold end to an accepted viewing time after the hold, at most to the
after-hold cap A, which komy decided to set from the provider's limit
(Q-105 (a), corner C23); and further rejected alerts or support-team
reports found false add their open time. RQ-006 therefore asks for at least
15 days of holding, the provider's own maximum, and whether a hold can be
extended by instruction (05-data-and-risk). If the provider's maximum is
shorter than the flow's longest hold without E14 (a) (336.5 hours), the
gap goes to komy (sponsor, DEC-003), not into a silent cap; outages and
repeated reviews are not capped and stay with RISK-102.
- **Support clock (Q-094 pending).** The support limits run on the country
  setting "every day" (default) or "working days only". Both are built and
  tested; komy's Q-094 answer picks one before slicing.

### Outages (E16 (c), NFR-011)
- **Our service down.** The external monitor checks the app interface every
  minute. Two or more consecutive failed checks make an outage window. The
  timer worker fires a deadline only when the latest good external check is
  under 3 minutes old; otherwise it holds firing. When checks are good
  again, the window is recorded, deadlines due inside it are moved, and only
  then does the worker resume. If the monitor itself cannot be read for 15
  minutes while the server's own health check passes, the worker resumes and
  komy is alerted (no window is recorded for a monitor failure).
- **Payment provider down.** The server's health query to the provider every
  minute; two or more consecutive failures make a provider outage window,
  applied the same way. Money instructions queue and retry (ADR-003).
- **Failed messages.** A text or push failure is not an outage and never
  moves a deadline.
- **During our outage at a viewing.** Phones store check-ins (see below). A
  stored check-in without the in-person code (for example the lister did not
  come) does not count, but if it falls inside a recorded outage window it
  opens a disagreement automatically, with the outage record and the stored
  location as evidence; the support team decides within its limit, or E20
  refunds.

### Offline check-in (FR-029, rule 9)
- When a viewing is confirmed, both apps receive a per-viewing secret. At
  the viewing each app shows a short time-based code made from that secret
  and the other party types it in; this works with no signal on either phone
  (DEC-006, made two-way).
- A check-in or "I'm here" made without signal is stored on the phone with
  its location, accuracy, mock-location flag and the other party's code.
  It counts as made at the time the code proves if (1) the code is valid for
  a time inside the 30-minute window, (2) the location is within the
  SPIKE-003 distance, and (3) the server receives it within 24 hours of the
  close of the check-in window (Q-097, reading R-32 confirmed in Q-100), as
  moved by any outage. Without a valid code, or arriving later, it does not
  count and is kept as evidence only.
- A missing code never counts against anyone who checked in online
  (DEC-006); the code decides only whether a record made without signal
  counts (DEC-009).
- Before every viewing both apps say, in the build's two languages, that
  with no signal at the home the other person's code is needed, and that a
  renter whose lister does not come and who has no signal should raise a
  disagreement from the app (CON-003, corner C22, RISK-119).

### States
| State | Meaning | Leaves by |
| --- | --- | --- |
| Held, no request | paid, no viewing asked yet | request (needs now before M and a time no later than H minus B) to Request open; M reached with no request: E12 (a) |
| Request open | renter asked; lister has 12 hours | lister confirms: Viewing confirmed; lister offers another time no later than H minus B: Offer open; lister offers only a time after H minus B and no later than T0 + 72 hours + A: After-hold offer (the lister's screen offers no later time, corner C23); 12 hours pass: Request unanswered |
| Request unanswered | the missed step of R-27 (a) has happened, at request + 12 hours | renter cancels: E6 (a); renter asks again before M: Request open (new 12 hours); renter asks again after M, after the warning screen: E12 (d) at that request; H reached: E6 (b) |
| Offer open | a different time inside the hold awaits the renter | accept: Viewing confirmed; decline: Awaiting second offer and E21 (H + 24 hours, once); no answer by H: E12 (c); the offered time passes unanswered: the offer lapses and the state waits for H, E12 (c) (corner C11) |
| After-hold offer | the only time offered is after H minus B, within the after-hold cap A | accept: E14 (a), anchor = that time + B, Viewing confirmed; cancel: E14 (b); no answer by H: E12 (c) |
| Awaiting second offer | renter declined the first offer; lister has 12 hours | lister offers a time no later than the extended H minus B: Second offer open; 12 hours pass: E6 (c) |
| Second offer open | the second time awaits the renter | accept: Viewing confirmed; decline: E12 (b) at once; no answer by H: E12 (c) |
| Viewing confirmed | time tv agreed; check-ins count from tv minus 30 minutes to tv plus 30 minutes | at tv + 30 minutes (as shifted by any outage): both counted in: Visited; otherwise Presence provisional with the row the records give (renter not in: E5; renter in and lister not: E7) |
| Presence provisional | E5 or E7 is recorded with its moment tv + 30 minutes, but is not final until W, 24 hours later (Q-101); no refund, no landlord payment, no strike; the home stays held for this renter and takes no new reservation, also past H (Q-103) | W reached with no counted late record and no disagreement: the row becomes final, money and strikes follow it (E7 refund within 3 days of that moment); a counted late record arrives: the records are re-read: both in: Visited with the hold end at the later of H and V (corner C20); renter in and lister not: E7; a disagreement is raised: waits for the support decision (48 hours) or E20, the home still held |
| Visited | both checked in | renter records match: Signing (E23); renter raises a mismatch alert: Review pause (alert); hold end reached with no verdict: E13, landlord money 24 hours after the hold end (Q-090) |
| Signing | E23 applies; S = match + 5 days | second signature: E1; landlord refuses or marks rented: E8; at S: renter only signed E17 (a), landlord only signed E17 (b), neither E17 (c); renter cancels or refuses the contract: recorded as "renter will not sign", the state stays until S (rule 14, R-30, corner 10) |
| Review pause (alert) | an alert is open, listing "under review" | confirmed: E10; rejected (or marked false): back to the state it paused, all deadlines shifted (E11); not decided within 24 hours: E20, refund, no strike (Q-092, R-20) |
| Review pause (report) | a report of renting elsewhere is open (E22); the lister is asked automatically at the report moment (Q-088) | silent 48 hours: E9 (b), or E18, or E8 after a match; lister admits: E9 (d), or E18, or E8; disputed and found true: E9 (c), or E18, or E8; renter's report found false: E19; support team's report found false: back to the paused state, deadlines shifted (rule 13); not decided 3 days after the report: E20; if the report was opened in Signing, both signatures completed: E1, which closes the report (Q-089) |
| Needs support | the facts of a hold cannot be proved after a restore (05-data-and-risk) | a support member settles the facts; the flow then continues; its timers do not fire meanwhile |
| Outcome recorded | exactly one ends row; nothing later changes it (rule 4) | money instruction per the row |

From every state before a final outcome, including review pauses and
Presence provisional, at any time:
- the landlord, or the agent or caretaker who listed the home, is removed:
  E15 at once, refund, no strike from this row (Q-044 (f), Q-092);
- the payment is reversed at the provider (confirmed by re-query): E16 (b)
  at once, the hold ends with no payout and no strike; the renter's money
  has already gone back through the reversal, so no refund instruction is
  sent, a support check case opens (Q-098, corner C17) and the daily
  reconciliation checks it (komy's Q-105 (b) block on reserving again
  until the check closes is not in this flow: it waits for a requirements
  amendment, corner C17);
- the tour is removed (the tenant withdraws permission, or the support team
  or approver removes it): E24 at once, refund, no strike (FR-035). If fraud
  is later found behind the removal (for example faked tenant permission),
  one strike is added, when the fraud is found and also after the hold
  ended, dated the day the fraud is found (Q-104 (b)), to whoever listed
  the home only: the landlord when the landlord
  listed it, otherwise the agent or caretaker and not the landlord (rule 4,
  reading R-33, FR-031); the fraud rule still lets the registration
  approver remove that person at once, which ends any of their other holds
  in E15; the refund stands. The server removes the tour at the moment a
  withdrawal is recorded, well inside the 24 hours of FR-035.

Before a match, outside a review pause: renter cancels in a case no higher
row covers: E2; renter refuses the unchanged contract: E3; landlord marks
the home rented: E9 (a), or E18 when a request had gone more than 12 hours
without an answer at that moment (R-27 (a)); landlord changes the contract
and the renter does not accept: E4 (silence until H or S counts as not
accepting, corner C14). In the Signing state the landlord marking it rented
is E8. During a review pause the renter's and lister's viewing actions are
disabled and shown as "paused while the support team checks" (R-27 (d)),
except that signing stays open in a report opened during Signing (Q-089).
Facts that arrive during Presence provisional are kept in the log and
applied in order only if the provisional row is replaced.

```mermaid
stateDiagram-v2
  [*] --> HeldNoRequest: payment confirmed within 10 min (T0)
  HeldNoRequest --> RequestOpen: request before M
  HeldNoRequest --> E12a: M reached
  RequestOpen --> ViewingConfirmed: lister confirms
  RequestOpen --> OfferOpen: other time inside hold
  RequestOpen --> AfterHoldOffer: only time after H minus B
  RequestOpen --> RequestUnanswered: 12 hours pass
  RequestUnanswered --> E6a: renter cancels
  RequestUnanswered --> RequestOpen: ask again before M
  RequestUnanswered --> E12d: ask again after M
  RequestUnanswered --> E6b: H reached
  OfferOpen --> ViewingConfirmed: accept
  OfferOpen --> AwaitSecondOffer: decline (E21 +24h once)
  OfferOpen --> E12c: H reached
  AfterHoldOffer --> ViewingConfirmed: accept (E14a)
  AfterHoldOffer --> E14b: cancel
  AfterHoldOffer --> E12c: H reached
  AwaitSecondOffer --> SecondOfferOpen: second time offered
  AwaitSecondOffer --> E6c: 12 hours pass
  SecondOfferOpen --> ViewingConfirmed: accept
  SecondOfferOpen --> E12b: decline
  SecondOfferOpen --> E12c: H reached
  ViewingConfirmed --> Visited: both counted in
  ViewingConfirmed --> PresenceProvisional: one or none in (E5 or E7)
  PresenceProvisional --> Visited: counted late record, both in (C20)
  PresenceProvisional --> E5orE7final: W reached, no change
  PresenceProvisional --> SupportDecision: disagreement raised
  Visited --> Signing: match (E23)
  Visited --> AlertPause: mismatch alert
  Visited --> E13: hold end reached (money 24h later)
  AlertPause --> E10: confirmed
  AlertPause --> Visited: rejected (E11 shift)
  AlertPause --> E20: undecided at 24 hours
  Signing --> E1: second signature
  Signing --> E8: landlord backs out
  Signing --> E17: S reached
  Signing --> AlertPause: mismatch alert
  HeldNoRequest --> ReportPause: report made
  Signing --> ReportPause: report made
  ReportPause --> E1: both signed (report opened in Signing)
  ReportPause --> E9orE18orE8: true, admitted or silent
  ReportPause --> E19: renter's report false
  ReportPause --> HeldNoRequest: support report false (rule 13 shift)
  ReportPause --> E20: undecided at 3 days
```

The diagram shows one entry into each review pause for readability; every
pre-outcome state can enter a pause and returns to the state it left. E15,
E16 (b) and E24 leave every pre-outcome state and are not drawn; outage
shifts move deadlines without changing state. E16 (a) is not a state of
the hold: it is the "no hold" path before T0.

### Precedence when facts complete together
The evaluator runs on every event and every due timer. It collects every
ends row whose trigger facts are complete and that is allowed in the
current state, and records the highest in the v013 draft order: E15 first
(fixed by Q-044 (f)); then E16 (b) (the money is no longer held, so no row
can pay it); then E24; then E1; then E20 and the rest of the table from E10
downward. E16 (b) and E24 above E1 follow R-26 (rows that give the renter
the fee back sit above rows that pay the landlord) and the v013 draft
order; this replaces the earlier draft's "E1 above TR". Orders fixed by
owner answers are kept: E20 above the row in dispute; E18 against E9, and
E9 against E6 and E7, by which happened first; E6 and E14 (b) above E2.
Timers due at the same minute are processed together. A tie in time
between a report or marking and the moment a request reaches 12 hours
unanswered is resolved by table order, so E18 wins (corner 7). While a
report is open only E15, E16 (b), E24, E20, E1 and the report's own
outcome rows (E8, E9 (b) to (d), E18, E19) can end the hold (rule 10).

### Timing corners: the design's answers
Corners 1 to 10 are those of Q-080 (PQ-80 in the requirements). C11 to C23
are corners the design found; C18, C20 and C22 were revised for v013, and
C17, C18, C20 and C23 carry komy's answers Q-104 and Q-105 (SRC-037). The
last column records komy's answer or says what is still to confirm.

| Corner | Answer in the design | Owner status |
| --- | --- | --- |
| 1 Viewing at or near the hold end; E14 (a) ending exactly at the viewing time | Viewing buffer B = 3 hours: an inside-the-hold time must start by H minus 3 hours; the lister's screen only offers such times, or "a time after the hold" (E14). E14 (a) sets the hold end to the accepted time plus 3 hours | Accepted (Q-091) |
| 2 Second offered time at the end of the 24-hour extension | The second time must start by the extended H minus 3 hours (R-25) | Accepted (Q-091) |
| 3 Latest time the support team asks the lister about a report | The app sends the request to the lister (push, text message, in the app) automatically at the report moment, on the support team's behalf; the 48 hours end 24 hours before the 3-day limit, so a silent lister reaches E9 (b) before E20 | Decided (Q-088) |
| 4 Renter tries to ask again after the 24-hour mark | "Ask again" opens a warning: asking now counts as change of mind and the fee goes to the landlord, while doing nothing keeps the full refund (E6 (b)); only an explicit second tap records E12 (d) (CON-003) | Accepted (Q-091) |
| 5 Signing while a report is open | Signing stays open in a report opened during Signing. Both signatures completed: E1, the deal completes, the fee goes to the landlord, the report closes with no strike from it. Otherwise the report's outcome rows decide: true or silent E8, renter's report false E19, support team's report false: signing resumes with the 5 days shifted, undecided at 3 days E20. A report made after E1 is outside the hold and handled as a complaint (rule 4) | Decided (Q-089) |
| 6 Two or more extensions in one hold | E21 adds 24 hours once; E11 and a rule-13 resume add the paused time; outage shifts add the outage time to deadlines inside it; E14 (a) moves the anchor; after a match S replaces H. Overlaps count once | Accepted (Q-091) |
| 7 How "first" is timed between a report and a missed step | Missed step at request + 12 hours unanswered (R-27 (a)); renting elsewhere at the report or marking time (R-27 (c)); equal times: E18 by table order | Accepted (Q-091) |
| 8 "Ask again" with less than 24 hours left | Allowed only before the current 24-hour mark; after it, corner 4 applies | Accepted (Q-091) |
| 9 Hold end after a support-team report is found false | Review pause: deadlines shifted by the open time; a viewing confirmed for a time inside the paused period is cancelled without fault, and the renter may ask again if the shifted mark has not passed | Accepted (Q-091) |
| 10 Ending before the 5 signing days once the landlord signed and the renter refused | No early end: the home stays held until S, then E17 (b) | Accepted (Q-091) |
| C11 An offered time passes with no answer | The offer lapses; the hold ends at H in E12 (c) | Accepted (Q-091) |
| C12 When money moves for rows decided from check-in records (E5, E7, E13) | E5 and E7: recorded at tv + 30 minutes, not final until W (24 hours later): no payout, refund or strike, the home stays held for the renter, a counted late record or a disagreement can change the row; final at W, then the E5 payout goes and the E7 refund goes within 3 days of that moment (rule 4). E13: recorded at the hold end, landlord money 24 hours later. A disagreement raised in those 24 hours waits for the support decision (48 hours) or E20. Rows decided by request and answer records (E2, E3, E4, E6, E9 (a), E12, E14 (b), E17, E18) and by a support decision or a signature pay at once | Decided (Q-090, Q-101, Q-103; v013 rules 4 and 9) |
| C13 Mismatch alert not decided within 24 hours | E20: refund, no strike; escalated to komy at 20 hours | Decided (Q-092, v013 E20) |
| C14 Landlord changes the contract and the renter gives no answer | Silence until H or S counts as not accepting: E4, refund | Accepted (Q-091) |
| C15 Lister wants to move a confirmed viewing | Not offered; absence is E7 or E5 | Accepted (Q-091) |
| C16 When a mismatch alert can be raised | Only after the renter checked in for this hold, and during the signing days | Accepted (Q-091) |
| C17 Payment unconfirmed, failed, reversed, or a service down (E16) | (a) unconfirmed in 10 minutes: shown failed, no hold, a late confirmation refunded automatically; (b) reversed during a hold: E16 (b), the hold ends, no payout, no strike. The support check (Q-098, design input of E16 (b)) opens a case at once, covers whether the provider confirms the reversal, whether the exact address had been released, and the renter account's earlier reversals, and is closed within 48 hours; it changes neither fee nor strikes. komy answered that the renter cannot reserve again until the check closes (Q-105 (b), SRC-037); that restricts who may reserve, which v013 does not provide for (BR-005 and BR-011: anyone with an account may reserve; E16 (b): the check changes neither fee nor strikes), so it is a requirements gap for the lead to route as an amendment and is not designed or tested here; (c) our service or the payment provider down: deadlines inside the outage move later by the outage time (see Outages); a reversal after a final outcome is a reconciliation case for the support team and the provider | Decided (Q-093, Q-098); the 48-hour check target is a design answer; the Q-105 (b) reserve block waits for a requirements amendment |
| C18 The tour is removed during a hold | E24: refund at the removal, no strike; listers cannot remove a tour while a hold runs. Fraud found later (design input "by when fraud must be found"): no deadline while the hold's records are kept (CON-005); the strike goes only to whoever listed (R-33), is added and dated on the day the fraud is found, and counts 12 months from then | Decided (Q-092, Q-097, Q-100; dating decided Q-104 (b), SRC-037) |
| C19 The agent or caretaker who listed is removed during a hold | E15: refund at the removal | Decided (Q-092) |
| C20 A counted late record shows both were present (Q-103) | E5 and E7 do not apply; the hold returns to Visited as a normal viewed hold. Design input of rule 4 (how long it carries on for the renter's verdict): it runs to the later of H and V, where V is 3 hours after the late record reaches the server (the same 3 hours as buffer B); at that end with no verdict, E13. The home is never held for two renters: it stayed held throughout W. The app tells a renter whose record waited for signal to record the verdict now. V adds at most 27 hours after the check-in window closes | Decided (Q-104 (a), SRC-037) |
| C21 Viewing time inside our outage, lister absent | The renter's stored check-in without a code does not count, so the records give E5; because it falls in a recorded outage it opens a disagreement automatically; support decides within 48 hours or E20 refunds | No change to the rule (FR-029 needs the code); the automatic disagreement is a design control |
| C22 Lone offline renter: no signal at the home, lister absent, no outage | The renter's check-in without a code does not count; the records give E5 (fee to the landlord), provisional until W. When the stored record reaches the server, the app offers the renter a one-tap disagreement with the stored location and time attached; the support team decides within 48 hours or E20 refunds. No automatic disagreement outside an outage, because raising one is the renter's choice (FR-029) | Follows from the approved requirement (DEC-009); residual RISK-119, acceptance owner risk-owner |
| C23 How far after the hold a lister may offer a viewing (E14 (a); design input of rules 8 and 9) | The "time after the hold" choice on the lister's screen, and the server, accept only a time no later than T0 + 72 hours + A, the after-hold cap (see "Clock and values"); A = P minus 315.5 hours, where P is the provider's longest holding period from RQ-006, so an after-hold hold still fits P with one rejected alert and one support-team report found false. A lister who wants a later time can only confirm, offer inside the hold, or leave the request unanswered, which the existing rows (E6, E12, E14 (b)) settle; no new outcome | Decided in principle (Q-105 (a), SRC-037); the value of A waits on RQ-006 and komy's approval before real payments |

### Path catalogue (one automated test each)
Every path runs with a controlled clock and the payment stand-in, on a home
the landlord listed and on one an agent listed (and a caretaker where
strikes differ), checking the row, its moment, the fee instruction, when it
is sent, and the strikes. Boundary tests run each timer one minute before,
at, and one minute after its limit, and each pair of timers that can be due
together at the same minute (VER-056 (5)). Paths P26 to P31, P42 to P44 and
P06 to P07 also run under both support clock settings (P62). Every path
that touches a phone runs on Android phones only at launch (CON-008).

| Path | Steps | Expected end |
| --- | --- | --- |
| P01 | no request by M | E12 (a) at M |
| P02 | confirmed viewing, renter not checked in (lister in, and lister not) | E5 at tv + 30 min, provisional until W, then landlord paid; no payment before W |
| P03 | renter in, lister not | E7 at tv + 30 min, provisional until W, then refund within 3 days of W and strikes per rule 7; no refund or strike before W |
| P04 | both in, match, both sign within 5 days | E1 at second signature |
| P05 | both in, no verdict | E13 at H, landlord paid 24 h later |
| P06 | both in, alert confirmed | E10 |
| P07 | alert rejected, then match, then sign | E11 shift, then E1 |
| P08 | request unanswered 12 h, renter cancels | E6 (a) |
| P09 | request unanswered, renter does nothing | E6 (b) at H |
| P10 | unanswered, ask again before M, then confirmed | continues to P02 to P06 |
| P11 | unanswered, ask again after M with warning | E12 (d) at the request |
| P12 | offer inside hold accepted | continues to P02 to P06 |
| P13 | offer declined (E21), second offer accepted | continues, H + 24 h |
| P14 | both offers declined | E12 (b) at second refusal |
| P15 | first declined, no second offer in 12 h | E6 (c) |
| P16 | first offer unanswered or lapsed | E12 (c) at H |
| P17 | second offer unanswered | E12 (c) at extended H |
| P18 | after-hold offer accepted | E14 (a), anchor tv + 3 h, continues |
| P19 | after-hold offer, renter cancels | E14 (b) |
| P20 | after-hold offer unanswered | E12 (c) at H |
| P21 | renter cancels, no higher row | E2 |
| P22 | renter refuses unchanged contract before match | E3 |
| P23 | landlord changes terms: rejected, silent, accepted | E4, E4 at H, continues |
| P24 | landlord marks rented, no missed step | E9 (a) |
| P25 | landlord marks rented after a missed step | E18 with E6 strikes |
| P26 | report, lister asked automatically, silent 48 h | E9 (b), strikes |
| P27 | report disputed, found true | E9 (c) |
| P28 | report admitted | E9 (d) |
| P29 | renter's report found false | E19 |
| P30 | support team's report found false | rule 13 shift, continues |
| P31 | report undecided at 3 days | E20 |
| P32 | report after a missed step, each answer | E18 |
| P33 | missed step during an open report | does not end; report outcome decides |
| P34 | landlord backs out in signing days | E8, one landlord strike, no E17 (a) later |
| P35 | report after match, true or silent | E8 |
| P36 | renter's report after match found false | E19 |
| P37 | 5 days, renter signed only | E17 (a) |
| P38 | 5 days, landlord signed only, including renter refused after match | E17 (b) |
| P39 | 5 days, neither signed, including renter refused | E17 (c) |
| P40 | report opened during signing: both sign before the outcome; then each report outcome without signing | E1 closes the report, fee to landlord, no strike; else E8, E19, rule 13 shift, E20 |
| P41 | landlord removed in each state, including during a pause and Presence provisional | E15 |
| P42 | disagreement in the 24-hour window, decided in 48 h | the decided row |
| P43 | disagreement undecided at 48 h | E20 |
| P44 | alert undecided at 24 h | E20, refund, no strike |
| P45 | subscription lapses during hold and signing | both run to the end; no new reservation after grace |
| P46 | E21, then alert rejected, then support report false | shifts add as corner 6 |
| P47 | E14 (a), then alert rejected | shift from the new anchor |
| P48 | same-minute completions: E15 against each row; E16 (b) against E24, E1 and each row; E24 against E1, E20, E19 and E5; E1 against E20; E18 against E9; E6 against E2; E14 (b) against E2; E8 against E17 (a); E4 against E12 and E13 | the higher row by the precedence order |
| P49 | missing in-person code with both online location check-ins | row unchanged (DEC-006) |
| P50 | collect unconfirmed at 10 min; confirmation at 11 min | shown failed, no hold, automatic refund (E16 (a)) |
| P51 | payment reversed in each pre-outcome state, including Signing and a report pause | E16 (b), no payout, no strike, reconciliation entry |
| P52 | reversal after a final outcome | outcome unchanged, reconciliation case opened |
| P53 | our outage covering H, M, a 12-hour window, tv + 30 min, S, a support limit (each) | each deadline moved by the outage time; outcomes as without the outage |
| P54 | payment provider outage covering the same deadlines | same as P53 |
| P55 | outages of 1 minute (ignored), overlapping our and provider outages (counted once), worker holding without a fresh good check, monitor unreadable 15 min | as in "Outages" |
| P56 | tour removed (tenant withdrawal, support removal) in each pre-outcome state, including a report pause | E24, refund, no strike; lister cannot remove a tour while a hold runs |
| P57 | tour removed, fraud found during and after the hold, on a home the landlord listed, one an agent listed and one a caretaker listed | E24 refund stands; 1 strike to whoever listed only (landlord, or agent or caretaker and not the landlord), dated at the finding and counting 12 months from that day, also when the finding comes months after the hold ended (R-33, C18, Q-104 (b)) |
| P58 | agent or caretaker who listed removed in each state | E15 |
| P59 | renter offline with code, lister online: late check-in received 23 h 59 min after the window, before H | Presence provisional replaced by Visited; continues |
| P60 | lister offline with code, renter online: late "I'm here" within 24 h | E7 replaced by Visited; no strike, no refund |
| P61 | late record with code received at 24 h 1 min; late record without code; code valid for a time outside the window; location too far | does not count; provisional row becomes final at W |
| P62 | P06, P07, P26 to P31, P42 to P44 under "every day" and "working days only" support clocks | the same rows with limits counted per setting |
| P63 | counted late record after H, both in; arriving 1 minute before W; and with H more than 3 hours away | hold runs to V (arrival + 3 h) and ends in E13 without a verdict, or E1 path after a match; with H later, runs to H; boundary at V minus 1 min, V, V plus 1 min (C20, Q-104 (a)) |
| P64 | viewing inside our outage, lister absent, renter stored check-in without code | E5 provisional plus automatic disagreement; decided row or E20 (C21) |
| P65 | subscription unpaid: reservations during grace, grace ends with a running hold, payment inside grace | grace keeps listings live; at day 7 listings stop and the hold runs on; payment inside grace restores; deletion clock starts at the end of the grace |
| P66 | E5 or E7 provisional with W ending after H; a second renter tries to reserve at H + 1 min and at W minus 1 min | refused both times; the home is never held for two renters (Q-103, VER-056 (5)) |
| P67 | outage covering W, and covering the 24-hour arrival limit for a record made without signal | W and the arrival limit move by the outage length; a record arriving inside the moved limit counts |
| P68 | E16 (b) reversal: support check case opened and closed in 48 h; reversal during W | no payout, no strike, case recorded; W stops mattering because the hold has ended |
| P69 | lone offline renter: renter check-in without code, lister absent, no outage; renter raises the offered disagreement, or does not | without disagreement: E5 final at W, landlord paid; with it: the support decision, or E20 refund at 48 h (C22, RISK-119) |
| P70 | longest hold of "Longest hold": E21, late "I'm here", match at V, rejected alert in signing, support-team report found false | ends at about 336.5 h with the row its facts give; the payment stand-in still holds the fee until then |
| P71 | after-hold offer at the cap (T0 + 72 h + A), at the cap plus 1 minute, and the P70 chain after an accepted offer at the cap, with a test value of A | at the cap: accepted, E14 (a); plus 1 minute: refused by the server and not shown on the lister's screen; the chain ends no later than T0 + P (C23, Q-105 (a)) |

## Failure, retry, idempotency and consistency
- **Consistency model.** One PostgreSQL database is the source of truth.
  Every change to a hold (an event, a timer, a support decision, an outage
  shift) runs in one serialisable transaction that locks the hold's row,
  appends the fact to the hold's log, re-evaluates the flow and, if a row
  ends the hold, writes the outcome, the strikes and the money instruction
  together. Two events for the same hold are processed one after the other.
  Users always see the committed state; the app shows "updating" until the
  server confirms an action, and "waiting for signal" for a stored
  check-in.
- **Timers.** Deadlines are rows with an absolute due time. The timer worker
  runs every minute, claims due rows with a skip-locked query, and feeds
  them to the flow as clock events, only while a good external check is
  under 3 minutes old. A missed run is caught up after any outage window is
  recorded and applied, in due-time order; each outcome records the moment
  the flow gives, not the moment it was processed (NFR-001 allows 5
  minutes; an alert fires at 2 minutes late).
- **Idempotency.** Every phone action carries a client-made action id; a
  repeat with the same id returns the first result (this also makes a
  stored offline check-in safe to resend). Every money instruction has a key
  "hold id + instruction kind", so a resend can never pay twice. Provider
  webhooks are deduplicated by provider event id.
- **Payment sender (ADR-003).** An outbox row is sent to the provider with
  retries after 1, 5, 15 and 60 minutes, then hourly; after 24 hours of
  failure the support desk and komy are alerted, leaving 2 days inside the
  3-day refund limit (NFR-006). Before acting on a webhook, the server
  re-queries the provider for the payment's status.
- **Payment confirmation (E16 (a)).** Collect is asynchronous: no hold and no
  address until the provider confirms; no confirmation in 10 minutes is
  shown as failed and the home stays free; a later confirmation is refunded
  automatically with its own idempotency key. A reversal is acted on only
  after re-query confirms it.
- **Uploads (NFR-013).** Tours are recorded to the app's private storage and
  uploaded to the file store in resumable chunks under one upload ticket per
  media id; a broken upload resumes from the last confirmed chunk after
  signal returns, with no refilming; a resend under the same ticket can never
  create a second tour; the recording stays on the phone until the server
  confirms the whole file, and is never moved to the phone's gallery. A listing cannot be submitted until the file store
  confirms the upload and the video service has accepted the copy (FR-005).
- **Check-in.** Online check-ins count when the server receives them inside
  the window. Offline check-ins follow "Offline check-in" above; the app
  keeps retrying in the background and shows the stored record and its
  deadline to the person.
- **Notifications.** Push first, text message for deadline-critical
  messages (a viewing request to answer, a report to answer, 2 hours before
  a lister's 12 hours end, grace ending); delivery failures are logged; a
  failed message never changes a deadline.
- **Reconciliation.** Daily, the server compares its money instructions,
  late-confirmation refunds and reversals with the provider's transaction
  list; any difference opens a support case and alerts komy (see
  05-data-and-risk).

## Observability
| Signal | Tied to | Alert when | Who is told |
| --- | --- | --- | --- |
| Hold-end lateness: processed time minus flow moment | NFR-001 (5 minutes) | any over 2 minutes; timer worker silent 3 minutes | building team on-call, komy (Q-094) |
| Monthly availability of the app interface from the external monitor | NFR-011 (99.5% a month: at most 3 hours 36 minutes down in a 30-day month, 3 hours 43 minutes in a 31-day month), VER-057 | 50% of the month's downtime budget used; any outage window recorded | komy, building team on-call |
| Outage windows applied to holds | E16 (c), NFR-001 | every window, with the holds it shifted | komy |
| Tour start time on the phone (time to first frame, with network type and measured speed, no personal data) | NFR-012 (9 of 10 plays within 5 seconds on about 5 megabits per second 4G), VER-060 | fewer than 9 of 10 plays on 4G within 5 seconds over 2 days in a row | building team |
| Upload resumes and failures | NFR-013, FR-005, VER-058 | failure share over 5% in a day; any duplicate tour | building team |
| Provisional no-show rows (E5, E7) and holds past H during W | NFR-001, FR-029 | any provisional row still open 5 minutes after its W | building team on-call |
| Refunds not confirmed by the provider | NFR-006 (3 days) | 24 hours unconfirmed; 48 hours unconfirmed (second alert) | support, komy |
| Open alerts by age | NFR-007 (24 hours) | 12 and 20 hours old | support team, komy at 20 hours |
| Registration queue age | NFR-008 (2 working days) | 1 working day | approver and backup |
| Open disagreements and reports by age | NFR-009, rule 10 (48 hours, 3 days) | 75% of the limit used | support team |
| Data requests by age | NFR-010 (14 days) | 10 days | support team |
| Reconciliation differences, reversals | CON-004, FR-021 | any | komy, support |
| Server errors | uptime target | error rate over 1% for 5 minutes | building team on-call |
| ID viewer use | NFR-003 | any view outside an open registration case | komy as data-owner |
| Monthly guardrail figures | FR-034 | pause rule reached | komy |
| Monthly running cost against budget | Q-094 (ceiling pending) | 80% of the ceiling once set; until then any month over USD 450 | komy as sponsor |

Logs carry ids, never names, phone numbers, addresses or document content
(data handling policy). Error reports from the app strip personal fields.
Until Q-094 names who is told at night, every alert above also goes to komy.

## Quality targets: design answers (NFR-001 to NFR-013, CON-008)
| Requirement | Design answer | Checked by |
| --- | --- | --- |
| NFR-001 hold ends when the flow says, within 5 minutes | server clock only; deadlines as rows fired every minute; outcomes stamped with the flow's moment; firing held while the service is not confirmed up, then caught up; the end moves only through E11, E14 (a), E16 (c), E21, E22, E23 and the no-show wait W (plus the C20 verdict time, Q-104 (a)); E14 (a) bounded by the after-hold cap A (C23); lateness alert at 2 minutes | VER-019, VER-056, paths P01 to P71, VER-101 |
| NFR-002 tour 3 to 8 minutes, or up to 12 for more than 4 bedrooms | the recorder enforces the minimum and the maximum for the home's bedroom count; the server re-checks the uploaded length | VER-024 |
| NFR-003 IDs seen only by the approver and the named backup | sensitive store with its own keys; view-only release to those two sessions with a second factor; every view logged (ADR-005) | VER-025, VER-040 |
| NFR-004 breach reported within 72 hours (Kenya) | written breach procedure; provider terms oblige quick notice to komy; logs and the ID viewer log show what was reached | VER-026 |
| NFR-005 floor areas within 5% | measuring module returns an area or "cannot measure", never a guess; hand measurement labelled; server switch to hand measurement per phone model (ADR-004, DEC-004) | VER-007, VER-039 |
| NFR-006 refunds within 3 days | refund instruction written with the outcome; outbox retries; alerts at 24 and 48 hours unconfirmed; for E7 the 3 days count from W (rule 4) | VER-020, VER-021, VER-102 |
| NFR-007 alerts decided within 24 hours | case countdown; alerts to support at 12 and 20 hours and to komy at 20; E20 by timer at 24 hours | VER-021, P44 |
| NFR-008 registrations within 2 working days | queue shows age in working days; alert at 1 working day to the approver and backup | VER-051 |
| NFR-009 other disagreements within 48 hours or refund | case countdown; E20 by timer at 48 hours | VER-052, P42, P43 |
| NFR-010 data requests within 14 days | support desk case with a 14-day clock; alert at 10 days; deletion through the nightly job | VER-053 |
| NFR-011 99.5% available each month | warm request instance on managed containers, managed PostgreSQL with point-in-time recovery, RTO 2 hours so one restore fits the month's budget; "down" = two consecutive failed one-minute external checks of a health address that also reads the database, planned maintenance counted as down; monthly figure from the monitor history; a two-zone database is the first step if a month is missed (RISK-120) | VER-057, VER-110 |
| NFR-012 9 of 10 tours start within 5 seconds on about 5 megabits per second 4G | adaptive streaming from the video service's edge (ADR-009) with a low first quality step and short segments, the tour's playback link and first segment requested when the listing page opens, poster frame shown at once (designer background knowledge, unverified; settled by the field test); time to first frame reported by the app | VER-060, VER-109 |
| NFR-013 uploads resume after a lost signal | resumable chunked upload with one ticket per media id; recording kept in the app's private storage until the server confirms; no refilming and no duplicate | VER-058, VER-109 |
| CON-008 Android first | launch release Android only; ARCore measuring module; iPhone later with ARKit and the hosted build service, no server change | VER-059, ADR-004 |

## Capacity
Designer estimates, to be replaced by pilot figures (VER-033):
- Target 50 reservations a month across both countries by end of 2027
  (OUTCOME-001): under 2 holds a day, so the hold engine's load is tiny;
  sizing is driven by video, not by transactions.
- Listings: plan for 2,000 live listings in Kenya. A tour of 3 to 12
  minutes at about 2 to 4 megabits per second is about 50 to 350 megabytes;
  originals in the file store about 0.2 to 0.5 terabytes for 2,000 listings;
  video service minutes stored about 14,000 (about 7 minutes of tour and
  clip per listing); deletion keeps both bounded (FR-025).
- Browsing: plan for 20 requests a second at peak on public pages, served
  with caching headers; tour playback is served by the video service's
  edge, not by the server.
- Text messages: about 10 to 20 per hold, 3 per sign-up and 2 per tenant
  permission; about 1,500 to 3,000 a month at target.
- Live calls: about 3,000 participant minutes a month at target (100 calls
  of 15 minutes, 2 people), inside the free allowances (SRC-031).
- Scaling triggers: server CPU over 60% for 15 minutes adds an instance (the
  managed service does this); database CPU over 60% for a day, or storage
  over 70%, moves to the next database size; video minutes reviewed monthly.

### Estimated monthly cost (Kenya, designer estimate, low confidence)
Prices from SRC-030 and SRC-031 (low), USD before tax, at about KES 129 per
USD (the researcher's assumption). Ranges run from launch (few listings) to
the 2027 target.

| Item | Basis | USD a month |
| --- | --- | --- |
| Cloud Run: request service and timer worker | always-on timer worker and one warm request instance, about 0.5 to 1.5 vCPU in total at Tier 2 rates of about USD 0.0000216 per vCPU-second after the free 200,000 (SRC-030 Q6), plus memory | 30 to 80 |
| Cloud SQL for PostgreSQL, single zone, with point-in-time recovery | smallest shared-core to 1 vCPU size plus 20 to 50 GB storage and backups (one rate seen about USD 0.0413 per vCPU-hour, unverified) | 35 to 90 |
| Cloud Storage (file store and vault) | 50 GB at launch to 500 GB at target at USD 0.025 per GB (SRC-030 Q9) | 1 to 15 |
| Key and secret service, network out, logs | a few keys (Google prices not retrieved; AWS shows USD 1 per key), modest data out since video plays from the video service | 5 to 40 |
| Cloudflare Stream | USD 5 per 1,000 minutes stored, bought in steps of 1,000; USD 1 per 1,000 minutes delivered; upload and encoding free (SRC-031 Q12 to Q14): 2,000 to 14,000 minutes stored, 5,000 to 30,000 delivered | 15 to 100 |
| Africa's Talking text messages | 500 to 3,000 messages at about KES 0.4 to 1.06 each (SRC-031) | 2 to 25 |
| LiveKit Cloud | inside 5,000 free minutes at target; a paid plan if production needs it (USD 50 a month in one older post, SRC-031) | 0 to 50 |
| Firebase Cloud Messaging | no charge (SRC-031) | 0 |
| Uptime and error monitoring | free or entry plans (delegated, not researched) | 0 to 30 |
| **Total** | | **about 90 to 430** |

One-time: sender name registration about KES 6,500 to 8,700 per network for
Safaricom and Airtel, about USD 100 to 135 (SRC-031 Q9, Q10); Google Play
USD 25 (SRC-027). Later: Apple USD 99 a year and the hosted iPhone build
service when iPhone starts. Not included: payment provider fees (DEC-003,
not priced), maps and travel time (not researched), the lawyer, people, and
a high-availability database (roughly doubles the database line if the pilot
shows it is needed for 99.5%). With Twilio instead of a Kenyan SMS company,
text messages would cost about USD 65 to 420 a month (SRC-031 Q5, Q6).
**Cost ceiling: pending Q-094.**

## Rollout
1. Local and test copy only, made-up data, payment stand-in and provider
   sandbox. Hold flow test suite P01 to P71 must pass in full (VER-056 (6)).
2. RQ-009 checks done (database and backups in the region; vendor rates and
   locations) before the live copy is created; RQ-006 answered before a
   payment provider is chosen (DEC-003).
3. Measuring spike app (SPIKE-001, SPIKE-003) on Android by the person komy
   has in Kenya (Q-083); results recorded before design approval of the
   measuring default. The same person runs the tour start and upload checks
   on Kenyan 4G with mid-range Android phones (VER-060, VER-058, field
   procedure VER-109). If SPIKE-002 (web pages on Android) passes, DEC-001 is
   shown to komy again (DEC-009).
4. Android closed test in Google Play (12 testers, 14 days for a personal
   account, PQ-86).
5. Kenya pilot with a few real landlords and **no real money and no real
   personal data** until the lawyer confirms the hosting and payment route
   (RISK-004, Q-084, Q-015) and DEC-008's consent, notice and provider
   safeguard steps are done (VER-107). Pilot measures VER-033.
6. Live: real payments switched on by a configuration flag owned by komy as
   sponsor, only after the after-hold cap A is set from RQ-006 and approved
   by komy (Q-105 (a), corner C23); the country pause (FR-034) is a built-in control, not a flag.
7. iPhone later, when komy says so (CON-008): the ARKit measuring module, the
   Apple account and the hosted iPhone build service are added; the server
   needs no change.
- Flags: payment live or sandbox; live calls on or off; support clock
  setting; each bought part can be switched to its stand-in in test copies
  only.

## Rollback
- Server: each release is a new Cloud Run revision; the previous revision is
  restored in under 10 minutes. Database changes are made in two steps
  (add, then remove after the next release) so the previous revision always
  works with the current database.
- Hold flow versions: each hold records the flow version it started under
  and finishes on that version, so a rollback or a rule change never
  changes a running hold's outcome (rule 4).
- Phone app: store releases cannot be pulled back; the server supports the
  current and previous app versions, and can require an update when an old
  version is unsafe. Measuring and filming changes ship behind a server
  switch so a faulty measuring version can fall back to hand measurement
  (Q-050) without a store release.
- Data: point-in-time restore of the database (see 05-data-and-risk); after
  a restore, the deletion log is replayed and the provider reconciliation is
  run before the service reopens; the restore time is recorded as an outage
  window, so deadlines inside it move (E16 (c)).

## Operational ownership
- komy holds every capacity (sponsor, product-owner, architect, data-owner,
  risk-owner, delivery-rep) and the accounts: Google Cloud, payment provider,
  Google Play, Africa's Talking, Cloudflare, LiveKit, monitoring; later Apple
  and the build service.
- Support team, registration approver and backup: not yet named (Q-094).
  The support limits run every day or on working days only, per komy's Q-094
  answer; both are built. With "every day", cover is needed on weekends; a
  missed limit refunds renters automatically (E20).
- On-call for outages: nobody yet. The building team fixes code; until Q-094
  names someone, komy receives every alert.
- Cost owner: sponsor (komy). Estimated running cost above; ceiling pending
  Q-094.

## Stack selection
Drivers: CON-007, NFR-001 and FR-021 (a tested state flow with a controlled
clock and exact money instructions); FR-005, FR-013 and NFR-005 (in-app
filming and augmented-reality measuring, DEC-001 and DEC-004); FR-027 (right-
to-left Arabic later, DEC-005); NFR-003 and BR-014 (sensitive data under
komy's control, DEC-007); DEC-008 Option A (one region abroad, safeguards,
consent, notice); NFR-011 to NFR-013 (99.5% a month, 9 of 10 tours start
within 5 seconds on about 5 megabits per second 4G, resumable uploads);
CON-008 (Android first); CON-001 (two repositories); DEC-009 (direction
kept after the v013 amendment); the
agent building team works in cloud Linux sessions; komy is solo and
non-technical, so running work must be small; cost (ceiling pending Q-094).

**Phone app.** Alternatives compared:

| Criterion | React Native with Expo and native measuring modules (chosen) | Flutter with native measuring code | Two native apps (Kotlin and Swift) | Unity for the whole app |
| --- | --- | --- | --- | --- |
| Requirements fit | camera recording with a maximum length, location and push documented (SRC-027); measuring as a native module using ARCore, the official route (SRC-027, DEC-004); right-to-left documented (SRC-027) | camera and location by plugins; measuring needs native code too; right-to-left not retrieved (SRC-027) | best access to ARCore and ARKit | official cross-platform AR (SRC-027), poor for forms, lists, payments and two-language text |
| Agent team in cloud Linux | Android builds on Linux, which is all that launch needs (CON-008); iPhone later on the hosted build service (SRC-027); same language (TypeScript) as the server | iPhone target is macOS only (SRC-027) | Kotlin app fine on Linux; Swift later needs a Mac; two codebases | heavy editor, licence, hard to run headless |
| Operability | over-the-air updates for screen fixes (designer background knowledge, unverified), store releases for native changes | store releases | store releases, twice once iPhone comes | store releases |
| Support horizon | widely used, active (designer background knowledge, unverified) | widely used, active (same) | platform vendors | vendor-led |
| Lock-in | the hosted build service is optional and not used at launch | low | none | Unity runtime and licence |
| Cost | Google Play USD 25 once; Apple and the build service only when iPhone starts | similar | double build effort later | licence plus effort |
| Exit cost | leaving React Native: rewrite of the screens, not of the server or the measuring module | rewrite of screens | none (it is the floor) | rewrite of the whole app |

**Server.** Alternatives compared:

| Criterion | TypeScript modular monolith on managed containers with managed PostgreSQL (chosen, ADR-001) | Backend-as-a-service with a document database and cloud functions | Backend-as-a-service on PostgreSQL with built-in sign-in and storage | Python or another language monolith |
| --- | --- | --- | --- | --- |
| Requirements fit | the hold flow in ordinary code with a clock passed in, testable path by path on Linux (CON-007, VER-056); one transaction per hold change; outage shifts as ordinary facts | multi-step transactions and timers are harder (designer background knowledge, unverified) | good fit for data; business rules split between database policies and functions | same fit as chosen |
| Access patterns | relational: holds, deadlines, strikes, reports | document reads fit browsing, not the strike and deletion queries | relational | relational |
| Agent team capability | one language for app and server, everything runs in a container in the session | vendor emulators and consoles | vendor tooling plus database policies | a second language |
| Operability | managed scaling, backups and restore; komy watches one dashboard | least to run | little to run | same as chosen |
| Support horizon | long-term-support runtime releases; PostgreSQL is decades old and active | vendor-dependent | vendor-dependent, open source underneath | similar |
| Lock-in | standard container and standard PostgreSQL; only the hosting is rented | high | medium | low |
| Cost | see "Estimated monthly cost" | lowest at small scale | low | same as chosen |
| Exit cost | moving to another cloud: export and import the database and files, re-encrypt the vault, and redeploy the container, about 1 to 2 weeks with a short planned stop | rewrite of the data layer and the rules, several weeks | move sign-in and storage, 2 to 4 weeks | same as chosen |

**Cloud company and region (ADR-008).** DEC-008 Option A fixes one region
outside Kenya with a large provider. No large cloud has a region in Kenya
(SRC-030, medium). Alternatives compared:

| Criterion | Google Cloud africa-south1, Johannesburg (chosen) | AWS af-south-1, Cape Town | Azure South Africa North, Johannesburg | Kenyan host (Lineserve, Servercore) | A European region of a large provider |
| --- | --- | --- | --- | --- | --- |
| Four services in one region (SRC-030) | containers (Cloud Run) yes; key service yes, key material kept in region; object storage yes with a price; PostgreSQL likely but only MySQL and SQL Server pages seen (to confirm, RQ-009) | containers (Fargate) yes; PostgreSQL (Aurora, RDS prices) yes; storage and key service are core but no region page seen | PostgreSQL with point-in-time restore yes; containers by a third-party list only; key and blob storage not confirmed | no host found with all four; PostgreSQL "launching soon" at one; no key service found | all four normally present (designer background knowledge, unverified) |
| Fit with DEC-008 Option A | yes (a transfer, with safeguards, consent and notice) | yes | yes | not the decided option; it is the DEC-008 Option B target if the lawyer requires ID and address data in Kenya | yes, but farther |
| Nearness to Kenya | about 58 to 70 ms for South African regions (a Kenyan host's own blog, SRC-030 Q13) | same claim | same claim | in Kenya | farther (not measured) |
| Operability for solo komy and the agent team | one container service with scale-to-zero, built-in HTTPS and revisions; fewest pieces (designer background knowledge, unverified) | containers need a cluster, task definitions, load balancer and network set-up; more pieces (same) | container apps similar to Cloud Run; less evidence | more self-run work (backups, upgrades) | as the provider |
| Support horizon | large provider, region live | large provider, region live since 2020 | large provider | small providers, maturity unknown | large provider |
| Lock-in | standard container and PostgreSQL; keys cannot be exported, so the vault is re-encrypted on exit and the ID-marker secret is kept in the secret service so it can move (ADR-005) | same pattern | same pattern | low | same pattern |
| Cost (SRC-030, low) | storage USD 0.025 per GB; containers priced; database rate unverified; total about USD 70 to 225 a month for hosting | database about USD 15 to 30 for the smallest sizes; container and storage rates not found; load balancer extra | prices not found for the region | cheapest list prices, database not launched | not researched |
| Exit cost | to AWS or Azure: about 1 to 2 weeks (ADR-001); before the build starts: nothing | same | same | same | same |

Chosen: Google Cloud africa-south1, governed by DEC-007 and DEC-008, on the
condition that RQ-009 confirms Cloud SQL for PostgreSQL with point-in-time
recovery and in-region backups there. If not confirmed, AWS Cape Town is
the alternative with the same shape (managed containers, RDS for
PostgreSQL, S3, KMS), and the migration cost before building is nil. If the
lawyer requires ID and address data in Kenya, the vault alone moves to a
Kenyan host (DEC-008 Option B, ADR-005), after research of a host with
managed encrypted storage. Confidence: low (prices are snippets).

**Bought parts (ADR-009).** Alternatives compared against the drivers
(DEC-007 buy commodity parts behind adapters; DEC-008 locations; cost;
NFR-012 tour start time; exit cost):

| Part | Chosen | Viable alternatives | Why chosen | Data location (SRC-031, low) | Exit cost |
| --- | --- | --- | --- | --- | --- |
| Text messages | Africa's Talking (Kenyan aggregator) | another Kenyan aggregator (Celcom Africa, MobileSasa); Twilio or Plivo | about KES 0.4 to 1.06 per message against about USD 0.13 to 0.14 for global providers, ten to twenty times less; direct routes to Safaricom and Airtel; plausibly processes in Kenya | Kenya, indirect evidence only; to confirm in its data processing terms (RQ-009) | adapter swap about 1 day plus a new sender name registration, 2 to 5 working days and about USD 100 to 135 |
| Tour video storage and playback | Cloudflare Stream | Mux; our own adaptive video files in Cloud Storage with a content delivery network | clear per-minute prices, free upload and encoding, adaptive streaming from a global edge that includes African cities, which serves the 5-second start target (NFR-012) | stored location not stated, probably US or EU; listed as a transfer | low: originals stay in our file store, so moving is a re-upload of every live tour, a few days |
| Live video calls | LiveKit Cloud with an EU (Frankfurt) project | Agora; Twilio Video (not researched) | project data can be pinned to the EU, which is easy to document as a safeguarded transfer; 5,000 free minutes cover the target; Agora states no storage region and lists operations sites in Shanghai and Santa Clara | EU for project data; media routed through its regions (no Africa media region seen) | low: adapter swap; the open-source LiveKit server can also be self-hosted (designer background knowledge, unverified) |
| Push notifications | Firebase Cloud Messaging, called directly by the server | Expo's push relay on top of it | Android requires it anyway; calling it directly keeps one fewer party handling device tokens; free | Google facilities anywhere (SRC-031 Q23); messages carry no personal detail | low: add Apple's service with iPhone; the Expo relay remains an option |
| iPhone builds | not at launch (CON-008) | hosted build service; self-hosted Mac | Android first | none at launch | not applicable until iPhone |

## Delegated to implementation
None of these is delegated yet by a recorded decision. The designer
proposes that the architect (komy) delegates them to the building team's
planner at design approval, each within the stated constraint:

| Choice | Constraint |
| --- | --- |
| Web framework, test tools, database access library, migration tool | runs in the agent's Linux session; controlled clock in tests |
| Maps and travel-time provider | behind an adapter with a stand-in; general-area point only for unpaid renters; data location recorded in the transfer list (DEC-008); cost reported against Q-094's ceiling |
| Error and uptime monitoring service | one-minute external checks, readable check history, no personal data in reports |
| Search method for listings (database text and area search first) | general area only for unpaid renters |
| General-area method (for example a rounded grid point) | the exact point is never derivable from it or from travel times (ADR-005) |
| Time-based code format and length for the in-person code | works offline on both phones; valid only for the viewing it was issued for |
| Screen design, language files and right-to-left layout method | every screen in both languages (FR-027) |
| Retry intervals inside the limits above, cache settings, instance sizes | NFR-001 and NFR-006 limits kept; NFR-011 to NFR-013 met |
| Resumable upload protocol and chunk size | NFR-013: resumes from the last confirmed chunk, one ticket per media id |
| Video first quality step and segment length | NFR-012 pass line in VER-060 |

Not delegated (need komy): the at-the-home distance (DEC-006, SPIKE-003),
the payment provider (DEC-003, after RQ-006), the support clock setting and
cost ceiling (Q-094), and the value of the after-hold cap A (Q-105 (a),
after RQ-006). The verdict time and fraud-strike dating are decided
(Q-104). The reserve block after a reversal (Q-105 (b)) needs a
requirements amendment first (corner C17).
