# Initiative brief

> Author: business analyst. Gate 1 framing for I-002, the farm planner split
> from I-001. Every statement traces to a source in `01-stakeholders.md`
> (SRC-), a recorded question (Q-) or a proposed question (PQ-NN; the lead
> assigns the Q- id when it records it). Nothing here is decided by the
> analyst. Open items stay `unknown`.

## Requester and context
komy, the solo owner of the existing Kenya poultry group-buying platform,
holds all six capacities for I-002 (sponsor, product-owner, architect,
data-owner, risk-owner, delivery-rep), confirmed "for this I-002 too, as for
I-001 confirmed" (SRC-003). komy is non-technical and works from a tablet
(SRC-008). The data handling policy is the project default (SRC-004). The
idea was first raised inside I-001 and moved here by the sponsor's split
(SRC-005). I-001 (public blog and web academy) is a separate initiative and
is not changed by this one (SRC-001, SRC-005).

## Problem
In the owner's words (SRC-001): "what i need to do about the design of the
poultry is to have a AI service" where the farmer adds the information he
has (the size of the area he needs to build on, money and other inputs) and
the system prepares a design and plan for him to start, "including the full
roadmap by AI". A preliminary plan comes first; once the farmer confirms it,
a fuller final design follows, with the warning "we are not responsible for
any failures in the implementation" (Q-001, SRC-002).

Restated plainly: a farmer in Kenya who wants to start or build a poultry
unit has some land, some money and some other resources, and does not know
what to build or in what order. komy wants a free public web page where the
farmer types in what he has and gets back, first, a rough plan, and then,
after he says yes to it, a fuller design and a step-by-step roadmap, all
prepared by AI, each carrying the non-responsibility warning. It is an
add-on: the SMS group-buying platform stays as it is (SRC-001, SRC-008).

Evidence and its limits: before the split, komy answered the question "who
struggles today without such plans" with "Farmers ask me weekly" (SRC-006;
confidence medium: komy's own observation, no count, no list of topics).
What farmers do today instead, what goes wrong for them, and how komy would
know the planner helped are `unknown` (Q-014, Q-013).

## Current state and evidence
- **No planner exists.** The platform at the base SHA has no planner page,
  no plan record and no design or drawing feature (SRC-012; confidence
  high).
- **No AI is used anywhere in the platform.** No AI library, no AI service
  and no outbound web client is listed in the dependencies or used in the
  application code (SRC-015; confidence high).
- **Farmers today get answers from komy directly**, weekly (SRC-006;
  confidence medium). How komy answers (phone, SMS, visits) and whether any
  printed guide is used is `unknown` (Q-014).
- **komy's inspiration** is a set of 14 third-party TikTok images of a
  1,500-layer house concept, 30 m x 10 m (SRC-007; confidence low as a
  source of rules; inspiration only, never reproduced, and not evidence of
  correct sizes).
- **Plan rules have no recorded source.** Who supplies and checks house
  dimensions, bird densities, ventilation and water needs is open (Q-002).

## Brownfield baseline
Repository: https://github.com/solaeg-art/kenya-poultry at base SHA
`caa931d839459d1e98657627053669b0752766c0`, inspected read-only with
`git show` / `git ls-tree` / `git grep` at that SHA (local copy
/home/user/nakuru-poultry-platform). The lead records it with `pex.sh repo`.

