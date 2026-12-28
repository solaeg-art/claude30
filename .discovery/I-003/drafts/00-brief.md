# Initiative brief

> Author: business analyst. Gate 1 framing for I-003, updated at Gate 2 with
> komy's recorded answers (MANIFEST.md Questions register). Every statement
> traces to a source in `01-stakeholders.md` (SRC-), to a recorded question
> (Q-), or to a newly proposed question (PQ-NN, listed in `02-requirements.md`
> under "Proposed questions"; the lead assigns the Q- id when it records it).
> Nothing here is decided by the analyst. Open items stay `unknown`.

## Requester and context
komy, the solo owner of this personal project, holds all six capacities
(sponsor, product-owner, architect, data-owner, risk-owner, delivery-rep),
confirmed after each was explained: "Yes. Both." (SRC-003). The data handling
policy is the project default (allowed provider anthropic; no secrets,
credentials, personal data, payment data or confidential-marked content in
any artifact; no compliance framework named), confirmed by komy (SRC-004).
komy is non-technical and works from a tablet (project guidance, CLAUDE.md).
komy chose Kenya because they plan to move there eventually, and says the
project is theirs, not for someone else (SRC-001). There is no existing system
and no execution repository (greenfield, MANIFEST.md Repository).

The sponsor recorded the profile as `sensitive`, with triggers identity,
payment, customer data, security and privacy, regulated data and compliance,
and confirmed the framing (SRC-011).

Recorded answers that shape this initiative (SRC-009, SRC-010, SRC-012,
SRC-013, SRC-014, SRC-015, SRC-016, SRC-017, SRC-018, SRC-019, SRC-020,
SRC-021, SRC-022, SRC-023, SRC-024, SRC-032, SRC-034, SRC-035, SRC-036,
SRC-039, SRC-041):

Amendment (Q-099, SRC-034): komy approved requirements version 8, then
reopened them for "a small amendment adding the Q-092, Q-093 and Q-097
rows". This draft also takes in komy's design-stage answers Q-088, Q-089,
Q-090, Q-095, Q-096 and Q-098 (SRC-032, SRC-034), so it is wider than Q-099
named. It changes two outcomes komy approved in version 8: in the two cases
decided from check-in records (the renter did not come, or came and gave no
verdict) the landlord now gets the fee 24 hours after the case is recorded,
not at once (Q-090); and an unpaid listing's 6-month deletion clock now
starts when the 7-day grace ends (Q-098). Everything below already includes
the amendment.

Second amendment (Q-114, SRC-039): during the design komy answered Q-109 to
Q-113 and then reopened the requirements for "one more small amendment".
It adds three cases in which the home stays held longer (listed under
Money below) and applies the other answers only where they set an outcome
or a limit: a report made during the 24-hour no-show wait (Q-109), the
payment provider (Q-110), support time limits on weekends (Q-111), keeping
periods for data the rules did not name (Q-112), and a payout due while the
landlord's payout number is being changed (Q-113). No money or strike
outcome komy set before is changed.

Owner change (Q-146, SRC-041): komy dropped camera measuring as "a bit
complicated" and chose "Keep sizes by hand". Every room size is measured by
tape, typed in and labelled "measured by hand"; the Gate 3 measuring test is
no longer run. The tape photos at a mismatch and the in-app camera for
filming tours are unchanged. No money or strike outcome changes if komy
confirms reading R-34, that the 5% rule applies to the typed-in sizes
(PQ-147). Q-146 replaces the measuring-test answers Q-082 (pass line),
Q-083 (who runs the test) and Q-124 (how the pass line counts), which no
longer apply. Q-116 said hand measurement as the normal method would be
decided in a new decision record when SPIKE-001 reports; SPIKE-001 is no
longer run, so that trigger never comes, and whether komy still wants a
decision record is PQ-150.

- Scope: renting only, plus reserving a home with a fee, to finish the deal
  later after seeing the place (Q-001).
- Renters: anyone, anywhere in Kenya (Q-002), and anyone in Qatar (Q-022).
- Countries: plan both Kenya and Qatar, and build them as two different
  repositories (Q-004). Qatar gets the same features and fee rules (Q-022;
  16 features, 15 since Q-146).
  Languages: English and Swahili in Kenya, English and Arabic in Qatar (Q-028).
