# Delivery map

> Author: delivery slicer. Slices are vertical: each delivers an actor outcome
> or tests a critical assumption end to end, and carries its own data,
> security, observability, migration, rollout, and verification work. Task
> detail exists only for the Now slice, and only in the execution handoff.
> The number of `Horizon: now` slices may not exceed the project WIP limit.
> The product owner orders slices; the delivery representative confirms
> feasibility. This team does not dictate estimates.
>
> Upstream: requirements v015
> (sha256:e72e646e204bcc05a6f2181d30dfdcdb6b88a89d340563cdab1b42ab8d937535)
> and design v006
> (sha256:ab07e895f168136c0dd7249d26422855a92ec7a25b36f2b95878acd657d0851f),
> both approved; decided records DEC-001, DEC-003, DEC-005, DEC-007 to
> DEC-011. Kenya build only; Qatar is a Later slice in its own repository
> (CON-001, DEC-005). WIP limit 1 (`pex.config` wip_active_slices).
>
> Approved conditions every slice keeps (none is reopened here):
> - No real person, real home or real fee in the service until the DEC-010
>   and DEC-011 conditions hold: SPIKE-001 passed (Q-082 pass line) and
>   reported to the risk-owner, SPIKE-003 passed and the at-the-home distance
>   reported to the product-owner, and the payment provider's written
>   confirmation (RQ-006). Until then every slice runs on test copies with
>   made-up people, homes and payments; trials run in real empty rooms and
>   record numbers only (03-options D12; Q-115).
> - Real money stays off until a named operator has passed the restore drill
>   (VER-106, RISK-122), the lawyer has confirmed the payment route, a
>   provider meets CON-004 in writing and komy has approved the after-hold
>   cap (Rollout step 6).
> - Android first; iPhone later (CON-008).
> - Q-105 (b), no new reservation after a reversed payment until the support
>   check closes, is parked for a later release (Q-106, SRC-038); it is not in
>   requirements v015 and appears here only as a Later hypothesis.

## Now
SLICE-001, the Kenya field-trial test app. It goes first because it is the
only work on the critical path to anything real that the building team can
do alone: the two field trials (SPIKE-001 measuring, SPIKE-003 check-in
distance) are conditions of DEC-010 and DEC-011, they cannot start until a
test app exists (Q-083), and their results decide the measuring default and
the at-the-home distance that later slices build on. It is small, uses no
server-side money or personal data, and gives the person komy has in Kenya
something to run as soon as it is ready. The rest of the build (SLICE-002
onward) can proceed on test copies while the field days are arranged.

## Next
Ordered at outcome level. All run on test copies with made-up data, the
payment stand-in or provider sandbox, and a test check-in distance until
SLICE-001 reports.
1. SLICE-002 - A lister lists a home end to end, and komy's approver
   approves it (sign-up, vault, guided listing, in-app tour, sizes,
   publish).
2. SLICE-003 - A renter judges a home without travelling (public browsing,
   tour playback, sizes, facts, commute, questions, shortlist, live call,
   honest check labels).
3. SLICE-004 - A renter reserves a home and the hold runs to its outcome
   (fee on the sandbox, viewing, check-in, match, signing, payout or
   refund), with every hold path tested.
4. SLICE-005 - The support team settles what goes wrong (mismatch alerts,
   disagreements, reports of renting elsewhere, strikes and removal,
   guardrail pause, data requests).
5. SLICE-006 - komy can see the service is ready for anything real (closed
   test, deletion, backups and restore drill, breach drill, monitoring,
   readiness checklist VER-107).

## Later
Outcomes and hypotheses only.
- SLICE-007 - Kenya pilot with a few real landlords, real personal data and
  no real money (Rollout step 5), once every DEC-010 and DEC-011 condition
  holds, the lawyer has confirmed hosting and FR-025 (h), Q-117 is answered
  and the support team is named (Q-094). Hypothesis: landlords will list and
  first viewings rarely find mismatches (VER-033, VER-036).
- SLICE-008 - Real reservation fees switched on (Rollout step 6), once a
  named operator has passed the restore drill, the lawyer has confirmed the
  payment route and a provider meets CON-004 in writing. Hypothesis: renters
  pay to hold a home they judged from the tour (OUTCOME-001).