**Boundaries.** One server-rendered web application with no script
framework, plus one worker process for the SMS outbox and scheduled jobs;
PostgreSQL is the only service (SRC-009). Functional areas: core (policy,
guard, logs, switches, build checks), parties (accounts, sign-in, roles),
farmers (registration), sms, orders (group buying), ledger, privacy, ops,
web (party pages and komy's back office), academy (SMS tips), demo and test
phones (SRC-009).

**Interfaces.** Public without sign-in: the front page, sign-in, terms and
health, plus the SMS webhook. Everything else (farmers, orders, prices,
support, komy's back office) sits behind a phone-code sign-in with one role
per session; komy's back office also needs a second factor (SRC-012). There
is no public form today that accepts input from someone who is not signed
in, other than the sign-in steps (SRC-012).

**Data stores and flows.** One application database and a separate
insert-only ledger store, both behind adapters; SMS goes through an adapter
with a stand-in until a provider is chosen (SRC-009). Registered farmers
are stored with name, county, location, bird type (broiler, layer or
kienyeji), flock size and language, each record with a retain-until date
(SRC-011). The platform keeps privacy notice versions stating a lawful
basis, handles rights requests and deletion, and purges on retention dates
(SRC-011, SRC-014). Farmer-data models are guarded: pages and jobs may read
them only through the policy module (SRC-010). There is no outbound
connection to any outside service except through the SMS adapter (SRC-009,
SRC-015).

**Deployment constraints.** Environments: local, staging, test, hosted
staging and production. Every copy except production holds made-up data
only; production waits for launch preconditions LP-1 to LP-11 recorded by
an earlier initiative (SRC-009). Secrets come only from environment
variables (SRC-009). A 100 KB first-load page budget is measured and
reported, not enforced (SRC-009). Sign-in session cookies last up to 14
days (SRC-012).

**Automated rules that already guard the platform** (SRC-010): the build
fails if code or templates name a fee, commission, subscription or levy
(except to state the no-fee rule), or name payment, credit-bureau or
messaging-app terms (including "M-Pesa", "wallet", "WhatsApp", "payout",
"escrow"); farmer data must be read through the policy module; every
farmer-facing SMS text needs English and Swahili.

**Conflicts and tensions between the request and current reality** (for the
owner and the designer; no source-level change is prescribed here):
1. **First outside AI service.** The planner would be the first feature to
   send information to an outside service other than SMS (SRC-015). The
   project's "allowed providers: anthropic" setting governs the planning
   team's own model use (SRC-004); whether it also limits which AI service
   the planner itself may send farmer inputs to is open (Q-007). Choosing a
   provider is a Gate 3 architect decision, not made here.
2. **AI deciding safety-relevant numbers.** Plan contents named in earlier
   framing include house size, stores, water, manure shed, biosecurity
   entry, cages, ventilation and a dimensioned floor plan (SRC-005). Which
   of these the AI may work out itself, and which must come from checked
   rules, is open (Q-008, Q-002).
3. **Structure.** Whether plans cover structural parts (foundations, posts,
   roof, walls) at all is open (Q-009); this decides much of the safety
   exposure.
4. **Keeping inputs and coming back to confirm.** The two-step flow
   (preliminary, then final after the farmer confirms; SRC-002) needs the
   farmer to find his preliminary plan again. Public pages keep nothing about
   a visitor today, and sign-in exists only for registered parties
   (SRC-012). Whether inputs are kept, how long, and how the farmer returns
   is open (Q-003, Q-010).
5. **Existing privacy regime.** Registered farmer data lives under notices,
   lawful basis, retention dates, rights requests and deletion (SRC-011,
   SRC-014). Whether kept planner inputs join that regime, or stay apart
   from it, is a data-owner question (Q-003) and a Gate 3 design matter.
6. **Money as an input.** The farmer's budget is financial information
   about a person, not a payment. The project prohibits payment data and
   personal data in planning artifacts (SRC-004); what the planner may
   collect at runtime is a data-owner question (Q-003, Q-010).
7. **Wording checks.** Fixed page text that says "fee", "levy" or
   "subscription" (for example a county approval fee in a cost list) or
   "M-Pesa" would fail the existing build checks (SRC-010). Where plan text
   lives decides whether this bites; a Gate 3 matter.
8. **Health in the roadmap.** A "full roadmap" for starting a flock may
   naturally include a vaccination programme. The existing SMS tip rule
   forbids medicine, vaccine product, dose or diagnosis (SRC-013). Whether
   that rule binds the planner is open (Q-011).
9. **Bird types.** The platform already knows broiler, layer and kienyeji
   farmers, with a 500-bird broiler limit in the group-buying pilot
   (SRC-011). Which birds the planner covers is open (Q-006); the pilot
   limit is a group-buying rule and does not by itself bind the planner.
10. **Prices and costs.** Group buying has posted supplier prices behind
    sign-in (SRC-012). Whether final-design costs use any price source, and
    which, is open (Q-005); using group-buying prices or naming its
    suppliers would touch the group-buying platform (SRC-001).
11. **Running cost of a free AI service.** The service is free and public
    (SRC-001); every AI plan costs komy money to produce, and nothing limits
    use today. Who pays and what limit applies is open (Q-012).
12. **Going public before launch.** Production waits for LP-1 to LP-11
    (SRC-009). Whether the planner may go public before those are met is
    open (Q-017).
13. **Language and page weight.** Farmer-facing texts today are English and
    Swahili (SRC-010); the planner's languages are open (Q-015). Drawings
    may exceed the 100 KB page budget (SRC-009).

## Affected users and stakeholders
Full map in `01-stakeholders.md`. In short:
- **Users:** any farmer in Kenya using the free public planner page
  (SRC-001).
- **People whose work changes:** komy, as operator, rule owner and support
  contact for wrong or failed plans (SRC-003).
- **People affected but not in the room:** builders (fundis) who build from
  a plan; workers and family on farms built from plans; neighbours; the
  birds' welfare; vets and para-professionals; the AI service provider;
  Kenyan building, environment and livestock authorities (SRC-005, Q-004).
- **People who must not be affected:** existing group-buying parties and
  registered farmers (SRC-001).
- **Decision authority:** komy holds all six capacities (SRC-003). No
  specialist (legal, structural, livestock) is consulted yet (Q-002, Q-004).

## Urgency
unknown. I-001's "No deadline" answer was given for I-001 only; whether it
also applies to I-002 has not been asked (Q-018).

## Non-goals
From the owner's idea and the dispatch constraints (SRC-001, SRC-002,
SRC-008):
- No change to the SMS group-buying platform, its pages, SMS texts or rules,
  and no change to its existing tests unless a later packet allows it.
- No change to I-001 (blog and web academy).
- No fee, charge or subscription for farmers; the planner is free.
- No SMS-provider, payment, credit-bureau or messaging-app integration.
- No real personal data outside production; made-up data only in local,
  staging, test and hosted-staging copies.
- No copying or reproduction of the 14 third-party TikTok images, their
  drawings or their layout; inspiration only (SRC-007).
- No plan presented as certified, approved or guaranteed for construction:
  every plan carries the non-responsibility warning (SRC-002).
- Not decided here and not a non-goal yet: whether structure, quantities,
  costs, health schedules or drawings are in scope (Q-008, Q-009, Q-011,
  Q-005).

## Profile recommendation
Recommendation: **sensitive**. The sponsor decides and records it with
`pex.sh profile`. Objective triggers found (SYSTEM.md "Depth profiles"):
- **Safety: yes.** Plans tell a farmer what to build and how many birds to
  keep in it. A wrong size, density, ventilation or structural detail can
  hurt people (a structure that fails) and birds (overcrowding, heat), and
  the farmer may spend all his money on it (SRC-001, SRC-005). The warning
  (SRC-002) does not remove the exposure; its legal standing is open
  (Q-004).
- **Customer data: likely yes.** Farmers enter their land size, money and
  other inputs, possibly their location (SRC-001). If any of it is kept
  (Q-003) or sent to an outside AI service (Q-007), this is customer data.
- **Contractual or compliance exposure: likely yes.** Whether the
  non-responsibility warning is effective under Kenyan law, and which Kenyan
  building, environment, livestock and data-protection rules apply, is open
  (Q-004, Q-016).
- **Material privacy risk: possible.** Farmer inputs going to an outside AI
  service, possibly outside Kenya (Q-007).
- **Identity:** only if returning to confirm needs a sign-in (Q-003,
  Q-010). **Payments:** none found; the budget is an input, not a payment.
  **Irreversible migration:** none; an add-on with no change to existing
  data. **High scale:** unknown; public and free for all of Kenya (Q-012).

Consequence the sponsor should know before choosing: project policy keeps
sensitive work "fail-closed" (`sensitive_workflows=fail-closed` in
`pex.config`), so a sensitive I-002 can be discovered and designed, but its
handoff to the building team is refused until the project enables sensitive
workflows. Narrowing scope to remove triggers (for example no structural
content, no kept inputs) is the sponsor's decision; the safety trigger
likely stays as long as plans give sizes or bird numbers. `pex.sh profile`
refuses a lower profile while any trigger remains.

## Proposed questions
Ranked by decision impact. All new ones are PQ-NN; the lead assigns Q- ids.
Recorded Q-002 to Q-006 stay open and are not repeated.

| PQ | Class | Gate | Question | Why it matters | Example answers | Answer owner | Due |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Q-007 | blocking | 2 | May what a farmer types in (land size, money, location, other inputs) be sent to an outside AI service, possibly one run outside Kenya? Does the "allowed providers: anthropic" setting also limit which AI service the planner may use? | Decides the data flow, the privacy trigger and which providers the architect may consider at Gate 3 | a) yes, any provider; b) yes, only the listed provider; c) yes, but only with nothing identifying; d) no outside AI | data-owner (komy) | before Gate 2 approval |
| Q-008 | blocking | 2 | What may the AI work out on its own, and what must come from fixed, checked rules? For example: house size, birds per square metre, feeders and drinkers, ventilation openings, materials and their quantities, costs | Sets the line between AI text and checked numbers; drives safety risk and testing | a) AI writes words only, all numbers from checked rules; b) AI proposes numbers, rules check them; c) AI decides everything | product-owner and risk-owner (komy) | before Gate 2 approval |
| Q-009 | blocking | 2 | Do plans cover structural parts (foundations, posts, roof, walls, cages that carry weight), or only layout and sizes, leaving structure to a qualified builder or engineer? | Structure is the largest safety exposure; decides whether a structural specialist must be consulted | a) layout and sizes only; b) structure too, checked by an engineer; c) structure as general advice only | risk-owner (komy) | before Gate 2 approval |
| Q-010 | blocking | 2 | Without any sign-in, how should a farmer come back to say yes to his preliminary plan? May the planner ask for anything that identifies him (name, phone, exact location)? | The two-step flow needs a way back; identifying details bring customer-data and possibly identity triggers | a) one sitting only, nothing kept; b) a code to note down; c) phone number; d) sign-in as a registered farmer | data-owner (komy) | before Gate 2 approval (refines Q-003) |
| Q-011 | blocking | 2 | Does the existing tip rule (no medicine, vaccine product, dose or diagnosis; refer health problems to a registered vet) also bind the planner's roadmap? | A start-up roadmap often includes vaccination; this decides whether it may | a) yes, same rule; b) roadmap may say "vaccinate, ask your vet" with no products or doses; c) other | product-owner and risk-owner (komy) | before Gate 2 approval |
| Q-012 | blocking | 2 | Each AI plan costs money to produce, and the page is free. Who pays, and what monthly spending limit or per-farmer limit should apply? What happens when the limit is reached? | A free public AI page can run up costs or be misused | a) komy pays up to a fixed amount a month; b) a limit of plans per day; c) unknown yet | sponsor (komy) | before Gate 2 approval |
| Q-013 | blocking | 2 | How will you know the planner is working? What number would you watch, starting from what, and what target by when? | Needed for the outcome's metric, baseline and target | a) plans produced a month; b) preliminary plans confirmed into final designs; c) farmers reporting they started building; d) fewer weekly design questions to komy | sponsor (komy) | before Gate 2 approval |
| Q-014 | non-blocking | 2 | What do farmers ask you about each week when it comes to design, and what goes wrong for them today without a plan? | Grounds the problem in evidence and tells which plan parts matter most | a) house size and bird numbers; b) costs; c) building mistakes seen; d) other | product-owner (komy) | before Gate 2 approval |
| Q-015 | non-blocking | 2 | Which languages does the planner use: English, Swahili, or both? | Sets every page and plan text | a) both; b) English only for now | product-owner (komy) | before Gate 2 approval |
| Q-016 | non-blocking | 2 | Do you want a qualified Kenyan legal reviewer to check the warning and the data handling before plans go public? | Decides whether a legal specialist consultation is recorded; complements Q-004 | a) yes, before going public; b) later; c) no | risk-owner (komy) | before Gate 2 approval |
| Q-017 | non-blocking | 2 | May the planner go public before the group-buying launch steps (LP-1 to LP-11) are done? | Affects whether real farmer inputs can exist before production is ready | a) yes; b) no, wait | product-owner (komy) | before Gate 2 approval |
| Q-018 | non-blocking | 2 | Is there a deadline for the planner, and what does waiting cost farmers? | Urgency is unknown | a) no deadline; b) a planting or building season; c) a date | sponsor (komy) | before Gate 2 approval |

