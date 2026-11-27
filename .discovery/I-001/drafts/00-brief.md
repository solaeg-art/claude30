# Initiative brief

> Author: business analyst. Gate 1 framing; frozen into the requirements bundle.
> Every statement below traces to a source in `01-stakeholders.md` (SRC-) or is
> marked `unknown` with a proposed question (PQ-NN; the lead assigns the Q- id
> when it records the question). Nothing here is decided by the analyst.

## Requester and context
komy, the solo owner of the existing Kenya poultry group-buying platform, who
holds all six capacities (sponsor, product-owner, architect, data-owner,
risk-owner, delivery-rep) per the recorded receipt (SRC-003). komy is
non-technical and works from a tablet (SRC-012). komy already runs the
SMS-first group-buying platform built under an earlier planning initiative
(SRC-004, SRC-005) and showed the lead 14 images of a third-party layer-house
concept as inspiration (SRC-011). What komy already knows about farmers'
planning difficulties, and how, is `unknown` (PQ-01).

## Problem
In the requester's words, as confirmed (SRC-001): "a free public web page where
any farmer in Kenya enters what they have and what they want and gets a farm
plan and building layout, plus a blog and a web-page academy, as an add-on
leaving the SMS group-buying platform unchanged."

Restated plainly: a farmer in Kenya who wants to start or grow a poultry
farm has no free, self-service way, on this platform, to turn what they have
(target flock, land, budget, location, water, power) and what they want into
a first farm plan and building layout. komy wants to offer that, plus a blog
and web learning pages, without changing anything the group-buying platform
does today.

This is a solution-shaped request. The problem behind it (who struggles
today, how often, and what it costs them) is `unknown` (PQ-01). Candidate
solution shapes are recorded for Gate 3, not chosen here.

Requested output, as answered by komy for Q-001 (SRC-002):
1. a **preliminary plan** from the farmer's inputs;
2. after the farmer confirms the preliminary plan, a **fuller final design**;
3. on every plan, a **warning** that the platform is not responsible for any
   failures in the implementation.

Requested plan contents (SRC-001, dispatch restatement): poultry house, feed
store, egg store, water tank and filtration, manure/compost shed, biosecurity
entry, cage system, ventilation, and a floor plan with dimensions and key
specifications. What the final design adds beyond the preliminary plan is
`unknown` (PQ-04).

## Current state and evidence
- **No farm planner exists.** At the base SHA there is no page, model or job
  that takes farm inputs and produces a plan or layout (SRC-004, SRC-007;
  confidence high, from the repository file list and URL table).
- **No blog exists.** No blog page, model or URL at the base SHA (SRC-007;
  confidence high).
- **"Academy" today means SMS tips, not web pages.** `apps/academy` holds
  short English and Swahili tips that komy writes and approves, sent by SMS
  on one weekday, limited to 3 SMS segments, under a content rule: "General
  husbandry only: no medicine, vaccine product, dose or diagnosis, and health
  problems are referred to a registered vet or para-professional" (Q-093 of
  the earlier initiative) (SRC-006; confidence high). The SMS tips switch is
  off in Release 1 (SRC-013; confidence high).
- **What farmers do today to plan a farm** (for example ask a builder, copy a
  neighbour, follow social-media posts, ask an extension officer) is
  `unknown` (PQ-01). The owner's inspiration images show one such source
  exists (SRC-011; confidence low as evidence of farmer behaviour).
- **How many farmers would use it** is `unknown` (PQ-02).

## Brownfield baseline
Repository: https://github.com/solaeg-art/kenya-poultry at base SHA
`caa931d839459d1e98657627053669b0752766c0` (inspected read-only; the local
working branch is one docs-only commit ahead and was not used).

