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
is not changed by this one (SRC-005).

## Problem
In the owner's words (SRC-001): "what i need to do about the design of the
poultry is to have a AI service". As restated by the lead in MANIFEST.md
(SRC-001; no read-back of this restatement is recorded for I-002): the
farmer adds the information he has (the size of the area he needs to build
on, money and other inputs) and the system prepares a design and plan for
him to start, including the full roadmap by AI. A preliminary plan comes first; once the farmer confirms it,
a fuller final design follows, with the warning "we are not responsible for
any failures in the implementation" (Q-001, SRC-002).

Restated plainly: a farmer in Kenya who wants to start or build a poultry
unit has some land, some money and some other resources, and does not know
what to build or in what order. komy wants a free public web page where the
farmer types in what he has and gets back, first, a rough plan, and then,
after he says yes to it, a fuller design and a step-by-step roadmap, all
prepared by AI, each carrying the non-responsibility warning. It is an
add-on: the SMS group-buying platform stays as it is, apart from a "Farm
planner" link on the public front page and a tab for signed-in roles
(Q-019, Q-029). "Free", "public", "any farmer in Kenya", "add-on" and
"group buying unchanged" come from the owner's confirmation of the
combined idea in I-001, before the split (SRC-001); they have not been
restated for I-002, and confirming them is proposed (Q-034).

Evidence and its limits: before the split, komy answered the question "who
struggles today without such plans" with "Farmers ask me weekly" (SRC-006;
confidence medium: komy's own observation, no count, no list of topics).
What farmers do today instead and what goes wrong
for them are `unknown` (Q-014). komy's success measure is 20 final designs
a month within 3 months of launch (Q-013, SRC-020).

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
- **Plan rules have no recorded source.** Resolved by Q-002: a qualified Kenyan
  livestock officer or vet writes or checks the fixed rules once and komy
  approves them (SRC-019).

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

**Interfaces.** Reachable without party sign-in: the front page, the
sign-in steps (phone, then code), sign-out and health; the SMS webhook and
an uptime callback, each with a token in the address; and the admin login,
which has its own login (SRC-012). The terms page is not public: it needs a
signed-in party, so a visitor who is not signed in cannot read it today
(SRC-012). Everything else (farmers, orders, prices, support, komy's back
office) sits behind a phone-code sign-in with one role per session; komy's
back office also needs a second factor (SRC-012). There is no public form
today that accepts input from a visitor who is not signed in, other than
the sign-in steps and the admin login (SRC-012).

**Data stores and flows.** One application database and a separate
insert-only ledger store, both behind adapters; SMS goes through an adapter
with a stand-in until a provider is chosen (SRC-009). Registered farmers
are stored with name, county, location, bird type (broiler, layer or
kienyeji), flock size and language, each record with a retain-until date
(SRC-011). The platform keeps privacy notice versions stating a lawful
basis, handles rights requests and deletion, and purges on retention dates
(SRC-011, SRC-014). Farmer-data models are guarded: page and job code (views, URL, admin
and job modules, management commands and the web area) may read them only
through the policy module (SRC-010). There is no outbound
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
fails if any application Python file (other than database migrations and
the check file itself) or any HTML page template names a fee, commission,
subscription or levy (except to state the no-fee rule), or names payment,
credit-bureau or messaging-app terms (including "M-Pesa", "wallet",
"WhatsApp", "payout", "escrow"; the dependency list is checked for these
too); page and job code (not templates) must read farmer data through the
policy module; every farmer-facing SMS text needs English and Swahili.

**Conflicts and tensions between the request and current reality** (for the
owner and the designer; no source-level change is prescribed here):
1. **First outside AI service.** The planner would be the first feature to
   send information to an outside service other than SMS (SRC-015). The
   project's "allowed providers: anthropic" setting governs the planning
   team's own model use (SRC-004); whether it also limits which AI service
   the planner itself may send farmer inputs to is open (Q-007). Resolved
   by Q-007: Anthropic's Claude only; no name or phone sent; county only,
   not the exact location (SRC-017).