- Who lists: landlords, and agents and caretakers acting for the landlord
  (Q-006). Every lister signs up with phone and ID; a person in komy's team
  who approves new registrations reviews them within 2 working days and is
  the only one who may open IDs, with one named backup person when the
  approver is away (Q-007, Q-024, Q-045). Every lister must also show a licence or
  ownership proof to list at all, which gives the verified badge: an
  estate-agent licence (agents), proof of owning the building (private
  landlords), or a signed letter from the landlord plus the landlord's proof
  of owning the building (caretakers); no ID-only listings (Q-019, Q-031,
  Q-032). When an agent or caretaker lists, the landlord has their own
  account with phone and ID, which the approver also checks, and approves
  each listing in the app before it goes live; that approval counts as
  agreement to the ownership proof uploaded for them (Q-040, Q-049). A
  landlord gets a strike for a confirmed mismatch or for refusing to rent
  after a match, and the agent or caretaker who listed the home gets their
  own strike for a confirmed mismatch; strikes expire after 12 months; 3
  strikes and the person is removed; forged documents mean removal at once;
  a removed person cannot sign up again with the same ID (Q-039, Q-042,
  Q-052). When an agent or caretaker lists, they confirm viewing times,
  attend viewings, answer renters' questions and attach the contract; the
  landlord approves the listing, signs the contract and receives the fee; if
  the agent or caretaker fails, both they and the landlord get a strike
  (Q-059). A landlord who lists their own home gets a strike for the same
  failures, not confirming a viewing time or not attending, and it is one
  strike, not two (Q-064, Q-067). Renting the home to someone else during
  the signing days after a match counts as refusing to rent: the renter is
  refunded and the landlord gets a strike (Q-066). Before a match,
  when a report says the landlord rented the home to someone else: if the
  lister (landlord, agent or caretaker) does not answer the support team
  within 48 hours of being asked, the report counts as true and the
  landlord gets a strike, and so does the agent or caretaker who listed the
  home (Q-072, Q-074, Q-076, Q-079); if the lister disputes the report and
  it is proven true, the landlord gets a strike (Q-074); if the lister
  admits it, no one gets a strike (Q-076). A landlord who marks the home
  rented in the app before missing any viewing step gets no strike, while
  one who had already missed a step gets a strike, and so does the agent or
  caretaker who listed (Q-074). In all these cases the renter is refunded. A
  renter who repeatedly makes false reports of renting elsewhere can be
  removed (Q-074). Every strike is set
  out row by row in the "Hold end states" table in `02-requirements.md`.
- Tours: filmed in the app by the landlord or their agent while registering
  the home, 3 to 8 minutes long, or up to 12 minutes for a home with more
  than 4 bedrooms (Q-003, Q-023, Q-050). A tour stays valid until the home is
  rented; relisting needs a new tour (Q-016, Q-020). A home where a tenant
  lives is filmed only when the tenant is not there and after the tenant
  confirmed permission in the app with a code sent to their phone; if the
  tenant withdraws it, the tour is removed within 24 hours and the home is
  filmed again when empty (Q-014, Q-049).
- Checking: this refines Q-003's "we check". Renters do the match check at
  the in-person viewing and earn game-like rewards for it; there is no team
  check before the first renter, relying on the refund if the home does not
  match; a renter may ask for a live video viewing before paying (Q-019).
  So "checked" means checked by renters at their viewings (Q-046, Q-051). A
  listing shows "Not yet checked by a renter" until the first check, then
  the last check date and how many renters confirmed a match, and after a
  confirmed mismatch "Re-filmed after a mismatch" with the date until the
  next renter match (Q-046). A mismatch alert does not hide the listing at
  once: it shows "under review" and new reservations pause while the support
  team checks it within 24 hours (Q-042); other disagreements are decided
  within 48 hours, and one not decided in time refunds the renter (Q-045).
  These support time limits count every day, weekends and nights included
  (Q-111).
- Measurements: the floor area of every room, the bathrooms and the
  balcony, in square metres, is measured by tape and typed in while the home
  is registered, and labelled "measured by hand"; komy dropped camera
  measuring as too complicated, so the earlier fallback is now the normal
  method (Q-050, Q-146). Each shown floor area must be within 5% of the real
  one, the 5% taken of the size measured by tape (Q-018, Q-023, Q-048,
  Q-060). Areas the home does not have are not listed; odd-shaped rooms are
  measured on their main rectangle, with a note; a breach is shown by photos
  of a tape measure along the length and width (Q-048). That the 5% rule
  still applies to typed-in sizes is reading R-34, for komy to confirm
  (PQ-147). A typed-in size can be wrong or inflated, and is found only when
  a renter measures with a tape or in an after-launch sample whose size is
  open (PQ-148); this stays an open risk for komy as risk-owner (RISK-017).