**Boundaries.** One web application with server-rendered pages and no script
framework (SRC-005, ADR-001 of the earlier initiative), plus one worker
process for the SMS outbox and scheduled jobs. Functional areas: core
(policy, guard, logs, switches, build checks), parties (accounts, sign-in,
roles), farmers (registration), sms, orders (group buying), ledger, privacy
(rights requests, deletion, retention), ops (health, breach register), web
(party pages and komy's back office), academy (SMS tips), demo and test
phones (SRC-004).

**Interfaces.** Public: the front page (landing page with the first sign-in
step), sign-in, terms, health, the SMS webhook. Everything else is behind a
phone-code sign-in with one role per session; komy's back office also needs a
second factor (SRC-007). Hosted staging adds a password-protected test-phones
page (SRC-008).

**Data stores and flows.** One relational database for the application and
a separate insert-only ledger store, both behind adapters; SMS goes through an
adapter with a stand-in until a real provider is chosen (SRC-004, SRC-005).
Farmer records hold name, phone, county, location, segment (broiler, layer,
kienyeji) and flock size; flock size is visible to komy only and never goes in
an SMS (SRC-009, SRC-010). Farmer registration already accepts any of Kenya's
47 counties, despite the "Nakuru" naming (SRC-010).

**Deployment constraints.** Environments: local, staging, test, hosted
staging and production. Every copy except production holds made-up data only;
production waits for launch preconditions (LP-1 to LP-11) recorded through the
earlier initiative (SRC-004, SRC-005, SRC-008). Every page response is sent
with "do not store" caching (SRC-007 middleware). A 100 KB first-load budget is
measured and reported, not enforced (SRC-005).

**Automated rules that already guard the existing platform** (SRC-009): views,
URL modules, admin and jobs may read farmer data only through the policy
module; no code, template or model may name a komy fee, commission,
subscription or levy except to state the no-fee rule; no code or template may
name a payment, credit-bureau or messaging-app integration (the check
searches for words including "M-Pesa", "wallet" and "WhatsApp"); every
farmer-facing SMS text needs English and Swahili.

**Conflicts and tensions between the request and current reality** (for the
designer and the owner; no source-level change is prescribed here):
1. **Name collision.** "Academy" already names the SMS tips area with its own
   approval and content rule. Whether the web academy is the same content
   shown on the web, separate content, or both is `unknown` (PQ-07).
2. **Content rule.** Whether the existing tip content rule (no medicine,
   dose or diagnosis) also binds the blog and web academy is `unknown`
   (PQ-07).
3. **Public, unsigned-in use.** Today only the front page, sign-in and terms
   are open without sign-in. The planner, blog and academy are asked to be
   public. Whether a farmer's inputs or plans are kept, and so become farmer
   data under the existing privacy rules, is `unknown` (PQ-05).
4. **Two kinds of "farmer".** Registered farmers in group buying are entered
   by helpers and checked for eligibility; "any farmer in Kenya" on the
   planner is anyone. Whether the two are ever linked is `unknown` (PQ-09).
5. **Wording checks.** The no-fee and no-messaging-app checks scan all code
   and templates, so blog or academy wording such as "vet fees" or a
   "share on WhatsApp" link would fail the existing build checks unless a
   packet allows otherwise (SRC-009). This affects what content can say, not
   just code.
6. **Languages.** Existing farmer-facing SMS texts must be in English and
   Swahili. The language of the new web pages is `unknown` (PQ-08).
7. **Drawings and page weight.** Floor plans with dimensions on low-cost
   phones may exceed the 100 KB first-load budget, which is report-only today
   (SRC-005). How plans are shown is a Gate 3 matter.
8. **Production is not live for real farmers yet.** A "free public" page for
   real farmers depends on production existing; the launch preconditions of
   the earlier initiative govern real data (SRC-004, SRC-005). Whether the
   planner may go public before those preconditions are met is `unknown`
   (PQ-10).

## Affected users and stakeholders
Full map in `01-stakeholders.md`. In short:
- **Users:** farmers anywhere in Kenya planning a poultry farm, signed in or
  not (SRC-001); readers of the blog and academy (SRC-001).
- **People whose work changes:** komy, as operator, content author and
  support contact (SRC-003, SRC-006); builders or contractors (fundis) a
  farmer hands a plan to (inferred from the plan's purpose; how they are
  affected is `unknown`).
- **People who must not be affected:** existing group-buying parties
  (helpers, suppliers, pick-up points, registered farmers) (SRC-001, SRC-004).
- **Possibly affected, not yet consulted:** people with building, livestock
  or veterinary expertise who could check plan rules (PQ-03); regulators for
  building approval, livestock, environment (manure) and data protection
  (PQ-06); the third-party creator whose images inspired the request (SRC-011).
- **Decision authority:** komy holds all six capacities (SRC-003). No
  capacity is unassigned. No specialist is recorded yet (PQ-03).

## Urgency
`unknown`: why now, any date that matters (for example a season, an event, a
partner), and what waiting would cost have not been stated (PQ-11).

## Non-goals
Confirmed by the owner or the dispatch constraints (SRC-001, SRC-012):
- No change to the SMS-first group-buying platform, its rules, its texts or
  its existing tests (unless a later packet explicitly allows a test change).
- No fee, charge or subscription for farmers or anyone else; the existing
  no-komy-fee rule stays.
- No payment, SMS provider, credit-bureau or messaging-app integration.
- No real personal data outside production; made-up data only in local,
  staging and hosted-staging copies.
- No copying or reproduction of the third-party TikTok images or their
  layout; they are noted only as the owner's inspiration (SRC-011).
- No responsibility for how a farmer implements a plan; every plan carries
  the warning (SRC-002). The exact wording and whether it is legally
  sufficient are open (PQ-06).

Not yet confirmed as non-goals (asked, not assumed): certified or
stamped construction drawings, building-permit applications, cost quotes
from named suppliers, veterinary or medicine advice, and selling or
ordering anything from the planner (PQ-04, PQ-07, PQ-09).

## Profile recommendation
Recommendation for the sponsor (komy decides with `pex.sh profile`):
**sensitive**, on these objective triggers:
- **Safety: yes.** The output is a building layout with dimensions and key
  specifications (poultry house, cages, ventilation, water tank and
  filtration, power) that a farmer may build from (SRC-001, SRC-002). A wrong
  dimension, ventilation or water specification can harm people or birds, or
  spread disease through a weak biosecurity entry. The warning (SRC-002)
  shifts responsibility but does not remove the safety impact.
- **Contractual or compliance exposure: likely, unconfirmed.** A liability
  disclaimer on public plans, and possible building-approval, environmental
  (manure) and livestock rules in Kenya, are open (PQ-06).
- **Customer data: unknown.** Location, budget, land and flock inputs from the
  public become farmer data if they are kept (PQ-05). The existing platform
  already treats flock size as restricted (SRC-009).
- **High scale or blast radius: possible.** Open to "any farmer in Kenya"
  with no sign-in (SRC-001); a wrong rule repeats in every plan.
- Identity, payment, irreversible migration: no (no sign-in is requested for
  the planner, payments are excluded, the existing platform is unchanged).

Consequence the sponsor should know before deciding: project policy sets
`sensitive_workflows=fail-closed`, so a sensitive initiative cannot be
authorized for handoff to the building team until the documented live
sensitive acceptance run passes. Narrowing scope to remove a trigger (for
example limiting output to general guidance without dimensions) is the
sponsor's decision, not the analyst's.

## GOAL-001 - Free self-service poultry farm planning for any farmer in Kenya
Owning-gate: 1
Statement: Any farmer in Kenya can, free of charge, enter what they have and what they want and receive a preliminary farm plan and building layout, then a fuller final design once they confirm it, each carrying a non-responsibility warning; and can read a blog and a web academy; all without changing the existing SMS group-buying platform.
Source: SRC-001, SRC-002

## OUTCOME-001 - Farmers receive a confirmed plan through the free planner
Owning-gate: 1
Links: GOAL-001
Metric: Number of final designs produced per month after a farmer confirmed the preliminary plan (exact counting method, and whether usefulness or building outcomes are measured instead or as well, open in PQ-02)
Baseline: 0 per month (no planner exists at the base SHA, SRC-007); farmer demand unknown (PQ-01, PQ-02)
Target: unknown (PQ-02)
Guardrail: The existing group-buying platform does not change: every test and build check that passes at base SHA caa931d8 still passes unchanged, and no group-buying page, SMS text or rule changes (SRC-001, SRC-012); no fee, payment or messaging-app integration appears (SRC-009); every plan shown carries the warning (SRC-002)