- SLICE-009 - The parked Q-105 (b) rule for a later release (Q-106): a
  renter whose payment was reversed cannot reserve again until the support
  check closes. Needs a requirements change before it is built.
- SLICE-010 - Past-tenant reviews switched on once Q-026 sets who may post
  and how reviews are removed.
- SLICE-011 - iPhone app, when komy says so (CON-008).
- SLICE-012 - Qatar build started from a tagged Kenya release in its own
  repository, after Qatar's rules are researched (RN-05, DEC-005).

## Dependencies and decoupling
| Slice | Depends on | How to decouple |
| --- | --- | --- |
| SLICE-001 | the person komy has in Kenya, phones and empty rooms (Q-083) | none needed for building; only the field days wait. The app can be checked on one phone before the field days so the trial is not wasted |
| SLICE-002 | test copy hosting (RQ-009 checks before a live copy, not before a test copy); SLICE-001 result for the measuring default | build both camera measuring and "measured by hand" from the start (Q-050), with the server switch per phone model (VER-108), so a failed SPIKE-001 changes a default, not the slice |
| SLICE-003 | listings from SLICE-002 | seed made-up listings in the test copy |
| SLICE-004 | listings and renter accounts from SLICE-002 and SLICE-003; at-the-home distance from SLICE-001; payment provider sandbox (RQ-006) | payment stand-in (design "Integrations"), a configurable test distance (DEC-011 point 2), seeded listings |
| SLICE-005 | holds from SLICE-004 | seed holds in each state with a controlled clock |
| SLICE-006 | SLICE-002 to SLICE-005 for drills on realistic data; Google Play account (Q-086) and 12 testers with made-up identities for the closed test | drills run on seeded test data; the closed test can start as soon as SLICE-002 and SLICE-003 work, without waiting for SLICE-005 |
| SLICE-007 | SLICE-001 passed (or new DEC records on failure, Q-116), RQ-006 written reply, lawyer on hosting and FR-025 (h), Q-117, Q-094 names, SLICE-006 | not decouplable by design: these are owner conditions (DEC-010, DEC-011, DEC-008) |
| SLICE-008 | SLICE-007, named operator passed VER-106, lawyer on payment route, provider chosen under CON-004, cap A approved (Q-105 (a)) | not decouplable: owner conditions (Rollout step 6) |
| SLICE-009 | a requirements change, SLICE-008 | none; parked by komy (Q-106) |
| SLICE-010 | Q-026 answered; SLICE-003 (module built behind a switch kept off) | the switch stays off until answered |
| SLICE-011 | komy's go-ahead; Apple account and hosted build service | server needs no change (Rollout step 7) |
| SLICE-012 | a tagged Kenya release, RN-05 research, Qatar payment route | country settings module (ADR-007) keeps Kenya work unaffected |

## Delivery feasibility (for komy as delivery representative)
- Now slice: buildable by the agent team in cloud Linux sessions (Android
  builds on Linux, ADR-004). The team cannot hold a real phone, so whether
  the measuring works on real Kenyan phones is only learned in the field;
  plan one short "does it open and measure" check on one phone in Kenya
  before the two field days. The test app can be installed from a download
  link, so it needs no Google Play account (Q-086 is needed later, for
  SLICE-006). The design's own guess for the trial is about 3 building days
  plus 2 field days (03-options); the building team sets its own estimate.
- Next slices: large but within one team; SLICE-004 is the biggest because
  it carries the 83 tested hold paths (P01 to P83). Bought parts are reached
  through stand-ins, so no vendor contract is needed to build.
- What only komy can unblock, and when: the person, phones, rooms and week
  in Kenya (before SLICE-001 can report); the Google Play account choice and
  12 testers (before SLICE-006); the payment provider's written answers
  (RQ-006, not yet asked; it gates SLICE-007 and should be started now
  because replies may take weeks); support names, night contact and a cost
  ceiling (Q-094, before SLICE-007; a ceiling for the building phase is
  useful now); Q-117 and the lawyer's answers (before SLICE-007); a named
  operator (before SLICE-008).