- Money: each lister account pays one monthly subscription to list, also an
  agent with many homes (Q-005, Q-021, Q-034). Renters pay a reservation fee,
  a share of the monthly rent, that holds the home for 3 days; the money is
  held by a licensed payment provider, not the app, until the outcome is
  clear (Q-039, lawyer to confirm); only a provider that extends its
  holding time when the app asks may be chosen (Q-110). It goes only to the
  landlord, never to an agent or caretaker (Q-040), and counts toward the
  first rent. If the landlord's payout number is being changed when a
  payout falls due, the payout goes on time to the old verified number, and
  to the new one only if that payment fails (Q-113). After a
  match the landlord gets it when both landlord and renter have signed the
  contract in the app, or when the 5 signing days end with the landlord
  signed and the renter not, or when a report the renter made is found
  false; otherwise the renter is refunded (Q-044, Q-051, Q-054, Q-076,
  Q-079). The hold starts only when the payment provider confirms the
  payment within 10 minutes; a payment not confirmed in that time is shown
  as failed, no hold starts, and a confirmation that arrives later is
  refunded automatically (Q-093). Every way a hold can end
  is one row of a single table ("Hold end states" in
  `02-requirements.md`): each row says who gets the fee, whether the renter
  is refunded and who gets a strike, with komy's time limits (Q-075,
  Q-078). The detailed step-by-step timing (which timer decides when two
  overlap, what happens near the end of the hold) is worked out at the
  design stage as a flow with an automatic test for every path, and may not
  change any of these money and strike decisions (Q-078); komy has accepted
  the design's answers to those timing points (Q-088, Q-089, Q-091). In
  short: the
  landlord gets the fee at once if, before a match, the renter changes
  their mind or refuses the contract terms shown before paying (Q-079;
  after a match these count as not signing, see the signing days below),
  does not ask for a viewing at least 24 hours before the
  hold ends (a later request counts as change of mind, and no time after
  the hold can be asked for), turns down both viewing times the lister offers
  inside the hold (Q-065, Q-069; in these two cases the hold ends at once,
  so others can reserve sooner, Q-070), neither accepts nor turns down an
  offered time before the hold ends (Q-071), asks again for a viewing after
  that 24-hour deadline (Q-074). The landlord also gets the fee, but only
  24 hours after the case is recorded so that a disagreement can still
  change it (Q-090), if the renter views but gives no verdict by the end of
  the hold, or does not come to a viewing the landlord confirmed in the app.
  The renter is
  refunded within 3 days if the landlord does not confirm a viewing time
  (or offer a different time inside the hold) within 12 hours and the
  renter cancels, does not offer a second time within 12 hours after the
  renter turned down the first (Q-069), never confirms one, is absent when
  the renter checks in, rents elsewhere before a match, refuses to rent after
  a match (including renting elsewhere during the signing days, Q-066),
  changes the contract after payment, or is removed during the hold, which
  also applies when the agent or caretaker who listed the home is removed
  (Q-092); if a mismatch is confirmed; if the only viewing time offered is
  after the hold and the renter cancels; if the support team does not
  decide a disagreement in time, including a mismatch alert not decided
  within 24 hours (Q-092); or if the home's tour is removed during the
  hold, for example because the tenant withdrew filming permission (no one
  gets a strike for that, unless fraud is found behind the removal: then
  whoever listed the home gets one strike, and the approver may still
  remove them at once, Q-092, Q-097) (Q-005, Q-017, Q-020, Q-033, Q-039,
  Q-041, Q-042, Q-044, Q-045). If the renter's payment is reversed during
  the hold, the reversal itself gives the renter the money back, the
  landlord gets nothing, no one gets a strike, and the support team checks
  every reversal (Q-093, Q-098). The hold is longer in these cases only: a rejected
  mismatch alert, or an accepted viewing time after the hold (Q-044); once
  by 24 hours when the renter turns down the first offered time, so the
  second offer and the viewing fit (Q-071); while a report of renting
  elsewhere is being checked (Q-072); and after a match, until both sign
  or 5 days pass (Q-056); during the 24-hour wait before a missed viewing
  is final, when the home stays held for the renter even past the 3 days
  (Q-101, Q-103); while the support team decides a disagreement about a
  missed viewing raised during that wait, within 48 hours or the renter is
  refunded (Q-114); for a hold still running, the hold ends 3 hours after
  support finds both were present, so the renter can still give a verdict,
  and a hold that has already ended is never restarted (Q-113); a dispute
  about any other record does not hold the home; while the support team decides the
  case the app opens itself for a hold whose records were lost when the
  service's data was restored from a backup, within 48 hours or the renter
  is refunded with no strike (Q-113); and any hold deadline that falls while the app or
  the payment service is down moves later by the length of the outage
  (Q-093). Reports of renting elsewhere: a report names the
  reservation and says what happened (Q-070); it stops new reservations of
  the home at once, while the renter's hold stays (Q-072); whoever listed
  the home, landlord, agent or caretaker, must answer the support team
  within 48 hours of being asked (the app asks them automatically the
  moment the report is made, Q-088), and no answer means the report counts as
  true: renter refunded, landlord strike, and a strike for the agent or
  caretaker who listed (Q-074, Q-076, Q-079); the support team decides
  within 3 days of the report (Q-074). A report the renter made that is
  proven false ends the hold with the fee to the landlord, as a change of
  mind, and no refund for the renter (Q-074, Q-076); a mistaken report made
  by the support team costs the renter nothing, and the hold carries on
  (Q-079); a report made during the 24-hour wait before a missed viewing is
  final is checked only after that is settled: "renter did not come" still
  gives the landlord the fee, and "lister absent" still refunds the renter
  with the lister's strikes, whatever the report says (Q-109); a report proven true after a dispute means a landlord strike
  (Q-074). When
  a landlord rents elsewhere before a match and also missed a viewing step,
  whichever happened first decides: marked rented first, no strike; missed
  step first, a strike; the renter is refunded either way (Q-074). At the viewing the renter checks
  in and the landlord or their agent taps "I'm here", both with the phone's
  location; only the renter checked in within 30 minutes of the viewing time
  means the landlord was absent and the renter is refunded; both checked in
  and no verdict by the renter means change of mind (Q-057). The app support team settles
  disagreements (Q-020, Q-045). After a match both sides have 5 days to
  sign: a landlord who does not sign refunds the renter in full and gets a
  strike, a renter who does not sign counts as change of mind, and if
  neither signs the renter is refunded with no strike (Q-054). The home
  stays held for that renter until the signing deadline, and nobody else can
  reserve it meanwhile (Q-056). If the lister's subscription lapses, a hold
  and signing days already running carry on to their end and the home takes
  no new reservations (Q-066). A lister whose subscription is unpaid has 7
  days' grace; when it ends unpaid, the listings stop being shown (Q-093).
  A check-in or "I'm here" made without signal counts if it is sent later
  with the in-person code and arrives within 24 hours (Q-095, Q-097),
  counted from the end of the 30-minute check-in window (reading R-32,
  confirmed by komy in Q-100, SRC-035). komy decided (Q-101, option A,
  SRC-035): the cases "renter did not come" (E5) and "lister absent" (E7)
  are not final, and no money or strike moves, until those 24 hours have
  passed, so a late check-in can still change who gets the fee. During
  that wait the home stays held for the renter and nobody else can reserve
  it; a late check-in that shows both people were there makes the viewing
  count as done, so the hold carries on as a normal viewed hold (Q-103,
  SRC-036). Fraud behind a removed tour gives the strike only to whoever
  listed the home, so the landlord gets none when an agent or caretaker
  listed (reading R-33, confirmed by komy in Q-100, SRC-035). Failed and
  reversed payments, outages and the
  grace period are no longer open; from Q-043 only the available-again
  feature is (Q-093). Amounts are open (Q-030, non-blocking, Gate 3).
