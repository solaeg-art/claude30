# System design

> Author: system designer. Gate 4 for I-003, Kenya build first, from the
> approved requirements baseline v017
> (sha256:cf8935b3bf6b96300a27f0318e071dcc9250df93bef36fcac5de1ed8d30164c1,
> approved by komy as product-owner on 2026-12-28) and the decided records
> DEC-003, DEC-005, DEC-007, DEC-008, DEC-009, DEC-014, DEC-015 and DEC-016.
> Superseded and not relied on: DEC-002 (by DEC-007), DEC-004 and DEC-010
> to DEC-013 (by DEC-015 and DEC-016), DEC-006 (by DEC-011, then DEC-016),
> DEC-001 (by DEC-014).
>
> Update after Q-146 (2026-12-28). komy dropped camera measuring (Q-146,
> SRC-041): every floor area is measured by tape, typed in during
> registration and labelled "measured by hand"; the 5% rule applies to the
> typed-in sizes (Q-149, reading R-34); SPIKE-001 is never run (VER-039).
> DEC-014 Option A keeps the Android-first phone app plus public web pages
> with no measuring code. DEC-015 Option A puts nothing in place of the
> measuring trial; the size risk is RISK-017 (v017 wording, Residual: yes,
> risk-owner). DEC-016 Option A keeps phone location plus the in-person
> code, and no real person, real home or real fee enters the service until
> SPIKE-003 has passed and the payment provider has confirmed in writing
> (RQ-006). komy's Q-108 answer (SRC-039) and the Q-115 readings still
> apply: no real home listed in the service, though empty homes may be used
> in a trial; Google Play closed-test testers use made-up identities; the
> no-money pilot also waits for the provider's written reply
> (evidence/SRC-040.md, receipt user-turn:2026-12-24/Approve all (condition
> decisions and readings), carried by DEC-016's shared conditions and
> Option A). This update removes the measuring module, ARCore, the
> measuring-default server switch and SPIKE-001, and reworks ADR-004 and
> VER-108; everything else is unchanged from design v006. DEC-008 is decided Option A: one region abroad with
> safeguards, consent and notice, a Kenyan lawyer confirming before any real
> data. DEC-009 is decided Option A: the Gate 3 direction stands, with the
> conditions listed under "Decided direction" below. The owner answers that
> v017 takes in (Q-088 to Q-093, Q-095 to Q-103, Q-109 to Q-114; SRC-032,
> SRC-034 to SRC-036, SRC-039) are applied through the requirements, and
> every requirement id cited here is a node of v017. komy's design answers
> Q-104 and Q-105 (SRC-037) are applied to corners C18, C20 and C23; Q-105
> (b) is parked for a later release by komy's answer Q-106 ("Later
> release", SRC-038), not designed or tested now (corner C17). Q-116
> (SRC-040) is answered by DEC-015: real people and homes may enter with
> hand measurement as the only method, decided openly in that record rather
> than by quietly relaxing a pass mark. Q-150 is answered by komy as
> risk-owner: "5 listings a month (Recommended): the person in Kenya
> re-measures 5 randomly chosen live listings each month, with the
> landlord's agreement to the visit"; it is applied in Runtime flow 11
> ("After-launch size sample") and in 05-data-and-risk. Rules cited in the
> older rework rows were first written against v015; every one is
> unchanged in v017, so they now cite v017 (F-034). Q-094 stays open and
> non-blocking until Gate 5, narrowed: its weekend part is answered by
> Q-111 (support limits count every day), so what remains is who the
> support team, approver and backup are, who is told of night outages, and
> the monthly cost ceiling, which is marked pending. No human decision is
> filled here.
>
> Rework of reviews/design-001.md (F-001 to F-016), now against v017. Every
> finding is listed with how it is addressed in "Rework of design-001 to design-004"
> at the end of this file. The questions the first rework proposed (PQ-108
> to PQ-113) are answered by komy (Q-108 to Q-113) and removed; their
> answers are applied here, in 05-data-and-risk and in the ADRs.
> "Coverage of requirements v017" below traces every BR, FR, NFR, CON and
> RISK node (F-014).
> Rework of reviews/design-002.md (F-017 to F-020), design-003.md
> (F-021, F-022), design-004.md (F-023 to F-025), design-005.md (F-026 to
> F-029) and design-006.md (F-030 to F-034) is listed in the same
> table.
> Diagrams are mermaid (`.discovery/pex.config` diagram_format). ADRs are in
> `adr/` next to this file (`drafts/adr/` while drafting, `artifacts/adr/`
> in a frozen design bundle).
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
- **The hold.** Your end states and time limits (requirements v017, "Hold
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
- **Your answers applied (Q-104, Q-105, Q-108 to Q-116).** A renter whose
  late check-in shows both people were there keeps the home until the
  3-day end or 3 hours after the record arrives, whichever is later; a
  fraud strike behind a removed tour is dated the day the fraud is found; a
  lister may offer a viewing after the hold only up to a cap, whose number
  is set once the payment company says how long it can hold a fee (RQ-006).
  The design may be approved now, but no real person, home or fee enters
  the service until the Kenya check-in trial passes and the payment
  company confirms in writing (DEC-016). Room sizes are typed in from a
  tape measure and shown as "measured by hand"; the app does not measure
  with the camera (Q-146, DEC-015). A report of
  renting elsewhere made while a no-show waits to become final is checked
  only after the no-show is settled: a final E5 or E7 decides the fee and
  strikes, whatever the report says (Q-109). Only a payment company that
  extends its holding time when the app asks may be chosen (Q-110). Support
  time limits count every day, weekends and nights included (Q-111). Your
  keeping periods for the data kinds your first rules did not name are
  applied, and the lawyer confirms item (h) before any real data (Q-112).
  After the support team finds both people were at a viewing, a hold still
  running ends 3 hours after that decision, never earlier than its normal
  end; a hold whose facts are lost in a restore gets an automatic
  disagreement, decided in 48 hours or refunded; a payout due while a
  payout number change waits goes on time to the old verified number
  (Q-113).
- **What still needs you.** (1) The cap's number, once RQ-006 answers.
  (2) Your answer that a renter whose payment was reversed cannot reserve
  again until the support check closes is parked for a later release, as
  you chose in Q-106 (SRC-038), not designed or tested now. (3) The
  check-in trial result and the provider's written reply, each reported to
  you before anything real starts (DEC-016). (3a) Your Q-150 answer is
  applied: each month 5 randomly chosen live listings are re-measured with
  a tape by the person in Kenya, with the landlord's agreement; a size more
  than 5% off puts the listing "under review" until the lister corrects
  it, with no refund or strike, and a refusal draws another listing
  (Q-152); sample records are kept 2 years (Q-153). One small point is
  asked below: how long a listing may stay "under review" before the size
  is corrected. Your answers Q-154 (request journal kept 7 days) and Q-155
  (a payout made in the minutes a restore lost stands) are applied. (3b) Whether you accept the risk
  that typed-in sizes are wrong or inflated (RISK-017). (4) Q-094's remaining parts
  before Gate 5: who the support team, approver and backup are, who is told
  of night outages, and your monthly cost ceiling. (5) Q-117: how long to
  keep the ID and details of a person whose registration is refused or
  withdrawn before any listing goes live, which your keeping rules do not
  say; no real data enters until it is answered (Rollout step 5, VER-107). Several cases stay risks for you as risk-owner
  (or sponsor) to accept or not, for example a renter alone at a home with
  no signal, whose lister does not come, cannot get a counting check-in,
  so the records point to the fee going to the landlord unless the renter
  disputes it (RISK-119); the others are listed in 05-data-and-risk.

## Decided direction (DEC-009, DEC-014, DEC-015, DEC-016)
DEC-009 Option A kept the Gate 3 direction (DEC-001, DEC-003, DEC-005,
DEC-007, DEC-008, and the measuring and check-in choices later restated).
After Q-146, DEC-014 Option A restates DEC-001 without camera measuring,
DEC-015 Option A replaces the measuring trial with nothing, and DEC-016
Option A keeps the check-in method with its trial "before any real person,
home or fee". Their conditions, and where this design meets them:

| Condition | Set by | Where met |
| --- | --- | --- |
| The phone app launches on Android only, iPhone later (CON-008); the install choice reads "Android at launch" | DEC-009, DEC-014 | Containers, Deployment, Rollout step 7, ADR-004; VER-059 |
| No measuring code: sizes are typed in and labelled "measured by hand"; no registration step measures with the camera | DEC-014, DEC-015 (Q-146, FR-013) | Containers, Runtime flow 2, ADR-004; VER-012, VER-039, VER-108 |
| The in-person code makes a check-in made without signal count (FR-029), and a missing code still counts against no one who checked in online | DEC-009, DEC-016 | "Offline check-in" below, ADR-006; paths P49, P59 to P61 |
| RQ-006 asks the provider about confirming or failing a payment within 10 minutes, reversal notices, and the flow's longest hold plus outage time instead of "about 8 days" | DEC-009 | "Longest hold" below; RQ-006 in 05-data-and-risk; ADR-003 |
| The lone offline renter case is named as a residual risk with its acceptance owner | DEC-009 | RISK-119 (risk-owner) in 05-data-and-risk; corner C22; path P69 |
| The install choice (now DEC-014) is shown to komy again if SPIKE-002 (web pages on Android) passes | DEC-009, DEC-014 | Rollout step 3 |
| No real person, real home or real fee in the service (the live copy, Rollout steps 5 and 6) until SPIKE-003 has passed and the at-the-home distance is reported to the product-owner, and the provider has confirmed in writing that it holds a fee and pays out or refunds on instruction, extends the holding time on instruction, confirms or fails a payment within 10 minutes and reports reversals; the measuring part of the condition is empty (DEC-015 Option A) | DEC-015, DEC-016 (Option A) | Rollout table "Conditions before anything real" and steps 3, 5 and 6; the live-copy intake switch (Deployment); VER-107; RISK-123 |
| Before that, test copies only, with made-up people, homes and payments and a test distance; the check-in trial runs in real empty homes and records numbers only; closed-test testers use made-up identities (Q-115, SRC-040) | DEC-015, DEC-016 | Rollout steps 1 to 4; 03-options D12 |
| If SPIKE-003 finds no distance that separates, the check-in choice returns to the product-owner as a new record and the condition is not met | DEC-016 | Rollout step 3; ADR-006 |
| RISK-017 (typed-in sizes may be wrong or inflated) stays open, Residual: yes, for the risk-owner to accept on its v017 wording; the after-launch tape sample is set by Q-150 (5 randomly chosen live listings a month, re-measured by the person in Kenya with the landlord's agreement) | DEC-015, Q-150, requirements v017 | Runtime flow 11; VER-007; Rollout step 5 |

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
(DEC-014, CON-008), and cloud hosting in Google Cloud africa-south1 (DEC-008,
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
| Phone app (one codebase, renter and lister roles; Android only at launch, CON-008) | Browse, reserve, request and answer viewings, check in with location and the in-person code (DEC-016), store a check-in made without signal and send it later (FR-029), record match or mismatch, sign, move-in photos; listers: guided listing, in-app-only filming, room sizes typed in from a tape measure and labelled "measured by hand" (FR-013, DEC-015; no camera measuring, no native measuring code, DEC-014), contract attach, answer questions and reports | komy (store account) | building team |
| Public pages | Server-rendered listing and search pages for visitors and shared links; never show an exact address or precise location (FR-026) | komy | building team |
| Staff website | Support desk (alerts, reports, disagreements, data requests, needs-support holds), registration queue and ID viewer for the approver and backup only, guardrail report and pause control for komy, and the live-copy intake switch for komy (DEC-016) | komy | building team |
| Server program (modular monolith, ADR-001) | Modules: accounts and roles, listings and media records, registration, holds (state flow, ADR-002), viewings and check-in, strikes and removal, payments connection (ADR-003), notifications, deletion schedule, guardrail report, data requests, outage log, country settings (ADR-007) | komy (hosting) | building team |
| Timer worker (same program, separate always-on process) | Every minute: loads due deadlines and feeds them to the hold flow as clock events, only while the service is confirmed up (see outages); sends reminders; runs the deletion schedule nightly | komy | building team |
| Cloud SQL for PostgreSQL | Source of truth for every record except media bytes and vault documents | komy | building team |
| File store (Cloud Storage bucket) | Tour and clip originals (kept while the listing lives, the exit path for the video service), move-in photos, tape photos | komy | building team |
| Sensitive store (vault, ADR-005; separate bucket and keys) | ID copies, licences, ownership proofs, landlord letters, exact addresses, precise coordinates, filming location stamps | komy (data-owner) | building team |

Contracts between units are owned by the building team and versioned:
the phone app talks to the server through one versioned interface, with
the server supporting the current and previous app version (see Rollback).
Contractual: one versioned interface, additive changes only within a
version, current and previous app version both served. Example only, within
that limit: a version marker in the path such as `/v1` (delegated, F-016).
The public pages and staff website are served by the server itself, so they
change together with it.

## Integrations and public contracts
| Contract | Direction and protocol | What crosses | Versioning and owner | Stand-in for tests |
| --- | --- | --- | --- | --- |
| App interface | phone app to server, HTTPS with JSON | everything the app does; never an exact address before payment, never an ID document; each confirmed party action returns a server-signed receipt (see "Restore and replay") | one version marker (for example `/v1`, delegated), additive changes only within a version; building team | test copy of the server |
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
- Live-copy intake switch (DEC-016). The live copy refuses every
  real sign-up, listing publication and payment collect until a switch is
  turned on, and the switch is set by komy's staff account only after the
  conditions of Rollout "Conditions before anything real" are recorded as
  met; turning it on is logged with the evidence ids. Test copies never
  hold real data and have no such switch. This is how "no real person, home
  or fee" is enforced rather than only stated (RISK-123, VER-107).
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
| Phone app to app interface | renter, lister, landlord | phone number confirmed by text-message code, then a device-bound session (refresh token tied to the install); sensitive actions (payout number change, landlord approval, signing) ask the code again | role and ownership checks on every call: a renter acts only on their own hold; the account that listed acts on its listing; only the landlord account signs and approves (FR-023, FR-028); a lister cannot remove a tour or listing while a hold on it is running; a payout number change follows "Payout number change" below and needs no staff check |
| Phone app offline record to server | renter or lister, sent later | the same session; the record carries the code the other party's phone displayed | the server alone checks that code against the other party's own code secret, which the sending phone never held (see "Offline check-in"); counted only under the offline check-in rule; otherwise kept as evidence |
| Staff website to staff interface | support team, approver, backup, komy | named staff accounts, password plus second factor, short sessions | support: alerts, reports, disagreements, data requests, needs-support holds; approver and backup only: registration decisions and the ID viewer (NFR-003); komy only: guardrail pause lift and the live-copy intake switch; every action logged with who and when |
| Server to sensitive store | server only | the server's own workload identity, which is the only identity granted read and decrypt on the vault and its key (see "Vault permissions") | ID documents released only to an approver or backup session, view-only, each view logged (ADR-005) |
| Provider webhooks to server | payment, text, video providers | provider signature checked; unknown or unsigned calls refused | a webhook can only report a fact; the server re-queries the provider before acting on money events (ADR-003) |
| Uptime monitor to server | monitor vendor | signed history read with a monitor key | can only add outage windows; a window shorter than 2 minutes is ignored; every window is shown to komy |
| Server to payment provider | provider | provider keys from the secret service | the server only instructs payouts to the landlord account's verified payout number |
| Cloud console | komy, building team on-call | Google accounts with second factor | komy holds owner rights; the building team works in the test copy; live access is granted by komy for a stated time, expires by itself, and is logged; no console identity, komy's included, holds read or decrypt on the vault (see "Vault permissions") |

### Vault permissions (F-012, ADR-005)
Designer background knowledge, unverified: Google Cloud offers per-key and
per-bucket permissions, deny policies, data-access audit logs and locked log
buckets; RQ-009 (e) confirms each in africa-south1 before the live copy.
- **Who may decrypt and read.** Only the server's workload identity is
  granted decrypt on the vault key and object read on the vault bucket. No
  person's account holds either, including komy's owner account in daily
  use and every building-team account. A deny rule on the vault bucket and
  key refuses those two permissions to every identity except the server's.
- **What an owner can still do.** An owner-level account can remove the
  deny rule and grant itself access; no cloud set-up fully prevents that.
  The design therefore detects it: data-access audit logs are switched on
  for the vault bucket and the vault key (they are off by default for
  storage), and every permission change on either is logged; the logs go to
  a separate log bucket in the same region with a retention lock, so they
  cannot be deleted early.
- **Alerts.** Any read or decrypt on the vault by an identity other than the
  server's, and any change to the vault's or key's permissions or deny rule,
  alerts komy (data-owner) and the registration approver at once.
- **Break-glass.** A separate emergency account, held by komy with a
  hardware second factor and not used day to day, is the only route to
  change the vault's permissions (for example a host move under DEC-008
  Option B or a key recovery). Each use is written up by komy with its
  reason; the alert above fires on it.
- **What remains.** komy's owner rights mean a person who controls komy's
  account could still reach IDs outside the logged viewer, seen only
  afterwards. Named as residual RISK-121 (acceptance owner: risk-owner).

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
   resumable upload to the file store; the floor area of each area typed in
   from a tape measure, in square metres, stored and shown with the label
   "measured by hand", with an odd-shape note where the main rectangle was
   measured; no step measures with the camera (FR-008, FR-013, Q-146); in
   the same step the lister marks, for each area, where it appears in the
   tour, by moving the tour to that moment and tapping the area's
   name (for example "bedroom 1 is here"); the area record stores the tour's media id and that time, the
   listing shows each size next to that point of the tour, and tapping a
   size plays the tour from there (FR-008 (2), F-033); publishing is
   refused while any area has no tour point, and a new tour (re-filming,
   relisting) clears the points so they are set again before it is
   published;
   contract attached (FR-032); landlord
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
   (NFR-006, rule 4 of "Hold end states"). A landlord payout due while a
   payout number change waits goes at the row's moment to the previous
   verified number (FR-021, corner C26).
6. **Support decisions.** Alert (24 hours, undecided = E20 refund),
   report (lister asked automatically at the report moment, 48 hours to
   answer, 3 days to decide), other disagreement (48 hours); each case
   shows its countdown; an undecided case reaches its default row by timer,
   not by a person (NFR-007, NFR-009). Every reversed payment opens a
   support check case (E16 (b)), see corner C17. The support limits count
   elapsed time every day, weekends and nights included, as komy answered
   (Q-111) and v017 states ("Owner time limits", rule 11, NFR-007, NFR-009,
   E20); a missed limit ends in E20. No working-days support clock exists
   or is configurable. The lister's 48 hours to answer a report also run on
   elapsed time. Only the registration limit of NFR-008 counts working
   days, as v017 says. A hold whose facts cannot be proved after a restore
   gets a disagreement opened by the app itself, with the same 48 hours
   (rule 11, corner C25).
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
11. **After-launch size sample (Q-150, VER-007, F-031).** komy's answer:
    "5 listings a month (Recommended): the person in Kenya re-measures 5
    randomly chosen live listings each month, with the landlord's agreement
    to the visit". On the first day of each month the server draws 5 live
    listings of the Kenya build at random and shows them on the staff
    website to a "size sample" staff account held by that person (named
    with the field-day person; same sign-in and second factor as other
    staff). For each, the landlord account is asked in the app and by text
    message to agree to a visit; the answer and its date are recorded. The
    app does not release the exact address to staff: the landlord arranges
    the visit and gives directions. At the visit the person measures each
    area's length and width with a tape (main rectangle for odd shapes),
    photographs the tape along each, and enters them; the server works out
    the tape floor area, compares the shown size against 5% of it (NFR-005,
    R-34) and stores one sample record per listing. The month's results
    (visits done, areas within and outside 5%, refusals) go to komy as
    risk-owner and product-owner each month as VER-007 evidence. komy's
    answer Q-152 ("Fix it, no penalty (Recommended)") sets what follows: a
    shown size more than 5% off the sample's tape marks the listing "under
    review", shown as such to renters with new reservations paused as for
    any listing under review, and the lister is asked to correct the size;
    the corrected size is typed in, labelled "measured by hand", and the
    listing leaves "under review" once it is within 5% of the sample's
    tape area. No refund, strike or removal follows, and a hold already
    running is not changed. When a landlord refuses the visit, the refusal
    is recorded and another live listing is drawn at random in its place,
    so that 5 are measured, or until no live listing is left to draw. Sample records and their tape photos are kept 2
    years (Q-153, 05 "Retention"). How long a listing may stay "under
    review" before the lister corrects it is not set (05 "Proposed
    questions"). Qatar's sample is not designed (RISK-010). VER-113 (05) carries out
    VER-007's live sample on this flow.

## Hold state flow (CON-007)
This section is the design answer to CON-007, NFR-001, VER-055, VER-056 and
Q-080, against "Hold end states" in requirements v017. It settles timing and
precedence only; every fee, refund and strike outcome is the v017 row (E1 to
E24, including E15 for a removed agent or caretaker, E16 (a), (b) and (c),
E20 for an undecided alert or disagreement, including the one the app opens
after a restore, and E24 for a tour removed during a hold), every owner
time limit in the "Owner time limits" table is kept, and the hold end moves
only through the extensions rule 3 lists: the "extends" rows E11, E14 (a),
E16 (c), E21, E22 and E23, the 24-hour no-show wait W, and the three
extensions komy added in Q-113 and Q-114: (i) the home held while the
support team decides a disagreement about E5 or E7 raised before W ends,
(ii) for a hold still running, the end 3 hours after support finds both
were present (C24), and (iii) the home held while the support team decides
the disagreement the app opens for a hold whose facts cannot be proved
after a restore (C25). The requirements note that the design called E24
"TR"; this draft uses E24.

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
- **Provider holding period P.** P is the longest total time the chosen
  provider confirms in writing that it holds one collected payment,
  counting the extensions it grants on the app's instruction (RQ-006 (1);
  CON-004 and Q-110: only a provider that extends on instruction may be
  chosen). P1 is the length of one holding period before an extension is
  needed. Both come from RQ-006 and are country settings.
- **After-hold cap A (Q-105 (a), corner C23).** A time offered "after the
  hold" (E14) must start no later than the base hold end T0 + 72 hours plus
  A. A is a country setting derived from P: after an after-hold viewing at
  tv the flow can still run 339.5 hours, using one of each v017 extension
  that can follow a viewing: check-in window 0.5, no-show wait W 24, a
  disagreement about E7 raised at the end of W and decided at its 48-hour
  limit (rule 3 (i)) 48, then "both present", so the hold ends 3 hours
  after that decision (rule 3 (ii), C24) 3, signing days 120, one rejected
  alert 24, one support-team report found false 72, and one restore whose
  facts could not be proved, held while the app's own disagreement is
  decided at its 48-hour limit (rule 3 (iii), C25) 48. So A = P minus
  411.5 hours (72 + 339.5), rounded down to a whole hour. This replaces the
  first rework's P minus 363.5 hours, which left out the C25 wait (v017
  rule 3 (iii)); the v002 figure of P minus 315.5 hours also left out the
  rule 3 (i) and (ii) wait (F-004). If the provider states no total limit,
  the formula sets no bound and A is the value komy approves. The value is
  not set until RQ-006 answers (SRC-037); test copies use a test value, and
  real payments are not switched on (Rollout step 6) until komy has
  approved A. A bounds the chain of one of each extension; outages and
  repeated reviews are carried by the provider's extension on instruction
  (Q-110, "Longest hold"). If P is shorter than 432.5 hours (the longest
  hold without E14 (a)), the provider cannot carry even that chain and
  DEC-003 returns to komy as sponsor before a provider is chosen.
