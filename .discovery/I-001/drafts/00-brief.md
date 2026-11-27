# Initiative brief

> Author: business analyst. Gate 1 framing, narrowed by the sponsor's split
> (SRC-014); frozen into the requirements bundle. Every statement below traces
> to a source in `01-stakeholders.md` (SRC-) or is marked `unknown` with a
> recorded question (Q-) or a proposed question (PQ-NN; the lead assigns the
> Q- id when it records it). Nothing here is decided by the analyst.

## Requester and context
komy, the solo owner of the existing Kenya poultry group-buying platform, who
holds all six capacities (sponsor, product-owner, architect, data-owner,
risk-owner, delivery-rep) per the recorded receipt (SRC-003). komy is
non-technical and works from a tablet (SRC-012). komy already runs the
SMS-first group-buying platform built under an earlier planning initiative
(SRC-004, SRC-005). komy reports that farmers ask komy questions every week
(SRC-015).

## Problem
In the requester's words, as narrowed by the sponsor's split (SRC-014): I-001
is "a public blog and web academy only": web pages, free, for any farmer in
Kenya, with no farmer details entered or kept and no building plans.

Restated plainly: farmers in Kenya ask komy questions every week (SRC-015),
and there is no public place on the platform where they can read answers and
learn for themselves. komy wants free public web pages (a blog and a learning
"academy") that anyone can read without signing in or giving any details,
without changing anything the group-buying platform does today.

Evidence and its limits: the weekly-questions answer (SRC-015) was given to
the question "who struggles today without such plans", asked before the
split. What farmers ask about, how komy answers today, and whether articles
would answer those questions are `unknown` (PQ-15). How success will be
measured is `unknown` (Q-007).

## Current state and evidence
- **No blog exists.** No blog page, model or address at the base SHA
  (SRC-007; confidence high).
- **No public learning pages exist.** Public pages today are only the front
  page, sign-in, terms and health (SRC-007; confidence high).
- **"Academy" today means SMS tips, not web pages.** `apps/academy` holds
  short English and Swahili tips that komy writes and approves, sent by SMS
  on one weekday, limited to 3 SMS segments, under a content rule: "General
  husbandry only: no medicine, vaccine product, dose or diagnosis, and health
  problems are referred to a registered vet or para-professional" (Q-093 of
  the earlier initiative), which komy confirms at each approval (SRC-006;
  confidence high). The SMS tips switch is off in Release 1 (SRC-013;
  confidence high). A "consultant" attribute on tips stays empty until a
  later slice of the earlier initiative (SRC-006; confidence high).
- **Farmers ask komy questions weekly** (SRC-015; confidence medium: the
  owner's own observation, no count or topic list).
- **No visit counting exists.** The base SHA has no analytics or page-visit
  counting; the only cookies are the sign-in session and form-protection
  cookies (SRC-017; confidence high).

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
second factor, and every SMS tip action is komy's alone behind it (SRC-006,
SRC-007). Hosted staging adds a password-protected test-phones page (SRC-008).
Page language markup today is English; every farmer-facing SMS text is in
English and Swahili (SRC-007, SRC-009).

**Data stores and flows.** One relational database for the application and
a separate insert-only ledger store, both behind adapters; SMS goes through an
adapter with a stand-in until a real provider is chosen (SRC-004, SRC-005).
SMS tip content is configuration that only komy changes, not farmer data
(SRC-006). A blog or web academy that keeps no reader details adds no farmer
data flow (SRC-014).

**Deployment constraints.** Environments: local, staging, test, hosted
staging and production. Every copy except production holds made-up data only;
production waits for launch preconditions (LP-1 to LP-11) recorded through the
earlier initiative (SRC-004, SRC-005, SRC-008). Every page response is sent
with "do not store" caching (SRC-007). A 100 KB first-load budget is measured
and reported, not enforced (SRC-005).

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
   approval and content rule. Whether the web academy reuses the SMS tips,
   is separate content, or both is `unknown` (Q-008).
2. **Content rule.** Whether the tip content rule (no medicine, vaccine
   product, dose or diagnosis) also binds the blog and web academy is
   `unknown` (Q-008).
3. **Housing content and the split.** The split removed building plans to
   remove the safety trigger (SRC-014). Whether articles may still give
   housing guidance with dimensions, bird densities or specifications is
   `unknown` (PQ-12); if they may, the safety question returns to the sponsor.
4. **Wording checks.** The no-fee and no-messaging-app checks scan all code
   and templates, so article wording such as "vet fees", a price, or a
   "share on WhatsApp" link could fail the existing build checks depending on
   where content lives (a Gate 3 matter) (SRC-009). Whether articles may name
   prices, products, suppliers or other sites at all is `unknown` (PQ-14).
5. **"No details kept" and measuring success.** No reader details may be
   entered or kept (SRC-014), yet success must be measured (Q-007). Whether
   visitors' technical traces (for example addresses in server logs, or an
   anonymous visit count) count as "details" is `unknown` (PQ-13).