- Accounts and data: renters browse without an account and need one, with
  name and phone and no ID, to reserve; they see the exact address only after
  paying (Q-007, Q-024). Nothing is deleted while a listing is live; unrented
  listings are deleted 6 months after they are removed, or, when the
  lister's subscription is unpaid, 6 months after the 7-day grace ends
  (Q-098); lister IDs and proofs are kept while the lister has live listings and
  deleted one year after the last one ends; for a removed person the app keeps,
  instead of the ID copy, only a scrambled marker of their ID number, enough
  to block a new sign-up, for 5 years, lawyer to confirm (Q-058); a rented
  home's tour and listing are kept one year (Q-063); move-in photos until the tenancy ends plus one year;
  renter accounts are deleted one year after last use; strike and mismatch
  records are kept 2 years; payment, dispute and deletion records are kept as
  long as the law requires, lawyer to confirm (Q-024, Q-038, Q-051, Q-053, Q-058).
  Lister and landlord accounts are deleted one year after their last listing
  ends, like their IDs, and the other kinds of data the rules did not name
  are kept as proposed in the design's data plan (`05-data-and-risk.md`,
  PQ-112); for a lister who withdraws consent to hosting, the lawyer
  confirms before any real data is collected whether the one year may stand
  (Q-112, FR-025).
  The support team answers requests to see, correct or delete data within 14
  days, lawyer to confirm the legal limit (Q-049).