- **Review pause (corners 6 and 9, accepted).** While a mismatch alert or a
  report of renting elsewhere is open, the hold's deadlines stop: the hold
  end, the 24-hour mark, the 12-hour answer windows, the second-offer
  window and the signing deadline do not run. When the review ends without
  ending the hold (alert rejected, E11; report made by the support team and
  found false, rule 13), every one of those deadlines moves later by the
  time the review was open. Overlapping reviews pause once. A review pause
  never stops the no-show wait W or the 24 hours for a record made without
  signal to arrive: those are an owner time limit counted from the close of
  the check-in window (R-32), which only an outage moves (E16 (c)). What a
  review opened while E5 or E7 is provisional does is set out under
  "Reviews during Presence provisional" below (F-003, Q-109).
- **Restore case pause (rule 3 (iii), corner C25; narrowed for F-017).**
  While the disagreement the app opens for a hold whose facts cannot be
  proved after a restore is open (the "restore case"), the home stays held
  for the renter (rule 3 (iii)) and exactly the deadlines that the accepted
  Review pause stops are paused, no others: the hold end, the 24-hour mark,
  the 12-hour answer windows, the second-offer window and the signing
  deadline. The parties' viewing and signing actions are shown "paused
  while the support team checks", as in a review pause (R-27 (d));
  check-ins, records made without signal, replayed receipts, alerts,
  reports and disagreements are still accepted. The support team decides
  within 48 hours, on elapsed time every day (Q-111), which row's facts are
  true (rule 11); if the decision leaves the hold running, the paused
  deadlines move later by the time the case was open, as after a review
  (E11); at 48 hours undecided, E20 refunds the renter with no strike.
  Overlapping with a review pause, the pause counts once.
- **Owner limits the restore case never moves (F-017).** Each of these
  keeps running on its own time, moved only by outages (E16 (c)), which
  include the restore's own outage window:
  - the no-show wait W and the 24 hours in which a record made without
    signal must reach the server (rule 9, R-32): a record arriving after
    that limit does not count, whether or not a restore case is open; a
    replayed receipt counts at its signed server time, because that is
    when the server first received it;
  - the support limits of any other case open on the same hold: a mismatch
    alert's 24 hours (NFR-007), a report's 3 days from the report (rule 10)
    and another disagreement's 48 hours (NFR-009, rule 11), each ending in
    E20 as v017 says when missed;
  - the lister's 48 hours to answer a report (rule 10);
  - the 24-hour wait for landlord money in E5 and E13 (Q-090);
  - the check-in window, which counts from a confirmed viewing time, and
    appointment times never move.
  When one of these limits is reached while the restore case is open: if
  the case is proved (every installation the journal lists has replayed
  and every listed staff decision is re-entered, F-024), that row applies
  at the limit exactly as without the case, and an "ends" row ends the
  hold then (rule 3); this includes another case's E20 (F-025). Until the
  case is proved, every such limit counts as one whose facts are in
  doubt. If whether the limit was met is itself among the facts in doubt (for
  example whether the lister answered a report, or when a check-in reached
  the server), the limit is not moved: the support decision says which
  facts were true at the limit (rule 11), and the row those facts give
  takes effect at the later of the limit and the decision. That later
  effect is only the home being held while support decides (rule 3 (iii)),
  the same pattern rule 3 (i) uses for E5 and E7; it never makes a record
  count that arrived after its limit, never gives a case more time to be
  decided, and never changes a row. Landlord money from E5 or E13 whose
  24-hour wait ends during the case is sent at the later of that wait's end
  and the decision, as for any disagreement raised in that wait (rule 9).
  Which deadlines pause is the design's answer to how extension (iii)
  combines with the others (rule 3, design input); it is the same list
  komy accepted for review pauses (corners 6 and 9, Q-091), and komy
  confirms it with the other corner answers under Q-080 at design approval.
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
  provisional the hold runs to the later of H and W, and, when a
  disagreement about E5 or E7 was raised before W ended, until the support
  team decides it or E20 at its 48 hours (rule 3 (i)). After a counted late
  record shows both were present, the hold runs to the later of H and the
  verdict time V, 3 hours after the record reaches the server (corner C20,
  Q-104 (a)). After a support decision that both were present, for a hold
  still running, the hold runs to the later of H and 3 hours after that
  decision (rule 3 (ii), corner C24, Q-113); a hold that has already ended
  is never restarted, so a "both present" decision made after the hold
  ended (for example during the 24-hour wait for landlord money in E13)
  starts no new hold, and rule 11 with that wait settles its money. After
  a match (E23) the signing deadline S = match time + 5 days + paused time
  and outage shift after the match replaces H.

### Longest hold (for RQ-006 and DEC-003)
DEC-003's acknowledged figure was "about 8 days". With v017 the longest hold
the flow allows with one of each extension rule 3 lists, measured from T0
to the last moment the provider must still hold the fee, is (designer
arithmetic from the owner time limits; F-004, redone for v017):

| Step | Hours from T0 |
| --- | --- |
| base hold end H | 72 |
| E21 used once (renter turns down the first time) | H = 96 |
| second viewing at the latest allowed time, H minus B | 93; check-in window closes 93.5 |
| the records give E7 (renter in, lister not); the lister raises a disagreement just before W ends, so the home stays held while support decides (rule 3 (i)) | W = 117.5 |
| the support team decides at its 48-hour limit that both were present (rule 11); the hold, still running, ends 3 hours after the decision (rule 3 (ii), C24, Q-113) | decision 165.5; end 168.5 |
| renter records a match at 168.5; signing days S = match + 5 days | 288.5 (about 12 days) |
| one mismatch alert during the signing days, rejected after 24 hours (E11) | 312.5 |
| one report made by the support team, open 3 days, found false (rule 13) | 384.5 |
| one database restore leaves this hold's signing facts unprovable; the app's own disagreement holds the home and pauses the Review pause deadlines, the signing deadline among them, until support decides at its 48-hour limit (rule 3 (iii), C25) | 432.5 (about 18 days), plus the restore's own outage time |
| landlord payout or refund then sent; refund confirmed within 3 days (NFR-006) | up to about 21 days before the money has fully left the provider |

This replaces the first rework's 384.5 hours, which left out the restore
case (C25), and the v002 figure of 336.5 hours, which also left out the
wait for the support decision (F-004). A counted late record and a
disagreement cannot both stretch the same viewing: a counted late record
that shows both present ends Presence provisional at once (V at most 120.5
hours here), so no disagreement about the presence row is left to wait
for; the disagreement path above is the longer of the two. A report made
during W (Q-109) cannot stretch the chain further: it is checked only once
the no-show facts are settled, it runs on its own 3 days from the report,
and its pause of the hold's deadlines overlaps the presence wait rather
than adding to it; placed in the signing days, as above, it adds its full
3 days. A disagreement about E13 is raised after the hold end and only
delays the landlord's money (at most 48 hours after a hold end of at most
168.5 hours in this chain), so it is shorter.

On top of this: every outage adds its length (E16 (c)), including the
restore's own outage window; E14 (a) moves the hold end to an accepted
viewing time after the hold, at most to the after-hold cap A, which komy
decided to set from the provider's holding period (Q-105 (a), corner C23);
and further rejected alerts, support-team reports found false or restore
cases add their open time. No owner rule caps those repeats or outages, so
a hold has no upper length in v017. komy's answer Q-110, now in CON-004,
settles how the money stays held: only a provider that extends the
holding time on the app's instruction may be chosen, so a hold still
running at the provider's holding time keeps its money and its row.