2. **AI deciding safety-relevant numbers.** Plan contents named in earlier
   framing include house size, stores, water, manure shed, biosecurity
   entry, cages, ventilation and a dimensioned floor plan (SRC-005). Which
   of these the AI may work out itself, and which must come from checked
   rules, was open. Resolved by Q-008: fixed, checked rules set the numbers;
   the AI only explains them and writes the plan and roadmap around them
   (SRC-017). Resolved by Q-002 and Q-031: a livestock officer or vet
   checks those rules, a fundi or quantity surveyor checks materials rules,
   komy approves (SRC-019, SRC-021). Still open after review F-003 and
   F-004: which of the earlier plan elements the preliminary plan contains
   and which housing system it covers (PQ-39), and who checks the budget
   table (Q-033), ventilation sizes and roadmap timings (PQ-40).
3. **Structure.** Whether plans cover structural parts (foundations, posts,
   roof, walls) at all was open. Resolved by Q-009: layout and sizes only, plus a clear note to
   have the structure designed and checked by a qualified fundi or engineer
   (SRC-017).
4. **Keeping inputs and coming back to confirm.** The two-step flow
   (preliminary, then final after the farmer confirms; SRC-002) needs the
   farmer to find his preliminary plan again. No public page today takes
   input from a visitor who is not signed in, other than the sign-in steps
   and the admin login, and sign-in exists only for registered parties
   (SRC-012). Whether inputs are kept, how long, and how the farmer returns
   was open. Resolved by Q-003 and Q-010: a private link, no name or phone
   asked, inputs and plans deleted after 30 days (SRC-017).
5. **Existing privacy regime.** Registered farmer data lives under notices,
   lawful basis, retention dates, rights requests and deletion (SRC-011,
   SRC-014). Whether kept planner inputs (with the private link and the
   visitor's internet address) count as personal data and join that
   regime is **not** settled by the recorded Q-003 answer, which covers
   only keeping and the 30 days. It is raised as a blocking data-owner
   question (PQ-36), with the legal review of data handling (Q-016,
   proposed blocking) and what the farmer is told before submitting
   (FR-011; contact PQ-37). The only notice page today, terms, needs
   sign-in (SRC-012). Review F-001.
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
   reads: general husbandry only, no medicine, vaccine product, dose or
   diagnosis, and health problems are referred to a registered vet or
   para-professional (SRC-013). Resolved by Q-011: the roadmap follows that
   rule and may say "plan your vaccinations with a vet" (SRC-019). Q-011's
   own wording ("no medicine names, vaccine doses or diagnoses") is shorter
   than the rule it adopts; the requirements use the full rule, and
   confirming that is proposed (Q-035).
9. **Bird types.** The platform already knows broiler, layer and kienyeji
   farmers, with a 500-bird broiler limit in the group-buying pilot
   (SRC-011). Resolved by Q-006: layers only at first; broilers and kienyeji may follow
   (SRC-019); the pilot
   limit is a group-buying rule and does not by itself bind the planner.
10. **Prices and costs.** Group buying has posted supplier prices behind
    sign-in (SRC-012). Resolved by Q-005: no prices in plans (SRC-020). Resolved by
    Q-032: a budget band shapes a suggested flock size without prices
    (SRC-021).
11. **Running cost of a free AI service.** The service is free and public
    (SRC-001, carried over from I-001; Q-034); every AI plan costs komy money to produce, and nothing limits
    use today. Who pays and what limit applies was open. Resolved by
    Q-012: komy pays, capped at KES 5,000 a month; at the cap the planner
    pauses until next month with a polite message (SRC-017).
12. **Going public before launch.** Production waits for LP-1 to LP-11
    (SRC-009). Whether the planner may go public before those are met is
    open (Q-017).
13. **Language and page weight.** Farmer-facing texts today are English and
    Swahili (SRC-010); the planner's languages are open (Q-015, proposed
    blocking); who writes and approves the Swahili warning is open
    (PQ-42). Drawings
    may exceed the 100 KB page budget (SRC-009).
14. **Where the planner lives.** I-001's blog and academy were decided to
    be built inside the main platform as a new menu tab, public only at
    launch (SRC-018). Whether the planner also lives inside the platform,
    or apart from it, was open. Resolved by Q-019: inside the main platform
    as a tab, one website, the same sign-in and backups (SRC-019). How a
    farmer who is not signed in reaches the tab was open (answered by Q-029: a
    "Farm planner" link on the public front page, the tab for every
    signed-in role, SRC-020). The front page is an existing page, so this
    changes it; I-001's exception for its own tab and link (SRC-018) does
    not cover I-002, so the I-002 requirements state their own allowance
    (CON-001).