## GOAL-001 - Free AI farm planner for any farmer in Kenya
Owning-gate: 1
Statement: Any farmer in Kenya can use a free public web page to enter what he has (the area he can build on, his money and other inputs) and receive an AI-prepared preliminary poultry design and plan, then, after he confirms it, a fuller final design with a full roadmap to start, each carrying the warning that the platform is not responsible for failures in the implementation, as an add-on that leaves the SMS group-buying platform unchanged.
Source: SRC-001, SRC-002, SRC-005, SRC-008

## OUTCOME-001 - Farmers start from a confirmed plan
Owning-gate: 1
Links: GOAL-001
Metric: unknown (Q-013); candidate measures are offered to komy in Q-013, none chosen
Baseline: 0 plans produced (no planner exists at base SHA caa931d8, SRC-012); farmers ask komy weekly, no count (SRC-006)
Target: unknown (Q-013); deadline unknown (Q-018)
Guardrail: The SMS group-buying platform does not change: every test and build check that passes at base SHA caa931d8 still passes unchanged, and no group-buying page, SMS text or rule changes (SRC-001, SRC-008, SRC-010); no fee, payment, SMS-provider, credit-bureau or messaging-app integration appears (SRC-008, SRC-010); no plan is shown without the non-responsibility warning (SRC-002); no real personal data exists outside production (SRC-008); nothing of the third-party TikTok images is reproduced (SRC-007)