**Keeping the money held for as long as the hold runs (F-005, Q-110).**
- The server keeps, for each hold, the provider's current holding deadline
  for that payment, as the provider reports it (first T0 + P1).
- It sends the provider's extension instruction 72 hours before that
  deadline, whatever the hold's state, and again before each new deadline
  while the hold runs, with an idempotency key "hold id + extension number";
  it re-queries the provider to confirm the new deadline. No outcome and no
  hold deadline changes.
- If an extension is refused or not confirmed, the sender retries within
  the ADR-003 limits and alerts the support desk and komy at once; a second
  alert goes 24 hours before the deadline. The hold itself goes on under
  its rows; nothing in the flow ends it because of the provider.
- RQ-006 (1) and (9) ask for the provider's written terms on extension:
  how often, by how long, how far ahead, whether there is a total limit,
  the cost, and what happens if an instruction fails or the holding period
  ends with no instruction (05-data-and-risk). VER-048 inspects those terms
  before a provider is chosen (DEC-003).
- What CON-004 does not settle, stated plainly: if every provider that
  answers RQ-006 sets a total limit on extensions, a hold that repeats
  reviews or outages past that total has no row in v017 that says who gets
  the fee; komy's fallback in Q-110 (a new refund-with-no-strike row) was
  not chosen and would need a requirements change. The design does not
  invent one. That case returns to komy as sponsor under DEC-003 when
  RQ-006 answers, before a provider is chosen; until then real payments
  stay off (Rollout step 6). A provider that later fails to extend as its
  terms promise is residual RISK-102.

- **Support clock (F-006, Q-111).** The support limits count elapsed time
  every day, weekends and nights included, as komy answered (Q-111) and
  v017 states; a missed limit ends in E20. No "working days only" setting
  exists. The lister's 48 hours to answer a report also run on elapsed
  time, so corner 3 (the 48 hours end 24 hours before the 3-day limit)
  holds as designed.

### Outages (E16 (c), NFR-011)
- **Our service down.** The external monitor checks the app interface every
  minute. Two or more consecutive failed checks make an outage window. The
  timer worker fires a deadline only when the latest good external check is
  under 3 minutes old; otherwise it holds firing. When checks are good
  again, the window is recorded, deadlines due inside it are moved, and only
  then does the worker resume.
- **Monitor unreadable while the service is up (F-007).** The request
  service also writes its own health record to the database every 30
  seconds (a health check that reads the database, the same as the
  external one). While the monitor can be read, its checks decide, so a
  fresh failed external check holds firing even if the own record is good.
  When the monitor's history has not been readable for 3 minutes, the own
  health records take over: the worker fires a deadline when the latest own
  record is under 3 minutes old. So when the monitor cannot be read but the
  service is up, firing goes on
  without a pause beyond about 3 minutes, and every hold still ends within
  the 5 minutes of NFR-001 (at most 3 minutes before the own records take
  over, plus the one-minute run, plus processing). While the monitor is unreadable, a gap of 2 minutes or
  more in the own health records counts as an outage window instead, and
  komy is alerted that the monitor is down. The v002 rule (resume only
  after 15 minutes) is withdrawn.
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
- **One secret per party, never shared (F-002).** When a viewing is
  confirmed, the server makes two code secrets for it: one for the renter's
  phone and one for the lister's phone. Each phone receives only its own
  secret. At the viewing each app shows a short time-based code made from
  its own secret and the other party types that code in; this works with no
  signal on either phone (DEC-016, made two-way). The code a phone shows
  proves that its owner was there; the code it receives can be checked only
  by the server, which holds both secrets. Neither phone holds, or can work
  out, the code the other phone would show, so a modified or rooted app on
  one side cannot make the other side's code. A typed code carries a check
  digit so the app can catch a typing slip offline, which says nothing
  about whether the code is genuine.
- A record that carries a code made from the sending phone's own secret, or
  from any secret other than the other party's for that viewing, is
  refused and kept as evidence; so is a record whose code fails the
  server's check. A party can only obtain the other's code from the other
  party, which needs both to be together or the other to hand it over
  (collusion by both is not an attack on either). The number of code
  records the server accepts per party per viewing is limited (delegated
  value, at most 3).
- A check-in or "I'm here" made without signal is stored on the phone with
  its location, accuracy, mock-location flag and the other party's code.
  It counts as made at the time the code proves if (1) the code, checked by
  the server against the other party's own secret, is valid for a time
  inside the 30-minute window, (2) the location is within the
  SPIKE-003 distance, and (3) the server receives it within 24 hours of the
  close of the check-in window (Q-097, reading R-32 confirmed in Q-100), as
  moved by any outage. Without a valid code, or arriving later, it does not
  count and is kept as evidence only.
- A missing code never counts against anyone who checked in online
  (DEC-016); the code decides only whether a record made without signal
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
| Presence provisional | E5 or E7 is recorded with its moment tv + 30 minutes, but is not final until W, 24 hours later (Q-101); no refund, no landlord payment, no strike; the home stays held for this renter and takes no new reservation, also past H (Q-103) | W reached with no counted late record and no open disagreement about the presence row: the row becomes final and ends the hold, money and strikes follow it (E7 refund within 3 days of that moment), also when a report of renting elsewhere is open (Q-109, rule 10); a counted late record arrives: the records are re-read: both in: Visited with the hold end at the later of H and V (corner C20); renter in and lister not: E7, which stays provisional until W because the lister's own late record can still arrive (F-003); a disagreement about E5 or E7 is raised before W: the home stays held while the support team decides (rule 3 (i)), within 48 hours or E20; the decision says which row's facts are true (rule 11): E5 or E7 true: that row becomes final at the later of the decision and W; both present: Visited, with the hold end at the later of H and 3 hours after the decision (rule 3 (ii), corner C24, Q-113); a dispute about any other record does not hold the home (rule 3); a mismatch alert or a report opened in this state: see "Reviews during Presence provisional" |
| Visited | both checked in | renter records match: Signing (E23); renter raises a mismatch alert: Review pause (alert); hold end reached with no verdict: E13, landlord money 24 hours after the hold end (Q-090) |
| Signing | E23 applies; S = match + 5 days | second signature: E1; landlord refuses or marks rented: E8; at S: renter only signed E17 (a), landlord only signed E17 (b), neither E17 (c); renter cancels or refuses the contract: recorded as "renter will not sign", the state stays until S (rule 14, R-30, corner 10) |
| Review pause (alert) | an alert is open, listing "under review" | confirmed: E10; rejected (or marked false): back to the state it paused, all deadlines shifted (E11); not decided within 24 hours: E20, refund, no strike (Q-092, R-20) |
| Review pause (report) | a report of renting elsewhere is open (E22); the lister is asked automatically at the report moment (Q-088) | silent 48 hours: E9 (b), or E18, or E8 after a match; lister admits: E9 (d), or E18, or E8; disputed and found true: E9 (c), or E18, or E8; renter's report found false: E19; support team's report found false: back to the paused state, deadlines shifted (rule 13); not decided 3 days after the report: E20; if the report was opened in Signing, both signatures completed: E1, which closes the report (Q-089); a report made during the no-show wait follows "Reviews during Presence provisional" (Q-109) |
| Needs support | the hold is a restore case: running at the restore point or started in the lost window, with a confirmed write for it in the lost window by the request journal (test in "Restore and replay", F-021, F-023); an ended hold is never one; the home stays held for this renter (rule 3 (iii)) | the app opens a disagreement for the hold automatically at reopening, before the timer worker resumes, on behalf of both parties, with the restore record as evidence; the support team decides within 48 hours which row's facts are true (rule 11), or at 48 hours E20 refunds the renter with no strike (corner C25, Q-113); meanwhile only the Review pause list of deadlines is paused (hold end, 24-hour mark, 12-hour windows, second-offer window, signing deadline), and, when the decision leaves the hold running, those resume shifted by the open time in the state the decided facts give; W, the 24 hours for records made without signal, other cases' support limits, the lister's 48 hours and the E5 and E13 money wait keep running, moved only by outages ("Restore case pause", "Owner limits the restore case never moves", F-017) |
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
  until the check closes is not in this flow: it is parked for a later
  release by komy's answer Q-106 (SRC-038), not designed or tested now,
  corner C17);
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

### Reviews during Presence provisional (F-003, Q-109)
The v002 sentence "facts that arrive during Presence provisional are kept
in the log and applied only if the provisional row is replaced" is
withdrawn: it would have kept a report from pausing the home and asking the
lister at once (Q-088, E22). Every fact is applied when it arrives, and
komy's answer Q-109 (v017 rule 10, E5, E7, E22) settles which row wins:
- **Report of renting elsewhere made during W, or while a disagreement
  about E5 or E7 holds the home (rule 3 (i)).** It is accepted at once:
  the home already takes no new reservations; the lister is asked
  automatically at the report moment and the 48 hours start (Q-088); the
  3-day decision limit starts from the report. Neither W nor the
  disagreement's 48 hours pause (a review never pauses them).
- **The report is checked after the no-show facts are settled (Q-109).**
  While the presence row is not settled, the report's outcome rows (E8,
  E9 (b) to (d), E18, E19) and its E20 are not applied, even when their
  facts complete (for example the lister stays silent 48 hours); they are
  kept in the log. Then:
  (1) E5 or E7 becomes final (at W, or at the support decision that its
  facts are true): it ends the hold with its own fee and strikes, whatever
  the report says (E5: fee to the landlord, no strike; E7: full refund and
  the E7 strikes), and the report has no further effect on this hold: it
  is closed undecided, so it is never "found false" and never counts
  toward a repeat false reporter (R-29); the listing's pause for new
  reservations lifts with the hold's end (rule 4).
  (2) The facts show both people were there (a counted late record, C20,
  or a support decision, C24): the hold goes on as Visited and the report
  is checked under rule 10 as usual, from that moment: its rows whose facts
  are already complete (for example 48 hours of silence already passed)
  apply at once, in table order; otherwise it runs to its outcome, and its
  3 days still count from the report (an owner limit), so E20 can follow
  soon after.
  (3) E15, E16 (b) and E24 end the hold at any time, as always.
  Edge: when a "both present" decision and the report's 3-day limit fall at
  the same minute, the presence decision is applied first (Q-109: the
  no-show facts are settled first), then the report's E20.
  This needs no rule v017 does not hold; it is the timing of rule 10 as
  Q-109 sets it.
- **Mismatch alert during W.** Allowed only with E7 provisional (the renter
  checked in, corner C16); not with E5 provisional (the renter did not
  check in). W keeps running. Confirmed before the row is final: E10
  (refund; the same strikes as E7, rule 7). Rejected: back to Presence
  provisional; the hold end moves by the review time (E11) and W does not
  move. Undecided at 24 hours before W: E20 (refund, no strike), which sits
  above the row in dispute (Q-045). W reached while the alert is open with
  no counted late record: E7 becomes final (refund and strikes) and the
  alert closes for this hold; the support team still decides it for the
  listing (FR-022 (4) and the guardrail count, FR-034), with no further hold
  outcome (rule 4).
- **A counted late record arrives while a review is open.** It is applied
  at once. If it shows both present, Presence provisional ends with Visited
  and the open review then runs under the normal rules: an alert as in
  Visited; a report under rule 10.
- **A disagreement and a report about the same hold.** Each is its own
  case with its own limit. When the disagreement is about E5 or E7 (rule 3
  (i)), the report waits for it, as above (Q-109). Otherwise the first ends
  row whose facts are complete decides, in table order.

### State diagram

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
  SupportDecision --> Visited: both present (C24)
  SupportDecision --> E5orE7final: E5 or E7 true
  SupportDecision --> E20: undecided at 48 hours
  PresenceProvisional --> ReportWaits: report made (Q-109)
  ReportWaits --> E5orE7final: W reached or E5 or E7 found true
  ReportWaits --> ReportPause: both present (C20 or C24)
  PresenceProvisional --> AlertPause: alert with E7 provisional
  [*] --> NeedsSupport: restore leaves facts unprovable
  NeedsSupport --> E20: undecided at 48 hours (C25)
  NeedsSupport --> Visited: decided, hold resumes in the state its facts give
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
pre-outcome state can enter a pause and returns to the state it left, with
the limits of C16 (alerts only after the renter checked in) and of
"Reviews during Presence provisional" (W never pauses; a report made during
W waits for the no-show facts, Q-109). Needs support (after a restore) can
follow any pre-outcome state; it is drawn once and leaves only through the
automatic disagreement (C25): E20 at 48 hours, or the state the decided
facts give (Visited is drawn as one example). E15,
E16 (b) and E24 leave every pre-outcome state and are not drawn; outage
shifts move deadlines without changing state. E16 (a) is not a state of
the hold: it is the "no hold" path before T0.

### Precedence when facts complete together
The evaluator runs on every event and every due timer. It collects every
ends row whose trigger facts are complete and that is allowed in the
current state, and records the highest in the v017 draft order: E15 first
(fixed by Q-044 (f)); then E16 (b) (the money is no longer held, so no row
can pay it); then E24; then E1; then E20 and the rest of the table from E10
downward. E16 (b) and E24 above E1 follow R-26 (rows that give the renter
the fee back sit above rows that pay the landlord) and the v017 draft
order; this replaces the earlier draft's "E1 above TR". Orders fixed by
owner answers are kept: E20 above the row in dispute; E18 against E9, and
E9 against E6 and E7, by which happened first; E6 and E14 (b) above E2.
Timers due at the same minute are processed together. A tie in time
between a report or marking and the moment a request reaches 12 hours
unanswered is resolved by table order, so E18 wins (corner 7). While a
report is open only E15, E16 (b), E24, E20, E1 and the report's own
outcome rows (E8, E9 (b) to (d), E18, E19) can end the hold (rule 10), and,
for a report made during the no-show wait, a final E5 or E7 (Q-109, rule
10); such a report's own rows apply only once the no-show facts are
settled ("Reviews during Presence provisional"). A presence decision and a
report row due at the same minute: the presence decision first (Q-109).

