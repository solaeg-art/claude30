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

Recorded answers that shape this initiative (SRC-009, SRC-010):

- Scope: renting only, plus reserving a home with a small amount, to finish
  the deal later after seeing the place (Q-001).
- Renters: anyone, anywhere in Kenya (Q-002). Who the renters in Qatar are is
  not yet asked (PQ-22).
- Countries: plan both Kenya and Qatar, and build them as two different
  repositories (Q-004).
- Tours: the landlord films the tour; "we" check that the home really matches
  the video (Q-003). A tour is about 5 minutes long (Q-003). A tour stays
  valid until the home is rented (Q-016). Who "we" is and how the check works
  is unknown (PQ-19).
- Money: landlords pay to list. Renters pay a reservation fee that holds the
  home for 3 days; it counts toward the first rent and is paid to the landlord;
  it is refunded, except when the renter changes their mind (Q-005, Q-017).
  Amounts are unknown (PQ-21); exact refund cases are unknown (PQ-20).
- Accounts: renters browse without an account but need one to reserve;
  landlords sign up with phone and ID (Q-007). Whether agents or caretakers
  may also list is open (Q-006).
- Features: all 16 candidate features are kept, plus measurements for each
  area of the home (each room, hall, kitchen, living room and so on) (Q-018).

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

- Renters in Kenya: anyone, anywhere in Kenya (Q-002). None consulted.
- Renters in Qatar: who they are is unknown (PQ-22). None consulted.
- Landlords: sign up with phone and ID, pay to list, film the tour (Q-003,
  Q-005, Q-007). Whether agents, property managers or caretakers may also list
  is open (Q-006). None consulted.
- Whoever does the "we check" match check: unknown (PQ-19).
- People living in a home when it is filmed, and neighbours who may appear in
  the street and neighbourhood clip: data subjects; what happens for occupied
  homes is open (Q-014).
- Past tenants who write reviews: data subjects and contributors (Q-018 item
  9); rules unknown (PQ-26).
- Payment providers: now affected, because money passes through the app
  (Q-005).
- Regulators in Kenya (data protection office, estate agents board, central
  bank, consumer protection) and in Qatar (not researched): not consulted
  (SRC-008, RN-05).
- komy: sponsor and holder of every capacity (SRC-003); also, as far as is
  known, the operator, payer and support contact (Q-012).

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
feature goes (PQ-25).

## Profile recommendation
Recorded by the sponsor: `sensitive`, triggers identity, payment,
customer-data, security-privacy, regulated-data, compliance (SRC-011).
Grounds: landlord ID checks and accounts (Q-007), reservation and listing fees
paid in the app (Q-005), videos filmed inside homes (Q-003), and Kenyan rules
that may treat property details as sensitive personal data (SRC-008). Note:
`sensitive_workflows=enabled` in `.discovery/pex.config`.

Conflict to keep visible: the product will handle personal data, while this
initiative's policy forbids personal data in model context and artifacts
(SRC-004). Artifacts describe kinds of data, never real values; no real
listing, video, ID or renter detail may be pasted into this discovery work.

## GOAL-001 - Renters choose a home without travelling to see many places
Owning-gate: 1
Statement: People looking for a home to rent, first in Kenya and also in Qatar, can decide which home to take from a recent, checked tour, and hold it with a small fee while they go to see it, without travelling to see lots of places.
Source: SRC-001, SRC-009 (Q-001, Q-004)

## OUTCOME-001 - Homes reserved through the app each month
Owning-gate: 1
Links: GOAL-001
Metric: Number of reservations made through the app per month (Q-009). Whether this counts Kenya only or Kenya and Qatar together is unknown (PQ-22).
Baseline: 0 reservations a month: no service exists yet (greenfield, MANIFEST.md Repository). How many places renters travel to today is still unknown (Q-008, RN-01).
Target: 50 reservations a month by end of 2027 (Q-009, SRC-010)
Guardrail: A home never looks better in the tour than in reality (Q-011, SRC-010), checked through confirmed mismatch reports (BR-002, FR-022)

## Question status
Recorded questions (MANIFEST.md Questions register). Answer owner for each is
komy; resolution owner is the lead.

| Id | State | Bears on |
| --- | --- | --- |
| Q-001, Q-002, Q-003, Q-004, Q-005, Q-007, Q-009, Q-011, Q-016, Q-017, Q-018 | answered | scope, users, tours, countries, money, accounts, outcome, guardrail, features |
| Q-006 | open, blocking at Gate 2 | who may list (agents, caretakers) |
| Q-014 | open, blocking at Gate 2 | homes filmed while occupied |
| Q-008, Q-010, Q-012, Q-013, Q-015 | open, non-blocking | own house hunt, urgency, running budget, AI role, specialist |

New questions proposed at Gate 2 (PQ-19 to PQ-29) are in
`02-requirements.md` under "Proposed questions".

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
