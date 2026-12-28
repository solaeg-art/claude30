# Delivery map

> Author: delivery slicer. Slices are vertical: each delivers an actor outcome
> or tests a critical assumption end to end, and carries its own data,
> security, observability, migration, rollout, and verification work. Task
> detail exists only for the Now slice, and only in the execution handoff.
> The number of `Horizon: now` slices may not exceed the project WIP limit.
> The product owner orders slices; the delivery representative confirms
> feasibility. This team does not dictate estimates.
>
> Upstream: requirements v017
> (sha256:cf8935b3bf6b96300a27f0318e071dcc9250df93bef36fcac5de1ed8d30164c1)
> and design v011
> (sha256:47ea5c1f26a05cd702e294f3c3645c1d436dafa7d29ed801d6124fe05b18ffbc),
> both approved; decided records DEC-003, DEC-005, DEC-007, DEC-008,
> DEC-009, DEC-014, DEC-015 and DEC-016. Superseded and not relied on:
> DEC-001, DEC-002, DEC-004, DEC-006, DEC-010 to DEC-013. Kenya build only;
> Qatar is a Later slice in its own repository (CON-001, DEC-005). WIP limit
> 1 (`pex.config` wip_active_slices).
>
> Why this version exists: komy dropped camera measuring (Q-146). Every room
> size is measured with a tape, typed in and shown as "measured by hand", and
> the 5% rule applies to typed-in sizes (Q-149, reading R-34). The measuring
> trial (SPIKE-001) never runs (VER-039). This invalidated delivery v001
> (MANIFEST invalidation 2026-12-28T17:27:14Z). What changes against v001:
> - SLICE-001 keeps only the check-in trial (SPIKE-003). The measuring
>   trial, the phone AR-support check and the measuring part of the
>   one-phone check are dropped.
> - SLICE-002 no longer waits for any SLICE-001 result. It builds a typed-in
>   size step with no camera measuring and no measuring switch (ADR-004,
>   VER-108).
> - SLICE-005 also builds the monthly tape sample (Runtime flow 11, VER-113).
>   SLICE-007 runs it for real from the no-money pilot (Q-158).
> - RISK-111 is withdrawn in design v011 and is linked nowhere. RISK-017 now
>   means typed-in sizes may be wrong or inflated, and it moves to the slices
>   that enter, check and sample sizes.
>
> Approved conditions every slice keeps (none is reopened here):
> - No real person, real home or real fee in the service until the DEC-015
>   and DEC-016 conditions hold. Those are: SPIKE-003 passed and the
>   at-the-home distance reported to the product-owner, and the payment
>   provider's written confirmation (RQ-006). The measuring part is empty
>   (DEC-015 Option A). Until then every slice runs on test copies with
>   made-up people, homes and payments and a test distance. The trial runs
>   in real empty homes and records numbers only (03-options D12; Q-115).
> - Real money stays off until a named operator has passed the restore drill
>   (VER-106, RISK-122), the lawyer has confirmed the payment route, a
>   provider meets CON-004 in writing and komy has approved the after-hold
>   cap (Rollout step 6).
> - Android first; iPhone later (CON-008).
> - Q-105 (b), no new reservation after a reversed payment until the support
>   check closes, is parked for a later release (Q-106, SRC-038). It is not
>   in requirements v017 and appears here only as a Later hypothesis.
>
> Owner answers given after design v011, carried as slice constraints (they
> change no approved requirement or design text):
> - Q-156 (option A): a listing that the tape sample puts "under review"
>   stays under review, with new reservations paused, until the lister
>   corrects the size. There is no time limit, no take-down, no refund and no
>   strike (SLICE-005, SLICE-007).
> - Q-157: a renter's match check and any mismatch alert compare the tape
>   with the size shown when that renter paid, even if the lister later
>   corrects it. So the size each reservation was shown is kept with it, as
>   the contract version already is (FR-032) (SLICE-004, SLICE-005). This
>   answers design-008 F-040.
> - Q-158: the monthly tape sample of 5 listings starts in the no-money
>   pilot, Rollout step 5 (SLICE-007), not at real fees. This answers
>   design-008 F-039.
> - Also carried: Q-152 (a sample finding puts the listing under review and
>   the lister corrects it, with no refund or strike; a refused visit draws
>   another listing), Q-153 (sample records and their tape photos kept 2
>   years), Q-154 (request journal kept 7 days) and Q-155 (a payout made in a
>   restore's lost minutes stands).
>
> Noted, not acted on here: design-008 F-041. ADR-002, ADR-006, ADR-008 and
> ADR-009 still cite requirements v015. The cited rules are unchanged in
> v017, so this map reads those references as v017. The ADR text is the
> designer's to correct in a later design version. No slice depends on the
> difference.

## Now
SLICE-001, the Kenya check-in trial. It stays first because it is the only
work on the critical path to anything real that the building team can do on
its own. SPIKE-003 is a condition of DEC-016, so the live service cannot open
until it passes. It is also nearly built: the check-in distances (TASK-002),
the signed test build, export, report and field instructions (TASK-003) and
build 0.1.1 (T-028) are merged on main of solaeg-art/kenya-rentals at
a1048ee. The person, phones and homes are named (Q-145). With measuring gone,
what is left is a check-in-only field run plus its report. The open choice is
whether that run needs a new build (PQ-159 below). The rest of the build
(SLICE-002 onward) can go ahead on test copies while the field day is
arranged.

## Next
Ordered at outcome level. All run on test copies with made-up data, the
payment stand-in or provider sandbox, and a test check-in distance until
SLICE-001 reports.
1. SLICE-002 - A lister lists a home end to end, and komy's approver
   approves it (sign-up, vault, guided listing, in-app tour, typed-in sizes
   linked to the tour, publish).
2. SLICE-003 - A renter judges a home without travelling (public browsing,
   tour playback, sizes "measured by hand", facts, commute, questions,
   shortlist, live call, honest check labels).
3. SLICE-004 - A renter reserves a home and the hold runs to its outcome
   (fee on the sandbox, viewing, check-in, match against the size shown at
   payment, signing, payout or refund), with every hold path tested.
4. SLICE-005 - The support team settles what goes wrong (mismatch alerts,
   disagreements, reports of renting elsewhere, strikes and removal,
   guardrail pause, data requests, and the monthly tape sample).
5. SLICE-006 - komy can see the service is ready for anything real (closed
   test, deletion, backups and restore drill, breach drill, monitoring,
   readiness checklist VER-107).

## Later
Outcomes and hypotheses only.
- SLICE-007 - Kenya pilot with a few real landlords, real personal data and
  no real money (Rollout step 5), once every DEC-015 and DEC-016 condition
  holds, the lawyer has confirmed hosting and FR-025 (h), Q-117 is answered
  and the support team is named (Q-094, Q-121). The monthly tape sample
  starts here (Q-158). Hypothesis: landlords will list, typed-in sizes stay
  within 5% of the tape, and first viewings rarely find mismatches (VER-033,
  VER-036, VER-113).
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
| SLICE-001 | the person in Kenya, phones and empty homes (named in Q-145); the field week (not yet given); komy's build choice (PQ-159) | none needed for building. Only the field day waits. The one-phone check runs before the field day so the field day is not wasted |
| SLICE-002 | test copy hosting (RQ-009 checks come before a live copy, not before a test copy) | no SLICE-001 dependency is left: sizes are always typed in (Q-146), so no trial result sets a default |
| SLICE-003 | listings from SLICE-002 | seed made-up listings in the test copy |
| SLICE-004 | listings and renter accounts from SLICE-002 and SLICE-003; the at-the-home distance from SLICE-001; the payment provider sandbox (RQ-006) | payment stand-in (design "Integrations"), a configurable test distance (DEC-016, Q-115), seeded listings |
| SLICE-005 | holds from SLICE-004; live listings from SLICE-002 for the tape sample draw | seed holds in each state and seeded live listings, with a controlled clock |
| SLICE-006 | SLICE-002 to SLICE-005 for drills on realistic data; Google Play personal account and 12 testers with made-up identities for the closed test (Q-120) | drills run on seeded test data. The closed test can start once SLICE-002 and SLICE-003 work, without waiting for SLICE-005 |
| SLICE-007 | SLICE-001 passed (or a new decision record on failure, DEC-016); the RQ-006 written reply; the lawyer on hosting and FR-025 (h); Q-117; Q-094 names; SLICE-005 (tape sample flow); SLICE-006 | cannot be decoupled by design: these are owner conditions (DEC-015, DEC-016, DEC-008) |
| SLICE-008 | SLICE-007; a named operator passed VER-106; the lawyer on the payment route; a provider chosen under CON-004; cap A approved (Q-105 (a)) | cannot be decoupled: owner conditions (Rollout step 6) |
| SLICE-009 | a requirements change; SLICE-008 | none; parked by komy (Q-106) |
| SLICE-010 | Q-026 answered; SLICE-003 (module built behind a switch kept off) | the switch stays off until Q-026 is answered |
| SLICE-011 | komy's go-ahead; Apple account and hosted build service | the server needs no change (Rollout step 7) |
| SLICE-012 | a tagged Kenya release; RN-05 research; Qatar payment route | the country settings module (ADR-007) keeps Kenya work unaffected |

## Delivery feasibility (for komy as delivery representative)
- Now slice, what exists: build 0.1.1 already does the check-in trial. One
  phone records each home's reference point and hands it to the other phones
  by a typed code. The other phones take inside, entrance and 500-metre-away
  readings. Readings flagged as fake are shown apart. Each home's reference
  is deleted when the home is finished, or 24 hours after its last reading.
  The export holds numbers only, and the report gives a SPIKE-003 pass or
  fail and the at-the-home distance. The app installs on phones without AR
  support, because AR is optional in its settings. So the check-in part
  works with or without the measuring screens.
- Now slice, what does not fit any more: 0.1.1 is still titled "Room
  measuring trial". Its start screen shows the Google AR notice and the
  phone's AR support, and it offers "Start area". The field instructions
  open with AR support and measuring (sections 3 and 4), the one-phone check
  begins with measuring an area, and section 7 plans a measuring day. The
  report always prints a SPIKE-001 line, which would read "no verdict: no
  field areas". The approved design describes the trial app as a
  "throwaway location-only Android test app" (Rollout step 3, 03-options).
- Does the Now slice need a new build? Three options, set out in PQ-159
  below. The recommendation is C, a check-in-only build. It matches the
  design's "location-only" wording with no reading needed. It gives the
  person in Kenya only the screens they will use. It drops the Google AR
  services setup. It gives komy one answer, not two. It costs one small
  building task, plus one uninstall and reinstall on each phone (build 0.1.1
  cannot be updated in place, Q-141 (2)). A and B save that building task,
  but leave measuring screens in front of the person, and they need komy as
  architect to confirm that 0.1.1 counts as "location-only".
- Field run, with the Q-145 inputs: the one empty room is enough for the
  one-phone check (two phones). Its check-in steps take more than 25 hours
  end to end, because the expiry step waits for the 24-hour deletion. The
  12 check-in homes are more than the 10 the trial plan needs, so 2 homes
  can be lost without a rerun. With four phones, one is the lister phone
  (its own readings never count) and three check in. Each checking-in phone
  must pass on its own (Q-128). The 7 measuring homes are no longer needed.
  The field week is not yet given (PQ-161).
- Next slices: large, but within one team. SLICE-004 is the biggest because
  it carries the 83 tested hold paths (P01 to P83). Bought parts are reached
  through stand-ins, so building needs no vendor contract. Removing camera
  measuring makes SLICE-002 smaller. The tape sample adds a staff screen and
  a monthly draw to SLICE-005.
- What only komy can unblock, and when: the field week and the build choice
  (before SLICE-001 can report); 12 testers with made-up identities (before
  SLICE-006); the payment providers' written answers (RQ-006, which Q-122
  says komy sends; this gates SLICE-007 and replies may take weeks); support
  names and the night contact (Q-094, Q-121, before SLICE-007); Q-117 and the
  lawyer's answers (before SLICE-007); a named operator (before SLICE-008).
  The person in Kenya also needs the landlords' agreement for each sample
  visit from SLICE-007 on (Q-150).