- Contract: the landlord uploads their own contract or uses the app's generic
  contract, which the landlord may amend; Claude drafts the generic contract,
  which is not legal advice (RISK-016; lawyer review is Q-015); the renter
  sees the full contract (rent, deposit, notice, house rules) before paying
  (Q-041); both sides sign it in the app (Q-051); renters take move-in photos
  and keep them in the app (Q-025).
- Guardrail: fewer than 1 confirmed mismatch per 20 in-person viewings each
  month in each country; above that, new listings in that country pause
  while komy reviews, but only once the country has had at least 20
  viewings that month; below 20, each mismatch is reviewed one by one
  (Q-047, Q-060). In-person viewings per rental are also tracked, aim
  under 2, blocking nothing (Q-047).
- Features: all 16 candidate features were kept, plus measurements for each
  area (Q-018); komy then dropped camera measuring, item 11 "room sizes from
  video", and kept the other 15, with every size measured by hand (Q-146).
- Service targets and phones (Q-095, Q-096): the app is up at least 99.5%
  of each month, at most about 3 and a half hours down in a 30-day month
  (NFR-011); 9 of 10 tour plays start within 5 seconds on a mid-range
  Android phone with a 4G connection of about 5 megabits per second
  (NFR-012, Q-102, SRC-035); a tour or clip upload cut by a lost signal carries
  on when the signal returns (NFR-013). At launch the app is for Android
  phones; iPhone comes later (CON-008).

## Problem
In the requester's confirmed words, restated by the lead and confirmed by komy
(SRC-001): "An app for people looking for a home to rent, first in Kenya and
later in Qatar, where every listing has a recent, checked video or 3D tour, so
they can decide without travelling to see lots of places." komy described
housing search in Kenya as "really a disaster" (SRC-001).

komy's own account of the pain, from a voice conversation as summarized by
the lead (SRC-002; the requester's account, not verified fact): komy spent two
weeks house-hunting while working 9 to 6; drove about 30 minutes, two or three
times a day, to see places; the places did not match their online photos; komy
wants a real tour inside the home to decide without visiting many places, and
thinks AI could help. Where and when that search happened is unknown (Q-008).

Restated plainly: people looking for a home to rent spend a lot of time and
travel going to see places, and many of those trips are wasted because the
place is not what the online photos showed. Renters in Kenya and Qatar also
face fake and copied listings and pressure to pay before seeing a home
(SRC-007). komy wants renters to be able to trust what they see online,
through a landlord-filmed tour that has been checked against the real home,
and to hold a home with a small fee while they go to see it.

Solution ideas recorded as candidate options for Gate 3, not requirements:
"an app" (SRC-001), "video or 3D tour" (SRC-001), and "AI could help"
(SRC-002; which problem AI would solve is Q-013, still open).

## Current state and evidence
- Kenya, how renters search today (SRC-007, confidence low to medium): rental
  portals (BuyRentKenya, Property24 Kenya, Jiji, Reemio) and, heavily, social
  media and WhatsApp groups. Some portals show pre-recorded virtual tours.
  Checks found are about the agent or seller, not about whether the home
  matches the video. No Kenyan platform was found offering a paid online
  reservation, live video viewing, renter reviews or AI search.
- Kenya, viewing fees: agents reportedly charge about KSh 1,500 to 3,000 to
  view (SRC-007, low to medium).
- Kenya, scams: copied listings, phantom homes and "pay a deposit to secure
  the house" pressure are well reported (SRC-007, medium to high that fraud is
  common; no numbers on scale). Consumer advice says never pay a booking or
  viewing fee before seeing the home (SRC-007). This conflicts with the
  reservation fee (RISK-001 in `02-requirements.md`).
