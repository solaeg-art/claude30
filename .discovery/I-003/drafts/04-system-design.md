# System design

> Author: system designer. Gate 4 for I-003, Kenya build first, from the
> approved requirements baseline v008
> (sha256:cecdf368f2512a59c90fccc81b0f3a488960f946b382772482a122eaa8046a78)
> and the decided records DEC-001, DEC-003, DEC-004, DEC-005, DEC-006 and
> DEC-007 (DEC-002 superseded by DEC-007). DEC-008 (where data is hosted) is
> proposed with this design and not decided; everything that depends on it
> says so. No human decision is filled here. Diagrams are mermaid
> (`.discovery/pex.config` diagram_format). ADRs are in `drafts/adr/`.
>
> Evidence note. Statements marked "designer background knowledge,
> unverified" are not evidence; each one is either covered by a proposed
> research question (RQ-007, RQ-008) or is a choice the reviewer can test by
> inspection. Numbers marked "designer estimate" are sizing guesses for
> capacity, not requirements.

## In plain words, for komy
- **What gets built.** One phone app (Android, and iPhone when you say so,
  Q-085) used by renters and listers; public web pages for browsing and
  shared links; a staff website for the support team and the registration
  approver; and one server program with one database that decides every
  hold, timer, strike and payment instruction. The server's clock decides,
  never a phone's.
- **What is bought.** The payment company that holds reservation fees
  (chosen after written confirmation, DEC-003), text-message codes, video
  storage and playback, live video calls, maps and travel times, push
  notifications, and a service that builds the iPhone app on its own Macs.
- **The hold.** Your 23 end states and 11 time limits are drawn as one
  step-by-step flow ("Hold state flow" below), with one automated test per
  path. It answers the 10 timing corners of Q-080 and 9 more the design
  found. Three answers can change who gets money or a strike and need your
  decision: corner 3 (the app asks the lister automatically the moment a
  report is made), corner 5 (signing pauses while a report is checked), and
  new corner C12 (money waits 24 hours so a disagreement can still be
  raised). Three more are open questions you already have (Q-043, Q-055).
- **Where data lives.** Kenyan law allows hosting abroad with safeguards,
  consent for sensitive data and a notice to the data protection office
  (SRC-029, low). DEC-008 asks you to choose; the design keeps the data
  portable either way.

## System context
Actors: renter (browses without an account, reserves with name and phone),
lister (landlord listing their own home, or an agent or caretaker), landlord
account (approves listings made for them, signs, receives the fee), tenant
of an occupied home (confirms filming permission by phone code), support
team member, registration approver and one named backup, komy as owner (lifts
the guardrail pause, reads monthly reports). Visitors and shared-link
recipients reach only public pages.