- Biggest delivery risks: the check-in trial finds no distance that
  separates (then a new decision record comes before anything real,
  DEC-016); no payment provider extends holding on instruction (then DEC-003
  returns to komy); nobody is named to run restores (real money stays off,
  RISK-122).

## Proposed questions
None blocks approval of this map. PQ-159 must be answered before the Gate 6
packet for SLICE-001 is written. The others gate named later steps. Answer
owner: komy. The ids are local proposals. The lead assigns register ids
(the register's next free id is Q-159).

| Id | Question | Options | Recommendation | Class | Gates |
| --- | --- | --- | --- | --- | --- |
| PQ-159 (product-owner and delivery-rep; architect only under A or B) | Camera measuring is dropped. What should the person in Kenya use for the check-in trial? | (A) Keep build 0.1.1 as it is. komy or the lead tells the person to skip the AR and measuring steps. No building work. The report still shows an empty SPIKE-001 line, and komy as architect confirms that 0.1.1 counts as the design's "location-only" test app. (B) Keep build 0.1.1 on the phones. The building team rewrites the field instructions, the note for komy and the report for check-in only, with no new app file. Same architect confirmation as A. (C) A new check-in-only build. It has no measuring screen, no AR support check, no Google AR notice or component and no camera permission. The report, field instructions and note cover check-in only. Each phone exports anything it holds, uninstalls 0.1.1 and installs the new build. The merged measuring work (TASK-001) is no longer offered to the person. Whether it is removed or switched off is the building team's choice | (C). It needs no reading of the approved design. The person in Kenya sees only what they will use, so no measuring work is done by mistake. The phones no longer need Google AR services. komy gets one answer. The cost is one small building task and one reinstall. Choose (B) if the field day must happen sooner than that task allows | non-blocking for this map; blocking for the Gate 6 packet | SLICE-001 packet |
| PQ-160 (product-owner) | Slice order after Q-146: keep SLICE-001 (check-in trial) as the only Now slice, then SLICE-002 to SLICE-006 in the same order as delivery v001? SLICE-005 now also builds the monthly tape sample, and SLICE-007 runs it for real (Q-158) | (a) keep the order (b) another order | (a). The trial is the only Now work on the critical path to anything real, and the Next order follows the actor's path: list, judge, reserve, settle, readiness | non-blocking | slicing approval |
| PQ-161 (delivery-rep) | Which week can the person in Kenya do the one-phone check (just over one day, in the empty room) and then the check-in field day (12 homes, each finished on every phone within 24 hours)? Which phone records the reference points? | (a) name the week and lister phone now (b) name them when the build is ready | (a), with the spare Infinix as the lister phone, so that the Tecno Spark, Samsung Galaxy A15 and Galaxy S23 Ultra are the three checking-in phones, from three price bands | non-blocking | SLICE-001 reporting |

## SLICE-001 - The person in Kenya runs the check-in trial with an Android test app, and komy receives pass or fail and the at-the-home distance
Owning-gate: 5
Links: OUTCOME-001, FR-029, CON-008, RISK-013, RISK-018, RISK-104, RISK-123, ADR-006, DEC-015, DEC-016
Horizon: now
Order: 1
Actor-outcome: The person in Kenya installs the Android test app on each trial phone. At each empty test home, one phone records a reference point, and each other phone checks in against it at the entrance, inside, and about 500 metres away. komy then reads, on her tablet, a plain SPIKE-003 result against the approved pass rule (DEC-016): the smallest distance that accepts at least 95% of genuine check-ins while rejecting a phone 500 metres away, each checking-in phone passing on its own (Q-128). If the trial passes, the report gives that distance as the at-the-home distance for the product-owner. There is no measuring trial and no SPIKE-001 verdict (Q-146, DEC-015, VER-039).
Includes: data: the trial records numbers only (distances, location accuracy, mock-location flag, phone model, app version). It never records an address, a person, a belonging or a photo. A reading's position is deleted once its distance is worked out. A home's reference point is deleted when the home is finished, or 24 hours after its last reading, and exports leave out unfinished and expired homes (Q-129, Q-140). No real person, home or fee enters any service copy (DEC-015, DEC-016, RISK-123). Security: test build only, with no sign-in, no payment and no vault code. The reference code is typed from phone to phone and never written down or sent. A Google account on a trial phone is used only to install the location-faking test app (Q-130, narrowed now that no AR services are needed). A lost phone is reported the same day (Q-131, RISK-013). Observability: each record carries its time, phone model and app version, and the report states which records it counted. Rollout: komy sends the build file and receives the export files and the run record by WhatsApp or email. The run record leaves out names, places, addresses and phone numbers, and the building session returns the report to komy as a file (Q-134, Q-137). Before a new build is installed, each phone exports and finishes every home (Q-134, Q-141 (2)). The build is either 0.1.1 or a new check-in-only build, as komy chooses in PQ-159. Field: a one-phone check with two phones in the one empty room comes before the field day. It covers the offline reference handover, inside and entrance readings, the fake-location flag and the 24-hour expiry. Its records never count (Q-136). Then one check-in field day across the 12 named homes, with the Tecno Spark, Samsung Galaxy A15, Samsung Galaxy S23 Ultra and the spare Infinix (Q-145). Verification: SPIKE-003 as DEC-016 states it, VER-059 (runs on Android), and the real-phone part of VER-104 (fake-location flag). The result is recorded as evidence and reported to the product-owner. It is the SPIKE-003 evidence that VER-107 later checks. A failure goes to a new decision record (DEC-016). Reused merged work: TASK-002 and TASK-003 at a1048ee. Not used: the TASK-001 camera measuring.
Dependencies: none for building. The field run needs the field week (PQ-161) and komy's build choice (PQ-159).
Not-applicable: ADR-002 - the hold state flow is not touched, because the trial only measures a distance and decides no hold outcome; ADR-004 - it governs the React Native product app, while this is a throwaway native Android test app, and no product screen is built in this slice; RISK-115 - no offline check-in or code counts toward any hold in this slice; RISK-119 - no hold or fee exists, so no renter can lose one; NFR-009 - no disagreement is raised or decided; CON-003 - no claim about a home is shown to any renter; CON-007 - no hold exists in this slice; RISK-108 - the test build is installed by direct download, not as a store release; ADR-009 - no bought part (text messages, video, live calls, push) is used; NFR-011 - the test app is not the public service, and availability is measured from SLICE-006; CON-001 - Kenya trial only, nothing is built for the Qatar repository; RISK-001 - no fee is paid; RISK-015 - landlord supply is not involved, it is tested in the pilot SLICE-007; RISK-117 - nothing runs beyond what the trial needs, and the cost ceiling is tracked from SLICE-002; RISK-017 - no size is entered or shown, and sizes are SLICE-002, SLICE-005 and SLICE-007; BR-008 - no hold or fee exists, the trial only supplies the distance that SLICE-004 configures; RISK-105 - no listing, travel time or video exists, and the reference point never leaves the trial phones except as a typed code between them; RISK-116 - no payment exists; ADR-005 - no service stores an ID, proof or exact address, and the reference point stays on the trial phone until it is deleted (Q-129)

## SLICE-002 - A lister lists a home end to end and komy's approver approves it, on the test copy
Owning-gate: 5
Links: OUTCOME-001, BR-001, BR-003, BR-004, BR-006, BR-007, BR-010, BR-011, BR-014, FR-001, FR-002, FR-003, FR-004, FR-005, FR-006, FR-007, FR-008, FR-009, FR-011, FR-013, FR-024, FR-027, FR-028, FR-035, NFR-002, NFR-003, NFR-005, NFR-008, NFR-013, CON-001, CON-002, CON-006, CON-008, RISK-002, RISK-003, RISK-006, RISK-007, RISK-013, RISK-017, RISK-103, RISK-106, RISK-108, RISK-113, RISK-117, RISK-118, RISK-121, RISK-123, ADR-001, ADR-003, ADR-004, ADR-005, ADR-007, ADR-008, ADR-009, DEC-014, DEC-015
Horizon: next
Order: 2
Actor-outcome: A made-up landlord, agent or caretaker signs up with a phone code, an ID and the proof for their role. The registration approver (or the backup) decides the registration in the staff website. The lister films the tour and street clip only from the live camera. For each area they type the floor area measured with a tape (with an odd-shape note where the main rectangle was measured) and mark that area's moment in the tour, and every size is labelled "measured by hand". They fill in the living facts and the checklist, and get the tenant's permission code where needed and the landlord's approval for a listing made by a go-between. They pay the subscription on the sandbox and publish a listing with the verified badge. Publishing is refused while an area has no tour point. Marking the home rented closes the listing, and relisting needs a new tour.
Includes: vault for IDs and proofs, readable only by the approver and backup; scrambled marker check at sign-up; resumable uploads; both languages on every screen; no measuring module, no camera measuring step and no measuring switch (DEC-014, DEC-015, ADR-004); a new tour clears the tour points; test copy only, with made-up identities; verifications VER-001 to VER-008 (VER-007 for completeness and the 5% boundary on test data), VER-010, VER-012, VER-024, VER-025, VER-028, VER-031, VER-037, VER-040, VER-042, VER-043, VER-050, VER-051, VER-058, VER-059, VER-108, VER-111, VER-112.
Dependencies: none on SLICE-001 any more; test copy hosting only.
Not-applicable: RISK-105 - no exact address or travel time is shown to anyone in this slice, that is SLICE-003 and SLICE-004; RISK-107 - the test copy holds only made-up data, and the lawyer's hosting check is a SLICE-007 condition; RISK-109 - support staffing is named before SLICE-007, and the approver here is a made-up staff account; RISK-110 - deletion and restore are SLICE-006; RISK-116 - no reservation payment exists; ADR-002 - no hold exists, and the effect of a withdrawn tenant permission on a hold (E24) is tested in SLICE-004; ADR-006 - no check-in happens; NFR-004 - the breach drill is SLICE-006; NFR-010 - data requests are handled in SLICE-005; NFR-011 - availability is measured in SLICE-006; CON-005 - only made-up records exist on the test copy, and keeping real records is SLICE-006; RISK-001 - no reservation fee is paid; RISK-004 - the subscription runs only on the payment sandbox, and payment authorisation is a SLICE-008 condition; RISK-005 - estate-agent status is a legal question for before SLICE-007; RISK-009 - the legal re-check is before SLICE-008; RISK-010 - Qatar is SLICE-012; RISK-011 - renter checks are in SLICE-004; RISK-014 - tax treatment is before SLICE-008; RISK-015 - landlord supply is tested in the pilot SLICE-007

## SLICE-003 - A renter judges a home without travelling, without an account
Owning-gate: 5
Links: OUTCOME-001, BR-005, BR-009, BR-010, BR-011, BR-014, FR-008, FR-012, FR-013, FR-014, FR-015, FR-016, FR-017, FR-018, FR-026, FR-027, FR-033, NFR-011, NFR-012, CON-002, CON-003, CON-006, CON-008, RISK-001, RISK-003, RISK-012, RISK-013, RISK-105, RISK-108, RISK-113, ADR-001, ADR-004, ADR-005, ADR-007, ADR-008, ADR-009
Horizon: next
Order: 3
Actor-outcome: A visitor, without an account, opens public listing pages and searches any Kenyan county. They play a tour that starts quickly on 4G. They read each area's typed-in size with its "measured by hand" label, and play the tour from that area's moment. They read the living facts, watch the street clip and check the commute from the general area. They ask a question, shortlist and share a link, book and join a live video viewing, and see honest check labels. The exact address stays hidden.
Includes: only the general-area point for unpaid visitors; no location metadata in playback copies; no size shown without its "measured by hand" label (CON-003); reviews module behind a switch kept off (Q-026); a field run of tour start and upload resume on Kenyan 4G by the person in Kenya (VER-109 tour and upload parts); verifications VER-011, VER-012 (label shown), VER-014 to VER-017, VER-035, VER-047, VER-057, VER-060, VER-105.
Dependencies: SLICE-002 (decoupled with seeded made-up listings)
Not-applicable: RISK-106 - no ID or marker can be reached from browsing; RISK-107 - made-up data only, and the hosting legal check is before SLICE-007; RISK-110 - deletion and restore are SLICE-006; RISK-114 - outage shifts move hold deadlines, which are SLICE-004; RISK-116 - no payment exists in this slice; RISK-117 - cost is tracked from SLICE-002 and reported in SLICE-006; RISK-118 - the hosting region is set up in SLICE-002; RISK-119 - no check-in or fee exists; RISK-120 - whether one zone meets 99.5% is judged in SLICE-006; RISK-121 - no ID can be reached from browsing, and vault permissions are SLICE-002; RISK-122 - the named operator is a SLICE-006 and SLICE-008 matter; ADR-006 - no check-in happens; NFR-010 - data requests are SLICE-005; CON-001 - Kenya build only; CON-005 - no payment, dispute or deletion record is made; RISK-015 - landlord supply is tested in SLICE-007; NFR-004 - the breach drill is SLICE-006; RISK-006 - data-protection registration duties are checked before SLICE-007; RISK-009 - the legal re-check is before SLICE-008; RISK-017 - this slice only shows the size and its label, while entry is SLICE-002 and checking is SLICE-004, SLICE-005 and SLICE-007; NFR-005 - sizes are entered in SLICE-002 and checked against a tape in SLICE-004, SLICE-005 and SLICE-007

## SLICE-004 - A renter reserves a home and the hold runs to exactly one outcome, on the payment sandbox
Owning-gate: 5
Links: OUTCOME-001, BR-008, BR-010, BR-012, BR-013, FR-010, FR-019, FR-020, FR-021, FR-022, FR-023, FR-026, FR-029, FR-031, FR-032, NFR-001, NFR-005, NFR-006, NFR-011, CON-002, CON-003, CON-004, CON-006, CON-007, CON-008, RISK-001, RISK-004, RISK-008, RISK-011, RISK-013, RISK-016, RISK-017, RISK-018, RISK-019, RISK-020, RISK-101, RISK-102, RISK-103, RISK-104, RISK-105, RISK-112, RISK-113, RISK-114, RISK-115, RISK-116, RISK-119, RISK-123, ADR-001, ADR-002, ADR-003, ADR-004, ADR-005, ADR-006, ADR-009
Horizon: next
Order: 4
Actor-outcome: A made-up renter opens an account with name and phone, reads the full contract, and pays the fee on the provider sandbox, and the home is held. A viewing is booked and confirmed. Both sides check in with location and the in-person code, online or without signal. The renter records match or mismatch, comparing the tape with the size shown when they paid (Q-157). Both sign in the app, and the landlord is paid or the renter refunded exactly as the hold end states say. The renter takes move-in photos.
Includes: the hold state flow with an injected clock, with all paths P01 to P83 passing; the payment port with stand-in, idempotency, reconciliation and extension on instruction; outage shifts; offline check-ins within 24 hours; a test check-in distance until SLICE-001 reports, then the reported distance; the size shown at payment kept with the reservation, as the contract version is (FR-032), so a later size correction never changes what that renter's match check or mismatch alert compares against (Q-157); a field run of the offline check-in part of VER-109; verifications VER-009, VER-018 to VER-020, VER-022, VER-023, VER-029, VER-044 to VER-046, VER-048, VER-055, VER-056, VER-101 to VER-104, VER-110.
Dependencies: SLICE-002 and SLICE-003 (decoupled with seeded data); the SLICE-001 distance (decoupled with a test distance); the RQ-006 sandbox (decoupled with the payment stand-in)
Not-applicable: RISK-109 - support staffing and limits are SLICE-005; NFR-007 - this slice only raises a mismatch alert, and its 24-hour decision is built in SLICE-005; RISK-117 - cost is tracked from SLICE-002 and reported in SLICE-006; RISK-120 - whether one zone meets 99.5% is judged in SLICE-006; RISK-122 - the named operator is a SLICE-006 and SLICE-008 matter; RISK-124 - restore cases are drilled in SLICE-006; ADR-008 - the hosting region is set up in SLICE-002 and not changed here; NFR-004 - the breach drill is SLICE-006; NFR-009 - other disagreements are decided in SLICE-005; CON-001 - Kenya build only; RISK-005 - estate-agent status is a legal question for before SLICE-007; RISK-006 - data-protection registration duties are checked before SLICE-007; RISK-009 - the legal re-check is before SLICE-008; RISK-010 - Qatar is SLICE-012; RISK-014 - tax treatment is before SLICE-008; RISK-015 - landlord supply is tested in SLICE-007; RISK-107 - made-up data only, and the hosting legal check is before SLICE-007; RISK-118 - the hosting region is set up in SLICE-002

## SLICE-005 - The support team settles what goes wrong within the time limits, and runs the monthly tape sample
Owning-gate: 5
Links: OUTCOME-001, BR-002, BR-006, BR-010, BR-014, FR-008, FR-013, FR-022, FR-031, FR-034, NFR-005, NFR-006, NFR-007, NFR-009, NFR-010, CON-002, CON-003, CON-005, CON-006, CON-007, RISK-002, RISK-011, RISK-017, RISK-019, RISK-020, RISK-106, RISK-109, RISK-119, RISK-124, ADR-001, ADR-002, ADR-005, ADR-006
Horizon: next
Order: 5
Actor-outcome: A support team member (a made-up staff account) decides a mismatch alert within 24 hours with tape photos, comparing them with the size the renter was shown at payment (Q-157). They decide other disagreements within 48 hours and reports of renting elsewhere within 3 days. They see strikes counted, expired and acted on (removal at 3, marker kept), and the monthly guardrail report and the country pause that only komy can lift. They answer a data request within 14 days, and a missed limit refunds the renter automatically. On the first day of each month the server draws 5 live listings at random for the "size sample" staff account, which never sees the exact address. Each landlord is asked to agree to the visit, and a refusal draws another listing. Tape sizes and photos are entered. A size more than 5% off puts the listing "under review", with new reservations paused and no refund or strike, until the lister corrects it, with no time limit (Q-152, Q-156). komy gets the monthly sample report.
Includes: support limits counted every day (Q-111); E20 defaults; staff actions logged; the tape sample flow (Runtime flow 11) on the test copy with a controlled clock; the sample finding and an open mismatch alert kept as separate "under review" causes, so one cannot clear the other (design-008 note); a sample correction never changes a running hold, fee or strike (Q-152, Q-157); sample records and tape photos deleted 2 years after the visit and readable only by the size sample account, support and komy, with every view logged (Q-153); verifications VER-007 (sample part on test data), VER-021, VER-045, VER-049, VER-052 to VER-054, VER-113 (test part).
Dependencies: SLICE-004 (decoupled with seeded holds and a controlled clock); SLICE-002 live listings (decoupled with seeded listings)
Not-applicable: RISK-103 - payout number protection is built in SLICE-004; RISK-105 - the general-area method is built in SLICE-003, and the size sample account never sees the exact address; RISK-107 - made-up data only, and the hosting legal check is before SLICE-007; RISK-110 - deletion and restore are SLICE-006; RISK-113 - bought-part data locations are recorded in SLICE-006; RISK-116 - the rule against reserving again after a reversal is parked (SLICE-009); RISK-117 - cost is reported in SLICE-006; RISK-118 - the hosting region is set up in SLICE-002; RISK-121 - vault permissions are built in SLICE-002; ADR-008 - hosting is set up in SLICE-002 and not changed here; ADR-009 - no new bought part is added, and the visit request reuses the text-message port from SLICE-002; NFR-008 - registration decisions are SLICE-002; NFR-011 - availability is SLICE-006; CON-001 - Kenya build only; CON-008 - support and the size sample work in the staff website, not the phone app; RISK-001 - fee trust is handled in SLICE-003 and SLICE-004; RISK-015 - landlord supply is tested in SLICE-007; NFR-004 - the breach drill is SLICE-006; RISK-006 - data-protection registration duties are checked before SLICE-007; RISK-009 - the legal re-check is before SLICE-008; ADR-004 - the phone app is not changed by support work; RISK-108 - no phone release is made here, and the lister corrects a size in the size step that SLICE-002 builds; RISK-101 - timer behaviour is built and tested in SLICE-004; RISK-112 - flow versioning is built in SLICE-004; RISK-114 - outage shifts are built in SLICE-004; RISK-122 - the named operator is a SLICE-006 and SLICE-008 matter; ADR-003 - the payment port is built in SLICE-004, and support decisions reach it through the hold flow

## SLICE-006 - komy can see the service is ready for anything real
Owning-gate: 5
Links: OUTCOME-001, BR-014, FR-025, NFR-004, NFR-011, CON-002, CON-005, CON-006, CON-008, RISK-006, RISK-007, RISK-009, RISK-106, RISK-107, RISK-108, RISK-110, RISK-113, RISK-114, RISK-117, RISK-118, RISK-120, RISK-121, RISK-122, RISK-123, RISK-124, ADR-001, ADR-005, ADR-008, ADR-009
Horizon: next
Order: 6
Actor-outcome: komy sees, in one readiness view: the Google Play closed test done, with testers using made-up identities; data deleted on schedule; a restore drill and a breach drill passed on test data; availability monitoring running; the monthly cost against her ceiling; and each VER-107 condition shown as met or not met. The live-copy intake switch stays off and refuses real sign-ups until she turns it on.
Includes: closed test (12 testers, 14 days for a personal account, Q-120); deletion job and backups, including the 2-year deletion of sample records (Q-153); the request journal kept 7 days (Q-154); restore drill VER-106, including the case where a payout made in the lost minutes stands and closes the case (Q-155); breach drill VER-026; uptime checks; consent and notice screens in both languages; transfer register; the building-phase cost ceiling of USD 100 a month (Q-121); verifications VER-026, VER-041, VER-057, VER-106, VER-107, VER-111.
Dependencies: SLICE-002 to SLICE-005 (drills on seeded data), Q-120 testers
Not-applicable: RISK-105 - the general-area method is built and tested in SLICE-003; RISK-116 - the rule against reserving again after a reversal is parked (SLICE-009); NFR-010 - data requests are handled in SLICE-005; CON-001 - Kenya build only; RISK-001 - fee trust is handled in SLICE-003 and SLICE-004; RISK-015 - landlord supply is tested in SLICE-007; ADR-004 - the phone app is not changed, only tested in the closed test

## SLICE-007 - Kenya pilot with a few real landlords and no real money, with the monthly tape sample running
Owning-gate: 5
Links: OUTCOME-001, BR-006, BR-010, BR-012, FR-024, NFR-003, NFR-004, NFR-005, NFR-008, NFR-011, CON-002, CON-008, RISK-001, RISK-002, RISK-005, RISK-006, RISK-007, RISK-009, RISK-011, RISK-014, RISK-015, RISK-017, RISK-103, RISK-106, RISK-107, RISK-109, RISK-113, RISK-117, RISK-118, RISK-121, RISK-123, ADR-005, ADR-008, DEC-015, DEC-016
Horizon: later
Order: 7
Actor-outcome: Hypothesis: a few real Kenyan landlords list real homes and real renters book viewings with fees on the sandbox only. Typed-in sizes stay within 5% of the tape in the monthly sample, and first viewings rarely find mismatches (VER-033, VER-036, VER-113).
Includes: only after the DEC-015 and DEC-016 conditions (SPIKE-003 passed and reported, the provider's written reply), the lawyer on hosting and FR-025 (h), Q-117, and the Q-094 names; the first monthly tape sample of 5 live listings by the person in Kenya, with each landlord's agreement, from this step (Q-158, Q-150), under Q-152 and Q-156; sample records from real homes kept 2 years (Q-153); verifications VER-007 (live sample), VER-027, VER-033, VER-036, VER-038, VER-113 (live sample).
Dependencies: SLICE-001, SLICE-005, SLICE-006
Not-applicable: ADR-001 - no server change, the pilot only turns on the live-copy intake; ADR-004 - no app change; ADR-009 - no new bought part; RISK-114 - outage shifts are built in SLICE-004 and move no real money in the pilot; RISK-120 - availability is judged in SLICE-006 before the pilot; RISK-122 - the named operator is a condition of real money, SLICE-008; CON-001 - Kenya build only

## SLICE-008 - Real reservation fees switched on
Owning-gate: 5
Links: OUTCOME-001, BR-008, FR-020, FR-021, NFR-001, NFR-006, NFR-009, NFR-011, CON-003, CON-004, CON-007, CON-008, RISK-001, RISK-004, RISK-005, RISK-008, RISK-009, RISK-014, RISK-015, RISK-018, RISK-019, RISK-020, RISK-101, RISK-102, RISK-103, RISK-104, RISK-109, RISK-112, RISK-114, RISK-115, RISK-116, RISK-117, RISK-119, RISK-120, RISK-122, RISK-123, RISK-124, ADR-001, ADR-002, ADR-003, ADR-006
Horizon: later
Order: 8
Actor-outcome: Hypothesis: real renters pay a real fee to hold a home they judged from the tour, moving toward 50 reservations a month (OUTCOME-001).
Includes: only after a named operator passes VER-106, the lawyer confirms the payment route, a provider meets CON-004 in writing and cap A is approved (Q-105 (a)). The monthly tape sample carries on from SLICE-007.
Dependencies: SLICE-007
Not-applicable: ADR-004 - no app change, real payments are a server flag; ADR-008 - hosting is unchanged; ADR-009 - no new bought part; CON-001 - Kenya build only; RISK-010 - Qatar is SLICE-012; RISK-107 - the hosting legal check is a condition of SLICE-007, already met by then

## SLICE-009 - Parked rule: no new reservation after a reversed payment until the support check closes
Owning-gate: 5
Links: OUTCOME-001, FR-020, RISK-001, RISK-116, ADR-002
Horizon: later
Order: 9
Actor-outcome: Hypothesis for a later release (Q-106): blocking a new reservation after a reversal reduces abuse of the exact address (RISK-116). It needs a requirements change first.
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
Links: OUTCOME-001, FR-013, CON-008, RISK-108, ADR-004, ADR-009
Horizon: later
Order: 11
Actor-outcome: Hypothesis: renters and listers on iPhone can use the same service once komy says so (CON-008), with sizes typed in and labelled "measured by hand" exactly as on Android.
Includes: Apple account, hosted build service; no measuring module on iPhone either (ADR-004); server unchanged.
Dependencies: SLICE-007
Not-applicable: RISK-017 - the typed-in size step is the same as on Android, and its risk is treated in SLICE-002, SLICE-005 and SLICE-007; NFR-005 - the same reason; RISK-123 - by then the DEC-015 and DEC-016 conditions hold; NFR-011 - availability is unchanged; CON-001 - Kenya build only; RISK-001 - no fee change; RISK-015 - landlord supply is unaffected; RISK-117 - the Apple fees are known one-off and yearly costs, reported when iPhone starts

## SLICE-012 - Qatar build from a tagged Kenya release
Owning-gate: 5
Links: OUTCOME-001, BR-011, CON-001, RISK-010, ADR-001, ADR-007
Horizon: later
Order: 12
Actor-outcome: Hypothesis: anyone in Qatar can find and reserve a home in a separate Qatar build once Qatar's rules are researched (RN-05).
Includes: separate repository (CON-001, DEC-005); verification VER-032.
Dependencies: SLICE-008, RN-05
Not-applicable: NFR-011 - the Kenya availability target is unchanged, and Qatar's targets come with RN-05; CON-008 - Qatar's phone platforms are set with RN-05; RISK-001 - Qatar fee trust is researched under RN-05; RISK-015 - Qatar landlord supply is researched under RN-05; RISK-117 - Qatar running cost is set when that build is planned