- Kenya, rules that may apply (SRC-008, confidence low, not legal advice): the
  Data Protection Act 2019, which may treat property details as sensitive
  personal data; possible registration with the data protection office; the
  Estate Agents Act and 2025 anti-money-laundering duties; payment-provider
  authorisation by the Central Bank of Kenya; the Consumer Protection Act on
  misleading claims. None of this is settled; each point is a constraint or
  risk for a Kenyan specialist to confirm (Q-015).
- Qatar, how renters search today (SRC-007, medium for Property Finder, low
  otherwise): Property Finder with a "Verified" badge and government-linked
  verified companies; Qatar Living; government platforms; live viewing done
  informally over WhatsApp; a Ministry of Interior alert on rental scams.
- Qatar, rules on personal data, filming in homes, property brokerage,
  payments and consumer protection: not yet researched (RN-05).
- How many places a renter visits today, and how often listings do not match
  the home: unknown; the only account is komy's own (SRC-002, low; Q-008,
  RN-01).

## Brownfield baseline
Not applicable: greenfield. MANIFEST.md records Execution-repository: none and
Base-sha: none; there is no existing system to inspect. komy wants Kenya and
Qatar built as two different repositories (Q-004).

## Affected users and stakeholders
Summary only; the full map, decision rights, glossary and source register are
in `01-stakeholders.md`.

- Renters in Kenya: anyone, anywhere in Kenya (Q-002). None consulted. They
  also do the match check at viewings (Q-019).
- Renters in Qatar: anyone in Qatar (Q-022). None consulted.
- Landlords: sign up with phone and ID, pay a monthly subscription, film the
  home in the app and measure it by tape (Q-005, Q-007, Q-021, Q-023,
  Q-146). None consulted.
- Agents and caretakers acting for landlords: may list (Q-006). None
  consulted.
- komy's team: the registration approver (approves new listers within 2
  working days, only one who opens IDs, Q-024, Q-045), one named backup for
  when the approver is away (Q-045), and the app support team (settles fee
  disputes and answers data requests, Q-020, Q-045, Q-049). Who they are and
  the budget for them is open (Q-012).
- Tenants living in a home when it is filmed: data subjects; filmed only when
  absent and after they confirm permission in the app with a code sent to
  their phone (Q-014, Q-049). Neighbours who may appear in the street clip:
  data subjects; open (Q-036).
- Past tenants who write reviews: data subjects and contributors (Q-018 item
  9); rules unknown (Q-026).
- Payment providers: affected, because money passes through the app (Q-005).
- Regulators in Kenya (data protection office, estate agents board, central
  bank, consumer protection) and in Qatar (not researched): not consulted
  (SRC-008, RN-05).
- komy: sponsor and holder of every capacity (SRC-003); also the operator
  and payer, with a team as above (Q-012).

Decision authority: all six capacities are held by komy (SRC-003). No
capacity is unassigned.

## Urgency
unknown (Q-010). The outcome target is dated end of 2027 (Q-009), and komy
plans to move to Kenya eventually (SRC-001); whether a date beyond that matters,
and what waiting would cost, is still open.

## Non-goals
From komy's answer "renting only and reserve the place" (Q-001):

- buying or selling homes;
- managing rented property, collecting rent, or other property services. The
  reservation fee counts toward the first rent (Q-017), but the app does not
  collect rent.

No longer a non-goal: Qatar is planned in this initiative and built as a
separate repository (Q-004). Feature 16 (digital contract and move-in photos)
is kept (Q-018), so finishing the rental agreement is in scope as far as that
feature goes: an uploaded or generic contract and the renter's move-in photos
(Q-025).

## Profile recommendation
Recorded by the sponsor: `sensitive`, triggers identity, payment,
customer-data, security-privacy, regulated-data, compliance (SRC-011).
Grounds: lister ID, licence and ownership-proof checks and accounts (Q-007,
Q-031), reservation fees and subscriptions paid in the app (Q-005, Q-021), videos filmed inside homes (Q-003), and Kenyan rules
that may treat property details as sensitive personal data (SRC-008). Note:
`sensitive_workflows=enabled` in `.discovery/pex.config`.

Conflict to keep visible: the product will handle personal data, while this
initiative's policy forbids personal data in model context and artifacts
(SRC-004). Artifacts describe kinds of data, never real values; no real
listing, video, ID or renter detail may be pasted into this discovery work.

