# Initiative brief

> Author: business analyst. Gate 1 framing for I-003. Every statement traces
> to a source in `01-stakeholders.md` (SRC-), or to a proposed question
> (PQ-NN, listed below under "Proposed questions"; the lead assigns the Q- id
> when it records it). Nothing here is decided by the analyst. Open items stay
> `unknown`. No research has been done yet: every market or legal claim is
> marked "needs research" and listed under "Research needs".

## Requester and context
komy, the solo owner of this personal project, holds all six capacities
(sponsor, product-owner, architect, data-owner, risk-owner, delivery-rep),
confirmed after each was explained: "Yes. Both." (SRC-003). The data handling
policy is the project default (allowed provider anthropic; no secrets,
credentials, personal data, payment data or confidential-marked content in
any artifact; no compliance framework named), confirmed by komy (SRC-004).
komy is non-technical and works from a tablet (project guidance, CLAUDE.md).
komy chose Kenya first because they plan to move there eventually, and says
the project is theirs, not for someone else (SRC-001). There is no existing
system and no execution repository (greenfield, MANIFEST.md Repository).

What komy already knows, by their own account: their own house-hunting
experience (SRC-002), and names of some existing property sites and tour
tools that a voice assistant mentioned to them (SRC-006). None of these has
been checked.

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
thinks AI could help. Where and when that search happened is unknown (PQ-08).

Restated plainly: people looking for a home to rent spend a lot of time and
travel going to see places, and many of those trips are wasted because the
place is not what the online photos showed. komy wants renters to be able to
trust what they see online, through a tour of the inside of the home that is
recent and has been checked, so that they only travel to the few places worth
seeing, or none.

Solution ideas recorded as candidate options for Gate 3, not requirements:
"an app" (SRC-001), "video or 3D tour" (SRC-001), and "AI could help"
(SRC-002; which problem AI would solve is PQ-13).

Earlier wording, not the confirmed scope: komy first called the idea a "real
estate super app" covering search, buying, renting, managing and services
(SRC-005). The confirmed idea is renting with checked tours (SRC-001).
Whether buying or any other service is in scope is unconfirmed (PQ-01).

## Current state and evidence
- Renters in Kenya: how they find rental homes today, how many places they
  visit, how much time and travel it takes, and how often listings do not
  match reality are all unknown. The only account is komy's own experience
  (SRC-002, confidence low: one person, relayed as a summary, place and date
  unknown, PQ-08). Needs research (RN-01, RN-02).
- komy's view that housing search in Kenya is "really a disaster" (SRC-001,
  confidence low: opinion, not yet supported by evidence).
- Existing services: a voice assistant named Property Finder Qatar, Qatar VR
  Home, Matterport, Zillow, Bayut 3D tours, and WhatsApp live video viewing
  (SRC-006, confidence low: unverified, not checked by anyone). Whether these
  exist, operate in Kenya or Qatar, and already offer checked tours is
  unknown. Research leads only (RN-03).
- Rules that may apply to filming inside homes, listing rental property,
  acting as a property agent, and handling renters' and landlords' personal
  data in Kenya and in Qatar: unknown. Needs research (RN-04) and possibly a
  human legal specialist (PQ-15).
- Qatar: no current-state information at all (PQ-04, RN-05).

## Brownfield baseline
Not applicable: greenfield. MANIFEST.md records Execution-repository: none and
Base-sha: none; there is no existing system to inspect.

## Affected users and stakeholders
Summary only; the full map, decision rights, glossary and source register are
in `01-stakeholders.md`.

- People looking for a home to rent in Kenya: primary users. Which people
  (city, budget, kind of home, local or moving from abroad) is unknown
  (PQ-02). None has been consulted.
- People who list homes for rent (landlords, agents, property managers,
  caretakers): who they are and whether they will take part is unknown
  (PQ-06). None has been consulted.
- Whoever makes and checks the tours: unknown (PQ-03, PQ-06).
- People living in or near a home when it is filmed (current tenants,
  neighbours): data subjects of the videos. Unassigned (PQ-14).
- Renters and listers in Qatar: later users; timing and scope unknown (PQ-04).
- komy: sponsor and holder of every capacity (SRC-003); also, as far as is
  known, the operator, payer and support contact (PQ-12).
- Regulators and any legal or privacy specialist: not consulted; whether a
  human specialist is required is PQ-15.

Decision authority: all six capacities are held by komy (SRC-003). No
capacity is unassigned.

## Urgency
unknown (PQ-10). komy plans to move to Kenya eventually (SRC-001); whether
that sets a date for this project, and what waiting would cost, has not been
asked.

## Non-goals
Confirmed by komy: none yet. Proposed for komy's confirmation (PQ-01, PQ-04),
based on the gap between the earlier "super app" wording (SRC-005) and the
confirmed idea (SRC-001):

- buying or selling homes (proposed non-goal, PQ-01);
- managing rented property, collecting rent, or other property services
  (proposed non-goal, PQ-01);
- Qatar in this initiative; Qatar comes "later" (SRC-001) and may be a
  separate initiative (proposed non-goal, PQ-04).