- Biggest delivery risks: the field trials fail (then a new decision record,
  Q-116, before anything real); no payment provider extends holding on
  instruction (then DEC-003 returns to komy); nobody named to operate
  restores (real money stays off, RISK-122).

## Proposed questions
None blocks slicing approval: the map does not depend on any answer, and
each item gates a named later slice. Answer owner komy.

| Id | Question | Options | Recommendation | Class | Gates |
| --- | --- | --- | --- | --- | --- |
| PQ-119 (Q-083 follow-up) | Who is the person in Kenya, which phones and empty homes, and which week? The trial needs at least 3 Android phones from different price bands (one low-cost Tecno, itel or Galaxy A), at least 5 empty homes with 30 areas for measuring and 10 for check-in, and a tape measure | (a) name them now (b) name them when the test app is ready | (a), so the field days are booked while the app is built | non-blocking, delivery-rep | SLICE-001 reporting |
| PQ-120 (Q-086) | Google Play under a personal account (USD 25, 14-day closed test with 12 testers using made-up identities) or an organisation account (needs a registered business)? | (a) personal (b) organisation | (a) personal for the closed test, unless you already have a registered business; the Now test app needs neither, it installs from a link. Re-check Google's rules for apps that take payments before SLICE-008 (not researched) | non-blocking, delivery-rep | SLICE-006 |
| PQ-121 (Q-094) | Who is the support team, approver and backup, who is told of night outages, and what monthly cost ceiling? | (a) answer all now (b) set only a building-phase ceiling now, names before the pilot | (b): a building-phase ceiling now (for example USD 100 a month for test copies), names and the launch ceiling (design estimate USD 90 to 430) before SLICE-007 | non-blocking, sponsor | SLICE-007 (names), SLICE-002 onward (ceiling) |
| PQ-122 (Q-117) | Keep the ID and details of someone refused or withdrawn before any listing goes live for how long? | (a) 1 year from refusal or withdrawal (b) delete at once (c) another period | (a), confirmed by the lawyer before real data | non-blocking, data-owner | SLICE-007 |
| PQ-123 (RQ-006) | Send the written questions to candidate payment providers now? | (a) now, in parallel with the build (b) after the field trials | (a): replies may take weeks and the pilot waits for them | non-blocking, sponsor | SLICE-007, SLICE-008 |
| PQ-124 (SPIKE-002) | Also run the web-page camera test (SPIKE-002) on the same field days? | (a) no, keep the Now slice small (b) yes | (a): it is not a condition of anything real; run it on the closed-test visit if wanted | non-blocking, product-owner | none |

## SLICE-001 - The person in Kenya runs the measuring and check-in trials with an Android test app, and komy receives pass or fail
Owning-gate: 5
Links: OUTCOME-001, BR-010, FR-008, FR-013, FR-029, NFR-005, CON-008, RISK-017, RISK-018, RISK-104, RISK-111, RISK-123, ADR-004, ADR-006, DEC-010, DEC-011
Horizon: now
Order: 1
Actor-outcome: The person komy has in Kenya installs an Android test app on each test phone, measures each empty test room's floor area with the phone camera by tapping its corners (or sees "cannot measure"), types the tape length and width, records a reference point at each test home and then check-ins at the entrance, inside and about 500 metres away; komy then reads, on her tablet, a plain result for each trial against the approved pass lines: SPIKE-001 at least 19 of 20 areas within 5% of the tape floor area, none worse than 10%, "cannot measure" instead of a wrong number (Q-082, VER-039); SPIKE-003 the smallest distance accepting at least 95% of genuine check-ins while rejecting a phone 500 metres away (DEC-011 (1) (b)).
Includes: data: records numbers only (areas, tape sizes, distances, location accuracy, mock-location flag, phone model), never an address, coordinates kept after the distance is worked out, a person, a belonging or a photo (03-options D12, Q-115); no real person, home or fee enters any service copy (DEC-010, DEC-011, RISK-123). Security: test build only, no sign-in with real identities, no payment or vault code. Observability: each result is timestamped with phone model and the phone's own check against Google's supported-phone list for augmented reality. Rollout: direct-download test build for the trial phones only, no store listing. Verification: VER-039 (SPIKE-001), SPIKE-003 as DEC-011 states it, VER-059 (runs on Android), and the mock-location part of VER-104 on a real phone. Results recorded as evidence and reported to the risk-owner (measuring) and product-owner (distance); a failure goes to a new decision record (Q-116, DEC-011 (3)).
Dependencies: none for building; the field days need the person, phones and empty rooms of Q-083
Not-applicable: ADR-002 - the hold state flow is not touched, the trial only measures a distance and decides no hold outcome; RISK-115 - no offline check-in or code counts toward any hold in this slice; NFR-009 - no disagreement is raised or decided; CON-003 - no claim about a home is shown to any renter; CON-007 - no hold exists in this slice; RISK-119 - no hold or fee exists, so no renter can lose one; RISK-108 - the test build is installed by direct download, not a store release, and the measuring fallback switch comes with SLICE-002; ADR-009 - no bought part (text messages, video, live calls, push) is used; NFR-011 - the test app is not the public service, availability is measured from SLICE-006; CON-001 - Kenya trial only, nothing is built for the Qatar repository; RISK-001 - no fee is paid; RISK-015 - landlord supply is not involved, it is tested in the pilot SLICE-007; RISK-117 - no running service beyond what the trial needs, the cost ceiling is tracked from SLICE-002