## GOAL-001 - Renters choose a home without travelling to see many places
Owning-gate: 1
Statement: People looking for a home to rent, first in Kenya and also in Qatar, can decide which home to take from a recent tour filmed in the app, checked by renters at their viewings, and hold it with a small fee while they go to see it, without travelling to see lots of places.
Source: SRC-001, SRC-009 (Q-001, Q-004), SRC-012 (Q-019 sets who checks), SRC-014 (Q-046 and Q-051 confirm this wording), SRC-016 (Q-051 quoted)

## OUTCOME-001 - Homes reserved through the app each month
Owning-gate: 1
Links: GOAL-001
Metric: Number of reservations made through the app per month, Kenya and Qatar counted together (Q-009, Q-022).
Baseline: 0 reservations a month: no service exists yet (greenfield, MANIFEST.md Repository). How many places renters travel to today is still unknown (Q-008, RN-01).
Target: 50 reservations a month by end of 2027 (Q-009, SRC-010)
Guardrail: A home never looks better in the tour than in reality (Q-011, SRC-010), counted through confirmed mismatch reports (BR-002, FR-022): fewer than 1 confirmed mismatch per 20 in-person viewings each month in each country; if a country with at least 20 in-person viewings that month reaches 1 or more per 20, new listings in that country pause while komy reviews, and landlord strikes still apply; with fewer than 20 viewings no pause applies and each mismatch is reviewed one by one (Q-047, Q-060, FR-034). Tracked alongside, blocking nothing: in-person viewings per rental, aim under 2 (Q-047), baseline unknown (Q-008, RN-01). Mismatches seen in live video viewings or by people who never reserve are not counted. Reading R-17: in-person viewings are counted by renter check-in (Q-055).

## Question status
Recorded questions (MANIFEST.md Questions register). Answer owner for each is
komy; resolution owner is the lead.

| Id | State | Bears on |
| --- | --- | --- |
| Q-001 to Q-007, Q-009, Q-011, Q-014, Q-016 to Q-025, Q-028, Q-031 to Q-034, Q-038 to Q-042, Q-044 to Q-054, Q-056 to Q-079 | answered | scope, users, tours, countries, money, accounts, who lists, occupied homes, checking, refunds, fees, Qatar, measurements, data, contract, languages, badge, caretaker proof, change of mind, subscription per lister, keeping data, hold end states, payee and landlord approval, contract before paying, mismatch alerts, time limits and backup approver, check display, guardrail, 5% rule, privacy and consent, fallbacks, readings R-01 to R-14, strikes, keeping periods, hold during the signing days, viewing check-in, re-registration marker, go-between duties, the 5% reference point and the guardrail minimum, third review, readings R-21 to R-24, strike for a landlord listing their own home and its count, viewing timing in the hold, renting elsewhere during the signing days, lapsed subscription during a hold, fourth review, a different viewing time offered, when a change-of-mind hold ends, report of renting elsewhere, an offered time left unanswered, one 24-hour hold extension, checking a report of renting elsewhere, outcomes of a report of renting elsewhere, which rule wins when two apply, the hold and fee rules as one ordered table, the last outcomes of reports of renting elsewhere, readings R-25 to R-29, hold timing moved to the design stage, renter cancel and refuse-contract before a match only, false-report cost only for the renter's own reports, caretaker report duty |
| Q-081 to Q-085, Q-087 to Q-093, Q-095 to Q-099 | answered | approval of version 8 with readings R-30 and R-31, phone-measuring test pass line and who runs it (replaced by Q-146, no longer apply), legal risk kept open, Android first (Q-085 and Q-096), where personal data is hosted, the lister asked at once on a report, signing during a report, the 24-hour wait for landlord money, the design's timing answers and the 3-hour viewing buffer, undecided mismatch alert, tour removed and removal of an agent or caretaker, failed and reversed payments, outages and the 7-day grace, service targets and check-in without signal, fraud strike behind a removed tour and the 24-hour limit for a late check-in, deletion clock after the grace and the support check of reversals, reopening requirements for this amendment |
| Q-100 to Q-103 | answered (SRC-035, SRC-036) | readings R-32 (when the 24 hours for a late check-in start) and R-33 (who gets the strike for fraud behind a removed tour), both confirmed; option A for a late check-in after E5 or E7 (no money or strike moves until the 24 hours pass); the tour play speed target (9 of 10 plays within 5 seconds, about 5 megabits per second 4G); the home stays held during the 24-hour wait, and a late check-in showing both were there counts as a done viewing |
| Q-104 to Q-108 | answered (design stage) | the design's timing answers for a late check-in and a fraud strike, the cap on viewings offered after the hold, the block on reserving again after a reversed payment (parked for a later release, Q-106, SRC-038, so not in these requirements), the evidence record for Q-106 (Q-107), and conditional design approval (Q-108); handled in the design |
| Q-109 to Q-114 | answered (SRC-039) | a report during the 24-hour no-show wait checked after the no-show facts, only a provider that extends its holding time, support limits every day including weekends, keeping periods for unnamed data (lawyer to confirm (h) before real data), corners C24 to C26, and this second small amendment adding the support-decision holds |
| Q-146 | answered (SRC-041) | camera measuring dropped; every size measured by tape, typed in and labelled "measured by hand"; replaces Q-082, Q-083 and Q-124 (the measuring-test pass line, who runs the test, how the pass line counts), which no longer apply; Q-116's trigger never comes (PQ-150); follow-ups PQ-147 to PQ-150 |
| Q-008, Q-010, Q-012, Q-013, Q-015, Q-026, Q-027 | open, non-blocking (Gate 2) | own house hunt, urgency, team and budget, AI role, specialist (also the "lawyer to confirm" points in Q-038, Q-039, Q-049, Q-053), reviews, feature details |
| Q-030, Q-035, Q-036, Q-037 | open, non-blocking (Gate 3) | fee amounts, whether the landlord sees move-in photos, live viewings of occupied homes and neighbours, rewards |
| Q-086, Q-094 | open, non-blocking (Gate 5) | app store account, team, night outages and cost ceiling; the weekend part of Q-094 is answered by Q-111 (every day, weekends included), for the lead to narrow |
| Q-029, Q-043, Q-055, Q-080 | open in the register, settled in part or in full by later answers (for the lead to close or narrow) | weak signal (settled by Q-095); failed payments, outages and grace (settled by Q-093), the available-again feature still open; R-20 and a hold on a home whose tour is removed (settled by Q-092), readings R-15 to R-19, the tenancy end date and how a tenant withdraws permission still open; the design's timing corners (settled by Q-088, Q-089, Q-091) |