### Timing corners: the design's answers
Corners 1 to 10 are those of Q-080 (PQ-80 in the requirements). C11 to C26
are corners the design found; C18, C20 and C22 were revised for v013, C17,
C18, C20 and C23 carry komy's answers Q-104 and Q-105 (SRC-037), and C24 to
C26 carry komy's answer Q-113 (SRC-039), which v017 takes into rule 3,
rule 11 and FR-021. The last column records komy's answer or says what is
still to confirm.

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
| C12 When money moves for rows decided from check-in records (E5, E7, E13) | E5 and E7: recorded at tv + 30 minutes, not final until W (24 hours later): no payout, refund or strike, the home stays held for the renter, a counted late record or a disagreement can change the row; final at W, then the E5 payout goes and the E7 refund goes within 3 days of that moment (rule 4). E13: recorded at the hold end, landlord money 24 hours later. A disagreement raised in those 24 hours waits for the support decision (48 hours) or E20. Rows decided by request and answer records (E2, E3, E4, E6, E9 (a), E12, E14 (b), E17, E18) and by a support decision or a signature pay at once | Decided (Q-090, Q-101, Q-103; v017 rules 4 and 9) |
| C13 Mismatch alert not decided within 24 hours | E20: refund, no strike; escalated to komy at 20 hours | Decided (Q-092, v017 E20) |
| C14 Landlord changes the contract and the renter gives no answer | Silence until H or S counts as not accepting: E4, refund | Accepted (Q-091) |
| C15 Lister wants to move a confirmed viewing | Not offered; absence is E7 or E5 | Accepted (Q-091) |
| C16 When a mismatch alert can be raised | Only after the renter checked in for this hold, and during the signing days | Accepted (Q-091) |
| C17 Payment unconfirmed, failed, reversed, or a service down (E16) | (a) unconfirmed in 10 minutes: shown failed, no hold, a late confirmation refunded automatically; (b) reversed during a hold: E16 (b), the hold ends, no payout, no strike. The support check (Q-098, design input of E16 (b)) opens a case at once, covers whether the provider confirms the reversal, whether the exact address had been released, and the renter account's earlier reversals, and is closed within 48 hours; it changes neither fee nor strikes. komy answered that the renter cannot reserve again until the check closes (Q-105 (b), SRC-037); that restricts who may reserve, which v017 does not provide for (BR-005 and BR-011: anyone with an account may reserve; E16 (b): the check changes neither fee nor strikes), so it is parked for a later release by komy's answer Q-106 (SRC-038), not designed or tested now; (c) our service or the payment provider down: deadlines inside the outage move later by the outage time (see Outages); a reversal after a final outcome is a reconciliation case for the support team and the provider | Decided (Q-093, Q-098); the 48-hour check target is a design answer; the Q-105 (b) reserve block is parked for a later release (Q-106, SRC-038), tracked for the lead to carry into the Gate 5 delivery map as a later-release item; meanwhile RISK-116 states the wider exposure |
| C18 The tour is removed during a hold | E24: refund at the removal, no strike; listers cannot remove a tour while a hold runs. Fraud found later (design input "by when fraud must be found"): no deadline while the hold's records are kept (CON-005); the strike goes only to whoever listed (R-33), is added and dated on the day the fraud is found, and counts 12 months from then | Decided (Q-092, Q-097, Q-100; dating decided Q-104 (b), SRC-037) |
| C19 The agent or caretaker who listed is removed during a hold | E15: refund at the removal | Decided (Q-092) |
| C20 A counted late record shows both were present (Q-103) | E5 and E7 do not apply; the hold returns to Visited as a normal viewed hold. Design input of rule 4 (how long it carries on for the renter's verdict): it runs to the later of H and V, where V is 3 hours after the late record reaches the server (the same 3 hours as buffer B); at that end with no verdict, E13. The home is never held for two renters: it stayed held throughout W. The app tells a renter whose record waited for signal to record the verdict now. V adds at most 27 hours after the check-in window closes | Decided (Q-104 (a), SRC-037) |
| C21 Viewing time inside our outage, lister absent | The renter's stored check-in without a code does not count, so the records give E5; because it falls in a recorded outage it opens a disagreement automatically; support decides within 48 hours or E20 refunds | No change to the rule (FR-029 needs the code); the automatic disagreement is a design control |
| C22 Lone offline renter: no signal at the home, lister absent, no outage | The renter's check-in without a code does not count; the records give E5 (fee to the landlord), provisional until W. When the stored record reaches the server, the app offers the renter a one-tap disagreement with the stored location and time attached; the support team decides within 48 hours or E20 refunds. Raised before W ends, it holds the home while it is decided (rule 3 (i)); the app shows the time left to raise it. No automatic disagreement outside an outage, because raising one is the renter's choice (FR-029) | Follows from the approved requirement (DEC-009); residual RISK-119, acceptance owner risk-owner |
| C23 How far after the hold a lister may offer a viewing (E14 (a); design input of rules 8 and 9) | The "time after the hold" choice on the lister's screen, and the server, accept only a time no later than T0 + 72 hours + A, the after-hold cap (see "Clock and values"); A = P minus 411.5 hours, where P is the provider's longest total holding period, extensions included, from RQ-006, so an after-hold hold still fits P with one presence disagreement decided at its limit, the 3 hours after it (C24), one rejected alert, one support-team report found false and one restore case decided at its limit (C25) (F-004; v017 rule 3); outages and repeated reviews are carried by the provider's extension on instruction (Q-110, CON-004). A lister who wants a later time can only confirm, offer inside the hold, or leave the request unanswered, which the existing rows (E6, E12, E14 (b)) settle; no new outcome | Decided in principle (Q-105 (a), SRC-037); the value of A waits on RQ-006 and komy's approval before real payments |
| C24 A disagreement during Presence provisional is decided "both present" (rule 11; F-004) | E5 and E7 do not apply (as Q-103 for a late record); the hold returns to Visited and runs to the later of H and 3 hours after the decision (the same 3 hours as C20 and buffer B); at that end with no verdict, E13. A decision that E5 or E7 is true makes that row final at the later of the decision and W. The home is held for this renter throughout (rule 3 (i)). A hold that has already ended is never restarted: a "both present" decision made after the hold ended (for example in the 24-hour wait for E13 money) starts no new hold, and rule 11 with that wait settles its money | Decided (Q-113, SRC-039; v017 rule 3 (i) and (ii), the owner time limits row for C24, NFR-001); the v013 requirement gap the first rework named is closed by the Q-114 amendment |
| C25 A hold whose facts cannot be proved after a restore (Needs support; F-008, F-021) | A hold running at the restore point or started in the lost window, with a confirmed write in the lost window by the request journal, is a restore case; an ended hold never is (test in "Restore and replay", F-023); proof counts per listed phone and re-entered staff decision (F-024). The app opens a disagreement for the hold automatically at reopening, before any deadline fires, with the restore record and any replayed actions as evidence; the support team decides within 48 hours, on elapsed time every day, which row's facts are true, or E20 refunds the renter with no strike at 48 hours; the home stays held and only the deadlines the accepted Review pause stops are paused meanwhile (hold end, 24-hour mark, 12-hour windows, second-offer window, signing deadline); W, the 24 hours for records made without signal, the support limits of other cases on the hold, the lister's 48 hours and the E5 and E13 money wait keep running, moved only by outages; a limit reached while facts are in doubt is not moved, and the row the decided facts give takes effect at the later of the limit and the decision ("Restore case pause", F-017); the restore time is an outage window (E16 (c)). No hold waits on a person without a limit | Decided (Q-113, SRC-039; v017 rule 3 (iii), rule 11, E20, NFR-009, VER-052); which deadlines pause is the design's answer to how this extension combines with the others (rule 3, design input), using the Review pause list komy accepted (corners 6 and 9, Q-091); for komy's confirmation with the other corners under Q-080 at design approval |
| C26 A payout falls due while a landlord's payout number change is waiting (F-009) | The payout goes at the row's moment to the landlord's previous verified number, which is still the landlord's own account (rule 1). Only if that payout fails (for example the old number is closed) is it retried and then sent to the new number at the end of the 72-hour wait; this is the one case where a landlord payout can arrive up to 72 hours after the moment its row names | Decided (Q-113, SRC-039; v017 FR-021); the 72-hour wait itself is the design's security control, residual RISK-103 (risk-owner) |

### Path catalogue (one automated test each)
Every path runs with a controlled clock and the payment stand-in, on a home
the landlord listed and on one an agent listed (and a caretaker where
strikes differ), checking the row, its moment, the fee instruction, when it
is sent, and the strikes. Boundary tests run each timer one minute before,
at, and one minute after its limit, and each pair of timers that can be due
together at the same minute (VER-056 (5)). Support limits run on elapsed
time every day (P62, Q-111). No path waits on an open question: the first
rework's two-option paths (P72, P73 on Q-109; P76, P77, P79 on Q-113; P78
on Q-110) now carry the single answer komy gave. Every path that touches a phone runs on Android phones only at launch
(CON-008).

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
| P49 | missing in-person code with both online location check-ins | row unchanged (DEC-016) |
| P50 | collect unconfirmed at 10 min; confirmation at 11 min | shown failed, no hold, automatic refund (E16 (a)) |
| P51 | payment reversed in each pre-outcome state, including Signing and a report pause | E16 (b), no payout, no strike, reconciliation entry |
| P52 | reversal after a final outcome | outcome unchanged, reconciliation case opened |
| P53 | our outage covering H, M, a 12-hour window, tv + 30 min, S, a support limit (each) | each deadline moved by the outage time; outcomes as without the outage |
| P54 | payment provider outage covering the same deadlines | same as P53 |
| P55 | outages of 1 minute (ignored), overlapping our and provider outages (counted once), worker holding without a fresh good check; monitor unreadable while the service is up, with a hold end due 1 minute after the monitor stops answering, and the monitor unreadable for 2 min 59 s and 3 min 1 s; a gap of 2 minutes in the own health records while the monitor is unreadable | as in "Outages": the own records take over at 3 minutes and the hold ends no more than 5 minutes after its flow moment (NFR-001); the gap is recorded as an outage window |
| P56 | tour removed (tenant withdrawal, support removal) in each pre-outcome state, including a report pause | E24, refund, no strike; lister cannot remove a tour while a hold runs |
| P57 | tour removed, fraud found during and after the hold, on a home the landlord listed, one an agent listed and one a caretaker listed | E24 refund stands; 1 strike to whoever listed only (landlord, or agent or caretaker and not the landlord), dated at the finding and counting 12 months from that day, also when the finding comes months after the hold ended (R-33, C18, Q-104 (b)) |
| P58 | agent or caretaker who listed removed in each state | E15 |
| P59 | renter offline with code, lister online: late check-in received 23 h 59 min after the window, before H | Presence provisional replaced by Visited; continues |
| P60 | lister offline with code, renter online: late "I'm here" within 24 h | E7 replaced by Visited; no strike, no refund |
| P61 | late record with code received at 24 h 1 min; late record without code; code valid for a time outside the window; location too far; a record carrying a code made from the sending phone's own secret (a self-made counterpart code); a code made from another viewing's secret; a fourth code record from the same party | does not count, kept as evidence; provisional row becomes final at W (F-002) |
| P62 | P06, P07, P26 to P31, P42 to P44 with the limits running across a Saturday and Sunday night | the same rows at the same elapsed-time limits, weekends and nights included (Q-111) |
| P63 | counted late record after H, both in; arriving 1 minute before W; and with H more than 3 hours away | hold runs to V (arrival + 3 h) and ends in E13 without a verdict, or E1 path after a match; with H later, runs to H; boundary at V minus 1 min, V, V plus 1 min (C20, Q-104 (a)) |
| P64 | viewing inside our outage, lister absent, renter stored check-in without code | E5 provisional plus automatic disagreement; decided row or E20 (C21) |
| P65 | subscription unpaid: reservations during grace, grace ends with a running hold, payment inside grace | grace keeps listings live; at day 7 listings stop and the hold runs on; payment inside grace restores; deletion clock starts at the end of the grace |
| P66 | E5 or E7 provisional with W ending after H; a second renter tries to reserve at H + 1 min and at W minus 1 min | refused both times; the home is never held for two renters (Q-103, VER-056 (5)) |
| P67 | outage covering W, and covering the 24-hour arrival limit for a record made without signal | W and the arrival limit move by the outage length; a record arriving inside the moved limit counts |
| P68 | E16 (b) reversal: support check case opened and closed in 48 h; reversal during W | no payout, no strike, case recorded; W stops mattering because the hold has ended |
| P69 | lone offline renter: renter check-in without code, lister absent, no outage; renter raises the offered disagreement, or does not | without disagreement: E5 final at W, landlord paid; with it: the support decision, or E20 refund at 48 h (C22, RISK-119) |
| P70 | longest hold of "Longest hold": E21, E7 provisional, disagreement raised at W minus 1 minute and decided "both present" at its 48-hour limit, match at 3 hours after the decision, rejected alert in signing, support-team report found false, then a restore leaving the signing facts unprovable, decided at its 48-hour limit; and the shorter chains without the restore case (384.5 h) and with a late "I'm here" instead of the disagreement | ends at about 432.5 h (the shorter chains at about 384.5 h and 336.5 h) with the row its facts give; the payment stand-in still holds the fee until then, through its extensions (P78) |
| P71 | after-hold offer at the cap (T0 + 72 h + A), at the cap plus 1 minute, and the P70 chain after an accepted offer at the cap, with a test value of A | at the cap: accepted, E14 (a); plus 1 minute: refused by the server and not shown on the lister's screen; the chain ends no later than T0 + P, with A = P minus 411.5 h (C23, Q-105 (a)) |
| P72 | E7 provisional, then a report of renting elsewhere made during W: lister asked at once; the lister silent 48 h, the lister admits, the report disputed and found true, a renter's report found false, a support team's report found false, the report undecided at 3 days; each with W reached first, and with a counted late record showing both present before W | home paused and lister asked at the report moment (Q-088); W reached: E7 final at W, refund within 3 days of W and the E7 strikes, whatever the report says, and the report closed undecided with no effect on the hold (Q-109); both present first: Visited, and the report then checked under rule 10 (E9 (b) to (d), E19, rule 13, E20 as its facts give) |
| P73 | E5 provisional, then a report during W, each outcome as in P72 | W reached: E5 final, landlord paid at W, no strike, report closed with no effect on the hold (Q-109); both present first: as P72 |
| P74 | E7 provisional, then a mismatch alert: confirmed before W; rejected before W; undecided at 24 hours before W; still open at W; and an alert attempt with E5 provisional | E10; back to Presence provisional with the hold end moved and W unchanged; E20; E7 final at W and the alert closed for the hold; refused (C16) |
| P75 | renter's counted late record arrives (renter in, lister not), then the lister's counted late record arrives before W; and without the lister's | Visited (C20); E7 provisional until W, then final (F-003) |
| P76 | disagreement raised during Presence provisional and decided: both present after H; both present before H; E5 true; E7 true; undecided at 48 h | Visited to the later of H and decision + 3 h, then E13 or the E1 path (rule 3 (ii), C24, Q-113); E5 or E7 final at the later of the decision and W; E20; a second renter refused throughout (rule 3 (i)) |
| P77 | restore of the database to a point 5 minutes earlier with confirmed actions lost: phones replay signed receipts; one hold still unprovable, decided at 47 h in each pre-outcome state, and undecided at 48 h across a weekend | replayed actions applied by their receipt time, once each; the unprovable hold goes to Needs support with an automatic disagreement; only the Review pause list is paused (hold end, 24-hour mark, 12-hour windows, second-offer window, signing deadline); decided: the hold resumes in the state its facts give with those deadlines shifted by the open time; undecided: E20, refund, no strike. While the case is open, each of these reaches its limit unmoved except by the restore's outage window: W with E7 records; a record made without signal arriving 1 minute after its 24 hours (does not count) and 1 minute before (counts); a replayed receipt for a check-in (counts at its signed time); a mismatch alert undecided at 24 h: with the case already proved, E20 at 24 h; with the case unproved at 24 h, E20 at the later of 24 h and proof or decision; with the staff rejection of that alert lost and re-entered after 24 h, E11, no E20 (F-025); a report with the lister silent at 48 h, case proved (E9 (b) at 48 h) and with the lister's answer lost and unreplayed (row at the later of 48 h and proof or decision); a report undecided at 3 days on a hold that is not a restore case (E20 at 3 days) and on an unproved restore case (E20 at the later of 3 days and proof or decision) (F-025). Phone-started replay: a phone whose sign-up, session and confirmed actions all fall in the lost window resends its receipts at its next contact once it sees the new restore number, and its hold is rebuilt; the same phone first contacting after 72 h finds its receipts expired and the hold in Needs support. Restore-case test (F-021, F-023): at reopening, before the timer worker resumes, a running hold with a journal write in the lost window becomes a case; a running hold with none does not, and its deadlines fire as normal; an incomplete journal falls back to every running hold. E5 ended case: E5 recorded before the restore point, no write in the window, nobody opens the app: not a case, landlord paid at the end of the 24-hour wait (moved by the outage), never E20. E5 with a disagreement raised in the window: restored from the journal line, money waits for it, decided or E20 at 48 h from its journal time. E1 ended case: both signed before the restore point, payout only waiting to be confirmed sent: resent under its key and reconciled, never refunded. Per-phone proof (F-024): the landlord, whose second signature was made on phone 1, contacts from phone 2: the case stays unproved; phone 1 replays: proved. Lost staff decision: an alert rejection in the lost window is re-entered from the journal line and the records, dated at its journal time, logged. E17 example: the landlord's second signature lost, the landlord's phone silent past S: no E17 (a) fires at S; the phone replays at 30 h: support decides E1; never replays: E20 at 48 h. E13 example: the renter's match verdict lost, the hold end passing during the case: no E13; replay: Signing from the verdict's signed time. A valid receipt arriving after the case was decided: kept as evidence, row unchanged; arriving in an E13 money wait: a disagreement can be raised (rule 9). Fallback case (F-026): journal with a sequence gap, a running hold whose lost write fell in the gap: the case lists nothing, is not proved at reopening, no limit fires on its restored facts, and it ends only on support's decision or its E20 at 48 h. Money already moved (F-027, F-036, Q-155): an E1 payout the reconciliation finds carried out in the lost window is recorded against the hold's instruction before reopening; the case closes on the payout, no refund is ever instructed, and support records E1 and decides its strikes; a refund found carried out is recorded likewise, and a later E20 sends no second refund (the server checks its own record first; the provider key is a second guard). Lost decision on an ended hold (F-028): an E5 disagreement decided in the lost window: no E20 at its 48 h until the decision is re-entered; the row takes effect at the later of 48 h and the re-entry, landlord money waiting meanwhile (rule 3 (iii), C25, Q-111, Q-113, F-017, F-020, F-021, F-023 to F-028, VER-106) |
| P78 | a hold still running 72 h before the provider's holding deadline (by repeated alerts and an outage), with the stand-in extending, refusing, and not confirming the extension; two extensions in one hold; a repeated extension instruction | extension sent 72 h before each deadline and confirmed by re-query; the hold ends by its own row with no outcome changed; on refusal or no confirmation: retries, alert to support and komy at once and again 24 h before the deadline, the hold goes on under its rows; a repeat instruction is applied once (Q-110, CON-004, RISK-102) |
| P79 | payout due (E1, E5 after its wait, E13 after its wait, E17 (b), E19, E2, E3) during a payout number change wait; old number works; old number fails | paid to the old verified number at the row's moment; on failure, retried and sent to the new number at the end of the 72 hours (C26) |
| P80 | E7 provisional with W ending inside an outage, and a report and an alert open | W moves by the outage only, not by the reviews; outcomes as P72 and P74 |
| P81 | E7 provisional, a disagreement about E7 raised before W (rule 3 (i)), then a report made: the lister silent 48 h while the disagreement is open; the disagreement decided "E7 true"; decided "both present"; decided "both present" at the same minute as the report's 3-day limit | E7 true: E7 final at the decision, refund and E7 strikes, report closed with no effect; both present: Visited, and the report's complete facts apply at once (E9 (b) with its strikes, by table order); same minute: the presence decision first, then the report's E20 (Q-109) |
| P82 | a "both present" decision made after the hold ended (during the 24-hour wait for E13 money); a disagreement about a record other than E5 or E7 raised during a hold | no new hold, the money follows rule 11 and the E13 wait; the other dispute does not hold the home past its end (rule 3) |
| P83 | C24 decision made during W, before H, and after H; C24 decision when H is later than decision + 3 h | the hold ends at the later of H and decision + 3 h; C24 never shortens a hold (rule 3 (ii)) |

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
  runs every minute, claims due rows so that each fires exactly once even
  if two workers run (contractual, ADR-002 (4); the claim method, for
  example a skip-locked query, is delegated), and feeds them to the flow as
  clock events, only while the service is confirmed up (a fresh good
  external check, or the own health records when the monitor cannot be
  read; see "Outages"). A missed run is caught up after any outage window is
  recorded and applied, in due-time order; each outcome records the moment
  the flow gives, not the moment it was processed (NFR-001 allows 5
  minutes; an alert fires at 2 minutes late).