## SLICE-002 - A lister lists a home end to end and komy's approver approves it, on the test copy
Owning-gate: 5
Links: OUTCOME-001, BR-001, BR-003, BR-004, BR-006, BR-007, BR-010, BR-011, BR-014, FR-001, FR-002, FR-003, FR-004, FR-005, FR-006, FR-007, FR-008, FR-009, FR-011, FR-013, FR-024, FR-027, FR-028, FR-035, NFR-002, NFR-003, NFR-005, NFR-008, NFR-013, CON-001, CON-002, CON-006, CON-008, RISK-002, RISK-003, RISK-006, RISK-007, RISK-013, RISK-017, RISK-103, RISK-106, RISK-108, RISK-111, RISK-113, RISK-117, RISK-118, RISK-121, RISK-123, ADR-001, ADR-003, ADR-004, ADR-005, ADR-007, ADR-008, ADR-009
Horizon: next
Order: 2
Actor-outcome: A made-up landlord, agent or caretaker signs up with a phone code, an ID and the proof for their role, the registration approver (or backup) decides it in the staff website, the lister films the tour and street clip only from the live camera, records each area by camera or by hand, fills living facts and the checklist, gets the tenant's permission code where needed and the landlord's approval for a go-between listing, pays the subscription on the sandbox, and publishes a listing with the verified badge; marking it rented closes it and relisting needs a new tour.
Includes: vault for IDs and proofs readable only by the approver and backup; scrambled marker check at sign-up; resumable uploads; both languages on every screen; server switch per phone model for camera measuring; test copy only with made-up identities; measuring default set from SLICE-001's result; verifications VER-001 to VER-008, VER-010, VER-012, VER-024, VER-025, VER-028, VER-031, VER-037, VER-040, VER-042, VER-043, VER-050, VER-051, VER-058, VER-059, VER-108, VER-111, VER-112.
Dependencies: SLICE-001 (measuring default only, decoupled by building both methods)
Not-applicable: RISK-105 - no exact address or travel time is shown to anyone in this slice, that is SLICE-003 and SLICE-004; RISK-107 - the test copy holds only made-up data, the lawyer's hosting check is a SLICE-007 condition; RISK-109 - support staffing is named before SLICE-007, the approver here is a made-up staff account; RISK-110 - deletion and restore are SLICE-006; RISK-116 - no reservation payment exists; ADR-002 - no hold exists, the effect of a withdrawn tenant permission on a hold (E24) is tested in SLICE-004; NFR-004 - the breach drill is SLICE-006; NFR-010 - data requests are handled in SLICE-005; NFR-011 - availability is measured in SLICE-006; CON-005 - only made-up records exist on the test copy, keeping real records is SLICE-006; RISK-001 - no reservation fee is paid; RISK-004 - the subscription runs on the payment sandbox only, payment authorisation is a SLICE-008 condition; RISK-005 - estate-agent status is a legal question for before SLICE-007; RISK-009 - the legal re-check is before SLICE-008; RISK-010 - Qatar is SLICE-012; RISK-011 - renter checks are in SLICE-004; RISK-014 - tax treatment is before SLICE-008; RISK-015 - landlord supply is tested in the pilot SLICE-007