PQ-62 and PQ-63 were recorded as Q-062 and Q-063 and answered by komy
(SRC-017); Q-064 to Q-068 are answered by komy (SRC-018, SRC-019); Q-069
and Q-070 are answered by komy (SRC-020); PQ-71 and PQ-72 were recorded as
Q-071 and Q-072 and answered by komy (SRC-021); PQ-73 was recorded as Q-073
and answered with Q-074 and Q-075 (SRC-022). PQ-76 and PQ-77 were
recorded as Q-076 and Q-077 and answered by komy (SRC-023): the last
outcomes of reports of renting elsewhere are set, and readings R-25 to
R-29 are confirmed. Q-078 and Q-079 are answered by komy (SRC-024): the
detailed hold timing moves to the design stage, and the last money and
strike points from review requirements-005 are set. PQ-80, PQ-81 and
PQ-100 were recorded as Q-080, Q-081 and Q-100; Q-081 is answered. Q-100,
Q-101 and Q-102 (PQ-102 recorded as Q-102) are answered by komy (SRC-035),
and Q-103, raised by review finding F-049, is answered by komy (SRC-036).
Q-109 to Q-114 are answered by komy (SRC-039) and applied in the second
amendment. Q-146 is answered by komy (SRC-041); four non-blocking
follow-up questions, PQ-147 to PQ-150, are proposed in `02-requirements.md`.

## Research needs
For the lead to dispatch to the researcher if komy agrees. Untrusted until
cited as SRC- evidence.

- RN-01: how many places and how much travel a typical rental search in Kenya
  takes (still open; SRC-007 has no numbers).
- RN-02: done in part by SRC-007 (scams common; no scale numbers).
- RN-03: done by SRC-007.
- RN-04: done at low confidence by SRC-008; primary legal texts could not be
  opened; a Kenyan specialist should confirm (Q-015).
- RN-05: now needed, because Qatar is in this initiative (Q-004): Qatar rules
  on personal data, filming inside homes, property brokerage and listing
  platforms, holding and passing on renters' money, and consumer protection.
- RN-06: Kenyan tax treatment of listing fees and of reservation fees passed
  to landlords (SRC-008 point f, not researched); same for Qatar.