- **Idempotency.** Every phone action carries a client-made action id; a
  repeat with the same id returns the first result (this also makes a
  stored offline check-in safe to resend). Every money instruction has a key
  "hold id + instruction kind", so a resend can never pay twice. Provider
  webhooks are deduplicated by provider event id.
- **Payment sender (ADR-003).** An outbox row is sent to the provider at
  its moment and retried on failure. Contractual (ADR-003): the first retry
  within 5 minutes, retries at least hourly after that, and an alert to the
  support desk and komy after at most 24 hours of failure, leaving 2 days
  inside the 3-day refund limit (NFR-006). Example only, within those
  limits (delegated): retries after 1, 5, 15 and 60 minutes, then hourly.
  Before acting on a webhook, the server re-queries the provider for the
  payment's status.
- **Payout number change (F-009).** A landlord changes the payout number
  in the app after the phone code is asked again. No staff member checks
  it: the registration approver's role stays as FR-024 sets it
  (registrations and IDs only). The controls are automatic: a notice to the
  old number and in the app with a "this was not me" action that freezes
  the change and opens a support case; a name check of the new number
  against the landlord account's name if the provider offers one (RQ-006
  (10)); and a 72-hour wait during which no payout goes to the new number.
  A payout that falls due during the wait goes to the previous verified
  number at the row's moment; only if that fails is it sent to the new
  number at the end of the wait (corner C26, Q-113, FR-021).