Until komy answers, these stay proposed, not confirmed.

## Profile recommendation
Recommended to the sponsor: `sensitive`. The analyst does not record the
profile; the sponsor decides with `pex.sh profile`. Objective triggers present
or likely, each from the confirmed idea, with the open question that settles
it:

1. Customer data (present): a rental listing service handles information
   about renters and listers, at least contact details and home locations
   (SRC-001; exact data is PQ-07).
2. Material privacy risk (present): every listing has a video or 3D tour of
   the inside of a home (SRC-001), which can show the people who live there,
   their belongings, and the home's exact location (PQ-14).
3. Identity (likely): a "checked" tour suggests checking who is listing a
   home and whether they may rent it out (SRC-001; what "checked" means is
   PQ-03; accounts are PQ-07).
4. Contractual or compliance exposure (likely, needs research): rules on data
   protection, filming private homes, and property agents in Kenya and later
   Qatar (RN-04, PQ-15).
5. Payment (unknown): whether the service takes any money, such as deposits,
   rent, listing fees or subscriptions (PQ-05).

Narrowing scope to remove a trigger is the sponsor's decision, not the
analyst's. Note: `sensitive_workflows=enabled` in `.discovery/pex.config`, so
a sensitive profile does not block handoff in this project.

Conflict to keep visible: the product will handle personal data, while this
initiative's policy forbids personal data in model context and artifacts
(SRC-004). The two do not clash at discovery time (artifacts describe kinds of
data, never real values), but any real listing, video, or renter detail must
not be pasted into this discovery work.

## GOAL-001 - Renters choose a home without travelling to see many places
Owning-gate: 1
Statement: People looking for a home to rent, first in Kenya, can decide which home to take from a recent, checked video or 3D tour, without travelling to see lots of places.
Source: SRC-001

## OUTCOME-001 - Fewer wasted trips to see rental homes
Owning-gate: 1
Links: GOAL-001
Metric: Number of homes a renter physically travels to see before choosing one (analyst reading of SRC-001 "without travelling to see lots of places"; komy to confirm or replace, PQ-09)
Baseline: unknown (PQ-09; komy's own account of two or three trips a day over two weeks, SRC-002, is one person's experience, not a baseline; RN-01)
Target: unknown (PQ-09)
Guardrail: unknown (PQ-11; candidate from SRC-002 for komy to confirm or reject: homes seen on a tour match the home in reality)

## Proposed questions
Ranked by how much downstream work each answer unblocks. Answer owner is komy
for every question (holder of all six capacities, SRC-003); the capacity
named is the one komy answers in. Resolution owner: the lead.

### PQ-01 - What is in and out of scope
Class: blocking. Gate: 1. Answer owner: komy (product-owner). Due: before `pex.sh frame`.
Question: The confirmed idea is renting with checked tours. Earlier you called it a "real estate super app". Is anything besides finding a home to rent part of this project?
Why it matters: scope sets every requirement, the users, and the risk profile; buying, rent collection or property management each add new users, money handling and rules.
Example answers: "Renting only"; "Renting now, buying later as a separate project"; "Renting plus paying the deposit in the app".

### PQ-02 - Who exactly the first renters are
Class: blocking. Gate: 1. Answer owner: komy (product-owner). Due: before `pex.sh frame`.
Question: Who is the first renter you want to help, and where in Kenya?
Why it matters: the city, kind of home, price range and type of renter decide what a listing and a tour must show and how the outcome is measured.
Example answers: "Working people in Nairobi renting a 1 to 2 bedroom flat"; "People moving to Kenya from abroad"; "Anyone renting anywhere in Kenya".

### PQ-03 - What "checked" and "recent" mean
Class: blocking. Gate: 1. Answer owner: komy (product-owner). Due: before `pex.sh frame`.
Question: When you say every tour is "recent" and "checked", what must be true? Checked by whom, for what, and how old may a tour be?
Why it matters: this is the promise that makes the app different; it sets the business rules, the cost of running the service, and the identity trigger for the profile.
Example answers: "Filmed in the last 30 days by our own person who visited"; "Landlord films it, we confirm the address and that they own it"; "Checked that the home really matches the video".

### PQ-04 - Is Qatar part of this initiative
Class: blocking. Gate: 1. Answer owner: komy (sponsor). Due: before `pex.sh frame`.
Question: Should Qatar be planned now as part of this project, or handled later as a separate project once Kenya works?
Why it matters: a second country doubles the rules, languages, users and research, and changes what must be designed in from the start.
Example answers: "Kenya only for now, Qatar a separate project later"; "Plan for both now, build Kenya first".

### PQ-05 - Does the app handle money
Class: blocking. Gate: 1. Answer owner: komy (sponsor). Due: before `pex.sh profile`.
Question: Will money pass through the app at all, for example deposits, rent, viewing or listing fees, or subscriptions?
Why it matters: handling payments is an objective trigger for the sensitive profile and brings its own rules and risks, including scams.
Example answers: "No money in the app at all"; "Landlords pay to list"; "Renters pay the deposit through the app".