## SLICE-003 - A renter judges a home without travelling, without an account
Owning-gate: 5
Links: OUTCOME-001, BR-005, BR-009, BR-011, BR-014, FR-012, FR-014, FR-015, FR-016, FR-017, FR-018, FR-026, FR-027, FR-033, NFR-011, NFR-012, CON-002, CON-003, CON-006, CON-008, RISK-001, RISK-003, RISK-012, RISK-013, RISK-105, RISK-108, RISK-113, ADR-001, ADR-004, ADR-005, ADR-007, ADR-008, ADR-009
Horizon: next
Order: 3
Actor-outcome: A visitor opens public listing pages and search for any Kenyan county without an account, plays a tour that starts quickly on 4G, reads area sizes with their camera or "measured by hand" labels, living facts and the street clip, checks the commute from the general area, asks a question, shortlists and shares a link, books and joins a live video viewing, and sees honest check labels; the exact address stays hidden.
Includes: general-area point only for unpaid visitors; no location metadata in playback copies; reviews module behind a switch kept off (Q-026); field run of tour start and upload resume on Kenyan 4G by the person in Kenya (VER-109 tour and upload parts); verifications VER-011, VER-014 to VER-017, VER-035, VER-047, VER-057, VER-060, VER-105.
Dependencies: SLICE-002 (decoupled with seeded made-up listings)
Not-applicable: RISK-106 - no ID or marker is reachable from browsing; RISK-107 - made-up data only, the hosting legal check is before SLICE-007; RISK-110 - deletion and restore are SLICE-006; RISK-114 - outage shifts move hold deadlines, which are SLICE-004; RISK-116 - no payment exists in this slice; RISK-117 - cost is tracked from SLICE-002 and reported in SLICE-006; RISK-118 - the hosting region is set up in SLICE-002; RISK-119 - no check-in or fee exists; RISK-120 - whether one zone meets 99.5% is judged in SLICE-006; RISK-121 - no ID is reachable from browsing, vault permissions are SLICE-002; RISK-122 - the named operator is a SLICE-006 and SLICE-008 matter; ADR-006 - no check-in happens; NFR-010 - data requests are SLICE-005; CON-001 - Kenya build only; CON-005 - no payment, dispute or deletion record is made; RISK-015 - landlord supply is tested in SLICE-007; NFR-004 - the breach drill is SLICE-006; RISK-006 - data-protection registration duties are checked before SLICE-007; RISK-009 - the legal re-check is before SLICE-008