6. **Languages.** Existing farmer-facing SMS texts must be in English and
   Swahili. The language of the new web pages is `unknown` (Q-010).
7. **Two kinds of "farmer".** Registered group-buying farmers are entered by
   helpers; readers of the blog are anyone. Whether the pages link to group
   buying or to registered farmers is `unknown` (Q-011).
8. **Production is not live for real users yet.** Public pages for real
   readers depend on production existing; whether these pages may go live
   before the launch preconditions are met is `unknown` (Q-012).
9. **Page weight.** Article pages with pictures may exceed the 100 KB
   first-load budget, which is report-only today (SRC-005).

## Affected users and stakeholders
Full map in `01-stakeholders.md`. In short:
- **Users:** readers of the blog and web academy: any farmer in Kenya and
  the public, without signing in (SRC-001, SRC-014).
- **People whose work changes:** komy, as operator, likely author or approver
  and support contact (SRC-003, SRC-006); who writes and who approves is
  `unknown` (Q-008).
- **People who must not be affected:** existing group-buying parties
  (helpers, suppliers, pick-up points, registered farmers) (SRC-001, SRC-004).
- **Possibly affected, not yet consulted:** registered vets and
  para-professionals that health content would refer readers to (SRC-006);
  possible outside authors or consultants (SRC-006, Q-008).
- **Decision authority:** komy holds all six capacities (SRC-003). No
  capacity is unassigned. No specialist consultation is recorded.

## Urgency
No deadline (SRC-016). Farmers ask komy weekly (SRC-015); what waiting costs
them has not been stated.

## Non-goals
Confirmed by the sponsor's split or the dispatch constraints (SRC-001,
SRC-012, SRC-014):
- No farm planner, no farm plans, no building layouts or construction
  drawings (moved to I-002).
- No farmer or reader details entered or kept.
- No change to the SMS-first group-buying platform, its rules, its texts or
  its existing tests (unless a later packet explicitly allows a test change).
- No fee, charge or subscription for readers or anyone else; the existing
  no-komy-fee rule stays.
- No payment, SMS provider, credit-bureau or messaging-app integration.
- No real personal data outside production; made-up data only in local,
  staging and hosted-staging copies.
- No copying or reproduction of the third-party TikTok images or their
  layout (SRC-011).

Not yet confirmed as non-goals (asked, not assumed): housing guidance with
dimensions (PQ-12), medicine or veterinary advice (Q-008), naming products,
prices or suppliers (PQ-14), links to group buying (Q-011).

## Profile recommendation
Decided by the sponsor: **standard**, triggers none, after narrowing scope to
the blog and web academy only (SRC-014; recorded in MANIFEST.md Profile). The
analyst's trigger re-check for the narrowed scope, for the record:
- Safety: removed by excluding building plans, **unless** housing guidance
  with dimensions or specifications is allowed in articles (PQ-12), or
  medicine and dose advice is allowed (Q-008).
- Customer data: removed by "no farmer details entered or kept", subject to
  what counts as details (PQ-13).
- Identity, payments, compliance, irreversible migration, blast radius: no
  new exposure identified for read-only public articles.
Changing the profile is the sponsor's decision, not the analyst's.

## Moved to I-002
By the sponsor's split (SRC-014), the farm planner and everything specific to
it moved to I-002: the farmer inputs (what they have, what they want), the
preliminary plan and fuller final design with its non-responsibility warning
(SRC-002, Q-001), the plan contents (house, stores, water, manure shed,
biosecurity entry, cages, ventilation, dimensioned floor plan) (SRC-001), plan
rules and specialists (Q-002), keeping farmer inputs (Q-003), warning wording
and Kenyan rules (Q-004), final-design contents (Q-005), bird types (Q-009),
the related safety and customer-data triggers, builders (fundis), neighbours
and the owner's inspiration images (SRC-011). Nothing in this list is a
requirement of I-001.

## GOAL-001 - Free public blog and web academy for any farmer in Kenya
Owning-gate: 1
Statement: Any farmer in Kenya, and the public, can read a blog and a web academy free of charge, without signing in and without entering or leaving any personal details, and without any change to the existing SMS group-buying platform.
Source: SRC-001, SRC-014, SRC-015

## OUTCOME-001 - Farmers find answers in the public blog and web academy
Owning-gate: 1
Links: GOAL-001
Metric: unknown (Q-007); how it may be counted without keeping reader details is open (PQ-13)
Baseline: 0 blog articles and 0 web academy pages published (no blog or web academy at the base SHA, SRC-007); farmers ask komy questions weekly, no count (SRC-015)
Target: unknown (Q-007); no deadline (SRC-016)
Guardrail: The existing group-buying platform does not change: every test and build check that passes at base SHA caa931d8 still passes unchanged, and no group-buying page, SMS text or rule changes (SRC-001, SRC-012); no fee, payment or messaging-app integration appears (SRC-009); no reader details are entered or kept (SRC-014)