### PQ-06 - Who lists homes and who makes the tours
Class: blocking. Gate: 2. Answer owner: komy (product-owner). Due: before requirements freeze.
Question: Who puts a home on the app, and who films its tour?
Why it matters: decides the second group of users, how tours stay recent and checked, and who the service depends on.
Example answers: "Landlords and agents list and film, we check"; "We send our own person to film every home"; "Caretakers film with their phones".

### PQ-07 - What information about people the app keeps
Class: blocking. Gate: 1. Answer owner: komy (data-owner). Due: before `pex.sh profile`.
Question: Will renters and listers have accounts, and what information about them would the app keep (for example name, phone, ID document)?
Why it matters: identity and customer data are profile triggers, and the data owner decides what may be collected and for how long.
Example answers: "Renters browse without an account; landlords sign up with a phone number"; "Everyone has an account; landlords show an ID".

### PQ-08 - Where and when your own house hunt happened
Class: non-blocking. Gate: 1. Answer owner: komy (product-owner). Due: before requirements freeze.
Question: Your two-week house hunt with the 30-minute drives: was that in Kenya, and roughly when? Do you know others who had the same experience?
Why it matters: today it is the only evidence of the problem; it is not yet known whether it describes renting in Kenya.
Example answers: "Nairobi, last year; two colleagues had the same"; "Doha, two years ago".

### PQ-09 - How you will know it worked
Class: blocking. Gate: 1. Answer owner: komy (sponsor). Due: before `pex.sh frame`.
Question: What would be measurably different if this works, compared with today, and by when?
Why it matters: an outcome needs a number to compare against and a target, or nobody can tell whether the app helped.
Example answers: "Renters visit 2 homes or fewer before choosing, within 6 months of launch"; "100 checked listings in one area by a date"; "Something else". Today's number is unknown; research may help (RN-01).

### PQ-10 - Why now
Class: non-blocking. Gate: 1. Answer owner: komy (sponsor). Due: before `pex.sh frame`.
Question: Is there a date that matters, for example your move to Kenya, and what would waiting cost?
Why it matters: sets urgency and how small the first slice should be.
Example answers: "No deadline, personal project"; "I want something working before I move".

### PQ-11 - What must not get worse
Class: blocking. Gate: 1. Answer owner: komy (risk-owner). Due: before `pex.sh frame`.
Question: While making house-hunting easier, what must never get worse?
Why it matters: the guardrail stops the service from causing harm while chasing its target.
Example answers: "A home must never look better in the tour than in reality"; "No renter loses money to a fake listing"; "Nobody living in a home is filmed without agreeing".

### PQ-12 - Who runs it and what it may cost
Class: non-blocking. Gate: 2. Answer owner: komy (sponsor). Due: before requirements freeze.
Question: Will you run and support the service yourself, and is there a monthly budget for running it and for making tours?
Why it matters: checked tours cost time and money per home; the budget limits how many homes can be covered.
Example answers: "Just me, up to an amount per month"; "I will hire someone in Kenya to film".

### PQ-13 - What AI should help with
Class: non-blocking. Gate: 2. Answer owner: komy (product-owner). Due: before requirements freeze.
Question: You said AI could help. Which part of the problem should it help with?
Why it matters: AI is a possible solution, considered at Gate 3; it needs a problem it solves first.
Example answers: "Spot when a tour does not match the photos"; "Answer renters' questions about a home"; "Not sure yet".

### PQ-14 - People who live in homes being filmed
Class: blocking. Gate: 2. Answer owner: komy (data-owner). Due: before requirements freeze.
Question: When a home is filmed while someone still lives there, what should happen about their agreement and their belongings or faces in the video?
Why it matters: these people are affected but not in the room; filming inside homes is a material privacy risk.
Example answers: "Only film empty homes"; "Current tenant must agree in writing"; "Blur faces and personal items".

### PQ-15 - Human legal or privacy specialist
Class: non-blocking. Gate: 1. Answer owner: komy (risk-owner). Due: before `pex.sh frame`.
Question: Do you want a human legal or privacy specialist in Kenya to check the rules before launch, and if so, at which point?
Why it matters: rules on data protection, filming in homes and property agents may apply (needs research, RN-04); an agent's research informs but never replaces a human specialist.
Example answers: "Yes, a Kenyan lawyer before launch"; "Not now; decide after research".

## Research needs
For the lead to dispatch to the researcher if komy agrees. Untrusted until
cited as SRC- evidence.

- RN-01: how renters in Kenya search for homes today, and how many places and
  how much travel a typical search takes (baseline for OUTCOME-001).
- RN-02: how often rental listings in Kenya do not match the home, and how
  common rental scams are.
- RN-03: whether the services named in SRC-006 exist, where they operate, and
  whether they already offer recent, checked tours in Kenya or Qatar.
- RN-04: rules in Kenya on personal data, filming inside homes, and acting as
  a property agent or listing platform.
- RN-05: the same for Qatar, only if PQ-04 puts Qatar in scope.