## SLICE-004 - A renter reserves a home and the hold runs to exactly one outcome, on the payment sandbox
Owning-gate: 5
Links: OUTCOME-001, BR-008, BR-012, BR-013, FR-010, FR-019, FR-020, FR-021, FR-023, FR-026, FR-029, FR-031, FR-032, NFR-001, NFR-006, NFR-011, CON-002, CON-003, CON-004, CON-006, CON-007, CON-008, RISK-001, RISK-004, RISK-008, RISK-011, RISK-013, RISK-016, RISK-018, RISK-019, RISK-020, RISK-101, RISK-102, RISK-103, RISK-104, RISK-105, RISK-112, RISK-113, RISK-114, RISK-115, RISK-116, RISK-119, RISK-123, ADR-001, ADR-002, ADR-003, ADR-004, ADR-005, ADR-006, ADR-009
Horizon: next
Order: 4
Actor-outcome: A made-up renter opens an account with name and phone, reads the full contract, pays the fee on the provider sandbox, the home is held, a viewing is booked and confirmed, both sides check in with location and the in-person code (online or without signal), the renter records match or mismatch, both sign in the app, and the landlord is paid or the renter refunded exactly as the hold end states say; the renter takes move-in photos.
Includes: hold state flow with an injected clock and all paths P01 to P83 passing; payment port with stand-in, idempotency, reconciliation and extension on instruction; outage shifts; offline check-ins within 24 hours; test check-in distance until SLICE-001 reports; field run of the offline check-in part of VER-109; verifications VER-009, VER-018 to VER-020, VER-022, VER-023, VER-029, VER-044 to VER-046, VER-048, VER-055, VER-056, VER-101 to VER-104, VER-110.
Dependencies: SLICE-002, SLICE-003 (decoupled with seeded data), SLICE-001 distance (decoupled with a test distance), RQ-006 sandbox (decoupled with the payment stand-in)
Not-applicable: RISK-109 - support staffing and limits are SLICE-005; RISK-117 - cost is tracked from SLICE-002 and reported in SLICE-006; RISK-120 - whether one zone meets 99.5% is judged in SLICE-006; RISK-122 - the named operator is a SLICE-006 and SLICE-008 matter; RISK-124 - restore cases are drilled in SLICE-006; ADR-008 - the hosting region is set up in SLICE-002 and not changed here; NFR-004 - the breach drill is SLICE-006; NFR-009 - other disagreements are decided in SLICE-005; CON-001 - Kenya build only; RISK-005 - estate-agent status is a legal question for before SLICE-007; RISK-006 - data-protection registration duties are checked before SLICE-007; RISK-009 - the legal re-check is before SLICE-008; RISK-010 - Qatar is SLICE-012; RISK-014 - tax treatment is before SLICE-008; RISK-015 - landlord supply is tested in SLICE-007; RISK-107 - made-up data only, the hosting legal check is before SLICE-007; RISK-118 - the hosting region is set up in SLICE-002

## SLICE-005 - The support team settles what goes wrong within the time limits
Owning-gate: 5
Links: OUTCOME-001, BR-002, BR-006, BR-014, FR-022, FR-031, FR-034, NFR-005, NFR-006, NFR-007, NFR-009, NFR-010, CON-002, CON-003, CON-005, CON-006, CON-007, RISK-002, RISK-011, RISK-019, RISK-020, RISK-106, RISK-109, RISK-119, RISK-124, ADR-001, ADR-002, ADR-005, ADR-006
Horizon: next
Order: 5
Actor-outcome: A support team member (a made-up staff account) decides a mismatch alert within 24 hours with tape photos, decides other disagreements within 48 hours and reports of renting elsewhere within 3 days, sees strikes counted, expired and acted on (removal at 3, marker kept), sees the monthly guardrail report and the country pause that only komy can lift, and answers a data request within 14 days; a missed limit refunds the renter automatically.
Includes: support limits counted every day (Q-111); E20 defaults; staff actions logged; verifications VER-021, VER-045, VER-049, VER-052 to VER-054.
Dependencies: SLICE-004 (decoupled with seeded holds and a controlled clock)
Not-applicable: RISK-103 - payout number protection is built in SLICE-004; RISK-105 - the general-area method is built in SLICE-003; RISK-107 - made-up data only, the hosting legal check is before SLICE-007; RISK-110 - deletion and restore are SLICE-006; RISK-113 - bought-part data locations are recorded in SLICE-006; RISK-116 - the reversal re-reserve rule is parked (SLICE-009); RISK-117 - cost is reported in SLICE-006; RISK-118 - the hosting region is set up in SLICE-002; RISK-121 - vault permissions are built in SLICE-002; ADR-008 - hosting is set up in SLICE-002 and not changed here; ADR-009 - no new bought part is added; NFR-008 - registration decisions are SLICE-002; NFR-011 - availability is SLICE-006; CON-001 - Kenya build only; CON-008 - support works in the staff website, not the phone app; RISK-001 - fee trust is handled in SLICE-003 and SLICE-004; RISK-015 - landlord supply is tested in SLICE-007; NFR-004 - the breach drill is SLICE-006; RISK-006 - data-protection registration duties are checked before SLICE-007; RISK-009 - the legal re-check is before SLICE-008; RISK-017 - measuring accuracy is SLICE-001, support only compares the shown size with tape photos; ADR-004 - the phone app is not changed by support work; RISK-101 - timer behaviour is built and tested in SLICE-004; RISK-112 - flow versioning is built in SLICE-004; RISK-114 - outage shifts are built in SLICE-004; RISK-122 - the named operator is a SLICE-006 and SLICE-008 matter; ADR-003 - the payment port is built in SLICE-004, support decisions reach it through the hold flow