External systems (all bought, each behind one narrow connection, DEC-007):
licensed payment provider (DEC-003), text-message provider (sign-up codes,
tenant permission code, deadline reminders), push notification services
(Google and Apple, through the app toolkit's push service), video storage
and playback service, live video call service, maps and travel-time service,
hosted iPhone build service and the two app stores (DEC-001, SRC-027), error
and uptime monitoring service, cloud hosting (location per DEC-008).

The boundary: everything that decides an outcome (hold state, strikes,
removal, deletion schedule, guardrail pause, who may open an ID) is inside
the server. Outside parties only carry messages, store or play media, or
move money on the server's instruction.

```mermaid
flowchart LR
  R[Renter phone app] --> API
  L[Lister and landlord phone app] --> API
  T[Tenant: phone code by SMS] --> SMS
  V[Visitor browser: public pages] --> WEB
  S[Support, approver, backup: staff website] --> STAFF
  subgraph Server[Server: one program, one database]
    API[App interface]
    WEB[Public pages]
    STAFF[Staff interface]
    CORE[Core: listings, holds, strikes, deletion, guardrail]
    TIMER[Timer worker]
    DB[(PostgreSQL)]
    FILES[(File store: tours, photos)]
    VAULT[(Sensitive store: IDs, proofs, exact addresses)]
  end
  API --> CORE
  WEB --> CORE
  STAFF --> CORE
  TIMER --> CORE
  CORE --> DB
  CORE --> FILES
  CORE --> VAULT
  CORE --> PAY[Licensed payment provider]
  PAY -. payment events .-> API
  CORE --> SMS[Text-message provider]
  CORE --> PUSH[Push services]
  CORE --> VID[Video storage and playback]
  R --> VID
  R --> CALL[Live video call service]
  L --> CALL
  CORE --> MAPS[Maps and travel time]
  BUILD[Hosted iPhone build service and app stores] -. ships .-> R
```

## Containers and boundaries
| Unit | Responsibility | Owner (run) | Owner (code) |
| --- | --- | --- | --- |
| Phone app (one codebase, renter and lister roles) | Browse, reserve, request and answer viewings, check in with location and the in-person code (DEC-006), record match or mismatch, sign, move-in photos; listers: guided listing, in-app-only filming, room measuring (DEC-004), contract attach, answer questions and reports | komy (store accounts) | building team |
| Measuring module inside the phone app | Native code using the phones' augmented-reality toolkits (ARCore on Android, ARKit on iPhone, SRC-027); returns a floor area or "cannot measure", never a guess (Q-082) | building team | building team |
| Public pages | Server-rendered listing and search pages for visitors and shared links; never show an exact address or precise location (FR-026) | komy | building team |
| Staff website | Support desk (alerts, reports, disagreements, data requests), registration queue and ID viewer for the approver and backup only, guardrail report and pause control for komy | komy | building team |
| Server program (modular monolith, ADR-001) | Modules: accounts and roles, listings and media records, registration, holds (state flow, ADR-002), viewings and check-in, strikes and removal, payments connection (ADR-003), notifications, deletion schedule, guardrail report, data requests, country settings (ADR-007) | komy (hosting) | building team |
| Timer worker (same program, separate process) | Every minute: loads due deadlines and feeds them to the hold flow as clock events; sends reminders; runs the deletion schedule nightly | komy | building team |
| PostgreSQL database | Source of truth for every record except media bytes and vault documents | komy | building team |
| File store | Tour and clip originals before handing to the video service, move-in photos, tape photos | komy | building team |
| Sensitive store (vault, ADR-005) | ID copies, licences, ownership proofs, landlord letters, exact addresses and precise coordinates; separate keys | komy (data-owner) | building team |

Contracts between units are owned by the building team and versioned:
the phone app talks to the server through one versioned interface
(`/v1`, with the server supporting the current and previous app version,
see Rollback); the public pages and staff website are served by the server
itself, so they change together with it.

## Integrations and public contracts
| Contract | Direction and protocol | What crosses | Versioning and owner | Stand-in for tests |
| --- | --- | --- | --- | --- |
| App interface | phone app to server, HTTPS with JSON | everything the app does; never an exact address before payment, never an ID document | `/v1` path, additive changes only within a version; building team | test copy of the server |
| Payment port (ADR-003) | server to provider over HTTPS; provider to server by signed webhooks | collect (mobile-money prompt), hold, pay to landlord's own account, refund, subscription charge, status queries; each instruction carries an idempotency key | one adapter per provider; provider chosen after RQ-006 and DEC-003's written confirmation; sponsor owns the commercial contract | payment stand-in that can succeed, fail, delay, duplicate and reverse |
| Text messages | server to provider, HTTPS | one-time codes, deadline reminders, the report request to a lister | adapter; candidate choice delegated (see below) | stand-in that records messages |
| Push | server to push service, HTTPS | deadline reminders with no personal detail in the message body | adapter | stand-in |
| Video | phone uploads directly to the video service with a one-time upload ticket from the server; resumable upload; playback by signed, time-limited links | tour and clip videos; the server strips location and device metadata before publishing (the stamp is kept server-side, FR-005) | adapter; residency per DEC-008 | stand-in |
| Live calls | both phones join a room the server opens with short-lived tokens | live audio and video, not recorded until Q-027 says so | adapter | stand-in |
| Maps and travel time | server to maps service | for an unpaid renter, travel time is computed from the listing's general-area point, never the exact point (FR-015, ADR-005) | adapter | stand-in with fixed answers |
| Hosted iPhone builds and stores | build pipeline to build service and stores | app binaries only, no user data | komy holds the accounts (Apple USD 99 a year, Google USD 25 once, SRC-027) | not applicable to runtime |

Every bought part sits behind an adapter in the server, so a change of
provider touches one module (DEC-007 Option A).

## Deployment
- Environments: **local** (agent cloud Linux session: server, PostgreSQL in
  a container, all stand-ins, controlled clock), **test copy** (hosted, made-
  up data only, payment provider's sandbox, used for real-phone checks),
  **live Kenya**. Qatar gets its own copy of all three later (DEC-005).
- Hosting shape (ADR-001): the server program as a container on a managed
  container service, a managed PostgreSQL with point-in-time recovery, and
  managed object storage, all in one region whose location DEC-008 decides.
  Which cloud company is chosen is pending RQ-007 (regions, managed
  services and prices); designer background knowledge, unverified: the large
  providers have regions in South Africa and Europe.
- Network: only the server's HTTPS entry is public; the database and stores
  accept connections only from the server; staff website on its own host
  name, behind sign-in with a second factor.
- Secrets (provider keys, signing keys, the ID-marker key) live in the
  cloud's key and secret service, never in the repository or in any
  artifact (data handling policy).
- Phone app: Android build on Linux in the agent session; iPhone build on
  the hosted build service (SRC-027). Store releases are made by komy's
  accounts.

## Trust boundaries
| Crossing | Who is on the far side | Authentication | Authorisation |
| --- | --- | --- | --- |
| Internet to public pages | anyone | none | read-only published listings, general area only; rate limits per address |
| Phone app to app interface | renter, lister, landlord | phone number confirmed by text-message code, then a device-bound session (refresh token tied to the install); sensitive actions (payout number change, landlord approval, signing) ask the code again | role and ownership checks on every call: a renter acts only on their own hold; the account that listed acts on its listing; only the landlord account signs and approves (FR-023, FR-028) |
| Staff website to staff interface | support team, approver, backup, komy | named staff accounts, password plus second factor, short sessions | support: alerts, reports, disagreements, data requests; approver and backup only: registration decisions and the ID viewer (NFR-003); komy only: guardrail pause lift; every action logged with who and when |
| Server to sensitive store | server only | workload identity | ID documents released only to an approver or backup session, view-only, each view logged (ADR-005) |
| Provider webhooks to server | payment, text, video providers | provider signature checked; unknown or unsigned calls refused | a webhook can only report a fact; the server re-queries the provider before acting on money events (ADR-003) |
| Server to payment provider | provider | provider keys from the secret service | the server only instructs payouts to the landlord account's verified payout number |
| Hosted build service | build vendor | komy's account with second factor | binaries only; no user data ever reaches it |

## Runtime flows
Normal flows (each also has its failure flow in the next section):

1. **Lister registration.** Sign-up with phone code, role, ID and proof
   uploaded straight to the sensitive store; registration queue shows age in
   working days (NFR-008); approver or backup views and decides; a sign-up
   whose ID number matches a removed person's marker is refused before any
   upload (FR-025, FR-031).
2. **Listing.** Guided steps in order (FR-004); tenant permission code for
   occupied homes (FR-035); in-app filming with live camera only, 3 to 8 or
   up to 12 minutes, kept inside the app's private storage until uploaded,
   never offered from the gallery (FR-005, NFR-002); measuring each area or
   "cannot measure" then hand size (FR-013); contract attached (FR-032);
   landlord approval for agent or caretaker listings (FR-028); publish only
   with a paid subscription and no country pause (FR-003, FR-034).
3. **Reserve.** Renter account (name, phone); full contract shown; the pay
   button sends a collect instruction; the hold starts only when the
   provider confirms the payment (time T0, server clock); the exact address
   is released to that renter (FR-026).
4. **Hold.** The hold state flow below decides every step and end.
5. **Payment outcome.** When a row ends the hold, the server writes one
   outcome record and one money instruction in the same database
   transaction; a sender delivers it to the provider (ADR-003); refunds are
   sent at once and must be confirmed within 3 days (NFR-006).
6. **Support decisions.** Alert (24 hours), report (lister asked at once,
   48 hours to answer, 3 days to decide), other disagreement (48 hours);
   each case shows its countdown; an undecided case reaches its default row
   by timer, not by a person.
7. **Deletion.** Nightly job applies FR-025 per kind of data and writes a
   deletion log with no deleted content.
8. **Guardrail.** Monthly job per country computes FR-034 figures; when the
   pause rule triggers, publishing in that country stops until komy lifts it.

## Hold state flow (CON-007)
This section is the design answer to CON-007, VER-056 and Q-080. It may
settle timing and precedence only; every fee, refund and strike outcome is
exactly the row of "Hold end states" in the requirements, and every owner
time limit is kept. Row names (E1 to E23) are the requirements' own.

### Clock and values
- All times are server times (UTC, shown in East Africa Time). Phones never
  decide a time.
- T0: payment confirmed by the provider. Base hold end H = T0 + 72 hours.
- The "24-hour mark" M is always the current H minus 24 hours, recomputed
  whenever H moves.
- **Viewing buffer B = 3 hours (design proposal, corner 1).** A viewing
  time inside the hold must start no later than H minus 3 hours, so the
  30-minute check-in window closes at least 2 hours 30 minutes before the
  hold ends and the renter has that time to record match or mismatch. A
  time later than H minus 3 hours counts as "after the hold would end" for
  E14.
- **Review pause (corners 6 and 9).** While a mismatch alert or a report of
  renting elsewhere is open, the hold's clock stops: the hold end, the
  24-hour mark, the 12-hour answer windows, the second-offer window and the
  signing deadline do not run. When the review ends without ending the hold
  (alert rejected, E11; report made by the support team and found false,
  rule 13), every one of those deadlines moves later by the time the review
  was open. Overlapping reviews pause once; the shift is the time during
  which at least one review was open.
- H is computed, never edited: H = anchor + 24 hours if E21 was used + total
  paused time. The anchor is T0 + 72 hours, or, after E14 (a), the accepted
  viewing time + B. After a match (E23) the signing deadline S = match time
  + 5 days + paused time after the match replaces H.

### States
| State | Meaning | Leaves by |
| --- | --- | --- |
| Held, no request | paid, no viewing asked yet | request (needs now before M and a time no later than H minus B) to Request open; M reached with no request: E12 (a) |
| Request open | renter asked; lister has 12 hours | lister confirms: Viewing confirmed; lister offers another time no later than H minus B: Offer open; lister offers only a time after H minus B: After-hold offer; 12 hours pass: Request unanswered |
| Request unanswered | the missed step of R-27 (a) has happened, at request + 12 hours | renter cancels: E6 (a); renter asks again before M: Request open (new 12 hours); renter asks again after M, after the warning screen: E12 (d) at that request; H reached: E6 (b) |
| Offer open | a different time inside the hold awaits the renter | accept: Viewing confirmed; decline: Awaiting second offer and E21 (H + 24 hours, once); no answer by H: E12 (c); the offered time passes unanswered: the offer lapses and the state waits for H, E12 (c) (corner C11) |
| After-hold offer | the only time offered is after H minus B | accept: E14 (a), anchor = that time + B, Viewing confirmed; cancel: E14 (b); no answer by H: E12 (c) |
| Awaiting second offer | renter declined the first offer; lister has 12 hours | lister offers a time no later than the extended H minus B: Second offer open; 12 hours pass: E6 (c) |
| Second offer open | the second time awaits the renter | accept: Viewing confirmed; decline: E12 (b) at once; no answer by H: E12 (c) |
| Viewing confirmed | time tv agreed; check-ins count from tv minus 30 minutes to tv plus 30 minutes | at tv + 30 minutes: renter not checked in: E5; renter in and lister not: E7; both in: Visited |
| Visited | both checked in | renter records match: Signing (E23); renter raises a mismatch alert: Review pause; H reached with no verdict: E13 |
| Signing | E23 applies; S = match + 5 days | second signature: E1; landlord refuses or marks rented: E8; at S: renter only signed E17 (a), landlord only signed E17 (b), neither E17 (c); renter cancels or refuses the contract: recorded as "renter will not sign", the state stays until S (rule 14, R-30, corner 10) |
| Review pause (alert) | an alert is open, listing "under review" | confirmed: E10; rejected (or marked false): back to the state it paused, all deadlines shifted (E11); not decided in 24 hours: open, see corner C13 |
| Review pause (report) | a report of renting elsewhere is open (E22); lister asked at the report moment (corner 3) | outcome rows only (R-27 (d)): silent 48 hours: E9 (b), or E18, or E8 after a match; lister admits: E9 (d), or E18, or E8; disputed and found true: E9 (c), or E18, or E8; renter's report found false: E19; support team's report found false: back to the paused state, deadlines shifted (rule 13); not decided 3 days after the report: E20 |
| Outcome recorded | exactly one ends row; nothing later changes it (rule 4) | money instruction per the row (see corner C12 for when it is sent) |

From every state before an outcome, at any time: the landlord is removed:
E15 at once. Before a match, outside a review pause: renter cancels in a
case no higher row covers: E2; renter refuses the unchanged contract: E3;
landlord marks the home rented: E9 (a), or E18 when a request had gone
more than 12 hours without an answer at that moment (R-27 (a)); landlord
changes the contract and the renter does not accept: E4. In the signing
state the landlord marking it rented is E8. During a review pause the
renter's and lister's viewing and signing actions are disabled and shown as
"paused while the support team checks", which is how R-27 (d) is enforced.

```mermaid
stateDiagram-v2
  [*] --> HeldNoRequest: payment confirmed (T0)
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
  ViewingConfirmed --> E5: renter absent at tv+30m
  ViewingConfirmed --> E7: lister absent at tv+30m
  ViewingConfirmed --> Visited: both present
  Visited --> Signing: match (E23)
  Visited --> AlertPause: mismatch alert
  Visited --> E13: H reached
  AlertPause --> E10: confirmed
  AlertPause --> Visited: rejected (E11 shift)
  Signing --> E1: second signature
  Signing --> E8: landlord backs out
  Signing --> E17: S reached
  Signing --> AlertPause: mismatch alert
  HeldNoRequest --> ReportPause: report made
  Signing --> ReportPause: report made
  ReportPause --> E9orE18orE8: true, admitted or silent
  ReportPause --> E19: renter's report false
  ReportPause --> HeldNoRequest: support report false (rule 13 shift)
  ReportPause --> E20: undecided at 3 days
```

The diagram shows one entry into each review pause for readability; every
pre-outcome state can enter a pause and returns to the state it left.
E15 (removal) leaves every pre-outcome state and is not drawn.

### Precedence when facts complete together
The evaluator runs on every event and every due timer. It collects every
ends row whose trigger facts are complete and that is allowed in the
current state (before or after a match, inside or outside a report), and
records the highest in the requirements' table order. Timers due at the
same minute are processed together. Orders fixed by owner answers are kept:
E15 first; E20 above the row in dispute; E18 against E9, and E9 against E6
and E7, by which happened first; E6 and E14 (b) above E2. A tie in time
between a report or marking and the moment a request reaches 12 hours
unanswered is resolved by table order, so E18 wins (strike) (corner 7).

### Timing corners: the design's answers
Corners 1 to 10 are those of Q-080 (PQ-80 in the requirements). C11 to C19
are new corners the design found. "Changes money or strike?" says whether
the proposed answer could give a different fee or strike result than a
plain reading of the table; those go back to komy before design approval.

| Corner | Proposed answer | Changes money or strike? |
| --- | --- | --- |
| 1 Viewing at or near the hold end; E14 (a) ending exactly at the viewing time | Viewing buffer B = 3 hours: an inside-the-hold time must start by H minus 3 hours; the lister's screen only offers such times, or "a time after the hold" (E14). E14 (a) sets the hold end to the accepted time plus 3 hours, so check-in and the verdict always fit | No: it limits which times can be picked; every end still follows its row. komy may choose another buffer |
| 2 Second offered time at the end of the 24-hour extension | The second time must start by the extended H minus 3 hours (R-25). Because a viewing request must be made at least 24 hours before H, the lister's 12 hours for a second offer always leave at least 9 hours of choice | No |
| 3 Latest time the support team asks the lister about a report | The app sends the request to the lister (push and text message, shown in the app) automatically at the moment the report is made, on the support team's behalf. The lister's 48 hours then end 24 hours before the 3-day decision limit, so a silent lister always reaches E9 (b) (strikes) before E20 (refund, no strike) | **Yes, to confirm**: it decides whether a silent lister gets a strike. It reads "being asked by the support team" as including an automatic request. Alternative for komy: a person in the support team must ask, within 24 hours of the report, and a late request means E20 |
| 4 Renter tries to ask again after the 24-hour mark | "Ask again" stays visible but opens a warning: asking now counts as change of mind and the fee goes to the landlord, while doing nothing keeps the full refund (E6 (b)). The safe choice is the default button; only an explicit second tap records E12 (d), at that moment (R-28, CON-003) | No: E12 (d) stays reachable, as the table requires |
| 5 Signing (E1) while a report is open, and a signed deal after the report | Signing is paused during an open report (R-27 (d)): a signature already given stays, but the second signature cannot be given, and nothing is paid. Found true: E8 (refund, landlord strike). Renter's report found false: E19 (fee to landlord). Support team's report found false: signing resumes with the 5 days shifted by the time the report was open. Not decided in 3 days: E20 (refund). A report made after E1 is outside the hold: the hold has ended and its money is not changed (rule 4); the support team handles it as a complaint | **Yes, to confirm**: a deal that was about to be signed can end in a refund. Alternative for komy: signing is allowed during a report and E1 closes the report as no longer relevant (fee to landlord, no strike) |
| 6 Two or more extensions in one hold | E21 adds 24 hours once; E11 and a rule-13 resume add the paused time; E14 (a) moves the anchor to the viewing time plus 3 hours; after a match, E23 replaces the hold end with the signing deadline, which later pauses also move. Overlapping pauses count once. The 24-hour mark always follows the current hold end | No |
| 7 How "first" is timed between a report and a missed step | A missed step happens at request + 12 hours unanswered (R-27 (a)); renting elsewhere happens at the report or marking time (R-27 (c)); only the renter's latest request counts. Equal times: E18 by table order | No (follows R-27 and the fixed order) |
| 8 "Ask again" with less than 24 hours left | Allowed only before the current 24-hour mark; after it, corner 4 applies. The 12-hour answer window always ends before the hold end because the mark is 24 hours before it | No |
| 9 Hold end after a support-team report is found false, when the check ran past the normal end | Review pause: the hold carries on with every deadline shifted by the time the report was open. A viewing confirmed for a time inside the paused period is cancelled without fault to either side, and the renter may ask again if the shifted 24-hour mark has not passed | No outcome changes; komy to accept the cancelled-viewing rule |
| 10 Ending before the 5 signing days once the landlord signed and the renter refused | No early end: the home stays held for that renter until the 5 days end, then E17 (b) (R-30, read literally) | No under this answer. Alternative for komy: end at once with E17 (b) when the landlord has signed, freeing the home sooner (this would remove the chance of E8 in the remaining days) |
| C11 A first or second offered time passes with no answer from the renter | The offer lapses; the renter cannot accept it any more and cannot make a new request (the request was answered, Q-069); the hold ends at H in E12 (c) | No (plain reading of E12 (c)) |
| C12 When money moves for rows decided from check-in records, and a disagreement raised after a row is recorded | The row is recorded at its moment, but the payment instruction waits 24 hours, during which either side may raise a disagreement about the records (FR-029); if one is raised, money waits for the support decision (48 hours) or for E20. Refunds still reach the renter within 3 days (NFR-006). Rows decided by a support decision or by a signature (E1, E8, E9 (b) to (d), E10, E15, E19, E20) pay without the wait | **Yes, to confirm**: E5, E12 and E13 say "landlord, at once"; this delays the landlord by up to 24 hours (72 if disputed). Without a wait, a disagreement after the payout cannot change where the money went. Alternative: pay at once and let a later disagreement only add a strike or a note |
| C13 Mismatch alert not decided within 24 hours | Pending Q-055 (reading R-20). Proposed: treat like E20, refund, no strike. Until answered this path is kept out of the build and the case is escalated to komy at 20 hours | **Yes, open**: needs komy's answer to R-20 |
| C14 Landlord changes the contract and the renter gives no answer | Silence until the hold end (or signing deadline) counts as not accepting: E4, refund | No (refund, plain reading of "does not accept"); komy to accept |
| C15 Lister wants to move a confirmed viewing | Not offered: a confirmed time stands; absence is E7 or E5 as the table says | No |
| C16 When a mismatch alert can be raised | Only after the renter checked in for this hold (at or after the viewing), and also during the signing days | No; komy to accept |
| C17 Payment fails, is reversed, or a service is down (E16) | No hold starts until the provider confirms payment. A reversal during a hold, or an outage of our service or the provider, puts the hold into "needs support" with no automatic end; komy's answer to Q-043 is needed (questions in 05-data-and-risk) | **Yes, open** (Q-043) |
| C18 The tour is removed during a hold (tenant withdraws permission) | Pending Q-055; the hold carries on unchanged until answered | **Yes, open** (Q-055) |
| C19 The agent or caretaker who listed is removed during a hold | Pending Q-055 (E15 scope); proposed: E15 applies only to the landlord's removal; the landlord account takes over the lister duties | **Yes, open** (Q-055) |

### Path catalogue (one automated test each)
Every path runs with a controlled clock and the payment stand-in, on a home
the landlord listed and on one an agent listed (and a caretaker where
strikes differ), checking the row, its moment, the fee instruction and the
strikes. Boundary tests run each timer one minute before, at, and one
minute after its limit, and each pair of timers that can be due together at
the same minute (VER-056 (5)).

| Path | Steps | Expected end |
| --- | --- | --- |
| P01 | no request by M | E12 (a) at M |
| P02 | confirmed viewing, renter not checked in (lister in, and lister not) | E5 at tv + 30 min |
| P03 | renter in, lister not | E7 at tv + 30 min, strikes per rule 7 |
| P04 | both in, match, both sign within 5 days | E1 at second signature |
| P05 | both in, no verdict | E13 at H |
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
| P26 | report, lister silent 48 h | E9 (b), strikes |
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
| P40 | report opened during signing, each report outcome | corner 5 |
| P41 | landlord removed in each state, including during a pause | E15 |
| P42 | disagreement in the 24-hour window, decided in 48 h | the decided row |
| P43 | disagreement undecided at 48 h | E20 |
| P44 | alert undecided at 24 h | held out of build until Q-055 (C13) |
| P45 | subscription lapses during hold and signing | both run to the end; no new reservation |
| P46 | E21, then alert rejected, then support report false | shifts add as corner 6 |
| P47 | E14 (a), then alert rejected | shift from the new anchor |
| P48 | same-minute completions: E15 against each row; E1 against E20; E18 against E9; E6 against E2; E14 (b) against E2; E8 against E17 (a); E4 against E12 and E13 | the higher row |
| P49 | missing in-person code with both location check-ins | row unchanged (DEC-006) |
| P50 | payment failed or reversed, outage | no hold, or "needs support" (C17, excluded until Q-043) |

## Failure, retry, idempotency and consistency
- **Consistency model.** One PostgreSQL database is the source of truth.
  Every change to a hold (an event, a timer, a support decision) runs in one
  serialisable transaction that locks the hold's row, appends the fact to
  the hold's log, re-evaluates the flow and, if a row ends the hold, writes
  the outcome, the strikes and the money instruction together. Two events
  for the same hold are therefore processed one after the other; the later
  sees the earlier's result. Users always see the committed state; the app
  shows "updating" until the server confirms an action.
- **Timers.** Deadlines are rows with an absolute due time. The timer worker
  runs every minute, claims due rows with a skip-locked query, and feeds
  them to the flow as clock events. A missed run (worker down) is caught up
  on restart in due-time order, and each outcome records the moment the
  flow gives, not the moment it was processed, so a late run never changes a
  row (NFR-001 allows 5 minutes; an alert fires at 2 minutes late).
- **Idempotency.** Every phone action carries a client-made action id; a
  repeat with the same id returns the first result. Every money instruction
  has a key "hold id + instruction kind", so a resend can never pay twice.
  Provider webhooks are deduplicated by provider event id.
- **Payment sender (ADR-003).** An outbox row is sent to the provider with
  retries after 1, 5, 15 and 60 minutes, then hourly; after 24 hours of
  failure the support desk and komy are alerted, which leaves 2 days for a
  person inside the 3-day refund limit (NFR-006). Before acting on a
  webhook, the server re-queries the provider for the payment's status.
- **Payment confirmation.** Collect is asynchronous: the renter sees "waiting
  for M-Pesa confirmation"; no hold and no address until the provider
  confirms; a collect with no confirmation in 10 minutes is shown as failed
  and the home stays free. Late confirmations after that are refunded
  automatically (designer proposal, part of Q-043).
- **Uploads.** Tours are recorded to the app's private storage and uploaded
  in resumable chunks; a broken upload resumes from the last chunk; the
  recording is never moved to the phone's gallery. A listing cannot be
  submitted until the video service confirms the upload (FR-005, Q-029).
- **Check-in.** Needs the server: the tap is accepted only when the server
  receives it inside the window. With no signal, the app keeps retrying for
  the window and shows the in-person code screen, which is evidence for a
  disagreement (DEC-006). Whether an offline check-in should count is part
  of Q-029.
- **Notifications.** Push first, text message for deadline-critical
  messages (a viewing request to answer, a report to answer, 2 hours before
  a lister's 12 hours end); delivery failures are logged; a failed message
  never changes a deadline.
- **Reconciliation.** Daily, the server compares its money instructions and
  outcomes with the provider's transaction list; any difference opens a
  support case and alerts komy (see 05-data-and-risk).

## Observability
| Signal | Tied to | Alert when | Who is told |
| --- | --- | --- | --- |
| Hold-end lateness: processed time minus flow moment | NFR-001 (5 minutes) | any over 2 minutes; timer worker silent 3 minutes | building team on-call, komy (Q-012) |
| Refunds not confirmed by the provider | NFR-006 (3 days) | 24 hours unconfirmed; 48 hours unconfirmed (second alert) | support, komy |
| Open alerts by age | NFR-007 (24 hours) | 12 and 20 hours old | support team |
| Registration queue age | NFR-008 (2 working days) | 1 working day | approver and backup |
| Open disagreements and reports by age | NFR-009, rule 10 (48 hours, 3 days) | 75% of the limit used | support team |
| Data requests by age | NFR-010 (14 days) | 10 days | support team |
| Reconciliation differences | CON-004, FR-021 | any | komy, support |
| Server errors and uptime | Q-029 (target proposed there) | error rate over 1% for 5 minutes; site down 2 minutes | building team on-call |
| ID viewer use | NFR-003 | any view outside an open registration case | komy as data-owner |
| Monthly guardrail figures | FR-034 | pause rule reached | komy |

Logs carry ids, never names, phone numbers, addresses or document content
(data handling policy). Error reports from the app strip personal fields.

## Capacity
Designer estimates, to be replaced by pilot figures (VER-033):
- Target 50 reservations a month across both countries by end of 2027
  (OUTCOME-001): under 2 holds a day, so the hold engine's load is tiny;
  sizing is driven by video, not by transactions.
- Listings: plan for 2,000 live listings per country. A tour of 3 to 12
  minutes at about 2 to 4 megabits per second is about 50 to 350 megabytes
  uploaded; with playback copies about 0.5 gigabytes per listing, so about
  1 terabyte for 2,000 listings, plus deletion keeps it bounded (FR-025).
- Browsing: plan for 20 requests a second at peak on public pages, served
  from a cache in front of the server.
- Text messages: about 10 to 20 per hold and 3 per sign-up; cost owner
  sponsor (Q-012).
- Scaling triggers: server CPU over 60% for 15 minutes adds an instance (the
  managed service does this); database CPU over 60% for a day, or storage
  over 70%, moves to the next database size; video storage reviewed monthly.

## Rollout
1. Local and test copy only, made-up data, payment stand-in and provider
   sandbox. Hold flow test suite must pass in full (VER-056 (6)).
2. Measuring spike app (SPIKE-001, SPIKE-003) by the person komy has in
   Kenya; results recorded before design approval of the measuring default.
3. Android closed test in Google Play (12 testers, 14 days for a personal
   account, PQ-86); iPhone test through the store's test channel if Q-085
   says iPhone at launch.
4. Kenya pilot with a few real landlords and **no real money**: the payment
   switch stays on the provider's sandbox until the lawyer confirms the
   payment route (RISK-004, Q-084) and DEC-008's notice and consent steps
   are done. Pilot measures VER-033.
5. Live: real payments switched on by a configuration flag owned by komy as
   sponsor; the country pause (FR-034) is a built-in control, not a flag.
- Flags: payment live or sandbox; live calls on or off; each bought part can
  be switched to its stand-in in test copies only.

## Rollback
- Server: each release is a new container revision; the previous revision
  is restored in under 10 minutes. Database changes are made in two steps
  (add, then remove after the next release) so the previous revision always
  works with the current database.
- Hold flow versions: each hold records the flow version it started under
  and finishes on that version, so a rollback or a rule change never
  changes a running hold's outcome (rule 4).
- Phone app: store releases cannot be pulled back; the server supports the
  current and previous app versions, and can require an update when an old
  version is unsafe. Measuring and filming changes ship behind a server
  switch so a faulty measuring version can fall back to hand measurement
  (komy's Q-050 rule) without a store release.
- Data: point-in-time restore of the database (see 05-data-and-risk); after
  a restore, the deletion log is replayed and the provider reconciliation is
  run before the service reopens.

## Operational ownership
- komy holds every capacity (sponsor, product-owner, architect, data-owner,
  risk-owner, delivery-rep) and the accounts: cloud, payment provider, store
  accounts, build service, text-message and video providers.
- Support team, registration approver and backup: not yet named (Q-012).
  The time limits of 24 hours, 48 hours, 3 days and 2 working days run every
  day of the week unless komy says otherwise, so cover is needed on
  weekends; a missed limit refunds renters automatically (E20).
- On-call for outages: nobody yet. The building team fixes code; who is
  woken when the site is down is part of Q-012.
- Cost owner: sponsor (komy). Running cost is hosting, per-use fees of the
  bought parts, store fees, and the build service; amounts depend on the
  providers chosen (RQ-007) and Q-012's budget.

## Stack selection
Drivers: CON-007, NFR-001 and FR-021 (a tested state flow with a controlled
clock and exact money instructions); FR-005, FR-013 and NFR-005 (in-app
filming and augmented-reality measuring, DEC-001 and DEC-004); FR-027 (right-
to-left Arabic later, DEC-005); NFR-003 and BR-014 (sensitive data under
komy's control, DEC-007); CON-001 (two repositories); the agent building
team works in cloud Linux sessions, and iPhone builds need a Mac or a hosted
build service (SRC-027); komy is solo and non-technical, so running work must
be small.

**Phone app.** Alternatives compared:

| Criterion | React Native with Expo and native measuring modules (chosen) | Flutter with native measuring code | Two native apps (Kotlin and Swift) | Unity for the whole app |
| --- | --- | --- | --- | --- |
| Requirements fit | camera recording with a maximum length, location and push documented (SRC-027); measuring as a native module using ARCore and ARKit, the official routes (SRC-027, DEC-004); right-to-left documented (SRC-027) | camera and location by plugins; measuring needs native code too; right-to-left not retrieved (SRC-027) | best access to ARCore and ARKit | official cross-platform AR (SRC-027), poor for forms, lists, payments and two-language text |
| Agent team in cloud Linux | Android builds on Linux; iPhone builds on the hosted build service from any host (SRC-027); same language (TypeScript) as the server | iPhone target is macOS only (SRC-027), so a hosted Mac service is still needed | Swift app needs a Mac or hosted Mac for every build; two codebases | heavy editor, licence, hard to run headless |
| Operability | over-the-air updates for screen fixes (designer background knowledge, unverified), store releases for native changes | store releases | store releases, twice | store releases |
| Support horizon | widely used, active (designer background knowledge, unverified) | widely used, active (same) | platform vendors | vendor-led |
| Lock-in | the hosted build service is optional: the same project builds on a self-hosted Mac | low | none | Unity runtime and licence |
| Cost | Apple and Google accounts; build service on a paid plan if the free plan is not enough (prices not researched, RQ-007) | similar plus a Mac build service | double build effort | licence plus effort |
| Exit cost | leaving the hosted build service: set up a Mac build machine or another Mac build service, about 1 to 3 days; leaving React Native: rewrite of the screens, not of the server or the measuring modules | rewrite of screens | none (it is the floor) | rewrite of the whole app |

**Server.** Alternatives compared:

| Criterion | TypeScript modular monolith on managed containers with managed PostgreSQL (chosen, ADR-001) | Backend-as-a-service with a document database and cloud functions | Backend-as-a-service on PostgreSQL with built-in sign-in and storage | Python or another language monolith |
| --- | --- | --- | --- | --- |
| Requirements fit | the hold flow in ordinary code with a clock passed in, testable path by path on Linux (CON-007, VER-056); one transaction per hold change | multi-step transactions and timers are harder; scheduled functions are coarse; the whole flow is harder to run with a controlled clock outside the vendor's emulator (designer background knowledge, unverified) | good fit for data; business rules split between database policies and functions | same fit as chosen |
| Access patterns | relational: holds, deadlines, strikes, reports | document reads fit browsing, not the strike and deletion queries | relational | relational |
| Agent team capability | one language for app and server, everything runs in a container in the session | vendor emulators and consoles | vendor tooling plus database policies | a second language |
| Operability | managed scaling, backups and restore; komy watches one dashboard | least to run | little to run | same as chosen |
| Support horizon | long-term-support runtime releases; PostgreSQL is decades old and active | vendor-dependent | vendor-dependent, but open source underneath | similar |
| Lock-in | standard container and standard PostgreSQL; only the hosting is rented | high: data model and rules tied to the vendor | medium: database portable, sign-in and storage tied | low |
| Cost | small fixed hosting plus usage (RQ-007) | lowest at small scale | low | same as chosen |
| Exit cost | moving to another cloud: export and import the database and files and redeploy the container, about 1 to 2 weeks with a short planned stop | rewrite of the data layer and the rules, several weeks | move sign-in and storage, 2 to 4 weeks | same as chosen |

Governing decisions: DEC-007 (build the core, buy commodity parts, managed
hosting), DEC-001 (one phone app plus public web pages), DEC-004 (phone
augmented reality with native code), DEC-005 (Qatar copies a Kenya
release). The cloud company and region wait for DEC-008 and RQ-007; the
design uses only parts every large provider offers (containers, managed
PostgreSQL, object storage, a key service), so that choice stays cheap to
change.

## Delegated to implementation
None of these is delegated yet by a recorded decision. The designer
proposes that the architect (komy) delegates them to the building team's
planner at design approval, each within the stated constraint:

| Choice | Constraint |
| --- | --- |
| Web framework, test tools, database access library, migration tool | runs in the agent's Linux session; controlled clock in tests |
| Text-message, push, video, live-call and maps providers | behind an adapter with a stand-in; data location per DEC-008; price within Q-012's budget |
| Error and uptime monitoring service | no personal data in reports |
| Search method for listings (database text and area search first) | general area only for unpaid renters |
| General-area method (for example a rounded grid point) | the exact point is never derivable from it or from travel times (ADR-005) |
| Screen design, language files and right-to-left layout method | every screen in both languages (FR-027) |
| Retry intervals inside the limits above, cache settings | NFR-001 and NFR-006 limits kept |

Not delegated (need komy): the viewing buffer value, corners 3, 5, C12 and
the other corner answers (Q-080), the hosting location (DEC-008), the payment
provider (DEC-003), the at-the-home distance (DEC-006, SPIKE-003).