15. **Personal data outside Kenya.** At base SHA caa931d8 the platform's
    component check fails when any component that stores or processes
    personal data is outside Kenya, and its required components include
    backups with the recovery archive and application logs
    (apps/ops/inventory.py; analyst read, not yet an evidence record).
    LP-1 asks for a Kenyan host with point-in-time recovery
    (docs/evidence/SLICE-001-evidence.md). Claude may handle answers
    outside Kenya (Q-007). How these fit depends on PQ-36; which copies
    outlive the 30 days depends on PQ-38. Review F-001, F-002.
16. **Siting and approval rules.** Q-004 also asked which Kenyan building,
    environment or livestock rules apply; the recorded answer covers only
    the warning. Siting distances, manure handling and county approval are
    raised as PQ-43 (RISK-011). Review F-007.

## Affected users and stakeholders
Full map in `01-stakeholders.md`. In short:
- **Users:** any farmer in Kenya using the free public planner page
  (SRC-001, carried over from I-001, Q-034; Q-029).
- **People whose work changes:** komy, as operator, rule owner and support
  contact for wrong or failed plans (SRC-003).
- **People affected but not in the room:** builders (fundis) who build from
  a plan; workers and family on farms built from plans; neighbours; the
  birds' welfare; vets and para-professionals; the AI service provider;
  Kenyan building, environment and livestock authorities (SRC-005, Q-004).
- **People who must not be affected:** existing group-buying parties and
  registered farmers (SRC-001, carried over from I-001; Q-034).
- **Decision authority:** komy holds all six capacities (SRC-003). No
  specialist (legal, structural, livestock) is consulted yet (Q-002, Q-004).

## Urgency
unknown. I-001's "No deadline" answer was given for I-001 only; whether it
also applies to I-002 has not been asked (Q-018).

## Non-goals
From the owner's idea and the dispatch constraints (SRC-001, SRC-002,
SRC-008). The first, third and fourth items rest on the I-001 confirmation
of the combined idea, I-001's Q-052 and the lead's dispatch, not on an
I-002 answer; confirming them for I-002 is proposed (Q-034):
- No change to the SMS group-buying platform, its pages, SMS texts or rules,
  and no change to its existing tests unless a later packet allows it;
  the only changes to existing pages are the "Farm planner" link on the
  public front page and the tab for signed-in roles (Q-019, Q-029).
- No change to I-001 (blog and web academy).
- No fee, charge or subscription for farmers; the planner is free.
- No SMS-provider, payment, credit-bureau or messaging-app integration.
- No real personal data outside production; made-up data only in local,
  staging, test and hosted-staging copies.
- No copying or reproduction of the 14 third-party TikTok images, their
  drawings or their layout; inspiration only (SRC-007).
- No plan presented as certified, approved or guaranteed for construction:
  every plan carries the non-responsibility warning (SRC-002).
- No structural design: layout and sizes only; the structure is left to a
  qualified fundi or engineer (Q-009).
- No name, phone number or exact location asked or sent to the AI (Q-007,
  Q-010).
- No medicine, vaccine product, dose or diagnosis in the roadmap; health
  problems are referred to a registered vet or para-professional (Q-011,
  SRC-013).
- No broiler or kienyeji plans at first (Q-006).
- No prices in plans (Q-005).
- No free-text box on the form (Q-021).

## Profile recommendation
Decided by the sponsor: **sensitive**, triggers safety, customer-data,
compliance and security-privacy (MANIFEST.md Profile; SRC-016). The
analyst's recommendation and its trigger evidence, kept for the record:
- **Safety:** plans tell a farmer what to build and how many birds to keep
  (SRC-001, SRC-005). Q-008 and Q-009 narrow it (checked rules set the
  numbers; layout and sizes only, structure checked by a qualified fundi or
  engineer) but do not remove it.
- **Customer data and security-privacy:** farmer inputs (land size, money,
  county) go to Anthropic's Claude and are kept 30 days behind a private
  link (Q-007, Q-010, SRC-017).
- **Compliance:** the warning's legal standing; reduced by Q-004 (approved
  English wording, checked once by a Kenyan lawyer before launch, SRC-019;
  the Swahili text is open, PQ-42); whether the lawyer also checks data
  handling is open (Q-016, proposed blocking); the data-protection position
  of planner answers is open (PQ-36); siting and approval rules are open
  (PQ-43).
- Identity, payments, irreversible migration: none found (no sign-in, no
  name or phone asked; the budget is an input, not a payment; an add-on).
Project policy keeps sensitive work fail-closed: the handoff to the building
team is refused until the project enables sensitive workflows; the sponsor
was told (SRC-016).