## SLICE-006 - komy can see the service is ready for anything real
Owning-gate: 5
Links: OUTCOME-001, BR-014, FR-025, NFR-004, NFR-011, CON-002, CON-005, CON-006, CON-008, RISK-006, RISK-007, RISK-009, RISK-106, RISK-107, RISK-108, RISK-110, RISK-113, RISK-114, RISK-117, RISK-118, RISK-120, RISK-121, RISK-122, RISK-123, RISK-124, ADR-001, ADR-005, ADR-008, ADR-009
Horizon: next
Order: 6
Actor-outcome: komy sees, in one readiness view, the Google Play closed test done with testers using made-up identities, data deleted on schedule, a restore drill and breach drill passed on test data, availability monitoring running, the monthly cost against her ceiling, and each VER-107 condition shown as met or not met, with the live-copy intake switch off and refusing real sign-ups until she turns it on.
Includes: closed test (12 testers, 14 days for a personal account, Q-086); deletion job and backups; restore drill VER-106; breach drill VER-026; uptime checks; consent and notice screens in both languages; transfer register; verifications VER-026, VER-041, VER-057, VER-106, VER-107, VER-111.
Dependencies: SLICE-002 to SLICE-005 (drills on seeded data), Q-086
Not-applicable: RISK-105 - the general-area method is built and tested in SLICE-003; RISK-116 - the reversal re-reserve rule is parked (SLICE-009); NFR-010 - data requests are handled in SLICE-005; CON-001 - Kenya build only; RISK-001 - fee trust is handled in SLICE-003 and SLICE-004; RISK-015 - landlord supply is tested in SLICE-007; ADR-004 - the phone app is not changed, only tested in the closed test

## SLICE-007 - Kenya pilot with a few real landlords and no real money
Owning-gate: 5
Links: OUTCOME-001, BR-006, BR-012, FR-024, NFR-003, NFR-004, NFR-008, NFR-011, CON-002, CON-008, RISK-001, RISK-002, RISK-005, RISK-006, RISK-007, RISK-009, RISK-011, RISK-014, RISK-015, RISK-103, RISK-106, RISK-107, RISK-109, RISK-113, RISK-117, RISK-118, RISK-121, RISK-123, ADR-005, ADR-008
Horizon: later
Order: 7
Actor-outcome: Hypothesis: a few real Kenyan landlords list real homes and real renters book viewings with fees on the sandbox only, and first viewings rarely find mismatches (VER-033, VER-036).
Includes: only after the DEC-010 and DEC-011 conditions, lawyer on hosting and FR-025 (h), Q-117 and Q-094 names; verifications VER-027, VER-033, VER-036, VER-038.
Dependencies: SLICE-001, SLICE-006
Not-applicable: ADR-001 - no server change, the pilot only turns on the live-copy intake; ADR-004 - no app change; ADR-009 - no new bought part; RISK-114 - outage shifts are built in SLICE-004 and move no real money in the pilot; RISK-120 - availability is judged in SLICE-006 before the pilot; RISK-122 - the named operator is a condition of real money, SLICE-008; CON-001 - Kenya build only

