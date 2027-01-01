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
> Delivery v003 (2026-12-29, gate 5 reopened by komy, "Plan the next
> part"). komy cannot run the Kenya field test now. komy answered Q-164
> with "Use the swap" (option 2) and "Keep the order", so the WIP limit
> stays at 1. Only these things change from v002:
> - SLICE-002 is the only Now slice (Order 1).
> - SLICE-001 moves to Next, first in line (Order 2). Its TASK-005 is done:
>   T-029, merged to kenya-rentals main as 0365907, build 0.2.0 with SHA-256
>   e079552b944eccd2a8fcbb88f3ec7508ce8b8b6251cb91caa580b62c7a5a505e.
>   TASK-006, the field run, is parked unchanged until komy names a field
>   week. T-029's review findings 1 to 4 stay carried to it.
> - SLICE-003 to SLICE-006 follow in Next in the same order as before.
>   Later is unchanged.
> - New decoupling: the released trial build files (0.1.0, 0.1.1, 0.2.0,
>   each with the text beside it) and the trial app stay unchanged while
>   SLICE-002 is built in the same repository. TASK-006 therefore still uses
>   0.2.0 exactly as reviewed.
>
> Delivery v004 (2026-12-29, gate 5 reopened). komy answered Q-165 with
> "Split into three (Recommended)". SLICE-002 turned out too big for one
> execution packet, so it is replaced by three slices. The id SLICE-002 is
> not reused; the v002 and v003 notes above name it as it was.
> - SLICE-013 (Now, Order 1): a made-up lister signs up and komy's approver
>   decides, on the local copy.
> - SLICE-014 (Next, Order 2): the approved lister builds and publishes a
>   listing, on the local copy.
> - SLICE-015 (Next, Order 3): the same flows on a hosted test copy, checked
>   on one real Android phone.
>
> SLICE-001 and SLICE-003 onward keep their order behind these. Their Order
> numbers move up by two, and nothing else in them changes except references
> to SLICE-002, which now name the part concerned. The links and
> verifications of SLICE-002 are shared out among the three parts, with
> none dropped. The decoupling from the trial app stays as in v003.
>
> Delivery v005 (2026-12-31, gate 5 reopened by komy, "Plan part 2"). Made
> from approved delivery v004
> (sha256:b952e8655dbd82e822c53a23566174699196bff28f5d238b3917bf4c79f8ea67);
> requirements v017 and design v011 are unchanged. Only these things change:
> - SLICE-013 is done. TASK-007 to TASK-009 were built as T-030, T-031 and
>   T-032 and are on kenya-rentals main at 691d7e8. Its section stays so its
>   links and verifications keep their trace. It is listed under "Done" and
>   nothing more is planned in it.
> - SLICE-014 becomes the only Now slice. The WIP limit stays at 1.
> - SLICE-014 now carries MANIFEST assumptions A-001 and A-002
>   (readiness-007 F-033, readiness-008 F-034). For a listing made by an
>   agent or caretaker, the approver or the backup checks the landlord's
>   own ID per listing (Q-170), in one decision with a reason when refused
>   (as Q-171 does for registrations), within 2 working days. FR-024 (5),
>   NFR-003, NFR-008, RISK-106 and RISK-121 are now linked, with the
>   landlord-ID parts of VER-025 and VER-040, and VER-051. The check that
>   the landlord's own account pays no subscription is also carried
>   (FR-028, BR-007, Q-051). RISK-106 and RISK-121 come out of its
>   Not-applicable list.
> - SLICE-014 also takes the items from T-030 to T-032 that belong to it
>   (listed in its Includes). Items for other slices are named in SLICE-013.
> - SLICE-015 and every other slice keep their order and their text. No
>   Order number changes. SLICE-014 keeps Order 2.
>
> Delivery v006 (2027-01-01, gate 5 reopened by komy, "Start", meaning plan
> part 3). Made from approved delivery v005
> (sha256:c11fcdeb8ffafc36b6de39831e23c1b860b501886f4a6956242cf204addc35e5);
> requirements v017 and design v011 are unchanged. Only these things change:
> - SLICE-014 is done. TASK-010 to TASK-013 were built as T-033 (7c25a13),
>   T-034 (68a4b5e), T-035 (6e83319) and T-036 (cdf6afd), all on
>   kenya-rentals main at cdf6afd. Its section stays so its links and
>   verifications keep their trace. It is listed under "Done" and nothing
>   more is planned in it.
> - SLICE-015 becomes the only Now slice. The WIP limit stays at 1. SLICE-001
>   and the slices after it keep their order in Next and Later. No Order
>   number changes. SLICE-015 keeps Order 3.
> - SLICE-015 now carries MANIFEST assumption A-003 (from handoff v009): the
>   real-phone parts of VER-005, VER-012, VER-024 and VER-108. FR-013,
>   NFR-002, RISK-108 and RISK-013 are now linked. NFR-002, RISK-108 and
>   RISK-013 come out of its Not-applicable list, and RISK-017 and NFR-005
>   are added to it. RISK-013 applies because a real phone records a real
>   filming place (PQ-196).
> - SLICE-015 also takes the device and hosted-copy items carried from T-030
>   to T-036 (listed in its Includes).
> - Q-166 (the Google Cloud account) and Q-167 (the real phone) are now due.
>   They are the inputs SLICE-015 needs. One new question, PQ-196, asks what
>   the real phone may film. See "Proposed questions".
>
> Delivery v007 (2027-01-01, gate 5 reopened by komy, "Yes, add them").
> Made from approved delivery v006
> (sha256:67ae06555f4e375d7e05ae37567f992d7456058bc832531decf158d1c6838abb);
> requirements v017 and design v011 are unchanged. Only these things change:
> - SLICE-015 links RISK-125 (the building-team key does not expire by
>   itself, has no second factor, and its Editor role can act as the server;
>   accepted by komy as risk-owner, Q-199) and RISK-126 (a leaked key or a
>   wrong size could spend past USD 100 a month before anyone acts; accepted
>   by komy as sponsor, Q-203). Both are defined in this map, section
>   "Slice risks".
> - Every other slice that shares a link with them records them as
>   Not-applicable, with a one-line reason. No other content, slice or order
>   changes.
>
> Delivery v010 (2027-01-01, after T-037 stop S9 and komy's Q-206 answer,
> "Go on without it"). Made from approved delivery v009
> (sha256:dec4db279071a0e6221d3bdb0100579cdb44e455292c04403a6a48cc2b5a6584).
> Only these things change: SLICE-015 links RISK-127 (no deny rule on the
> test copy, defined in "Slice risks"), and every other slice that shares a
> link with it records it as Not-applicable with a one-line reason. No other
> content, slice or order changes.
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
SLICE-015: the lister and approver flows of SLICE-013 and SLICE-014 run on a
hosted test copy in Google Cloud Johannesburg (africa-south1), and are
checked on one real Android phone. It is the third of the three parts
SLICE-002 was split into (Q-165). It is the only Now slice, and the WIP
limit stays at 1 (Q-164). It builds on what SLICE-013 and SLICE-014 put on
kenya-rentals main at cdf6afd, with made-up people and homes only, and
depends on nothing in SLICE-001 (see "Dependencies and decoupling"). It is
the first slice that needs things only komy can give: her Google Cloud
account with time-limited access for the building team (Q-166), and the
real phone (Q-167). It carries A-003 (the real-phone parts of VER-005,
VER-012, VER-024 and VER-108) and the device checks that the computer-run
tests of T-030 to T-036 could not make.

## Next
Ordered at outcome level. All run on local or test copies with made-up
data, the payment stand-in or provider sandbox, and a test check-in distance
until SLICE-001 reports.
1. SLICE-001 - The person in Kenya runs the check-in trial with build 0.2.0,
   and komy receives SPIKE-003 pass or fail and the at-the-home distance.
   TASK-005 is done. TASK-006, the field run, is parked unchanged until komy
   names a field week. It comes back as Now through a later delivery version.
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

## Done
- SLICE-013 - A made-up lister signs up and komy's approver decides, on the
  local copy. Built as TASK-007 (T-030, 103a56d), TASK-008 (T-031, 4a59bf6)
  and TASK-009 (T-032, 691d7e8), all on kenya-rentals main at 691d7e8 with
  no pull request (Q-125). Its section below keeps `Horizon: later` only
  because the map's Horizon field has no "done" value. Nothing more is
  planned in it.
- SLICE-014 - The approved lister builds and publishes a listing, on the
  local copy. Built as TASK-010 (T-033, 7c25a13), TASK-011 (T-034, 68a4b5e),
  TASK-012 (T-035, 6e83319) and TASK-013 (T-036, cdf6afd), all on
  kenya-rentals main at cdf6afd with no pull request (Q-125). Its section
  below keeps `Horizon: later` only because the map's Horizon field has no
  "done" value. Nothing more is planned in it.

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
| SLICE-001 | the person in Kenya, phones and empty homes (named in Q-145); a field week (not yet given) | building is done (build 0.2.0, Q-159). Only TASK-006 waits for the field week. The one-phone check runs before the field day so the field day is not wasted |
| SLICE-013 | the local environment only (server, database and stand-ins in the building session); the kenya-rentals repository, shared with the trial app | nothing in SLICE-001 is needed: the check-in distance is first used in SLICE-004, where a test distance stands in for it. The shared repository is decoupled by leaving the released trial build files (0.1.0, 0.1.1, 0.2.0 and the text beside each) and the trial app unchanged, so TASK-006 still uses 0.2.0 exactly as reviewed |
| SLICE-014 | SLICE-013, which is done (kenya-rentals main 691d7e8) | done: built on kenya-rentals main at cdf6afd. Its tests reached every state through the SLICE-013 flows, with no hand-set states, and the trial files and app stayed unchanged |
| SLICE-015 | SLICE-013 and SLICE-014, both done (kenya-rentals main cdf6afd); komy's Google Cloud account with billing and time-limited access for the building team (Q-166, now due, blocking before this slice starts); one real Android phone (Q-167, now due); what that phone may film (PQ-196) | the flows already pass on the local copy, so only the hosted set-up and the real-phone checks wait. If the account comes first and the phone later, the hosted set-up and its checks can run first, and the real-phone checks follow on the same test copy. Bought parts stay on their stand-ins unless the packet settles a sandbox, so no provider contract is needed. RQ-009 checks come before a live copy, not before a test copy. Nothing in SLICE-001 is needed. The trial files and app stay unchanged |
| SLICE-003 | listings from SLICE-014 | seed made-up listings in the test copy |
| SLICE-004 | listings and renter accounts from SLICE-014 and SLICE-003; the at-the-home distance from SLICE-001; the payment provider sandbox (RQ-006) | payment stand-in (design "Integrations"), a configurable test distance (DEC-016, Q-115), seeded listings |
| SLICE-005 | holds from SLICE-004; live listings from SLICE-014 for the tape sample draw | seed holds in each state and seeded live listings, with a controlled clock |
| SLICE-006 | SLICE-013 to SLICE-015 and SLICE-003 to SLICE-005 for drills on realistic data; Google Play personal account and 12 testers with made-up identities for the closed test (Q-120) | drills run on seeded test data. The closed test can start once SLICE-015 and SLICE-003 work, without waiting for SLICE-005 |
| SLICE-007 | SLICE-001 passed (or a new decision record on failure, DEC-016); the RQ-006 written reply; the lawyer on hosting and FR-025 (h); Q-117; Q-094 names; SLICE-005 (tape sample flow); SLICE-006 | cannot be decoupled by design: these are owner conditions (DEC-015, DEC-016, DEC-008) |
| SLICE-008 | SLICE-007; a named operator passed VER-106; the lawyer on the payment route; a provider chosen under CON-004; cap A approved (Q-105 (a)) | cannot be decoupled: owner conditions (Rollout step 6) |
| SLICE-009 | a requirements change; SLICE-008 | none; parked by komy (Q-106) |
| SLICE-010 | Q-026 answered; SLICE-003 (module built behind a switch kept off) | the switch stays off until Q-026 is answered |
| SLICE-011 | komy's go-ahead; Apple account and hosted build service | the server needs no change (Rollout step 7) |
| SLICE-012 | a tagged Kenya release; RN-05 research; Qatar payment route | the country settings module (ADR-007) keeps Kenya work unaffected |

## Delivery feasibility (for komy as delivery representative)
- Why the split (Q-165): SLICE-002 needed a new React Native app, the
  TypeScript server and database, the staff website, the vault, sign-up,
  approval, the whole guided listing and a hosted test copy. That is about 9
  large build tasks and 27 VER checks, too many for one execution packet.
  Each of the three parts ends with something komy can see working.
- SLICE-013 (done): built by the agent team in cloud Linux sessions on the
  local copy, with made-up identities only and no account, cost, phone or
  person. It is on kenya-rentals main at 691d7e8.
- SLICE-014 (done): built the same way on the local copy, with no account,
  cost, phone or person. It is on kenya-rentals main at cdf6afd. Every check
  that needs a real phone, a real browser or a hosted copy was left for
  SLICE-015 and is listed there.
- Now slice (SLICE-015): needs komy's Google Cloud account with billing and
  time-limited access for the building team (Q-166). The test copy must
  stay within the USD 100 a month building ceiling (Q-121). It also needs one
  real Android phone (Q-167), and an answer on what that phone may film
  (PQ-196). The cloud session still cannot run an emulator (Q-133), so the
  real-phone checks are done by hand on that phone, by komy or whoever holds
  it, following written steps, with a plain-text record as the evidence (as
  Q-134 set for the trial). The building team can set up the hosted copy
  and run its checks before the phone checks. The packet will split the
  slice into trace-linked tasks of at most 7 criteria each. The planner owns
  the task sizes. The RQ-009 checks gate only a live copy.
- SLICE-001, parked: build 0.2.0, the check-in-only test app, is done (T-029,
  0365907, Q-159). TASK-006, the field run, waits unchanged for a field week,
  and T-029's review findings 1 to 4 stay carried to it. The live service
  still cannot open until SPIKE-003 passes (DEC-016). So parking it delays
  Rollout step 5, not the building.
- Field run, when it happens, with the Q-145 inputs: the one empty room is enough for the
  one-phone check (two phones). Its check-in steps take more than 25 hours
  end to end, because the expiry step waits for the 24-hour deletion. The
  12 check-in homes are more than the 10 the trial plan needs, so 2 homes
  can be lost without a rerun. With four phones, one is the lister phone
  (its own readings never count) and three check in. Each checking-in phone
  must pass on its own (Q-128). The person in Kenya chooses the lister phone,
  the same for every home (Q-160). The field week is not yet given.
- Next slices: large, but within one team. SLICE-004 is the biggest because
  it carries the 83 tested hold paths (P01 to P83). Bought parts are reached
  through stand-ins, so building needs no vendor contract. Removing camera
  measuring made the listing part (SLICE-014) smaller. The tape sample adds a staff screen and
  a monthly draw to SLICE-005.
- What only komy can unblock, and when: the Google Cloud account, one real
  Android phone and what it may film (now, before SLICE-015 starts); a field week (before SLICE-001 can
  report and return to Now); 12 testers with made-up identities (before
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
No question blocks approval of this map. Answer owner: komy. The ids are
local proposals; the lead assigns register ids.

Inputs SLICE-015 needs, now due. komy deferred both on 2026-12-29 until
SLICE-015 starts. Her Q-166 answer ("Before part 3") said the lead asks again
then, and that time is now. The lead asks both again before the SLICE-015
packet is frozen, because the packet has to name the account and the phone
and may have no blocking question left open.

| Id | Question | Options | Recommendation | Class | Gates |
| --- | --- | --- | --- | --- | --- |
| Q-166 (sponsor and data-owner), now due | For the hosted test copy: will you open, or name, a Google Cloud account with billing in Johannesburg (africa-south1), give the building team time-limited access to it, and keep it within the USD 100 a month building limit? It holds made-up data only | (a) yes, now; (b) not yet, and SLICE-015 waits | (a). The account is yours. Access for the building team expires by itself and is logged (design "Trust boundaries"), and a monthly cost alert warns you before USD 100 | blocking before SLICE-015 starts, and before its packet is frozen | SLICE-015 |
| Q-167 (delivery-rep), now due | Which one real Android phone is used for the real-phone checks? | (a) your own Android tablet; (b) a trial phone in Kenya, used by the person there | (a), so the checks need no field trip and no one else. It installs the test build from a file, as in the trial, and the build is removed afterwards. It must have a camera and let you install an app from a file | blocking before its packet is frozen | SLICE-015 |

PQ-196 (data-owner), new in v006. What may the real phone film? VER-005
and VER-024 need a real tour and street clip filmed with the live camera,
and FR-005 stamps each with the place it was filmed. On the test copy that
place goes into the vault. If the phone is komy's tablet, the place is where
she is, which is real personal data, and the video shows a real room. Until
now the rule has been made-up people and homes only (DEC-015, DEC-016; for
the trial, no camera video of any real place, Q-126).
- Options: (a) film only a plain wall or floor, with no person, face,
  document, window or street in view, and delete every test video and its
  filming place from the test copy when SLICE-015 ends; (b) also hide the
  real place by using a fake-location test app on the phone (it needs a
  Google account on the phone, as Q-130 allowed for the trial phones);
  (c) film somewhere other than a home, under (a).
- Recommendation: (a). It keeps the test small, keeps faces and belongings
  out, and the filming place lives only in the vault, where only the
  server's identity can read it, until it is deleted.
- Class: non-blocking for this map; blocking before the SLICE-015 packet is
  frozen. Gates: SLICE-015.

Answered since v005:
- PQ-181 became Q-181: reuse the landlord's approved check, upload again
  while the listing waits, and the clock starts once the ID is uploaded.
- Q-182 and Q-184 to Q-195, komy's choices for and while SLICE-014 was
  built. Q-183 (an agent naming a landlord who is an approved lister) stays
  open, before SLICE-007.

Answered since v002:
- Q-159 (option C, a check-in-only build): done as build 0.2.0.
- Q-160 (the person in Kenya picks the lister phone).
- Q-164 ("Use the swap" and "Keep the order").
- Q-165 ("Split into three (Recommended)").
- Q-166 ("Before part 3": komy opens or names the cloud account before
  SLICE-015 starts, and the lead asks again then) and Q-167 ("Decide
  later", before SLICE-015). Both are now due and asked again above.
- Q-170 ("Per listing") and Q-171 ("Whole registration"), which shape the
  landlord's ID check in SLICE-014.

Still open and owned by komy: a field week for SLICE-001. It gates SLICE-001
returning to Now, not this map.

## SLICE-001 - The person in Kenya runs the check-in trial with an Android test app, and komy receives pass or fail and the at-the-home distance
Owning-gate: 5
Links: OUTCOME-001, FR-029, CON-008, RISK-013, RISK-018, RISK-104, RISK-123, ADR-006, DEC-015, DEC-016
Horizon: next
Order: 4
Actor-outcome: The person in Kenya installs the Android test app on each trial phone. At each empty test home, one phone records a reference point, and each other phone checks in against it at the entrance, inside, and about 500 metres away. komy then reads, on her tablet, a plain SPIKE-003 result against the approved pass rule (DEC-016): the smallest distance that accepts at least 95% of genuine check-ins while rejecting a phone 500 metres away, each checking-in phone passing on its own (Q-128). If the trial passes, the report gives that distance as the at-the-home distance for the product-owner. There is no measuring trial and no SPIKE-001 verdict (Q-146, DEC-015, VER-039).
Includes: data: the trial records numbers only (distances, location accuracy, mock-location flag, phone model, app version). It never records an address, a person, a belonging or a photo. A reading's position is deleted once its distance is worked out. A home's reference point is deleted when the home is finished, or 24 hours after its last reading, and exports leave out unfinished and expired homes (Q-129, Q-140). No real person, home or fee enters any service copy (DEC-015, DEC-016, RISK-123). Security: test build only, with no sign-in, no payment and no vault code. The reference code is typed from phone to phone and never written down or sent. A Google account on a trial phone is used only to install the location-faking test app (Q-130, narrowed now that no AR services are needed). A lost phone is reported the same day (Q-131, RISK-013). Observability: each record carries its time, phone model and app version, and the report states which records it counted. Rollout: komy sends the build file and receives the export files and the run record by WhatsApp or email. The run record leaves out names, places, addresses and phone numbers, and the building session returns the report to komy as a file (Q-134, Q-137). Before a new build is installed, each phone exports and finishes every home (Q-134, Q-141 (2)). The build is 0.2.0, the check-in-only build of TASK-005 (Q-159; T-029, 0365907, SHA-256 e079552b944eccd2a8fcbb88f3ec7508ce8b8b6251cb91caa580b62c7a5a505e). It replaces 0.1.1 on each phone. Field: a one-phone check with two phones in the one empty room comes before the field day. It covers the offline reference handover, inside and entrance readings, the fake-location flag and the 24-hour expiry. Its records never count (Q-136). Then one check-in field day across the 12 named homes, with the Tecno Spark, Samsung Galaxy A15, Samsung Galaxy S23 Ultra and the spare Infinix (Q-145). Verification: SPIKE-003 as DEC-016 states it, VER-059 (runs on Android), and the real-phone part of VER-104 (fake-location flag). The result is recorded as evidence and reported to the product-owner. It is the SPIKE-003 evidence that VER-107 later checks. A failure goes to a new decision record (DEC-016). Status: TASK-005 is done (T-029, merged as 0365907, build 0.2.0). TASK-006, the field run, is parked unchanged until komy names a field week, and T-029's review findings 1 to 4 stay carried to it. While it is parked, the released trial build files (0.1.0, 0.1.1, 0.2.0 and the text beside each) and the trial app stay unchanged.
Dependencies: none for building, which is done. The field run needs a field week (not yet given), with the lister phone chosen in Kenya (Q-160).
Not-applicable: ADR-002 - the hold state flow is not touched, because the trial only measures a distance and decides no hold outcome; ADR-004 - it governs the React Native product app, while this is a throwaway native Android test app, and no product screen is built in this slice; RISK-115 - no offline check-in or code counts toward any hold in this slice; RISK-119 - no hold or fee exists, so no renter can lose one; NFR-009 - no disagreement is raised or decided; CON-003 - no claim about a home is shown to any renter; CON-007 - no hold exists in this slice; RISK-108 - the test build is installed by direct download, not as a store release; ADR-009 - no bought part (text messages, video, live calls, push) is used; NFR-011 - the test app is not the public service, and availability is measured from SLICE-006; CON-001 - Kenya trial only, nothing is built for the Qatar repository; RISK-001 - no fee is paid; RISK-015 - landlord supply is not involved, it is tested in the pilot SLICE-007; RISK-117 - nothing runs beyond what the trial needs, and the cost ceiling is tracked from SLICE-013; RISK-017 - no size is entered or shown, and sizes are SLICE-014, SLICE-005 and SLICE-007; BR-008 - no hold or fee exists, the trial only supplies the distance that SLICE-004 configures; RISK-105 - no listing, travel time or video exists, and the reference point never leaves the trial phones except as a typed code between them; RISK-116 - no payment exists; ADR-005 - no service stores an ID, proof or exact address, and the reference point stays on the trial phone until it is deleted (Q-129)

## SLICE-013 - A made-up lister signs up and komy's approver decides, on the local copy (SLICE-002 part 1)
Owning-gate: 5
Links: OUTCOME-001, BR-006, BR-011, BR-014, FR-001, FR-002, FR-024, FR-027, FR-028, NFR-003, NFR-008, CON-001, CON-002, CON-006, CON-008, RISK-002, RISK-006, RISK-007, RISK-103, RISK-106, RISK-117, RISK-121, RISK-123, ADR-001, ADR-004, ADR-005, ADR-007, ADR-009, DEC-014
Horizon: later
Order: 1
Actor-outcome: A made-up landlord, agent or caretaker opens the Android app and signs up with a phone code. They see the consent screen for keeping ID and property data abroad, choose their role, and upload an ID and the proof for that role (estate-agent licence, proof of owning the building, or a landlord's letter with that proof). The sign-up is refused before any upload if the ID number matches a removed person's marker. The registration approver, or the named backup, signs in to the staff website with a second factor. They see the queue with each registration's age in working days, view the ID and proof view-only with each view logged, and approve or refuse. An approved lister is shown as eligible for the verified badge. A made-up landlord whose home a go-between will list has their own account with phone and ID. Every screen is in English and Swahili.
Includes: the design's local environment only: the server and PostgreSQL in the building session, every bought part on its stand-in (text-message stand-in for codes), and a controlled clock (04-system-design "Deployment"). Made-up identities and made-up ID images only, with no real document. The vault is built as its own store, readable only by the server's identity, released to an approver or backup session view-only and logged (ADR-005); the cloud permission set-up is checked in SLICE-015. The removed-person marker check is made with a secret. Staff accounts are made-up (Q-094 names come before SLICE-007). Computer-run tests with no emulator (Q-133). Verifications: VER-001 (sign-up and approval part), VER-002, VER-025, VER-028, VER-040, VER-042 (this slice's screens), VER-051. Status (v005): done. TASK-007 is T-030 (103a56d), TASK-008 is T-031 (4a59bf6) and TASK-009 is T-032 (691d7e8), all on kenya-rentals main at 691d7e8, each passed by the building team's review and test, with komy's data-owner sign-off on the no-leak checks (Q-177, Q-180). Owner choices made while building: Q-173 to Q-180, including pdf.js for the view-only viewer (Q-179) and the typed ID number not shown to the approver (Q-178). Moved to SLICE-014, as the v004 packet said: the landlord's ID check per listing with the landlord-ID parts of VER-040 and VER-025, NFR-008 for that check, and the landlord no-subscription check (A-001, A-002). Moved to SLICE-004: the renter-role run of VER-025 (A-001). Items carried from T-030 to T-032 to other slices: SLICE-015 takes HTTPS for the app interface (T-030 review info 9); a limit on the code requests by source address as well as by number (T-030 review notes); the document picker on a real phone (T-031 review info 6); the cloud key service, deny rules and audit logs, since on the local copy the vault key and the second-factor key sit beside the data (T-031 review info 8, T-032 review info 8, VER-112); the note that staff need a current browser, because a request without Fetch Metadata is refused the document (T-032 review low 12); and PDFs that need the JBIG2 or colour-profile codecs (T-032 review info 13). SLICE-005 takes this: an ID number marked within the hour between check and store is refused only at submission (T-031 review info 11). SLICE-006 takes this: the hourly ID-check count of a phone number goes with its account when the account is deleted (T-031 review info 12).
Dependencies: nothing in SLICE-001; the local environment only. It shares the kenya-rentals repository with the trial app, and is decoupled by leaving the released trial build files (0.1.0, 0.1.1, 0.2.0 and the text beside each) and the trial app unchanged.
Not-applicable: RISK-105 - no listing, address or travel time exists yet; RISK-107 - the local copy holds only made-up data, and the lawyer's hosting check is a SLICE-007 condition; RISK-109 - support staffing is named before SLICE-007, and the approver here is a made-up staff account; RISK-110 - deletion and restore are SLICE-006; RISK-116 - no reservation payment exists; ADR-002 - no hold exists; ADR-003 - no payment is made, and the subscription is SLICE-014; ADR-006 - no check-in happens; ADR-008 - nothing is hosted, and the hosted test copy is SLICE-015; NFR-004 - the breach drill is SLICE-006; NFR-010 - data requests are handled in SLICE-005; NFR-011 - availability is measured in SLICE-006; CON-005 - only made-up records exist, and keeping real records is SLICE-006; RISK-001 - no reservation fee is paid; RISK-003 - no home is filmed, and filming is SLICE-014; RISK-004 - no payment exists; RISK-005 - estate-agent status is a legal question for before SLICE-007; RISK-009 - the legal re-check is before SLICE-008; RISK-010 - Qatar is SLICE-012; RISK-011 - renter checks are in SLICE-004; RISK-013 - no home location is recorded, and listings are SLICE-014; RISK-014 - tax treatment is before SLICE-008; RISK-015 - landlord supply is tested in the pilot SLICE-007; RISK-017 - no size is entered, and sizes are SLICE-014; RISK-108 - no store release is made, and the app is tested on the computer; RISK-113 - every bought part is a stand-in here, and real providers are first used in SLICE-015; RISK-118 - nothing is hosted, and the region is set up in SLICE-015; RISK-125 - built on the local copy with no cloud key; the building-team key exists only for the SLICE-015 test copy and is deleted when that slice ends (Q-199); RISK-126 - built on the local copy with no cloud spending; the leaked-key spending risk belongs to the SLICE-015 test copy; RISK-127 - built on the local copy, where the vault key sits with the server; the missing deny rule concerns only the SLICE-015 test copy (Q-206)

## SLICE-014 - The approved lister builds and publishes a listing, on the local copy (SLICE-002 part 2)
Owning-gate: 5
Links: OUTCOME-001, BR-001, BR-003, BR-004, BR-007, BR-010, BR-011, BR-014, FR-003, FR-004, FR-005, FR-006, FR-007, FR-008, FR-009, FR-011, FR-013, FR-024, FR-027, FR-028, FR-035, NFR-002, NFR-003, NFR-005, NFR-008, NFR-013, CON-001, CON-002, CON-006, CON-008, RISK-002, RISK-003, RISK-007, RISK-013, RISK-017, RISK-103, RISK-106, RISK-108, RISK-117, RISK-121, RISK-123, ADR-001, ADR-003, ADR-004, ADR-005, ADR-007, ADR-009, DEC-014, DEC-015
Horizon: later
Order: 2
Actor-outcome: The made-up lister approved in SLICE-013 follows the guided listing steps in the app. They film the tour (3 to 8 minutes, or up to 12 for homes with more than 4 bedrooms) and the street clip only from the live camera, and both upload resumably. For each area they type the floor area measured with a tape (with an odd-shape note where the main rectangle was measured) and mark that area's moment in the tour, and every size is labelled "measured by hand". They fill in the living facts and the checklist, and get the tenant's permission code where the home is occupied. When an agent or caretaker lists, the listing names the landlord's own account (opened with phone and ID in SLICE-013 and shown "awaiting approval", Q-175). The approver or the named backup then checks that landlord's ID in the staff website, view-only with each view logged, and approves or refuses the check with a reason in one decision (Q-170; Q-171 by analogy). The check's age counts in working days with the same alert, within 2 working days (NFR-008, R-B, R-C), and the result is recorded with date and decider (FR-024 (5), FR-028 (5)). The landlord's own account approves the listing, which also covers the ownership proof uploaded for it (FR-028 (6)), and pays no subscription (FR-028, BR-007, Q-051). The lister pays the subscription on the payment stand-in and publishes a listing with the verified badge. A go-between's listing cannot go live until the landlord's ID check is approved and the landlord has approved the listing. Publishing is refused while a step is incomplete or an area has no tour point. Marking the home rented closes the listing, and relisting needs a new tour, which clears the tour points.
Includes: the local environment, stand-ins (payment, text messages, local object store for media) and a controlled clock, as in SLICE-013; no measuring module, no camera measuring step and no measuring switch (DEC-014, DEC-015, ADR-004); the filming location stamp kept in the vault (FR-005); subscription grace of 7 days before listings stop (Q-093); upload resume tested with a cut connection on the computer, and on a real phone in SLICE-015; made-up homes only; verifications VER-001 (publishing part), VER-003 to VER-008 (VER-007 for completeness and the 5% boundary on test data), VER-010, VER-012, VER-024, VER-025 (landlord-ID part: the landlord's ID reached by no account other than an approver or backup session, the listing agent or caretaker included), VER-031, VER-037, VER-040 (landlord-ID part: the check recorded by the approver or backup only, with decision, date, decider and any reason), VER-042 (this slice's screens), VER-043 (with the check that the landlord's own account is never charged a subscription), VER-050, VER-051 (the landlord ID check's age in working days and its alert), VER-058 (computer-run part), VER-108. Carried assumptions A-001 and A-002 (readiness-007 F-033, readiness-008 F-034): these landlord-ID and no-subscription items. Carried from T-030 to T-032 (SLICE-013 build): every listing action is refused by the server for an account that is not an approved lister of the right role, not only by the app (T-030 review info 10); the landlord-only account reaches the approver only as a per-listing check and never through its account state or the registration queue (T-031 review finding 4, Q-175); the landlord's ID is released only while its check awaits a decision (T-032 lead resolution, least release); the typed ID number is not shown to the approver (Q-178); the existing logged view-only viewer with pdf.js is reused (Q-179); the result message goes in the language recorded when the landlord's ID was submitted (T-032 lead resolution); the removed-person check already runs on landlord-only sign-ups (readiness-008 F-035, T-031); one made-up ID kind until Q-169 is answered (before SLICE-007). PQ-181 settles reuse, refusal and the clock of the landlord ID check before this slice's packet is frozen. Status (v006): done. TASK-010 is T-033 (7c25a13), TASK-011 is T-034 (68a4b5e), TASK-012 is T-035 (6e83319) and TASK-013 is T-036 (cdf6afd), all on kenya-rentals main at cdf6afd, each passed by the building team's review and test, with komy's data-owner sign-off on the no-leak checks (Q-187, Q-191, Q-192, Q-195). Owner choices made for and while building: Q-181, Q-182 and Q-184 to Q-195 (Q-183 stays open, before SLICE-007), including the 7-day limit before a recording must be filmed again (Q-186), one size per bedroom and expo-video for tour points (Q-188), the landlord approving again after a change and seeing the exact address (Q-190), asking again about a tenant at relisting (Q-193), and the reversed-payment cases (Q-194, Q-195). Carried to SLICE-015: A-003 and the device and hosted-copy checks of T-033 to T-036 (listed in SLICE-015). A-005 was built in TASK-012 (T-035).
Dependencies: SLICE-013, which is done (kenya-rentals main 691d7e8): approved listers, landlord-only accounts awaiting their ID check, the vault, the staff website and its viewer, and the working-day age and alert exist. Tests reach every state through those flows, with no hand-set states. Nothing in SLICE-001 is needed: sizes are always typed in (Q-146). The trial files and app stay unchanged, as for SLICE-013.
Not-applicable: RISK-105 - no exact address or travel time is shown to anyone in this slice, that is SLICE-003 and SLICE-004; RISK-107 - made-up data only, and the lawyer's hosting check is a SLICE-007 condition; RISK-109 - support staffing is named before SLICE-007; RISK-110 - deletion and restore are SLICE-006; RISK-116 - no reservation payment exists; ADR-002 - no hold exists, and the effect of a withdrawn tenant permission on a hold (E24) is tested in SLICE-004; ADR-006 - no check-in happens; ADR-008 - nothing is hosted, and the hosted test copy is SLICE-015; NFR-004 - the breach drill is SLICE-006; NFR-010 - data requests are handled in SLICE-005; NFR-011 - availability is measured in SLICE-006; CON-005 - only made-up records exist, and keeping real records is SLICE-006; RISK-001 - no reservation fee is paid; RISK-004 - the subscription runs only on the payment stand-in, and payment authorisation is a SLICE-008 condition; RISK-005 - estate-agent status is a legal question for before SLICE-007; RISK-009 - the legal re-check is before SLICE-008; RISK-010 - Qatar is SLICE-012; RISK-011 - renter checks are in SLICE-004, and whether one approver and a backup keep to 2 working days at real volume is a staffing matter for before SLICE-007 (Q-094), while this slice only tracks and tests each made-up check's age; RISK-014 - tax treatment is before SLICE-008; RISK-015 - landlord supply is tested in the pilot SLICE-007; RISK-113 - every bought part is a stand-in here, and real providers are first used in SLICE-015; RISK-118 - nothing is hosted, and the region is set up in SLICE-015; RISK-006 - data-protection registration duties are checked before SLICE-007; RISK-125 - built on the local copy with no cloud key; the building-team key exists only for the SLICE-015 test copy and is deleted when that slice ends (Q-199); RISK-126 - built on the local copy with no cloud spending; the leaked-key spending risk belongs to the SLICE-015 test copy; RISK-127 - built on the local copy, where the vault key sits with the server; the missing deny rule concerns only the SLICE-015 test copy (Q-206)

## SLICE-015 - The lister and approver flows run on a hosted test copy and a real Android phone (SLICE-002 part 3)
Owning-gate: 5
Links: OUTCOME-001, BR-014, FR-001, FR-005, FR-013, NFR-002, NFR-003, NFR-013, CON-002, CON-008, RISK-013, RISK-108, RISK-113, RISK-117, RISK-118, RISK-121, RISK-123, RISK-125, RISK-126, RISK-127, ADR-001, ADR-004, ADR-005, ADR-008, ADR-009
Horizon: now
Order: 3
Actor-outcome: komy sees the flows of SLICE-013 and SLICE-014 working on a hosted test copy in Google Cloud Johannesburg (africa-south1), with made-up identities and homes only. A made-up lister on one real Android phone signs up, picks a made-up ID from the phone's files, is approved in the staff website, and films the tour and street clip with the live camera, types in the sizes and marks their tour moments, and publishes a listing. The phone refuses a stored video, and no step measures a size with the camera. An upload interrupted by turning data off resumes with no refilming and no duplicate. The tour plays back on the phone. The vault on the test copy can be read only by the server's identity, and the staff website works in a current browser.
Includes: the test copy set up as the design's "Deployment" describes (Cloud Run, Cloud SQL for PostgreSQL, file store and vault buckets, keys and secrets in the region), with the building team's access time-limited and logged; made-up data only, with no live-copy intake switch on a test copy; the app and the staff website reach the test copy over HTTPS, replacing the local copy's plain HTTP on 127.0.0.1 (T-030 review info 9, T-034); the test-only stand-in entries (tenant withdrawal, payment stand-in) are absent from the test copy's settings unless the packet names a guarded way to keep them, since they carry no sign-in (T-036 review info 6 and 23); the limit on code requests also counts by source address (T-030 review notes); the vault key, the staff second-factor key and the marker secret sit in the cloud key and secret services with the deny rules and audit logs, not beside the data as on the local copy (T-031 review info 8, T-032 review info 8, VER-112); the test build installed from a file on the real phone, with no store release, and removed afterwards; the text-message and video providers used through their sandboxes or kept on stand-ins, as the packet settles, so no real phone number receives a code; the payment stand-in for the subscription; the monthly cost kept within USD 100 (Q-121). Carried assumption A-003 (handoff v009): the real-phone parts of VER-005 (trying to add a stored video from the phone is refused, and each tour carries its date and filming place), VER-012 (no step on the phone measures a size with the camera, and every size shows "measured by hand"), VER-024 (tours filmed on the phone just under and over the length limits are refused or accepted as the rule says) and VER-108 (on the phone: no measuring switch, a filming setting changed on the server takes effect without a new build, the previous app build works against the current server, and the forced-update screen shows; the iPhone part stays with SLICE-011). Device checks carried from T-030 to T-036, which the computer-run tests could not make: the document picker on the phone, including that no copy of a document stays on the phone (T-031 review info 6); the camera and recording on the phone, with the permission prompts, real location, private phone storage, stopping the recording when the screen is left, and the gallery refused (T-033 review info 17, T-033 and T-036 not-checked lists); the phone clock only as a fallback to the server clock (T-033 review low 19); a real network cut during upload; video playback, scrubbing to a moment and playing from a stored point with WAKE_LOCK and ACCESS_NETWORK_STATE blocked (T-034 review info 4); the merged Android manifest of the built app, checked for the allowed permissions only (T-034, T-036); Swahili shown correctly on the phone; PDFs that need the JBIG2 or QCMS (colour-profile) paths in the staff viewer (T-032 review info 13); and the staff website in a real current browser, with the note that staff need a current browser, because a request without Fetch Metadata is refused the document (T-032 review low 12, T-035 and T-036 not-checked lists). Evidence: the building team checks the test copy; the real-phone checks are made by hand on the phone from written steps, with a plain-text record that leaves out names, places, addresses and phone numbers, and no screenshot of a document (as Q-134 and Q-137 set for the trial). What the phone films follows PQ-196: the listings stay made-up, but the filming place the phone records is real, so it is kept only in the vault and deleted with the test videos when the slice ends (RISK-013). Verifications: VER-005 (real phone), VER-012 (real phone), VER-024 (real phone), VER-058 (real phone), VER-059, VER-108 (real phone), VER-111 (test copy set-up part), VER-112 (test copy).
Dependencies: SLICE-013 and SLICE-014, both done (kenya-rentals main cdf6afd); komy's Google Cloud account with billing and time-limited access for the building team (Q-166, now due, blocking before this slice starts); one real Android phone (Q-167, now due); what that phone may film (PQ-196). The trial files and app stay unchanged.
Not-applicable: RISK-017 - this slice checks only that sizes are typed in and labelled on a real phone, and whether they are right is checked by tape in SLICE-004, SLICE-005 and SLICE-007; NFR-005 - the same reason; RISK-107 - the test copy holds only made-up data, and the lawyer's hosting check is a SLICE-007 condition; RISK-110 - deletion and restore are SLICE-006; RISK-116 - no reservation payment exists; NFR-004 - the breach drill is SLICE-006; NFR-011 - availability is measured in SLICE-006; CON-005 - only made-up records exist; RISK-001 - no reservation fee is paid; RISK-015 - landlord supply is tested in the pilot SLICE-007; ADR-002 - no hold exists; ADR-006 - no check-in happens; NFR-010 - data requests are handled in SLICE-005; CON-001 - Kenya build only; CON-006 - only made-up data is held, and notices and consent screens are checked for real data in SLICE-006; RISK-003 - only made-up homes are filmed, and the occupied-home rule is built in SLICE-014; RISK-006 - data-protection registration duties are checked before SLICE-007; RISK-007 - the test copy holds only made-up IDs, accounts and videos, and the vault set-up is checked under RISK-121; RISK-009 - the legal re-check is before SLICE-008; RISK-010 - Qatar is SLICE-012; RISK-105 - no exact address or travel time is shown, that is SLICE-003 and SLICE-004; RISK-106 - only made-up IDs exist, and the vault set-up is checked under RISK-121

## SLICE-003 - A renter judges a home without travelling, without an account
Owning-gate: 5
Links: OUTCOME-001, BR-005, BR-009, BR-010, BR-011, BR-014, FR-008, FR-012, FR-013, FR-014, FR-015, FR-016, FR-017, FR-018, FR-026, FR-027, FR-033, NFR-011, NFR-012, CON-002, CON-003, CON-006, CON-008, RISK-001, RISK-003, RISK-012, RISK-013, RISK-105, RISK-108, RISK-113, ADR-001, ADR-004, ADR-005, ADR-007, ADR-008, ADR-009
Horizon: next
Order: 5
Actor-outcome: A visitor, without an account, opens public listing pages and searches any Kenyan county. They play a tour that starts quickly on 4G. They read each area's typed-in size with its "measured by hand" label, and play the tour from that area's moment. They read the living facts, watch the street clip and check the commute from the general area. They ask a question, shortlist and share a link, book and join a live video viewing, and see honest check labels. The exact address stays hidden.
Includes: only the general-area point for unpaid visitors; no location metadata in playback copies; no size shown without its "measured by hand" label (CON-003); reviews module behind a switch kept off (Q-026); a field run of tour start and upload resume on Kenyan 4G by the person in Kenya (VER-109 tour and upload parts); verifications VER-011, VER-012 (label shown), VER-014 to VER-017, VER-035, VER-047, VER-057, VER-060, VER-105.
Dependencies: SLICE-014 (decoupled with seeded made-up listings)
Not-applicable: RISK-106 - no ID or marker can be reached from browsing; RISK-107 - made-up data only, and the hosting legal check is before SLICE-007; RISK-110 - deletion and restore are SLICE-006; RISK-114 - outage shifts move hold deadlines, which are SLICE-004; RISK-116 - no payment exists in this slice; RISK-117 - cost is tracked from SLICE-013 and reported in SLICE-006; RISK-118 - the hosting region is set up in SLICE-015; RISK-119 - no check-in or fee exists; RISK-120 - whether one zone meets 99.5% is judged in SLICE-006; RISK-121 - no ID can be reached from browsing, and vault permissions are SLICE-013 and SLICE-015; RISK-122 - the named operator is a SLICE-006 and SLICE-008 matter; ADR-006 - no check-in happens; NFR-010 - data requests are SLICE-005; CON-001 - Kenya build only; CON-005 - no payment, dispute or deletion record is made; RISK-015 - landlord supply is tested in SLICE-007; NFR-004 - the breach drill is SLICE-006; RISK-006 - data-protection registration duties are checked before SLICE-007; RISK-009 - the legal re-check is before SLICE-008; RISK-017 - this slice only shows the size and its label, while entry is SLICE-014 and checking is SLICE-004, SLICE-005 and SLICE-007; NFR-005 - sizes are entered in SLICE-014 and checked against a tape in SLICE-004, SLICE-005 and SLICE-007; RISK-125 - the building-team key exists only for the SLICE-015 test copy and is deleted when that slice ends (Q-199); any later cloud access is set up, and its risk assessed, in its own slice; RISK-127 - the missing deny rule concerns only the SLICE-015 test copy (Q-206); the live copy needs the deny rule before any data (VER-112, RQ-009)

## SLICE-004 - A renter reserves a home and the hold runs to exactly one outcome, on the payment sandbox
Owning-gate: 5
Links: OUTCOME-001, BR-008, BR-010, BR-012, BR-013, FR-010, FR-019, FR-020, FR-021, FR-022, FR-023, FR-026, FR-029, FR-031, FR-032, NFR-001, NFR-005, NFR-006, NFR-011, CON-002, CON-003, CON-004, CON-006, CON-007, CON-008, RISK-001, RISK-004, RISK-008, RISK-011, RISK-013, RISK-016, RISK-017, RISK-018, RISK-019, RISK-020, RISK-101, RISK-102, RISK-103, RISK-104, RISK-105, RISK-112, RISK-113, RISK-114, RISK-115, RISK-116, RISK-119, RISK-123, ADR-001, ADR-002, ADR-003, ADR-004, ADR-005, ADR-006, ADR-009
Horizon: next
Order: 6
Actor-outcome: A made-up renter opens an account with name and phone, reads the full contract, and pays the fee on the provider sandbox, and the home is held. A viewing is booked and confirmed. Both sides check in with location and the in-person code, online or without signal. The renter records match or mismatch, comparing the tape with the size shown when they paid (Q-157). Both sign in the app, and the landlord is paid or the renter refunded exactly as the hold end states say. The renter takes move-in photos.
Includes: the hold state flow with an injected clock, with all paths P01 to P83 passing; the payment port with stand-in, idempotency, reconciliation and extension on instruction; outage shifts; offline check-ins within 24 hours; a test check-in distance until SLICE-001 reports, then the reported distance; the size shown at payment kept with the reservation, as the contract version is (FR-032), so a later size correction never changes what that renter's match check or mismatch alert compares against (Q-157); a field run of the offline check-in part of VER-109; verifications VER-009, VER-018 to VER-020, VER-022, VER-023, VER-029, VER-044 to VER-046, VER-048, VER-055, VER-056, VER-101 to VER-104, VER-110, and VER-025 (renter-role run: a renter account reaches no ID document through any page or link, carried by MANIFEST assumption A-001 from readiness-007 F-033).
Dependencies: SLICE-013, SLICE-014 and SLICE-003 (decoupled with seeded data); the SLICE-001 distance (decoupled with a test distance); the RQ-006 sandbox (decoupled with the payment stand-in)
Not-applicable: RISK-109 - support staffing and limits are SLICE-005; NFR-007 - this slice only raises a mismatch alert, and its 24-hour decision is built in SLICE-005; RISK-117 - cost is tracked from SLICE-013 and reported in SLICE-006; RISK-120 - whether one zone meets 99.5% is judged in SLICE-006; RISK-122 - the named operator is a SLICE-006 and SLICE-008 matter; RISK-124 - restore cases are drilled in SLICE-006; ADR-008 - the hosting region is set up in SLICE-015 and not changed here; NFR-004 - the breach drill is SLICE-006; NFR-009 - other disagreements are decided in SLICE-005; CON-001 - Kenya build only; RISK-005 - estate-agent status is a legal question for before SLICE-007; RISK-006 - data-protection registration duties are checked before SLICE-007; RISK-009 - the legal re-check is before SLICE-008; RISK-010 - Qatar is SLICE-012; RISK-014 - tax treatment is before SLICE-008; RISK-015 - landlord supply is tested in SLICE-007; RISK-107 - made-up data only, and the hosting legal check is before SLICE-007; RISK-118 - the hosting region is set up in SLICE-015; RISK-125 - the building-team key exists only for the SLICE-015 test copy and is deleted when that slice ends (Q-199); any later cloud access is set up, and its risk assessed, in its own slice; RISK-127 - the missing deny rule concerns only the SLICE-015 test copy (Q-206); the live copy needs the deny rule before any data (VER-112, RQ-009)

## SLICE-005 - The support team settles what goes wrong within the time limits, and runs the monthly tape sample
Owning-gate: 5
Links: OUTCOME-001, BR-002, BR-006, BR-010, BR-014, FR-008, FR-013, FR-022, FR-031, FR-034, NFR-005, NFR-006, NFR-007, NFR-009, NFR-010, CON-002, CON-003, CON-005, CON-006, CON-007, RISK-002, RISK-011, RISK-017, RISK-019, RISK-020, RISK-106, RISK-109, RISK-119, RISK-124, ADR-001, ADR-002, ADR-005, ADR-006
Horizon: next
Order: 7
Actor-outcome: A support team member (a made-up staff account) decides a mismatch alert within 24 hours with tape photos, comparing them with the size the renter was shown at payment (Q-157). They decide other disagreements within 48 hours and reports of renting elsewhere within 3 days. They see strikes counted, expired and acted on (removal at 3, marker kept), and the monthly guardrail report and the country pause that only komy can lift. They answer a data request within 14 days, and a missed limit refunds the renter automatically. On the first day of each month the server draws 5 live listings at random for the "size sample" staff account, which never sees the exact address. Each landlord is asked to agree to the visit, and a refusal draws another listing. Tape sizes and photos are entered. A size more than 5% off puts the listing "under review", with new reservations paused and no refund or strike, until the lister corrects it, with no time limit (Q-152, Q-156). komy gets the monthly sample report.
Includes: support limits counted every day (Q-111); E20 defaults; staff actions logged; the tape sample flow (Runtime flow 11) on the test copy with a controlled clock; the sample finding and an open mismatch alert kept as separate "under review" causes, so one cannot clear the other (design-008 note); a sample correction never changes a running hold, fee or strike (Q-152, Q-157); sample records and tape photos deleted 2 years after the visit and readable only by the size sample account, support and komy, with every view logged (Q-153); verifications VER-007 (sample part on test data), VER-021, VER-045, VER-049, VER-052 to VER-054, VER-113 (test part).
Dependencies: SLICE-004 (decoupled with seeded holds and a controlled clock); SLICE-014 live listings (decoupled with seeded listings)
Not-applicable: RISK-103 - payout number protection is built in SLICE-004; RISK-105 - the general-area method is built in SLICE-003, and the size sample account never sees the exact address; RISK-107 - made-up data only, and the hosting legal check is before SLICE-007; RISK-110 - deletion and restore are SLICE-006; RISK-113 - bought-part data locations are recorded in SLICE-006; RISK-116 - the rule against reserving again after a reversal is parked (SLICE-009); RISK-117 - cost is reported in SLICE-006; RISK-118 - the hosting region is set up in SLICE-015; RISK-121 - vault permissions are built in SLICE-013 and checked on the test copy in SLICE-015; ADR-008 - hosting is set up in SLICE-015 and not changed here; ADR-009 - no new bought part is added, and the visit request reuses the text-message port from SLICE-013; NFR-008 - registration decisions are SLICE-013; NFR-011 - availability is SLICE-006; CON-001 - Kenya build only; CON-008 - support and the size sample work in the staff website, not the phone app; RISK-001 - fee trust is handled in SLICE-003 and SLICE-004; RISK-015 - landlord supply is tested in SLICE-007; NFR-004 - the breach drill is SLICE-006; RISK-006 - data-protection registration duties are checked before SLICE-007; RISK-009 - the legal re-check is before SLICE-008; ADR-004 - the phone app is not changed by support work; RISK-108 - no phone release is made here, and the lister corrects a size in the size step that SLICE-014 builds; RISK-101 - timer behaviour is built and tested in SLICE-004; RISK-112 - flow versioning is built in SLICE-004; RISK-114 - outage shifts are built in SLICE-004; RISK-122 - the named operator is a SLICE-006 and SLICE-008 matter; ADR-003 - the payment port is built in SLICE-004, and support decisions reach it through the hold flow; RISK-125 - the building-team key exists only for the SLICE-015 test copy and is deleted when that slice ends (Q-199); any later cloud access is set up, and its risk assessed, in its own slice; RISK-127 - the missing deny rule concerns only the SLICE-015 test copy (Q-206); the live copy needs the deny rule before any data (VER-112, RQ-009)

## SLICE-006 - komy can see the service is ready for anything real
Owning-gate: 5
Links: OUTCOME-001, BR-014, FR-025, NFR-004, NFR-011, CON-002, CON-005, CON-006, CON-008, RISK-006, RISK-007, RISK-009, RISK-106, RISK-107, RISK-108, RISK-110, RISK-113, RISK-114, RISK-117, RISK-118, RISK-120, RISK-121, RISK-122, RISK-123, RISK-124, ADR-001, ADR-005, ADR-008, ADR-009
Horizon: next
Order: 8
Actor-outcome: komy sees, in one readiness view: the Google Play closed test done, with testers using made-up identities; data deleted on schedule; a restore drill and a breach drill passed on test data; availability monitoring running; the monthly cost against her ceiling; and each VER-107 condition shown as met or not met. The live-copy intake switch stays off and refuses real sign-ups until she turns it on.
Includes: closed test (12 testers, 14 days for a personal account, Q-120); deletion job and backups, including the 2-year deletion of sample records (Q-153); the request journal kept 7 days (Q-154); restore drill VER-106, including the case where a payout made in the lost minutes stands and closes the case (Q-155); breach drill VER-026; uptime checks; consent and notice screens in both languages; transfer register; the building-phase cost ceiling of USD 100 a month (Q-121); verifications VER-026, VER-041, VER-057, VER-106, VER-107, VER-111.
Dependencies: SLICE-013 to SLICE-015 and SLICE-003 to SLICE-005 (drills on seeded data), Q-120 testers
Not-applicable: RISK-105 - the general-area method is built and tested in SLICE-003; RISK-116 - the rule against reserving again after a reversal is parked (SLICE-009); NFR-010 - data requests are handled in SLICE-005; CON-001 - Kenya build only; RISK-001 - fee trust is handled in SLICE-003 and SLICE-004; RISK-015 - landlord supply is tested in SLICE-007; ADR-004 - the phone app is not changed, only tested in the closed test; RISK-125 - the building-team key exists only for the SLICE-015 test copy and is deleted when that slice ends (Q-199); any later cloud access is set up, and its risk assessed, in its own slice; RISK-126 - the leaked-key spending risk is tied to the SLICE-015 key, deleted when that slice ends (Q-199); this slice's running cost stays under RISK-117; RISK-127 - the missing deny rule concerns only the SLICE-015 test copy (Q-206); the live copy needs the deny rule before any data (VER-112, RQ-009)

## SLICE-007 - Kenya pilot with a few real landlords and no real money, with the monthly tape sample running
Owning-gate: 5
Links: OUTCOME-001, BR-006, BR-010, BR-012, FR-024, NFR-003, NFR-004, NFR-005, NFR-008, NFR-011, CON-002, CON-008, RISK-001, RISK-002, RISK-005, RISK-006, RISK-007, RISK-009, RISK-011, RISK-014, RISK-015, RISK-017, RISK-103, RISK-106, RISK-107, RISK-109, RISK-113, RISK-117, RISK-118, RISK-121, RISK-123, ADR-005, ADR-008, DEC-015, DEC-016
Horizon: later
Order: 9
Actor-outcome: Hypothesis: a few real Kenyan landlords list real homes and real renters book viewings with fees on the sandbox only. Typed-in sizes stay within 5% of the tape in the monthly sample, and first viewings rarely find mismatches (VER-033, VER-036, VER-113).
Includes: only after the DEC-015 and DEC-016 conditions (SPIKE-003 passed and reported, the provider's written reply), the lawyer on hosting and FR-025 (h), Q-117, and the Q-094 names; the first monthly tape sample of 5 live listings by the person in Kenya, with each landlord's agreement, from this step (Q-158, Q-150), under Q-152 and Q-156; sample records from real homes kept 2 years (Q-153); verifications VER-007 (live sample), VER-027, VER-033, VER-036, VER-038, VER-113 (live sample).
Dependencies: SLICE-001, SLICE-005, SLICE-006
Not-applicable: ADR-001 - no server change, the pilot only turns on the live-copy intake; ADR-004 - no app change; ADR-009 - no new bought part; RISK-114 - outage shifts are built in SLICE-004 and move no real money in the pilot; RISK-120 - availability is judged in SLICE-006 before the pilot; RISK-122 - the named operator is a condition of real money, SLICE-008; CON-001 - Kenya build only; RISK-125 - the building-team key exists only for the SLICE-015 test copy and is deleted when that slice ends (Q-199); any later cloud access is set up, and its risk assessed, in its own slice; RISK-126 - the leaked-key spending risk is tied to the SLICE-015 key, deleted when that slice ends (Q-199); this slice's running cost stays under RISK-117; RISK-127 - the missing deny rule concerns only the SLICE-015 test copy (Q-206); the live copy needs the deny rule before any data (VER-112, RQ-009)

## SLICE-008 - Real reservation fees switched on
Owning-gate: 5
Links: OUTCOME-001, BR-008, FR-020, FR-021, NFR-001, NFR-006, NFR-009, NFR-011, CON-003, CON-004, CON-007, CON-008, RISK-001, RISK-004, RISK-005, RISK-008, RISK-009, RISK-014, RISK-015, RISK-018, RISK-019, RISK-020, RISK-101, RISK-102, RISK-103, RISK-104, RISK-109, RISK-112, RISK-114, RISK-115, RISK-116, RISK-117, RISK-119, RISK-120, RISK-122, RISK-123, RISK-124, ADR-001, ADR-002, ADR-003, ADR-006
Horizon: later
Order: 10
Actor-outcome: Hypothesis: real renters pay a real fee to hold a home they judged from the tour, moving toward 50 reservations a month (OUTCOME-001).
Includes: only after a named operator passes VER-106, the lawyer confirms the payment route, a provider meets CON-004 in writing and cap A is approved (Q-105 (a)). The monthly tape sample carries on from SLICE-007.
Dependencies: SLICE-007
Not-applicable: ADR-004 - no app change, real payments are a server flag; ADR-008 - hosting is unchanged; ADR-009 - no new bought part; CON-001 - Kenya build only; RISK-010 - Qatar is SLICE-012; RISK-107 - the hosting legal check is a condition of SLICE-007, already met by then; RISK-126 - the leaked-key spending risk is tied to the SLICE-015 key, deleted when that slice ends (Q-199); this slice's running cost stays under RISK-117

## SLICE-009 - Parked rule: no new reservation after a reversed payment until the support check closes
Owning-gate: 5
Links: OUTCOME-001, FR-020, RISK-001, RISK-116, ADR-002
Horizon: later
Order: 11
Actor-outcome: Hypothesis for a later release (Q-106): blocking a new reservation after a reversal reduces abuse of the exact address (RISK-116). It needs a requirements change first.
Includes: requirements amendment, then design and tests.
Dependencies: SLICE-008
Not-applicable: NFR-001 - the rule decides only whether a new reservation may start, not when a hold ends; CON-007 - same reason, no hold timing changes; RISK-004 - the payment route is settled in SLICE-008; RISK-009 - the legal re-check is before SLICE-008; RISK-101 - no timer changes; RISK-124 - no restore behaviour changes; NFR-011 - availability is unchanged; CON-001 - Kenya build only; CON-008 - server rule, no phone platform change; RISK-015 - landlord supply is unaffected; RISK-117 - no running cost change

## SLICE-010 - Past-tenant reviews switched on
Owning-gate: 5
Links: OUTCOME-001, FR-014, RISK-012
Horizon: later
Order: 12
Actor-outcome: Hypothesis: renters trust reviews by past tenants once komy sets who may post and how false reviews are removed (Q-026).
Includes: switch turned on; verification VER-013.
Dependencies: SLICE-003, Q-026
Not-applicable: NFR-011 - availability is unchanged; CON-001 - Kenya build only; CON-008 - no phone platform change; RISK-001 - no fee change; RISK-015 - landlord supply is unaffected; RISK-117 - no material running cost change

## SLICE-011 - iPhone app
Owning-gate: 5
Links: OUTCOME-001, FR-013, CON-008, RISK-108, ADR-004, ADR-009
Horizon: later
Order: 13
Actor-outcome: Hypothesis: renters and listers on iPhone can use the same service once komy says so (CON-008), with sizes typed in and labelled "measured by hand" exactly as on Android.
Includes: Apple account, hosted build service; no measuring module on iPhone either (ADR-004); server unchanged.
Dependencies: SLICE-007
Not-applicable: RISK-017 - the typed-in size step is the same as on Android, and its risk is treated in SLICE-014, SLICE-005 and SLICE-007; NFR-005 - the same reason; RISK-123 - by then the DEC-015 and DEC-016 conditions hold; NFR-011 - availability is unchanged; CON-001 - Kenya build only; RISK-001 - no fee change; RISK-015 - landlord supply is unaffected; RISK-117 - the Apple fees are known one-off and yearly costs, reported when iPhone starts

## SLICE-012 - Qatar build from a tagged Kenya release
Owning-gate: 5
Links: OUTCOME-001, BR-011, CON-001, RISK-010, ADR-001, ADR-007
Horizon: later
Order: 14
Actor-outcome: Hypothesis: anyone in Qatar can find and reserve a home in a separate Qatar build once Qatar's rules are researched (RN-05).
Includes: separate repository (CON-001, DEC-005); verification VER-032.
Dependencies: SLICE-008, RN-05
Not-applicable: NFR-011 - the Kenya availability target is unchanged, and Qatar's targets come with RN-05; CON-008 - Qatar's phone platforms are set with RN-05; RISK-001 - Qatar fee trust is researched under RN-05; RISK-015 - Qatar landlord supply is researched under RN-05; RISK-117 - Qatar running cost is set when that build is planned

## Slice risks
Residual risks SLICE-015 adds. komy accepted RISK-125 and RISK-126 (Q-199,
Q-203). RISK-127 follows komy's Q-206 answer and needs her acceptance as
risk-owner.

## RISK-125 - The building team's cloud key does not expire by itself, has no second factor, and its Editor role can act as the server
Owning-gate: 6
Links: SLICE-015, BR-014, NFR-003, RISK-121, ADR-005
Verification: VER-112
Statement: The key of `building-team@inspiring-lens-519517-r6.iam.gserviceaccount.com` does not expire by itself, because a personal account has no organisation and the setting that makes keys expire needs one; it has no second factor, so anyone who gets its text can act as the building team on project `inspiring-lens-519517-r6`, including starting paid services, until it is deleted; and its Editor role can run code as the server's own identity, so the vault deny rule does not separate the building team from the test copy's vault by that route. Delivery v006 says "time-limited", and the design's Cloud console row says "Google accounts with second factor".
Likelihood: low
Impact: medium
Treatment: accept, as komy chose in Q-199: the key is deleted when the slice ends or 30 days after the first key is made, whichever comes first (by 2027-01-31 at the latest), and a replacement key made under S7 keeps that date; the key's value never appears in the repository, evidence, logs, command output or chat (Build-test-constraints (2), S7); the project's admin activity log records every change the key makes; the test copy holds made-up data and the plain-wall videos Q-198 allows only; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-126 - A leaked key or a wrongly sized service could spend past USD 100 a month before anyone acts
Owning-gate: 6
Links: SLICE-015, BR-007, RISK-117, RISK-125
Verification: VER-111
Statement: komy's budget alert on project `inspiring-lens-519517-r6` warns at USD 100 but does not stop spending, so a leaked building-team key or a wrongly sized service could spend past the USD 100 a month building-phase limit (Q-121) before anyone acts; after the slice the test copy keeps running (Q-201) and only komy can act on it. RISK-117 covers an uncertain estimate, not spending started with a leaked credential.
Likelihood: low
Impact: medium
Treatment: accept, as komy chose in Q-203 as sponsor; limits in the packet: the key's latest date (Q-199, RISK-125), S7, the USD 80 forecast limit and scale-down in S8, the forecasts in TASK-014 AC6 and TASK-018 AC4, and komy's written steps for pausing the test copy herself; acceptance is the sponsor's decision
Acceptance-owner: sponsor
Residual: yes

## RISK-127 - The test copy has no deny rule, so anyone with Owner, or anyone able to grant use of the vault key, could read vault objects
Owning-gate: 6
Links: SLICE-015, BR-014, NFR-003, RISK-121, ADR-005
Verification: VER-112
Statement: A deny policy needs a Google organisation, and komy's project `inspiring-lens-519517-r6` has none, so the SLICE-015 test copy has no deny rule on the vault (Q-206). The vault is guarded only by server-side encryption with a key that only the server's dedicated identity is granted to use; the Editor and Owner basic roles do not include Cloud KMS encrypt or decrypt, so Editor holders (the building team, the default compute service account) can read encrypted bytes but not decrypt them. An Owner can change the key's permissions and so grant itself decrypt, and anyone able to grant key use could then read vault objects: made-up IDs and the real filming places of plain-wall videos (Q-198).
Likelihood: low
Impact: medium
Treatment: accept, following komy's Q-206 answer: made-up data and plain-wall filming only; the server runs as its own dedicated identity, never the default compute service account; only that identity is granted key use; data-access audit logs on Cloud Storage and the vault key, and the alert to komy on any other read or use and on any permission change to the key, so a self-grant is detected, not prevented; the real filming places are deleted when the slice ends (Q-198); the deny rule stays required before the live copy holds any data (VER-112, RQ-009); acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes
