# Initiative brief

> Author: business analyst. Gate 1 framing for I-002, the farm planner split
> from I-001. Every statement traces to a source in `01-stakeholders.md`
> (SRC-), a recorded question (Q-) or a proposed question (PQ-NN, listed in
> `02-requirements.md` "Open questions"; the lead assigns the Q- id when it
> records it). Nothing here is decided by the analyst. Open items stay
> `unknown`.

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
"group buying unchanged" first came from the owner's confirmation of the
combined idea in I-001, before the split (SRC-001), and komy has confirmed
them for I-002 (Q-034, SRC-026). The whole planner is in English and
Swahili (Q-015, SRC-025).

Evidence and its limits: before the split, komy answered the question "who
struggles today without such plans" with "Farmers ask me weekly" (SRC-006;
confidence medium: komy's own observation, no count, no list of topics).
What farmers do today instead and what goes wrong
for them are `unknown` (Q-014). komy's success measure is 20 final designs
a month within 3 months of launch (Q-013, SRC-020, read back and
confirmed, SRC-029).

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
   komy approves (SRC-019, SRC-021). Since review F-003 and F-004: the
   preliminary plan contains one deep-litter house with its size and birds,
   a sketch with feed store, water point, manure shed and clean-entry point
   with sizes, feed and water amounts and a step outline; deep litter only
   at first (Q-039); the vet or livestock officer also checks ventilation
   sizes and step-by-step timings (Q-040); the fundi or quantity surveyor
   checks the budget-to-birds table (Q-033) (SRC-024). All these checks
   happen before launch, not before the planning approvals (Q-050,
   SRC-026).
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
   visitor's internet address) join that regime was not settled by Q-003.
   Since review F-001, komy decided: planner answers are treated like
   other farmer information (notice, rights, lawful basis), with a written
   exception for Claude being outside Kenya, checked by a lawyer (Q-036);
   the notice gives the platform's existing privacy contact (Q-037); the
   Kenyan lawyer checks the warning, the notice and the data handling
   (Q-016) (SRC-023). The only notice page today, terms, needs sign-in
   (SRC-012), so the notice sits on the planner page (FR-011).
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
   than the rule it adopts; komy confirmed the roadmap follows the full
   rule (Q-035, SRC-025).
9. **Bird types.** The platform already knows broiler, layer and kienyeji
   farmers, with a 500-bird broiler limit in the group-buying pilot
   (SRC-011). Resolved by Q-006: layers only at first; broilers and kienyeji may follow
   (SRC-019); the pilot
   limit is a group-buying rule and does not by itself bind the planner.
10. **Prices and costs.** Group buying has posted supplier prices behind
    sign-in (SRC-012). Resolved by Q-005: no prices in plans (SRC-020). Resolved by
    Q-032: a budget band shapes a suggested flock size without prices
    (SRC-021); the fundi or quantity surveyor checks that table (Q-033,
    SRC-024). At read-back komy asked to widen Q-032's list of form inputs
    (SRC-022). He chose four extra fixed-choice inputs: how the flock
    starts, how warm the area is, what the ground is like, and whether he
    has kept chickens before. They may go to Claude, and the vet's rules
    cover them before launch (Q-055, SRC-030).
11. **Running cost of a free AI service.** The service is free and public
    (SRC-001; Q-034, SRC-026); every AI plan costs komy money to produce, and nothing limits
    use today. Who pays and what limit applies was open. Resolved by
    Q-012: komy pays, capped at KES 25,000 a month (raised from KES 5,000
    at read-back, SRC-022); a plan starts only if it cannot push the
    month's spending past the cap, otherwise the planner pauses until next
    month with a polite message; komy sets the exchange rate by hand
    (Q-049, SRC-022, SRC-026).
12. **Going public before launch.** Production waits for LP-1 to LP-11
    (SRC-009, SRC-034): "No real farmer, party or personal data may enter
    any environment until the packet's launch phases are met" (SRC-009).
    Resolved by Q-017 (SRC-031): the planner goes public only once the
    platform's launch preconditions are met, including signed processing
    terms with Anthropic covering farmers' answers. Anthropic's data
    processing addendum is part of its Commercial Terms by reference, with
    no separate signature step (SRC-037), so the requirements read "signed"
    as "accepted in writing" (analyst reading; komy may confirm). The
    Kenyan lawyer also checks the transfer of answers from Kenya under
    those terms, since the addendum names no Kenya-specific transfer
    mechanism (SRC-037; LP-P7). The platform's LP-4
    covers processor terms for the host, the ledger stores and the SMS
    aggregator only (SRC-034), so the Anthropic terms are a planner
    addition (LP-P7). Resolved by Q-059 (SRC-031): every expert check is
    done before launch, and "approximate" labels appear only on test
    copies (BR-009). Review F-016, F-017.
13. **Language and page weight.** Farmer-facing texts today are English and
    Swahili (SRC-010); the planner is in both throughout (Q-015); a
    professional translator writes the Swahili warning, the lawyer checks
    both languages, komy approves (Q-042) (SRC-025). Drawings may exceed
    the 100 KB page budget (SRC-009).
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
    backups with the recovery archive and application logs (SRC-032;
    apps/ops/inventory.py). LP-1 asks for a Kenyan host with
    point-in-time recovery (SRC-034;
    docs/evidence/SLICE-001-evidence.md). Both records were read from the
    platform's working tree with branch main at caa931d8; uncommitted
    changes could not be ruled out. Claude may handle answers
    outside Kenya (Q-007). Resolved in principle by Q-036: a written,
    lawyer-checked exception for Claude. Copies: everything a farmer enters
    is gone within 31 days at most, backups age out on their own with the
    period in the notice, server logs never keep the link or answers,
    Claude on its shortest keeping setting (Q-038, SRC-023; that phrase
    is since replaced by Q-065 a, see below). Since then:
    server logs keep a planner visitor's internet address for at most 7
    days, as for the blog and academy, and no backup keeps planner data
    beyond 31 days (Q-056, SRC-030). The 30 days in Q-022 is when a plan
    becomes due for deletion. The 31 days in Q-038 is the latest the daily
    run removes it, so the two agree. Resolved by Q-058 (SRC-031): no copy
    of a plan exists anywhere, backups included, more than 31 days after
    the farmer's last visit, which keeps the Q-038 promise. Since the
    platform shares one set of backups and a recovery archive (Q-019),
    meeting this without changing how the rest of the platform is backed
    up and restored is a Gate 3 and Gate 4 matter (RISK-014). Resolved by
    Q-060 (SRC-035): a "last visit" is a person loading the plan page
    through the farmer's link (a forwarded link counts as the farmer);
    komy's help openings, chat-app link previews, openings after deletion
    and backup restores do not count. Q-060 speaks of a "30-day deletion
    clock": that is when a plan becomes due for deletion, so it agrees with
    the 31-day latest. Q-061 was first answered (SRC-036): the 31-day
    promise includes Anthropic's copy. Evidence then showed that no
    published Anthropic arrangement ends every kept copy within 31 days:
    standard keeping is 30 days, items flagged by Anthropic's automated
    safety systems may be kept up to 2 years, and copies the law requires
    have no stated end, even with zero data retention (SRC-037). komy
    reopened Gate 2 and re-answered Q-061 (SRC-039): the 31-day no-copy
    promise covers the platform only (planner records, backups and recovery
    archive, logs); the notice states honestly that Anthropic normally
    keeps what it receives for 30 days, may keep flagged items up to 2
    years and copies required by law longer; farmers give no name or
    phone; the lawyer checks the wording (RISK-015 for what remains).
    Resolved by Q-065 a and Q-066 (SRC-040): Claude runs on Anthropic's
    standard 30-day keeping unless Anthropic grants zero retention, which
    komy may apply for but launch does not wait for; the notice states
    whichever applies, and komy confirmed its exact sentence about
    Anthropic; Anthropic's Enterprise Frontier Safeguards arrangement,
    which needs a komy-owned store outside Kenya, is never used.
    Whether ODPC registration and a DPIA, which the platform treats as
    gating financing only (SRC-034), are needed for the planner is part of
    the Kenyan lawyer's data-handling check (LP-P4). Review F-001, F-002,
    F-015, F-018, F-023, F-024.
16. **Siting and approval rules.** Q-004 also asked which Kenyan building,
    environment or livestock rules apply; the recorded answer covers only
    the warning. Resolved by Q-043 (SRC-030): plans leave out siting
    distances and county approval. Every plan carries a fixed note to check
    with the county, and the lawyer checks that note (BR-008, RISK-011).
    The recorded Q-043 asked about siting and county approval only. The
    manure shed's place and size come from the vet's rules (Q-039, Q-055).
    Review F-007.
17. **More form inputs.** At read-back komy asked for more useful inputs
    on the form (SRC-022). Resolved by Q-055 (SRC-030): four fixed-choice
    inputs were added (flock start, warmth of the area, ground, experience),
    all covered by the vet's rules before launch (FR-016). Day-old chicks
    with no power raise a warmth safety point (RISK-013).

## Affected users and stakeholders
Full map in `01-stakeholders.md`. In short:
- **Users:** any farmer in Kenya using the free public planner page
  (SRC-001; Q-034, SRC-026; Q-029).
- **People whose work changes:** komy, as operator, rule owner and support
  contact for wrong or failed plans (SRC-003).
- **People affected but not in the room:** builders (fundis) who build from
  a plan; workers and family on farms built from plans; neighbours; the
  birds' welfare; vets and para-professionals; the AI service provider;
  Kenyan building, environment and livestock authorities (SRC-005, Q-004).
- **People who must not be affected:** existing group-buying parties and
  registered farmers (SRC-001; Q-034, SRC-026).
- **Decision authority:** komy holds all six capacities (SRC-003). No
  specialist is consulted yet. komy requires a livestock officer or vet, a
  fundi or quantity surveyor, a professional translator and a Kenyan
  lawyer, each checking before launch, not before the planning approvals
  (Q-002, Q-031, Q-033, Q-040, Q-042, Q-016, Q-050).

## Urgency
unknown. I-001's "No deadline" answer was given for I-001 only; whether it
also applies to I-002 has not been asked (Q-018).

## Non-goals
From the owner's idea and the dispatch constraints (SRC-001, SRC-002,
SRC-008). The first, third and fourth items first rested on the I-001
confirmation of the combined idea, I-001's Q-052 and the lead's dispatch;
komy has confirmed them for I-002 (Q-034, SRC-026):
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
- No broiler or kienyeji plans at first (Q-006); no cage houses at first,
  deep litter only (Q-039).
- No prices in plans (Q-005).
- No free-text box on the form (Q-021).
- No siting distances and no county-approval advice in plans; a fixed note
  tells the farmer to check with his county (Q-043).

## Profile recommendation
Decided by the sponsor: **sensitive**, triggers safety, customer-data,
compliance and security-privacy (MANIFEST.md Profile; SRC-016). The
analyst's recommendation and its trigger evidence, kept for the record:
- **Safety:** plans tell a farmer what to build and how many birds to keep
  (SRC-001, SRC-005). Q-008 and Q-009 narrow it (checked rules set the
  numbers; layout and sizes only, structure checked by a qualified fundi or
  engineer) but do not remove it.
- **Customer data and security-privacy:** farmer inputs (land size, money,
  county) go to Anthropic's Claude and are kept behind a private link,
  due for deletion 30 days after the last visit, with no platform copy
  anywhere more than 31 days after it; Anthropic may keep what it receives
  for 30 days normally, flagged items up to 2 years and copies required by
  law longer, which the notice states (Q-007, Q-010, SRC-017; Q-058,
  Q-061, SRC-031, SRC-037, SRC-039); treated like other farmer information under
  the privacy rules (Q-036, SRC-023).
- **Compliance:** the warning's legal standing; reduced by Q-004 and Q-042
  (approved English wording, Swahili by a professional translator, both
  checked once by a Kenyan lawyer before launch, SRC-019, SRC-025); the
  lawyer also checks the notice and data handling (Q-016, SRC-023); siting
  and approval are left out of plans, with a lawyer-checked county note
  (Q-043, SRC-030).
- Identity, payments, irreversible migration: none found (no sign-in, no
  name or phone asked; the budget is an input, not a payment; an add-on).
Project policy keeps sensitive work fail-closed: the handoff to the building
team is refused until the project enables sensitive workflows; the sponsor
was told (SRC-016).

## Questions raised at Gate 1
The twelve questions proposed at Gate 1 are recorded as Q-007 to Q-018 in
MANIFEST.md. Answered so far: Q-007, Q-008, Q-009, Q-010, Q-012 (SRC-017).
Later answered: Q-011 (SRC-019), Q-013 (SRC-020), Q-015 (SRC-025),
Q-016 (SRC-023) and Q-017 (SRC-031). Open: Q-014 and Q-018
(non-blocking).
Gate 2 questions are recorded as Q-019 to Q-030; none
remains blocking (Q-023, Q-031, Q-032 answered, SRC-021); new proposals
are in `02-requirements.md`. Q-033 (budget-to-flock table checker) was
recorded and is now answered (SRC-024). Recorded after evidence review: Q-034 (confirm the
I-001 carry-overs for I-002) and Q-035 (confirm the full tips rule for the
roadmap). After requirements review pass 001, PQ-36 to PQ-49 were
recorded as Q-036 to Q-049, and Q-050 was added; komy answered Q-015,
Q-016 and Q-033 to Q-050 except Q-043 and Q-044 (SRC-022 to SRC-029).
PQ-56 and PQ-57 were recorded as Q-056 and Q-057. komy then answered
Q-043, Q-044 (its read-back was done as Q-051 to Q-054), Q-055, Q-056 and
Q-057 (SRC-030). PQ-58 was recorded as Q-058; komy then answered Q-058,
Q-017 and Q-059 (SRC-031). PQ-60 was recorded as Q-060 and answered
(SRC-035). Q-061 was recorded by the lead after requirements review pass
003 and answered (SRC-036); after komy reopened Gate 2 on the evidence of
SRC-037, it was re-answered (SRC-039). Q-064 (notice wording about
Anthropic under zero data retention) was recorded as a non-blocking
Gate 3 question and answered a when komy approved requirements v006: if
Anthropic grants zero retention, the notice states that shorter period
(MANIFEST.md Approvals, requirements/v006). After requirements review pass 005, Q-065
(what "shortest keeping setting" means) and Q-066 (exact notice wording
about Anthropic; Enterprise Frontier Safeguards never used) were recorded
and answered, and Q-038 was updated by Q-065 a (SRC-040). No
blocking question is open, recorded or proposed.

## Assumptions
Proposed here as PA-01 to PA-03 and now recorded in MANIFEST.md as A-001
to A-003 (cited by those ids in the requirements). A-003 is validated by
komy (SRC-031); A-001 and A-002 are open. Review F-010, F-011.

| Id | Assumption | Why it matters | Validation owner | How it could be checked |
| --- | --- | --- | --- | --- |
| A-001 (PA-01) | Farmers who would use the planner can reach and use a web page on a phone with internet; the existing platform is SMS-first (SRC-009) | If false, OUTCOME-001 cannot be met however good the plans are | product-owner | ask a few farmers who ask komy today (Q-014), or count front-page visits to the planner link after launch |
| A-002 (PA-02) | The 20 final designs a month target is a suggestion komy accepted ("all suggestions", SRC-020) with no demand baseline: SRC-006 says "farmers ask me weekly" with no count | The target cannot be judged until a baseline exists | sponsor | Q-014 and the first 3 months of counts (FR-010) |
| A-003 (PA-03) | komy does not read planner records by direct database access; only the pages are checked (FR-013) | Q-023 promises counts only (confirmed at read-back, SRC-022), but komy is the operator with database access | data-owner | validated: komy reads planner records only through the planner's pages (SRC-031) |

## GOAL-001 - Free AI farm planner for any farmer in Kenya
Owning-gate: 1
Statement: Any farmer in Kenya can use a free public web page to enter what he has (the area he can build on, his money and other inputs) and receive an AI-prepared preliminary poultry design and plan, then, after he confirms it, a fuller final design with a full roadmap to start, each carrying the warning that the platform is not responsible for failures in the implementation, as an add-on that leaves the SMS group-buying platform unchanged apart from a "Farm planner" link on the public front page and a tab for signed-in roles.
Source: SRC-001 and SRC-026 (free, public, any farmer in Kenya and add-on; Q-034), SRC-002, SRC-005, SRC-008, SRC-019 and SRC-028 (Q-019), SRC-020 and SRC-022 (Q-029)

## OUTCOME-001 - Farmers start from a confirmed plan
Owning-gate: 1
Links: GOAL-001
Metric: final designs produced a month, counted without anything about any farmer (Q-013, SRC-020, SRC-029)
Baseline: 0 final designs a month; 0 plans produced (no planner exists at base SHA caa931d8, SRC-012); farmers ask komy weekly, no count (SRC-006)
Target: 20 final designs a month within 3 months of launch (Q-013, SRC-020); an accepted "all suggestions" target with no demand baseline (A-002, open); deadline unknown (Q-018)
Guardrail: The SMS group-buying platform does not change: every test and build check that passes at base SHA caa931d8 still passes unchanged, and no group-buying page, SMS text or rule changes, apart from the "Farm planner" link on the public front page and the tab for signed-in roles (SRC-001, SRC-008 and SRC-026, Q-034; SRC-010; Q-019, Q-029); no fee, payment, SMS-provider, credit-bureau or messaging-app integration appears (SRC-008, SRC-010); no plan is shown without the non-responsibility warning (SRC-002); no real personal data exists outside production (SRC-008, SRC-009); nothing of the third-party TikTok images is reproduced (SRC-007). Harm and quality guardrails, counted with nothing about any farmer: komy is alerted whenever more than 1 plan in 4 in a day is withheld by the text check (Q-041, SRC-025; FR-012); wrong-plan reports are counted monthly and any report of harm to people or birds pauses new plans and final designs until the rule checker has looked and, if a rule was found wrong, until the corrected version is re-checked and approved, and plans already shown that used a rule found wrong carry a fixed notice and are remade under the corrected rule at the farmer's next visit (Q-047, SRC-025; Q-076 a, SRC-047; Q-079 a, SRC-050; Q-081 a, SRC-051; FR-014, FR-017); 0 plans shown with a number of a kind that has no checker (BR-002)