## SLICE-008 - Real reservation fees switched on
Owning-gate: 5
Links: OUTCOME-001, BR-008, FR-020, FR-021, NFR-001, NFR-006, NFR-009, NFR-011, CON-003, CON-004, CON-007, CON-008, RISK-001, RISK-004, RISK-005, RISK-008, RISK-009, RISK-014, RISK-015, RISK-018, RISK-019, RISK-020, RISK-101, RISK-102, RISK-103, RISK-104, RISK-109, RISK-112, RISK-114, RISK-115, RISK-116, RISK-117, RISK-119, RISK-120, RISK-122, RISK-123, RISK-124, ADR-001, ADR-002, ADR-003, ADR-006
Horizon: later
Order: 8
Actor-outcome: Hypothesis: real renters pay a real fee to hold a home they judged from the tour, moving toward 50 reservations a month (OUTCOME-001).
Includes: only after a named operator passes VER-106, the lawyer confirms the payment route, a provider meets CON-004 in writing and cap A is approved (Q-105 (a)).
Dependencies: SLICE-007
Not-applicable: ADR-004 - no app change, real payments are a server flag; ADR-008 - hosting is unchanged; ADR-009 - no new bought part; CON-001 - Kenya build only; RISK-010 - Qatar is SLICE-012; RISK-107 - the hosting legal check is a condition of SLICE-007, already met by then

## SLICE-009 - Parked rule: no new reservation after a reversed payment until the support check closes
Owning-gate: 5
Links: OUTCOME-001, FR-020, RISK-001, RISK-116, ADR-002
Horizon: later
Order: 9
Actor-outcome: Hypothesis for a later release (Q-106): blocking re-reservation after a reversal reduces abuse of the exact address (RISK-116). Needs a requirements change first.
Includes: requirements amendment, then design and tests.
Dependencies: SLICE-008
Not-applicable: NFR-001 - the rule decides only whether a new reservation may start, not when a hold ends; CON-007 - same reason, no hold timing changes; RISK-004 - the payment route is settled in SLICE-008; RISK-009 - the legal re-check is before SLICE-008; RISK-101 - no timer changes; RISK-124 - no restore behaviour changes; NFR-011 - availability is unchanged; CON-001 - Kenya build only; CON-008 - server rule, no phone platform change; RISK-015 - landlord supply is unaffected; RISK-117 - no running cost change

## SLICE-010 - Past-tenant reviews switched on
Owning-gate: 5
Links: OUTCOME-001, FR-014, RISK-012
Horizon: later
Order: 10
Actor-outcome: Hypothesis: renters trust reviews by past tenants once komy sets who may post and how false reviews are removed (Q-026).
Includes: switch turned on; verification VER-013.
Dependencies: SLICE-003, Q-026
Not-applicable: NFR-011 - availability is unchanged; CON-001 - Kenya build only; CON-008 - no phone platform change; RISK-001 - no fee change; RISK-015 - landlord supply is unaffected; RISK-117 - no material running cost change

## SLICE-011 - iPhone app
Owning-gate: 5
Links: OUTCOME-001, FR-013, NFR-005, CON-008, RISK-017, RISK-108, RISK-111, ADR-004, ADR-009
Horizon: later
Order: 11
Actor-outcome: Hypothesis: renters and listers on iPhone can use the same service once komy says so (CON-008).
Includes: iPhone measuring module, Apple account, hosted build service; server unchanged.
Dependencies: SLICE-007
Not-applicable: RISK-123 - by then the DEC-010 and DEC-011 conditions hold, iPhone measuring is checked against the same pass line before it is the default; NFR-011 - availability is unchanged; CON-001 - Kenya build only; RISK-001 - no fee change; RISK-015 - landlord supply is unaffected; RISK-117 - the Apple fees are known one-off and yearly costs, reported when iPhone starts

## SLICE-012 - Qatar build from a tagged Kenya release
Owning-gate: 5
Links: OUTCOME-001, BR-011, CON-001, RISK-010, ADR-001, ADR-007
Horizon: later
Order: 12
Actor-outcome: Hypothesis: anyone in Qatar can find and reserve a home in a separate Qatar build once Qatar's rules are researched (RN-05).
Includes: separate repository (CON-001, DEC-005); verification VER-032.
Dependencies: SLICE-008, RN-05
Not-applicable: NFR-011 - the Kenya availability target is unchanged, Qatar's targets come with RN-05; CON-008 - Qatar's phone platforms are set with RN-05; RISK-001 - Qatar fee trust is researched under RN-05; RISK-015 - Qatar landlord supply is researched under RN-05; RISK-117 - Qatar running cost is set when that build is planned