- **Provider holding extension (Q-110, CON-004).** For each held payment
  the server keeps the provider's current holding deadline and sends the
  extension instruction 72 hours before it, with the key "hold id +
  extension number", confirmed by re-query; failures retry within the
  money-instruction limits and alert at once ("Longest hold").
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
- **Restore and replay (F-008).** Every party action the server confirms
  (request, answer, acceptance, refusal, check-in, "I'm here", verdict,
  signature, cancel) returns a receipt signed with a server key kept in the
  secret service, carrying the action id and the server time. The app keeps
  each confirmed action with its receipt for 72 hours after confirmation
  (the 5-minute recovery point plus a margin for a restore within the
  2-hour recovery time and a phone that is off for a weekend). Sign-up,
  phone confirmation, sign-in and payment start also return receipts, so a
  phone can prove an account or session the restored database no longer
  holds. **Replay starts from the phone (F-020).** The restored database
  cannot know every phone that was active in the lost window (its
  sessions, push tokens and sign-ups may be gone), so the server does not
  rely on asking them. Every restore raises a restore number, which the
  server returns with every response and in a small public status
  answer. Each app sends the restore number it last saw with every
  request and checks the status answer when it starts and when signal
  returns; when the number has changed, or the server says its session is
  unknown, the app first resends every receipt it still holds that the
  server has not acknowledged under the new number, through a replay
  connection that needs no session (the server signature is the proof),
  and only then signs in again. Each receipt is applied once (by its
  action id) at its signed server time, which a phone cannot forge, and the
  server acknowledges it under the new number. As a nudge only, the server
  also sends a push and a text message to every party of a hold it still
  knows, and to the numbers in the provider's records for payments it does
  not know (found by the reconciliation below).
  **Request journal (F-023, F-024).** Besides the database, the request
  service writes one journal line for every confirmed write, by a phone or
  on the staff website, before it returns the response: action id, hold id
  and case id if any, account id, app installation id (or staff account),
  action kind and server time, with a sequence number per service
  instance; no names, numbers, locations or other content. The journal is
  kept in the platform's log service in the same region (DEC-008) for 7
  days, outside the database, so a database restore does not lose it. The
  7 days is komy's data-owner answer Q-154 ("7 days (Recommended)", F-029).
  After a restore, the lost window (restore point to failure) is read from
  it, and its sequence numbers show whether it is complete.
  **Which holds are restore cases, and when (F-021, narrowed for F-023).**
  The test is applied once, at reopening, before the timer worker
  resumes. A hold is a restore case when it was running at the restore
  point, or started in the lost window, and the journal shows at least
  one confirmed write for it in the lost window (or the provider
  reconciliation shows a payment the database does not know). Only those
  holds have a fact a lost action could change; a running hold with no
  write in the window has complete facts, and its timers are recomputed
  from the restored log. A hold whose outcome was recorded before the
  restore point is never a restore case and is never reopened (rule 4):
  - its money moves as its row gives; a payout or refund only waiting to
    be confirmed sent is resent under its idempotency key and checked by
    the reconciliation, never refunded or changed (for example E1 after
    both signed, E5 after the renter did not come);
  - if the journal shows a disagreement raised in the lost window during
    its E5 or E13 money wait, that disagreement was really raised: it is
    restored from the replayed receipt or, until the receipt comes, from
    the journal line, dated at its journal time, and the money waits for
    it exactly as for any rule 9 disagreement, decided within its 48 hours
    from that time or E20 (rule 11). Nothing else holds the money, and no
    disagreement with a refund default is opened for an ended hold.
  If the journal for the window is incomplete or unreadable, the fallback
  is the wider test of the first F-021 rework (every hold running at the
  restore point), still never including ended holds, and the gap is
  named in RISK-124. A fallback case has no journal list to count, so it
  is never proved by the journal: it stays unproved until the support team
  decides it, on the records, the receipts phones replay and the parties'
  accounts, or until its own E20 at 48 hours; every limit on it takes
  effect as for an unproved case below (F-026).
  For each restore case the app opens the C25 disagreement at reopening,
  so rule 3 (iii) holds its home from that moment.
  **When a restore case is proved (F-024).** Proof counts per phone, not
  per party: the case's facts are proved when every app installation the
  journal lists for that hold in the lost window has replayed its
  receipts under the new restore number, and every staff decision it
  lists has been re-entered. A party who contacts from another or a
  reinstalled phone does not prove the case; the staff screen shows each
  listed installation and decision and whether it is recovered.
  **Lost staff decisions (F-024).** Staff actions return no receipt, so
  every staff decision the journal lists in the lost window (an alert
  confirmed or rejected, a report or disagreement decided, a registration
  decided) is re-decided by the support team from the records and the
  journal line, entered as a re-entry that cites the restore record and
  the journal line, dated at the original journal time, and logged in the
  staff action log. Until it is re-entered, its case's facts are in doubt.
  The support team decides each restore case within 48 hours (rule 11) and
  is guided to decide once the case is proved, or when a listed
  installation has not replayed, on the journal lines and the accounts the
  parties give; otherwise E20 at 48 hours refunds the renter with no strike,
  the bounded answer komy chose for C25 (Q-113).
  **Limits during an unproved restore case (F-025).** For a hold that is
  not a restore case, every limit, including another case's E20 (an
  alert's 24 hours, a report's 3 days, a disagreement's 48 hours), fires
  at its limit as without a restore. For a restore case that is already
  proved at the limit, the same. For a restore case still unproved at the
  limit, the limit is not moved, and its row, another case's E20
  included, takes effect at the later of the limit and the moment the case
  is proved or decided, with the recovered facts applied at their own
  times first; so a re-entered rejection of that alert gives E11, not E20.
  Only rows that arise from new facts after reopening end such a hold at
  once: E15, E16 (b), E24, and the restore case's own E20 at its 48 hours.
  **Lost decisions on an ended hold's disagreement (F-028).** An ended
  hold is not a restore case, but a rule 9 disagreement raised during its
  E5 or E13 money wait may have been decided in the lost window. When the
  journal lists that decision, the disagreement does not take E20 at its
  48-hour limit until the decision is re-entered (see "Lost staff
  decisions"); its row takes effect at the later of the limit and the
  re-entry, and the landlord money keeps waiting meanwhile. Money already
  sent on the lost decision is handled as below.
  **A valid receipt that arrives after its hold's row fired (F-021).**
  With that test, a receipt for a lost action can arrive after an ends row
  only once its case has been decided, because no row fires on a limit
  while an unproved case is open. Such a receipt is checked and kept as
  evidence; it does not reopen the decided case or change the row, the
  fee or the strikes (rule 4). If it arrives during the 24-hour wait for
  landlord money in E5 or E13, the party may raise a disagreement under
  rule 9 as for any other fact, and rule 11 settles it. So a lost second
  signature cannot give E17 (a) at S on the restored facts: the journal
  makes the hold a restore case, S is paused, and support decides E1 once
  the landlord's phone replays, or on the journal line and accounts, or
  E20 at 48 hours. The same holds for a lost match verdict (no E13 at the
  hold end) and a lost cancel or refusal. A listed phone that does not
  make contact within the 72 hours its receipts are kept cannot replay;
  C25 bounds its case (RISK-124). Money instructions and payments
  lost in the restore are found again by the provider reconciliation before
  reopening.
  **Money already moved in the lost window (F-027).** The server writes an
  outcome and its money instruction in one transaction (ADR-003), and the
  instruction's idempotency key names the hold and the kind, so a payout or
  refund the reconciliation finds carried out in the lost window proves
  that the hold reached an outcome with that money direction. Before
  reopening, the server records each payout or refund the reconciliation
  finds against the hold's money instruction, as carried out, and from then
  on never instructs a second money movement for that hold's fee: no
  second refund after a refund, and no refund after a payout (F-036). The
  provider's idempotency key ("hold id + kind", ADR-003) stays as a second
  guard only. For its restore case, or its ended-hold disagreement:
  - a refund found carried out settles the money; the case's E20 at 48
    hours, if it comes, records E20 against the refund already made and
    sends nothing;
  - a payout found carried out proves the outcome, as komy chose in Q-155
    (option B, "The payment stands"): the payment actually made counts as
    the hold's outcome and the case closes, with no refund to the renter.
    The support team records which row paid the landlord, and decides any
    strike that row carries, from the payout record, the journal and the
    parties' receipts (Q-155, FR-031).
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
| Provider holding extensions | CON-004, FR-021, RISK-102 (F-005, Q-110) | any extension refused or not confirmed; any hold within 24 hours of its provider holding deadline without a confirmed extension | support, komy |
| Live-copy intake switch | DEC-016, RISK-123 | any change of the switch; any real sign-up, publication or collect attempted while it is off | komy |
| Uptime monitor unreadable | NFR-001, NFR-011 (F-007) | history not readable for 3 minutes (own health records take over) | komy, building team on-call |
| Vault and vault key access by any identity other than the server's; any permission change on them | NFR-003, BR-014 (F-012) | any | komy as data-owner, registration approver |
| Payout number changes and "this was not me" freezes | FR-028, RISK-103 (F-009) | any freeze | support, komy |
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
| NFR-001 hold ends when the flow says, within 5 minutes | server clock only; deadlines as rows fired every minute; outcomes stamped with the flow's moment; firing held while the service is not confirmed up, then caught up; when the uptime monitor cannot be read, the service's own health records take over after 3 minutes, so a monitor failure never delays a hold end past 5 minutes (F-007); the end moves only through E11, E14 (a), E16 (c), E21, E22, E23, the no-show wait W, and the three rule 3 extensions of Q-114 (the presence disagreement, the 3 hours after a "both present" decision, C24, and the restore case, C25), plus the C20 verdict time V that Q-104 (a) set as the design input of rule 4; E14 (a) bounded by the after-hold cap A (C23); lateness alert at 2 minutes | VER-019, VER-056, paths P01 to P83, VER-101 |
| NFR-002 tour 3 to 8 minutes, or up to 12 for more than 4 bedrooms | the recorder enforces the minimum and the maximum for the home's bedroom count; the server re-checks the uploaded length | VER-024 |
| NFR-003 IDs seen only by the approver and the named backup | sensitive store with its own keys; view-only release to those two sessions with a second factor; every view logged (ADR-005) | VER-025, VER-040 |
| NFR-004 breach reported within 72 hours (Kenya) | written breach procedure; provider terms oblige quick notice to komy; logs and the ID viewer log show what was reached | VER-026 |
| NFR-005 floor areas within 5% | every size typed in from a tape and labelled "measured by hand" (FR-013, DEC-015); renter match check, mismatch alert with tape photos, strikes; after-launch tape sample of 5 randomly chosen live listings a month with the landlord's agreement (Q-150, Runtime flow 11); nothing checks sizes before launch (RISK-017, residual) | VER-007, VER-012, VER-039 |
| NFR-006 refunds within 3 days | refund instruction written with the outcome; outbox retries; alerts at 24 and 48 hours unconfirmed; for E7 the 3 days count from W (rule 4) | VER-020, VER-021, VER-102 |
| NFR-007 alerts decided within 24 hours | case countdown; alerts to support at 12 and 20 hours and to komy at 20; E20 by timer at 24 hours | VER-021, P44 |
| NFR-008 registrations within 2 working days | queue shows age in working days; alert at 1 working day to the approver and backup | VER-051 |
| NFR-009 other disagreements within 48 hours or refund | case countdown on elapsed time every day, weekends included (Q-111); E20 by timer at 48 hours; a hold left unprovable by a restore gets a disagreement opened automatically (C25) | VER-052, P42, P43, P62, P76, P77 |
| NFR-010 data requests within 14 days | support desk case with a 14-day clock; alert at 10 days; deletion through the nightly job | VER-053 |
| NFR-011 99.5% available each month | warm request instance on managed containers, managed PostgreSQL with point-in-time recovery, RTO 2 hours so one restore fits the month's budget; "down" = two consecutive failed one-minute external checks of a health address that also reads the database, planned maintenance counted as down; monthly figure from the monitor history; a two-zone database is the first step if a month is missed (RISK-120) | VER-057, VER-110 |
| NFR-012 9 of 10 tours start within 5 seconds on about 5 megabits per second 4G | adaptive streaming from the video service's edge (ADR-009) with a low first quality step and short segments, the tour's playback link and first segment requested when the listing page opens, poster frame shown at once (designer background knowledge, unverified; settled by the field test); time to first frame reported by the app | VER-060, VER-109 |
| NFR-013 uploads resume after a lost signal | resumable chunked upload with one ticket per media id; recording kept in the app's private storage until the server confirms; no refilming and no duplicate | VER-058, VER-109 |
| CON-008 Android first | launch release Android only; iPhone later with the hosted build service, no server change | VER-059, ADR-004 |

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
**Conditions before anything real (F-001, DEC-015, DEC-016).** komy chose
conditional design approval (Q-108, SRC-039). After Q-146 the conditions
are recorded in DEC-015 (risk-owner) and DEC-016 (product-owner), both
decided Option A, which supersede DEC-010 and DEC-011 (themselves
superseding DEC-004 and DEC-006). Camera measuring and its trial
(SPIKE-001) are gone, and DEC-015 puts nothing in their place. So the
design may be approved with the at-the-home distance and the provider's
holding period still pending; what was "before design approval" is
"before any real person, real home or real fee in the service". Stated
plainly, so that approval does not quietly relax a condition an owner
acknowledged:

| Condition | Set by | Must hold before | Status | Reported to |
| --- | --- | --- | --- | --- |
| Measuring part of the condition: none. Sizes are typed in from a tape and labelled "measured by hand"; no measuring trial is run (Q-146, VER-039) | DEC-015 (Option A), which is DEC-016 (a) | not applicable | decided | risk-owner |
| SPIKE-003 run in Kenya and passed: a distance accepting at least 95% of genuine check-ins at the test homes while rejecting a phone 500 metres away; the smallest such distance set as the at-the-home distance | DEC-016 (b) | Rollout step 5 (first real person, home or fee) | not yet run: needs a location-only test app and a named person in Kenya (Q-083 no longer applies; field-day question proposed in 03-options) | product-owner |
| If SPIKE-003 finds no distance that separates: the check-in choice returns to the product-owner as a new record, and the condition is not met | DEC-016 | step 5 | applies only on failure | product-owner |
| The provider's written confirmation (RQ-006, DEC-003): it holds a fee and pays out or refunds on instruction, extends the holding time on instruction (Q-110, CON-004, VER-048), confirms or fails a payment within 10 minutes and reports reversals (DEC-009) | DEC-016 (c) | step 5, so the no-money pilot also waits for it (Q-115, SRC-040; DEC-016 Option A) | not yet asked | sponsor (provider choice), risk-owner and product-owner (condition met) |
| Before both hold: test copies only, made-up people, homes and payments, a test distance; the trial in real empty homes recording numbers only; closed-test testers with made-up identities (Q-115, SRC-040) | DEC-015, DEC-016 | until step 5 | in force; enforced by the live-copy intake switch (Deployment) | komy |
| RISK-017 (typed-in sizes may be wrong or inflated) accepted or not by the risk-owner on its v017 wording; the after-launch tape sample is set by Q-150 (5 randomly chosen live listings a month, by the person in Kenya, with the landlord's agreement), so it is not a condition of step 5 | DEC-015, Q-150, requirements v017 | design approval (acceptance is the risk-owner's step; it is not a condition of step 5) | open | risk-owner |
| SPIKE-002 (web pages on Android) run; if it passes, the install choice (DEC-014) is shown to komy again | DEC-009, DEC-014 | not a condition of approval or of step 5 | not yet run (same real phones) | product-owner |
| RQ-005 (Kenya's cross-border rules) | 03-options | done | met (SRC-029, low) | none |

The live-copy intake switch is turned on only by komy's staff account, and
only after each condition above is recorded as evidence and reported to
the named capacity (VER-107). 03-options "Readiness for options review"
is brought in line with this table.

1. Local and test copy only, made-up data, payment stand-in and provider
   sandbox. Hold flow test suite P01 to P83 must pass in full (VER-056 (6)).
2. RQ-009 checks done (database and backups in the region; vendor rates and
   locations; the vault permission and audit features, RQ-009 (e)) before
   the live copy is created; RQ-006 answered in writing before a payment
   provider is chosen (DEC-003) and before step 5 (DEC-016).
3. Field trials with a throwaway location-only Android test app (SPIKE-003,
   with SPIKE-002 on the same day) by a person komy names in Kenya (Q-083
   no longer applies; field-day question proposed in 03-options), in real
   empty homes recording numbers only, with no address, person or belonging
   (03-options D12; Q-115, SRC-040: no real home is listed in the service,
   though empty homes are used in a trial); results recorded as evidence and
   the at-the-home distance reported to the product-owner (DEC-016). On
   failure, the new decision record of the table above comes before step 5.
   The same person runs the tour start and upload checks on Kenyan 4G with
   mid-range Android phones (VER-060, VER-058, field procedure VER-109). If
   SPIKE-002 passes, the install choice (DEC-014) is shown to komy again
   (DEC-009).
4. Android closed test in Google Play (12 testers, 14 days for a personal
   account, PQ-86) on the test copy, with made-up listings and identities
   (Q-115, SRC-040): no real IDs, no real homes, the text-message provider's sandbox
   or test numbers, and testers' own Google accounts held by Google only.
5. Kenya pilot with a few real landlords and **real personal data but no
   real money (F-013)**, and only after all of these: every condition in
   the table above holds and is reported (DEC-015, DEC-016), including the
   provider's written reply (Q-115, SRC-040); the Kenyan lawyer has confirmed the
   hosting route (DEC-008: before any real data) and DEC-008's consent,
   notice and provider safeguard steps are done (VER-107); the lawyer has
   answered FR-025 (h), keeping a lister's ID for a year after consent is
   withdrawn (Q-112); komy has answered Q-117 (keeping period for the ID
   and details of someone refused or withdrawn before any listing goes
   live), and the requirements amendment or confirmed reading it leads to
   is in place, confirmed with the lawyer (F-022); the support team,
   approver and backup are named (Q-094). Then komy turns on the live-copy intake switch for sign-ups and
   listings only; payments run on the provider's sandbox, so no real fee is
   taken. The pilot handles real names, phone numbers, IDs and proofs,
   tours of real homes and exact addresses, in the live copy only. It
   measures VER-033 (mismatches at first viewings and approval workload
   with real registrations).
6. Live: real payments switched on by a configuration flag owned by komy as
   sponsor, only after: the lawyer confirms the payment route (RISK-004,
   Q-084, Q-015); a provider is chosen that meets CON-004 in writing,
   including extension on instruction (Q-110, VER-048), or, if every
   provider sets a total limit on extensions, komy has decided that case
   under DEC-003 ("Longest hold"); the after-hold cap A is set from RQ-006
   and approved by komy (Q-105 (a), corner C23); and a named operator is in
   place for the recovery steps that need a person (see "Operational
   ownership", F-015). The country pause (FR-034) is a built-in control,
   not a flag.
7. iPhone later, when komy says so (CON-008): the Apple account and the
   hosted iPhone build service are added; the server needs no change.
- Flags: live-copy intake (off until the DEC-015 and DEC-016 conditions
  hold); payment live or sandbox; live calls on or off; past-tenant
  reviews on or off (off until Q-026 is answered); each bought part can be
  switched to its stand-in in test copies only. There is no support clock
  flag: the limits count every day (Q-111).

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
  version is unsafe. Filming changes ship behind a server switch, as in
  design v006. There is no measuring switch: sizes are always typed in
  (Q-146), so no measuring version exists to fall back from.
- Data: point-in-time restore of the database (see 05-data-and-risk); after
  a restore, the deletion log is replayed, the phones' signed receipts are
  replayed ("Restore and replay") and the provider reconciliation is
  run before the service reopens; the restore time is recorded as an outage
  window, so deadlines inside it move (E16 (c)).

## Operational ownership
- komy holds every capacity (sponsor, product-owner, architect, data-owner,
  risk-owner, delivery-rep) and the accounts: Google Cloud, payment provider,
  Google Play, Africa's Talking, Cloudflare, LiveKit, monitoring; later Apple
  and the build service.
- Support team, registration approver and backup: not yet named (Q-094).
  The support limits count elapsed time every day, weekends and nights
  included (Q-111), so cover is needed on weekends; a missed limit refunds
  renters automatically (E20).
- On-call for outages: nobody yet. The building team fixes code; until Q-094
  names someone, komy receives every alert.
- **Which recovery steps are automatic, and which need a person (F-015).**
  komy is non-technical and works from a tablet (CLAUDE.md), so the design
  does not count on komy to operate the system.

  | Step | Automatic? | Who acts otherwise |
  | --- | --- | --- |
  | Restart of a crashed request or worker instance | yes: the managed container service restarts it and keeps one worker always on | nobody |
  | Catch-up of missed deadlines, outage windows, deadline shifts | yes (timers, "Outages") | nobody |
  | Retries of money instructions; refund-unconfirmed alerts | yes (outbox) | support acts on the alert |
  | Point-in-time backups | yes (managed) | nobody |
  | A defaulted support case (E20) | yes, by timer | nobody |
  | Database restore after loss or corruption (RTO 2 hours), deletion replay, reconciliation, replay request to phones | no: a runbook, written so that a building-team session can run it with time-limited live access komy grants | a named operator |
  | Key or vault recovery; break-glass on the vault | no | komy with the operator |
  | Acting on reconciliation differences with the provider | no | support with the provider; komy for money decisions |
  | Moving to two database zones if a month misses 99.5% | no | operator, after komy approves the cost |
  | A region-wide outage | no automatic recovery (single region, DEC-008); deadlines shift (E16 (c)) | operator |

  Condition before real money is switched on (Rollout step 6): a named
  operator (a person or a contracted service) who can run the restore
  runbook within the 2-hour RTO at any hour, with the restore drill
  (VER-106) passed by that operator; recorded in VER-107. Until then, the
  steps marked "no" rest on komy starting a building-team session, which
  cannot meet the RTO at night: residual RISK-122 (acceptance owner:
  risk-owner).
- Cost owner: sponsor (komy). Estimated running cost above; ceiling pending
  Q-094.

## Stack selection
Drivers: CON-007, NFR-001 and FR-021 (a tested state flow with a controlled
clock and exact money instructions); FR-005, FR-013 and NFR-005 (in-app
filming, sizes typed in by hand with no camera measuring, DEC-014 and
DEC-015); FR-027 (right-
to-left Arabic later, DEC-005); NFR-003 and BR-014 (sensitive data under
komy's control, DEC-007); DEC-008 Option A (one region abroad, safeguards,
consent, notice); NFR-011 to NFR-013 (99.5% a month, 9 of 10 tours start
within 5 seconds on about 5 megabits per second 4G, resumable uploads);
CON-008 (Android first); CON-001 (two repositories); DEC-009 (direction
kept after the v013 amendment, still standing for v017); CON-004 with Q-110
(a provider that extends its holding time on instruction); DEC-015 and
DEC-016 (nothing real before the check-in trial and the provider's written
reply, so the build starts on test copies); the
agent building team works in cloud Linux sessions; komy is solo and
non-technical, so running work must be small; cost (ceiling pending Q-094).

**Phone app.** Alternatives compared:

| Criterion | React Native with Expo (chosen) | Flutter | Two native apps (Kotlin and Swift) | Unity for the whole app |
| --- | --- | --- | --- | --- |
| Requirements fit | camera recording with a maximum length, location and push documented (SRC-027); no measuring module needed (DEC-014, Q-146); right-to-left documented (SRC-027) | camera and location by plugins; right-to-left not retrieved (SRC-027) | best access to camera and location | its main advantage, cross-platform augmented reality (SRC-027), is no longer needed; poor for forms, lists, payments and two-language text |
| Agent team in cloud Linux | Android builds on Linux, which is all that launch needs (CON-008); iPhone later on the hosted build service (SRC-027); same language (TypeScript) as the server | iPhone target is macOS only (SRC-027) | Kotlin app fine on Linux; Swift later needs a Mac; two codebases | heavy editor, licence, hard to run headless |
| Operability | over-the-air updates for screen fixes (designer background knowledge, unverified), store releases for native changes | store releases | store releases, twice once iPhone comes | store releases |
| Support horizon | widely used, active (designer background knowledge, unverified) | widely used, active (same) | platform vendors | vendor-led |
| Lock-in | the hosted build service is optional and not used at launch | low | none | Unity runtime and licence |
| Cost | Google Play USD 25 once; Apple and the build service only when iPhone starts | similar | double build effort later | licence plus effort |
| Exit cost | leaving React Native: rewrite of the screens, not of the server | rewrite of screens | none (it is the floor) | rewrite of the whole app |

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
| Time-based code format, length, time step and check digit for the in-person code; the per-party record limit (at most 3) | works offline on both phones; one secret per party per viewing, each phone holding only its own, checked only by the server (contractual, ADR-006); valid only for the viewing it was issued for |
| Screen design, language files and right-to-left layout method | every screen in both languages (FR-027) |
| Retry intervals (for example 1, 5, 15 and 60 minutes, then hourly), deadline claim method (for example a skip-locked query), interface version marker (for example `/v1`), cache settings, instance sizes | contractual limits: each deadline fires once (ADR-002); first money retry within 5 minutes, then at least hourly, alert after at most 24 hours (ADR-003); one versioned interface serving the current and previous app version; NFR-001, NFR-006 and NFR-011 to NFR-013 met (F-016) |
| Health record interval of the request service (30 seconds as designed) and the takeover age (3 minutes) | a monitor failure never delays a hold end past 5 minutes (NFR-001, F-007) |
| Receipt signing method and phone keeping period for confirmed actions (72 hours as designed) | receipts cannot be made by a phone; kept at least the recovery point plus the recovery time plus a margin (F-008) |
| Resumable upload protocol and chunk size | NFR-013: resumes from the last confirmed chunk, one ticket per media id |
| Video first quality step and segment length | NFR-012 pass line in VER-060 |
| Provider extension lead time (72 hours before the holding deadline as designed) | the extension is confirmed before the deadline with room for retries within the ADR-003 limits (Q-110) |

Not delegated (need komy): the at-the-home distance (DEC-016, set from
SPIKE-003 and reported to the product-owner), how long a listing may stay
"under review" after a size-sample finding (proposed question in 05;
Q-152 to Q-155 are answered and applied), acceptance of RISK-017
(risk-owner), the payment provider (DEC-003, after RQ-006's written
reply, meeting CON-004 and Q-110), the case of a provider whose
extensions have a total limit (DEC-003, "Longest hold"), the cost ceiling
(Q-094), the value of the after-hold cap A (Q-105 (a), after RQ-006),
turning on the live-copy intake switch (DEC-015, DEC-016) and real
payments (Rollout step 6). Decided and applied, so no longer open: the
report-during-wait order (Q-109), extension on instruction (Q-110), the
every-day support clock (Q-111), the keeping periods (Q-112, with the
lawyer's answer to (h) due before real data), corners C24 to C26 (Q-113),
the verdict time C20 and fraud-strike dating (Q-104). The reserve block
after a reversal (Q-105 (b)) is parked for a later release by komy's
answer Q-106 (SRC-038), not designed or tested now (corner C17).

## Coverage of requirements v017 (F-014)
Every node of requirements v017 (sha256:cf8935b3...64c1) and where this
design serves it, or the human decision or open question that defers it.
v017 has the same BR, FR, NFR, CON and RISK ids as v015 and changes only
the measuring nodes (BR-010, FR-004, FR-008, FR-013, NFR-005, RISK-017,
VER-007, VER-012, VER-039); their rows below are restated for Q-146, and
every other row is unchanged from the v015 table (F-034).
"Hold flow" means "Hold state flow" above; 05 means 05-data-and-risk.

| Node | Design element | Deferral or open item |
| --- | --- | --- |
| BR-001 | in-app filming (Runtime flow 2, ADR-004); renter match check (FR-010 row); live calls (ADR-009) | none |
| BR-002 | mismatch alert and E10 (Hold flow); guardrail (Runtime flow 9); labels (FR-033 row); sizes typed in and labelled "measured by hand" (ADR-004) | RISK-017 acceptance (risk-owner); sample findings per Q-152 (Runtime flow 11); "under review" time limit question (05) |
| BR-003 | listing stays live until marked rented; relisting needs a new tour (FR-011 row) | none |
| BR-004 | no buying, rent collection or property features in any unit (Containers) | none |
| BR-005 | public pages without account; renter account name and phone only (Runtime flow 3, 05 Privacy) | none |
| BR-006 | registration with ID and proof, approver queue (Runtime flow 1, ADR-005) | none |
| BR-007 | subscription per lister account, 7 days' grace (Runtime flow 7, ADR-003) | amounts Q-030 |
| BR-008 | Hold flow, including the rule 3 extensions of Q-113 and Q-114 and the Q-109 order; payment port with extension on instruction (ADR-002, ADR-003) | provider written reply RQ-006 (DEC-003, DEC-016) |
| BR-009 | tours, sizes, facts, clip, commute, reviews, questions, live calls (rows below) | reviews wait on Q-026 |
| BR-010 | size step for every area, typed in from a tape, "measured by hand" label, odd-shape note (Runtime flow 2, ADR-004); 5% rule applied at mismatch (R-34, FR-022) | RISK-017 acceptance (risk-owner); after-launch sample per Q-150, Q-152 and Q-153 (Runtime flow 11); "under review" time limit question (05); Q-055 |
| BR-011 | one service for all of Kenya; Qatar copy (ADR-007) | Qatar RN-05 |
| BR-012 | viewing records and viewings-per-rental figure (Runtime flow 9) | Q-027 (what "fewer wasted viewings" means) |
| BR-013 | contract attach, in-app signing, move-in photos (Hold flow Signing; 05 Data concepts) | Q-035 |
| BR-014 | vault (ADR-005), general area, retention per FR-025 including Q-112 (a) to (h) (05) | lawyer's answer to FR-025 (h) before real data (Q-112, Q-015); Q-055 |
| FR-001 | lister sign-up with phone code, ID and proof to the vault (Runtime flow 1) | none |
| FR-002 | badge shown only while the approval stands; computed from the registration record | none |
| FR-003 | subscription charge and grace (Runtime flow 7, ADR-003) | M-Pesa recurring billing (RQ-006 (5)) |
| FR-004 | guided listing steps in order (Runtime flow 2) | checklist contents Q-027 |
| FR-005 | live-camera-only recording, stamp in the vault, resumable upload (ADR-004, Integrations) | none |
| FR-006 | checklist step in the guided listing; submission blocked until each item is confirmed | contents Q-027 |
| FR-007 | street clip filmed in the app, same capture path as the tour | neighbours in clips Q-036 |
| FR-008 | one area record per room in square metres with the "measured by hand" label, odd-shape note and its tour point (tour media id and time), set by the lister in the size step; the size shows next to that point and plays the tour from there; publishing refused while an area has no tour point (Runtime flow 2, 05 Data concepts, F-033) | none |
| FR-009 | living-facts step in the guided listing; covered by the match check | none |
| FR-010 | match or mismatch recorded only by the renter with the hold after a counted check-in; reward ledger credits one reward per completed check per hold; a mismatch alert the support team marks false removes points (R-05); amounts are a country setting | amounts and who pays Q-037 |
| FR-011 | marking rented closes the listing and removes it from search; the server refuses to republish with the old tour id, so relisting needs a new tour; who marked it and when is logged | none |
| FR-012 | public pages and search, no account, general area only | none |
| FR-013 | size typed in during registration, always labelled "measured by hand", no camera measuring step (ADR-004, DEC-015) | who measures for an agent or caretaker, Q-055 (reading R-15) |
| FR-014 | review module built behind a switch kept off; reviews shown with dates; report and removal by support; kept and deleted with the listing (FR-025 (c)) | who may post and removal rules Q-026 (switch stays off until answered) |
| FR-015 | travel time from the general-area point, rounded, rate-limited (ADR-005) | maps provider delegated |
| FR-016 | question goes to the account that listed; answer shown on the listing; the asker's name and phone are never shown; kept with the listing (FR-025 (d)) | who answers in practice Q-027 |
| FR-017 | shortlist on the renter account; a shared link carries only listing ids and opens public pages, never the renter's name or phone or an exact address | none |
| FR-018 | live calls through LiveKit, not recorded (ADR-009) | recording Q-027; occupied homes Q-036 |
| FR-019 | renter account with name and phone, hosting notice (Runtime flow 3) | none |
| FR-020 | collect, 10-minute confirmation, hold start (Runtime flow 3, Hold flow) | share of rent Q-030 |
| FR-021 | outcome and money instruction in one transaction (ADR-002, ADR-003); payout during a number change to the old verified number (C26); holding extended on instruction (Q-110) | provider written reply RQ-006 |
| FR-022 | alert with tape photos, "under review", 24-hour countdown, E10, E11, E20 (Hold flow) | none |
| FR-023 | contract attach, in-app signing, E1 and E17, move-in photos (Hold flow) | Q-035, Q-055 |
| FR-024 | registration queue, approver and backup only (Staff website, ADR-005) | names Q-094 |
| FR-025 | nightly deletion job applying every kind, including Q-112 (a) to (g) (05 Retention) | (h) lawyer before real data (Q-112, Q-015); Q-055 |
| FR-026 | exact address released only to a renter with a paid hold (ADR-005) | none |
| FR-027 | language files, both languages, right-to-left ready (ADR-004, ADR-007) | none |
| FR-028 | landlord account approves each go-between listing; payee is the landlord's verified number (ADR-003) | none |
| FR-029 | viewings, check-in, offline codes (Hold flow, ADR-006) | distance from SPIKE-003 before anything real (DEC-016) |
| FR-031 | strikes from the row only, 12-month expiry, removal at 3, marker (ADR-002, ADR-005) | none |
| FR-032 | contract version and hash stored with the hold; change detection; E3, E4 | none |
| FR-033 | labels computed from the check history: "Not yet checked by a renter" until the first counted match; last check date and match count; "Re-filmed after a mismatch" with its date until the next match; no other wording says "checked" | none |
| FR-034 | monthly job per country; the publishing step refuses while the country is paused; only komy's staff account can lift it; pause and lift logged with dates; the report lists each confirmed mismatch below 20 viewings | none |
| FR-035 | tenant code, withdrawal removes the tour at once, E24 (Hold flow) | how a tenant withdraws and record keeping Q-055 |
| NFR-001 to NFR-013 | "Quality targets" table above | as stated there |
| CON-001 | two repositories, Qatar copy from a tagged Kenya release (ADR-007); VER-028 inspection | none |
| CON-002 | DEC-008 Option A safeguards, consent, notice, transfer register (05 Residency) | lawyer Q-015 |
| CON-003 | warning screens (corner 4), honest labels (FR-033), fee terms in both languages | wording check Q-015, VER-029 |
| CON-004 | the app never holds money; payment port with extension on instruction (ADR-003, Q-110); provider chosen only on written terms (VER-048) | lawyer Q-084, Q-015; RQ-006 |
| CON-005 | payment, refund, dispute and deletion records never deleted until the legal period is known (05 Retention) | Q-015 |
| CON-006 | notices, consent records, 14-day requests (05 Privacy) | Q-015 |
| CON-007 | Hold flow and path catalogue P01 to P83; support limits every day (Q-111) | none open; a provider total extension limit, if RQ-006 finds one, goes to komy ("Longest hold") |
| CON-008 | Android only at launch (ADR-004) | none |
| RISK-001 | refunds by row, live call before paying, badge, clear terms; a willingness check is a delivery step | stays as written (risk-owner) |
| RISK-002 | approver review, marker, strikes, renter checks | stays as written |
| RISK-003 | tenant permission code, filming only when the tenant is away, live calls not recorded | Q-036; stays as written |
| RISK-004 | the app never holds money; sandbox until the lawyer confirms (Rollout step 6) | Q-084, Q-015; stays as written |
| RISK-005 | no design control can settle estate-agent status; the design keeps the app out of the money flow (CON-004) and offers the generic contract only as a template | Q-015; stays as written (risk-owner) |
| RISK-006 | DEC-008 steps, impact assessment recommended (05 Privacy) | Q-015; RISK-107 |
| RISK-007 | vault, logged viewer, vault permissions and audit, breach procedure | RISK-106, RISK-121 |
| RISK-008 | warning screens and fee wording in both languages; VER-029 with renters | Q-015; stays as written |
| RISK-009 | legal re-check before launch (Rollout step 6) | Q-015; stays as written |
| RISK-010 | Qatar not designed beyond the country settings module (ADR-007) | RN-05; stays as written |
| RISK-011 | rewards ledger with fraud flags (05 Abuse cases); support limits with E20 | RISK-109; Q-037 |
| RISK-012 | reviews switched off until Q-026 sets who may post and how reviews are removed | Q-026; stays as written |
| RISK-013 | general area, rounded travel times, no metadata in playback copies (ADR-005) | RISK-105 |
| RISK-014 | not a design matter: tax treatment needs research and a specialist | RN-06; stays as written (risk-owner) |
| RISK-015 | not a design matter; a delivery step (talk to landlords) | Q-030, VER-036 |
| RISK-016 | the generic contract is a template the landlord may amend; lawyer review before use | Q-015, VER-038 |
| RISK-017 | "measured by hand" label, 5% rule on typed-in sizes (R-34), renter match check, mismatch alert with tape photos, strikes, after-launch tape sample of 5 live listings a month (VER-007, Q-150, Runtime flow 11); nothing checks sizes before launch | v017 wording, Residual: yes, acceptance by the risk-owner (DEC-015); sample findings and keeping per Q-152 and Q-153; RISK-111 withdrawn (05) |
| RISK-018 | location with accuracy and mock flag, two-way codes, disagreement route; no real hold before SPIKE-003 passes | DEC-016 (distance); RISK-104, RISK-115, RISK-119, RISK-123 |
| RISK-019 | lister asked at once (Q-088), E19, repeat false reporters; a report during the no-show wait cannot turn E5 into a refund (Q-109) | stays as written |
| RISK-020 | Hold flow and path tests P01 to P83 | RISK-101 |

## Rework of design-001 to design-004
Every finding of reviews/design-001.md to design-006.md, how this draft addresses it
against requirements v017 and the decided records, and where. No finding
is disputed. Owner answers cited are in SRC-038, SRC-039 and SRC-040
(Q-115, Q-116).

| Finding | How addressed | Where |
| --- | --- | --- |
| F-001 (high) DEC preconditions for Gate 4 approval not met or re-routed | Re-routed by a human decision: komy chose conditional approval (Q-108), recorded as DEC-010 (risk-owner, supersedes DEC-004) and DEC-011 (product-owner, supersedes DEC-006); the spikes and RQ-006 now bind before any real person, home or fee, not before design approval. The design states each condition, its owner and its status, enforces it with a live-copy intake switch, and cites only DEC-010 and DEC-011. 03-options "Readiness for options review" is brought in line | "Decided direction"; Rollout "Conditions before anything real" and steps 3, 5, 6; Deployment; VER-107; RISK-123; 03-options |
| F-002 (high) one shared secret lets either phone make the other's code | One code secret per party per viewing; each phone holds only its own; the server alone checks a received code; a self-made counterpart code is refused (first rework, kept) | "Offline check-in"; ADR-006; threat table; P61; VER-110 |
| F-003 (high) report or alert during Presence provisional, effect on W undefined | komy's Q-109, now v017 rule 10, E5, E7 and E22: a report made during the no-show wait is checked after the no-show facts are settled; a final E5 or E7 ends the hold with its own fee and strikes whatever the report says; with both present the report goes on under rule 10. W never pauses; a re-read E7 stays provisional until W; alerts during W as before. The two-option paths are now single-answer paths | "Reviews during Presence provisional"; States; diagram; Precedence; P72, P73, P74, P75, P80, P81 |
| F-004 (high) no continuation after "both present", wait left out of longest hold and cap A | komy's Q-113 and Q-114, now v017 rule 3 (i) and (ii): the home is held while support decides, and a hold still running ends 3 hours after a "both present" decision, never earlier than its normal end, never restarting an ended hold. Longest hold redone with every v017 extension, including C25 (rule 3 (iii)): 432.5 hours (about 18 days) with one of each; A = P minus 411.5 hours | "Clock and values"; "Longest hold"; C24; P70, P71, P76, P82, P83; RQ-006 (05) |
| F-005 (high) no outcome for a hold outlasting the provider's holding period | komy's Q-110, now CON-004 and VER-048: only a provider that extends the holding time on instruction may be chosen, so a running hold keeps its money and its row. The server sends the extension 72 hours before each holding deadline, confirms it and alerts on failure. Stated plainly: if every provider sets a total limit on extensions, v017 holds no row for a hold past that total; that case goes to komy as sponsor under DEC-003 before a provider is chosen | "Longest hold"; ADR-003; P78; RQ-006 (1) and (9); RISK-102 |
| F-006 (medium) "working days only" support clock would change owner limits | komy's Q-111, now v017 owner time limits and rule 11: support limits count every day, weekends and nights included; no working-days setting exists; the lister's 48 hours are elapsed time | Runtime flow 6; "Support clock"; ADR-007; P62; Q-094 narrowed |
| F-007 (medium) monitor-unreadable fallback can break NFR-001 | The service's own health records take over after 3 minutes, so a hold still ends within 5 minutes (first rework, kept) | "Outages"; P55; VER-101; RISK-114 |
| F-008 (medium) Needs support has no limit; lost online check-ins can flip rows | Signed receipts replayed after a restore (first rework, kept); komy's Q-113 (C25), now v017 rule 3 (iii), rule 11 and E20: the app opens a disagreement, the home is held, support decides in 48 hours or E20 refunds with no strike; the hold's deadlines pause meanwhile (narrowed to the Review pause list in the design-002 rework, F-017 below) | "Restore and replay"; "Restore case pause"; Needs support; C25; P77; VER-106 |
| F-009 (medium) 72-hour payout-number wait can move payout moments; approver duty | komy's Q-113 (C26), now v017 FR-021: a payout due during the wait goes on time to the previous verified number; only a failed one goes to the new number at the end of the wait. No staff check, so FR-024's approver role is unchanged | "Payout number change"; C26; P79; VER-103; RISK-103 |
| F-010 (medium) Q-105 (b) set aside without a receipt | Q-106 ("Later release") is recorded as SRC-038 and cited; RISK-116 states the widened exposure the risk-owner is asked about; the lead carries the parked rule into the Gate 5 delivery map | C17; abuse cases (05); RISK-116 |
| F-011 (medium) retention gaps for several personal-data kinds | komy's Q-112, now v017 FR-025 (a) to (h): each kind mapped and kept as approved; (h), a year abroad after consent is withdrawn, is for the lawyer to confirm before any real data | 05 "Retention, residency and deletion"; Rollout step 5; VER-041; VER-107 |
| F-012 (medium) cloud-administrator access to the vault outside NFR-003 | Vault permission model, deny rule, audit logs in a locked bucket, alerts, break-glass account (first rework, kept); remaining exposure named | "Vault permissions"; ADR-005; VER-112; RISK-121 |
| F-013 (medium) pilot uses real landlords but promised no real personal data | The pilot handles real personal data in the live copy with no real money, and only after the DEC-015 and DEC-016 conditions (including the provider's written reply, Q-115), the lawyer's hosting check and FR-025 (h); VER-033 is met with real registrations | Rollout step 5; VER-107 |
| F-014 (medium) no coverage map | Coverage table for every v017 BR, FR, NFR, CON and RISK node, with deferrals tied to a decision or question id | "Coverage of requirements v017" |
| F-015 (medium) nobody named for operations | Automatic recovery steps listed; manual steps need a named operator before real money (VER-106, VER-107); residual RISK-122 until then | "Operational ownership"; RISK-122 |
| F-016 (low) implementation details in prose without an ADR | Each detail marked contractual (with its ADR) or as an example within a delegated limit (first rework, kept; the provider extension lead time added) | "Containers and boundaries"; "Failure, retry, idempotency and consistency"; "Delegated to implementation" |
| F-017 (medium) the restore case pause stops owner time limits that v017 lets only an outage move | Narrowed within v017 rule 3 (iii) and CON-007, with no new rule: while the restore case is open the home stays held and only the deadlines of the accepted Review pause stop (hold end, 24-hour mark, 12-hour windows, second-offer window, signing deadline), shifted by the open time if the hold runs on. Stated for each owner limit: W and the 24 hours for a record made without signal, the support limits of other cases on the hold (alert 24 hours, report 3 days, other disagreement 48 hours), the lister's 48 hours, the E5 and E13 24-hour money wait and the check-in window keep running, moved only by outages, the restore's own window included. A record arriving after its limit never counts; a limit reached while facts are in doubt is not moved, and the row the decided facts give takes effect at the later of the limit and the decision (the rule 3 (i) pattern). The pause list is the design's answer to how extension (iii) combines (rule 3, design input), for komy's confirmation with the other corners under Q-080 | "Restore case pause"; "Owner limits the restore case never moves"; Needs support; "Longest hold" (unchanged, 432.5 h); C25; P77; VER-106 and "Backup, restore and recovery" (05); ADR-002 (5) |
| F-018 (low) Q-115 and Q-116 cited to the MANIFEST Questions register | Cited to evidence/SRC-040.md (Q-115, Q-116, receipt user-turn:2026-12-24/Approve all (condition decisions and readings)), together with the DEC-010 and DEC-011 clauses that carry them: DEC-010 points 2 and 3, DEC-011 point 2 and DEC-011's Option A cons | header; "Decided direction" rows 7 and 8; Rollout table and steps 3 to 5; "Delegated to implementation"; coverage BR-010; 05 header and "Proposed questions"; ADR-004; ADR-006 |
| F-019 (low) append-only fact log against FR-025 (a)'s 90-day location replacement; registration record unmapped; ADR location note | The precise check-in location is not in the fact log: it lives in a separate check-in location record that the log entry references by id, and the nightly deletion job replaces it with the distance from the home and its accuracy after 90 days (FR-025 (a)), leaving the log untouched. The registration record is mapped: its decision as a staff decision (CON-005, FR-025 (f)), its personal link with the lister account (FR-025 (e)); a person refused or withdrawn before any listing went live has no FR-025 start date, raised as PQ-117 (data-owner) rather than assumed. The ADR note now names `adr/` next to the design files, `artifacts/adr/` when frozen | 05 "Data concepts and ownership", "Retention, residency and deletion", mapping table and "Proposed questions" (PQ-117); ADR-002 (1); header note |
| F-020 (low) the replay request may not reach phones the restored database does not know | Replay now starts from the phone: every restore raises a restore number returned with every response and in a public status answer; an app that sees a changed number, or an unknown session, resends every unacknowledged receipt through a replay connection needing no session, before signing in again. Sign-up, phone confirmation, sign-in and payment start also return receipts. Push and text messages are only a nudge. A phone silent past its 72 hours leaves its hold in Needs support, bounded by C25 | "Restore and replay"; P77; VER-106 and "Backup, restore and recovery" (05); ADR-002 (9) |
| F-021 (medium) with phone-started replay, nothing defines when a hold is unprovable or what a late valid receipt does | A restore case is defined by a test applied once at reopening, before any deadline fires: every hold running at the restore point, started in the lost window, or ended with landlord money still waiting or unsent. Each gets the C25 disagreement at once, so rule 3 (iii) holds its home; no extension is added. Facts count as proved when every party has contacted under the new restore number; support decides within 48 hours, guided to decide only after every party has replayed or given an account, otherwise E20. While the case is open, limits that run on take effect only at the later of the limit and the decision, so no row a lost action could change fires on restored facts. A valid receipt after a decided case is evidence only (rule 4), or grounds for a rule 9 disagreement during an E5 or E13 money wait. No new money or strike rule. Remaining exposure named as RISK-124 (risk-owner) | "Restore and replay"; Needs support; C25; P77 (E17 and E13 examples); VER-106, "Backup, restore and recovery" and RISK-124 (05); ADR-002 (9) and Consequences |
| F-022 (low) PQ-117 gates real data in its text only | Q-117's answer, and the amendment or confirmed reading it leads to, confirmed with the lawyer, is now a step 5 precondition and part of VER-107 | Rollout step 5; "What still needs you" (5); VER-107 and "Proposed questions" (05) |
| F-023 (medium) restore-case test (c) puts ended holds under C25, where E20 could refund a settled fee | Part (c) is removed: a hold whose outcome was recorded before the restore point is never a restore case and never reopened (rule 4). A payout or refund only waiting to be confirmed sent is resent under its idempotency key and reconciled, never refunded. A new request journal outside the database (ids and action kinds only, 7 days, same region) shows which holds had a confirmed write in the lost window; only running holds with such a write become restore cases. A disagreement the journal shows raised during an E5 or E13 money wait is restored from its journal line and holds the money exactly as v017 rule 9 does. No new money rule, no later payout moment, so no question for komy | "Restore and replay" (request journal; restore-case test); Needs support; C25; P77 (E5 and E1 cases); VER-106, data concepts, retention and RISK-124 (05); ADR-002 (9) |
| F-024 (low) "every party has contacted" does not prove every lost action came back | Proof now counts per app installation: every installation the journal lists for the hold in the lost window must replay, so a second or reinstalled phone does not prove the case. Staff decisions in the lost window are re-decided by support from the records and the journal line, entered as a logged re-entry dated at the original time, and the case stays unproved until then | "Restore and replay" ("When a restore case is proved", "Lost staff decisions"); "Owner limits the restore case never moves"; P77; VER-106 (second-phone case) |
| F-025 (low) whether another case's E20 waits for replay was stated two ways | One rule: on a hold that is not a restore case, or a restore case already proved, another case's E20 fires at its limit; on an unproved restore case it takes effect at the later of its limit and proof or decision, with recovered facts applied first (a re-entered alert rejection gives E11). P77 states the proof status of every sub-case | "Limits during an unproved restore case"; "Owner limits the restore case never moves"; P77 |
| F-026 (low, design-005; carried by design-006 F-030) a fallback case has nothing to count and can count as proved at once | A fallback case is never proved by the journal: it stays unproved until support decides it or its E20 at 48 hours, and every limit on it takes effect as for an unproved case | "Restore and replay" (fallback); P77; VER-106; RISK-124 |
| F-027 (low, design-005; F-030) a payout or refund already carried out in the lost window can still meet E20 | An executed instruction found by the reconciliation proves the outcome's money direction; a carried-out refund makes a later E20 refund a refused duplicate; no E20 refund is instructed against a carried-out payout; if support has not re-entered the row in 48 hours, the case stays open as a reconciliation case for komy with no automatic refund. Not a v017 row, so it is named in RISK-124 and asked as a proposed question (05). Since replaced: komy chose option B (Q-155), so the payout closes the case, and the server never sends a second refund (F-035, F-036) | "Money already moved in the lost window"; P77; VER-106; RISK-124; 05 "Proposed questions" |
| F-028 (low, design-005; F-030) a staff decision lost in the window on an ended hold's disagreement is not protected from E20 | That disagreement does not take E20 at its limit until the listed decision is re-entered; its row takes effect at the later of the limit and the re-entry, money waiting. RISK-124's sentence "Ended holds are not exposed to E20" is corrected | "Lost decisions on an ended hold's disagreement"; P77; VER-106; RISK-124 |
| F-029 (low, design-005; F-030) the request journal's 7 days is not an FR-025 or CON-005 kind | Since answered: komy set 7 days as data-owner (Q-154). Earlier: the 7 days is put to the data-owner as a proposed question; no real data is collected until it is answered | "Request journal"; 05 mapping table and "Proposed questions"; Rollout step 5; VER-107 |
| F-030 (low) design-005's F-026 to F-029 still open, RISK-124 sentence about ended holds | Closed by the four rows above | as above |
| F-031 (low) Q-150 blocking class, and no data mapping for the sample record | Q-150 answered by komy (5 randomly chosen live listings a month, by the person in Kenya, with the landlord's agreement) and applied; the sample record is a data concept with its keeping period read from FR-025 (b), for the data-owner to confirm; what a finding outside 5% does and what a refusal does to the month's count are proposed questions, not assumed; 03-options' Q-150 class now matches DEC-015. Since answered: Q-152 (findings and refusals) and Q-153 (2 years) | Runtime flow 11; Rollout table; 05 data concepts, mapping table, "Proposed questions"; VER-113 (carries out VER-007's live sample); 03-options |
| F-032 (low) wrong DEC-016 letters | SPIKE-003 cited as DEC-016 (b); the measuring row as DEC-015, which is DEC-016 (a); the provider row stays DEC-016 (c) | Rollout "Conditions before anything real" |
| F-033 (low) FR-008 (2) link from each area to its place in the tour | In the size step the lister marks each area's moment in the tour; the area record keeps the tour media id and time; the size shows next to it and plays the tour from there; publishing refused while an area has none; a new tour clears the points | Runtime flow 2; coverage FR-008; 05 "Area measurement"; ADR-004 |
| F-034 (low) stale v015 references | Restated against v017; the coverage section states that v017 has the same ids and changes only the measuring nodes | header; "Coverage of requirements v017"; Hold state flow; Runtime flow 6 |
| F-035 (low, design-007) PQ-156 gated before real money only in its own text | komy has answered it (Q-155, option B, "The payment stands"), and the design now builds B: a payout made in the lost window proves the outcome and the case closes, so no default replaces an owner-decided refund and no step 6 gate is needed | "Money already moved in the lost window"; P77; VER-106; RISK-124 |
| F-036 (low, design-007) blocking a second refund relied on the provider's key days later | The server records each payout or refund the reconciliation finds against the hold's money instruction before reopening and never instructs a second money movement for that fee; the provider key is a second guard only | "Money already moved in the lost window"; ADR-003; P77; VER-106; RISK-124 |
| F-037 (low, design-007) size sample record had no classification or access row, and the keeping answer was not enforced | Classification row added (personal; readers: the size sample account, support and komy); the keeping period is komy's answer Q-153 (2 years), so no draw waits on an open answer | 05 "Classification, purpose and access", retention and mapping tables; Runtime flow 11; VER-113 |
| F-038 (low, design-007) ADRs cite v015 and an open Q-150 | ADR-003, ADR-004 and ADR-007 now cite v017; ADR-004 cites Q-150 as answered (5 listings a month, VER-113) and Q-152 | ADR-003; ADR-004; ADR-007 |
| komy's answers Q-152 to Q-155 (no finding) | Q-152: a sample finding more than 5% off marks the listing "under review" until the lister corrects it, no refund or strike, a refused visit draws another listing; Q-153: sample records kept 2 years; Q-154: request journal kept 7 days; Q-155: option B as above | Runtime flow 11; "Request journal"; "Money already moved"; 05 retention, mapping, RISK-124, VER-106, VER-107, VER-113 |

## Update after Q-146 (no review finding)
Requirements v017 and the decided records DEC-014, DEC-015 and DEC-016
change the design in these places only; every other part is design v006
as approved. The rows above for F-001 and F-018 describe the v006 rework
and are kept as history; their DEC-010 and DEC-011 clauses are now carried
by DEC-015 and DEC-016.

| Change | Governing record | Where |
| --- | --- | --- |
| Camera measuring, the ARCore measuring module, the later ARKit module and the measuring-default server switch removed; sizes typed in from a tape and labelled "measured by hand" | DEC-014, DEC-015, Q-146, FR-013 | Containers; Runtime flow 2; Rollback; Stack selection; ADR-004; Quality targets (NFR-005, CON-008); coverage BR-010, FR-008, FR-013 |
| SPIKE-001 and its pass line (Q-082, Q-083, Q-124) removed; the measuring trial has no replacement | DEC-015, VER-039 | Decided direction; Rollout table and step 3; "Delegated to implementation" |
| "Conditions before anything real" restated: SPIKE-003 passed and the provider's written reply, nothing for measuring | DEC-016 Option A, DEC-015 Option A | Rollout; Deployment (intake switch); ADR-003; ADR-006 |
| SPIKE-003 runs on its own field day with a location-only test app, by a person to be named (Q-083 no longer applies) | DEC-016 | Rollout step 3 |
| RISK-017 referenced by id in its v017 wording, Residual: yes, risk-owner; Q-150 answered and applied as Runtime flow 11 | requirements v017, DEC-015, Q-150 | 05 RISK-017 note, data concepts, retention and "Proposed questions"; "What still needs you" |
| VER-108 no longer tests a measuring switch | DEC-015 | 05 VER-108 |