## Questions raised at Gate 1
The twelve questions proposed at Gate 1 are recorded as Q-007 to Q-018 in
MANIFEST.md. Answered so far: Q-007, Q-008, Q-009, Q-010, Q-012 (SRC-017).
Later answered: Q-011 (SRC-019), Q-013 (SRC-020). Open: Q-014 to Q-018
(non-blocking). Gate 2 questions are recorded as Q-019 to Q-030; none
remains blocking (Q-023, Q-031, Q-032 answered, SRC-021); new proposals
are in `02-requirements.md`. Q-033 (budget-to-flock table checker) is
recorded and open. Recorded after evidence review: Q-034 (confirm the
I-001 carry-overs for I-002) and Q-035 (confirm the full tips rule for the
roadmap). After requirements review pass 001, PQ-36 to PQ-49 are proposed
and Q-015, Q-016, Q-033, Q-034 and Q-035 are proposed for reclassification
to blocking, all in `02-requirements.md` ("Proposed questions",
"Proposed reclassifications").

## Proposed assumptions
For the lead to record with a validation owner (MANIFEST Assumptions is
empty). Review F-010, F-011.

| PA | Assumption | Why it matters | Validation owner | How it could be checked |
| --- | --- | --- | --- | --- |
| PA-01 | Farmers who would use the planner can reach and use a web page on a phone with internet; the existing platform is SMS-first (SRC-009) | If false, OUTCOME-001 cannot be met however good the plans are | product-owner | ask a few farmers who ask komy today (Q-014), or count front-page visits to the planner link after launch |
| PA-02 | The 20 final designs a month target is a suggestion komy accepted ("all suggestions", SRC-020) with no demand baseline: SRC-006 says "farmers ask me weekly" with no count | The target cannot be judged until a baseline exists | sponsor | Q-014 and the first 3 months of counts (FR-010) |
| PA-03 | komy does not read planner records by direct database access; only the pages are checked (FR-013) | Q-023 promises counts only, but komy is the operator with database access | data-owner | komy confirms at the read-back (PQ-44) |

## GOAL-001 - Free AI farm planner for any farmer in Kenya
Owning-gate: 1
Statement: Any farmer in Kenya can use a free public web page to enter what he has (the area he can build on, his money and other inputs) and receive an AI-prepared preliminary poultry design and plan, then, after he confirms it, a fuller final design with a full roadmap to start, each carrying the warning that the platform is not responsible for failures in the implementation, as an add-on that leaves the SMS group-buying platform unchanged apart from a "Farm planner" link on the public front page and a tab for signed-in roles.
Source: SRC-001 (free, public, any farmer in Kenya and add-on carried over from I-001; Q-034), SRC-002, SRC-005, SRC-008, SRC-019 (Q-019), SRC-020 (Q-029)

## OUTCOME-001 - Farmers start from a confirmed plan
Owning-gate: 1
Links: GOAL-001
Metric: final designs produced a month, counted without anything about any farmer (Q-013, SRC-020)
Baseline: 0 final designs a month; 0 plans produced (no planner exists at base SHA caa931d8, SRC-012); farmers ask komy weekly, no count (SRC-006)
Target: 20 final designs a month within 3 months of launch (Q-013, SRC-020); an accepted "all suggestions" target with no demand baseline (PA-02); deadline unknown (Q-018)
Guardrail: The SMS group-buying platform does not change: every test and build check that passes at base SHA caa931d8 still passes unchanged, and no group-buying page, SMS text or rule changes, apart from the "Farm planner" link on the public front page and the tab for signed-in roles (SRC-001 and SRC-008, carried over from I-001 and its Q-052, Q-034; SRC-010; Q-019, Q-029); no fee, payment, SMS-provider, credit-bureau or messaging-app integration appears (SRC-008, SRC-010); no plan is shown without the non-responsibility warning (SRC-002); no real personal data exists outside production (SRC-008, SRC-009); nothing of the third-party TikTok images is reproduced (SRC-007). Harm and quality guardrails, counted with nothing about any farmer: the share of plans withheld by the text check stays at or below the limit decided in PQ-41 (proposed: komy alerted when more than 1 in 4 in a day, FR-012); wrong-plan reports are counted monthly and any report of harm to people or birds pauses new plans until the rule checker has looked (proposed, PQ-47); 0 plans shown with a number of a kind that has no checker (BR-002)
