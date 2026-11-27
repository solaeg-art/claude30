# Stakeholders, authority, glossary, sources

> Author: business analyst. Agents may *identify* stakeholders; they never
> speak for them. A capacity with no confirmed human stays visibly unassigned
> and is recorded in MANIFEST.md only through `pex.sh capacity` with a direct
> human receipt. PQ-NN are proposed questions; the lead assigns Q- ids.
> Scope narrowed by the sponsor's split (SRC-014): blog and web academy only.

## Stakeholder map
| Stakeholder | Interest | Affected how | Consulted how | Represented by |
| --- | --- | --- | --- | --- |
| Readers of the blog and web academy: any farmer in Kenya and the public, not signed in | unknown: not yet asked; komy reports they ask questions weekly (SRC-015, PQ-15) | Primary users; read published content; enter and leave no details (SRC-014) | not yet | unassigned (komy speaks as product-owner, not as a reader) |
| komy as operator, author or approver, and support contact | stated by komy (SRC-001, SRC-014) | Likely writes or approves content and answers readers' questions; exact role open (Q-008) | interview (lead session) | komy |
| Other content authors or consultants, if any | unknown (Q-008) | Would write or check articles; a consultant attribute exists on SMS tips but is empty (SRC-006) | not yet | unassigned |
| Registered group-buying farmers | unknown | Must not be affected; may also read the pages; any link between pages and group buying is open (Q-011) | not yet | unassigned |
| Helpers, suppliers and pick-up points (existing parties) | unknown | Must not be affected; their pages and SMS stay as they are (SRC-001) | not yet | unassigned |
| Registered vets and para-professionals | unknown | Readers with health problems may be referred to them if the tip content rule applies (SRC-006, Q-008) | not yet | unassigned |
| Building team (planner, builder, reviewer, tester agents) | receive an approved packet | Execute the Now slice later | through the execution handoff | komy as delivery-rep |

## Decision rights
| Capacity | Decision scope | Human | Authority confirmed |
| --- | --- | --- | --- |
| sponsor | whether this is worth doing, priority, go/no-go, profile | komy | user-turn:2026-11-27/1. Correct 2.the default as they are 3. Fuller and add warning message (SRC-003) |
| product-owner | scope, content rules, requirement and slice approval, handoff authorization | komy | same receipt (SRC-003) |
| architect | system boundaries, significant technology choices | komy | same receipt (SRC-003) |
| data-owner | what counts as reader details, what may be kept, access | komy | same receipt (SRC-003) |
| risk-owner | whether a remaining risk (for example wrong advice in an article) is acceptable | komy | same receipt (SRC-003) |
| delivery-rep | whether slices are feasible to execute | komy | same receipt (SRC-003) |

Data handling policy: project defaults confirmed by komy (SRC-003):
allowed provider anthropic; prohibited content secrets, credentials,
personal data, payment data and confidential-marked; no compliance framework
named.

## Glossary
| Term | Meaning | Source |
| --- | --- | --- |
| Add-on | New pages added beside the existing platform; nothing existing changes | SRC-001 |
| Blog | Public web pages of articles published by the platform | SRC-001, SRC-014 |
| Web academy | Public learning pages on the web; distinct from the SMS tips academy until Q-008 says otherwise; how it differs from the blog is open (PQ-15) | SRC-001, SRC-006, SRC-014 |
| SMS tips academy | The existing `apps/academy`: short bilingual tips komy writes and approves, sent by SMS weekly; switched off in Release 1 | SRC-006, SRC-013 |
| Tip content rule | "General husbandry only: no medicine, vaccine product, dose or diagnosis, and health problems are referred to a registered vet or para-professional" | SRC-006 |
| Reader details | Anything a reader would enter or the platform would keep about a reader; none allowed; whether technical traces count is open (PQ-13) | SRC-014 |
| Publish | Make a content item visible on the public pages | analyst's plain-language gloss |
| Group buying | The existing SMS-first service where helpers place joint orders of feed and non-prescription items for farmers | SRC-004 |
| Helper | An existing party who registers farmers and works orders on their behalf | SRC-004 |
| komy | The platform owner's account and role name; holds every capacity | SRC-003, SRC-004 |
| Made-up data | Invented people, numbers and farms used in every copy except production | SRC-004, SRC-012 |
| Test copy (hosted staging) | A hosted copy of the platform that holds made-up data only | SRC-008 |
| Profile | How much human interaction the planning gates need: routine, standard or sensitive; the sponsor sets it | Toolkit SYSTEM.md |

## Moved to I-002
Stakeholders and terms specific to the farm planner moved to I-002 with the
sponsor's split (SRC-014): farmers entering farm inputs, builders or
contractors (fundis) who build from a plan, building, livestock-housing and
veterinary specialists who would check plan rules, neighbours affected by
farms built from plans, regulators for building approval, environment and
livestock rules, and the third-party creator whose images inspired the plan
(SRC-011). Glossary terms moved: farm planner, what they have, what they
want, preliminary plan, final design, building layout, biosecurity entry,
warning, and layer, broiler and kienyeji as plan types.

## Source register
| Source | Title | Type | Date | Confidence | Notes |
| --- | --- | --- | --- | --- | --- |
| SRC-001 | Owner's confirmed idea (user-turn: "yes, web pages, any farmer in Kenya"), as restated in the lead's dispatch | interview | 2026-11-27 | high | Original combined idea; planner part moved to I-002 by SRC-014 |
| SRC-002 | Q-001 answer: preliminary, then final design once confirmed by the farmer; fuller; warning "we are not responsible for any failures in the implementation" | interview | 2026-11-27 | high | Planner only; moved to I-002 (SRC-014) |
| SRC-003 | Capacities and data policy receipt ("1. Correct 2.the default as they are 3. Fuller and add warning message") | interview | 2026-11-27 | high | MANIFEST.md Capacities and Data handling policy |
| SRC-004 | Execution repository README.md at base SHA caa931d8 | repository | 2026-11-27 | high | Still names "Nakuru County" while registration accepts all 47 counties (SRC-010) |
| SRC-005 | docs/execution-plan.md at base SHA caa931d8 (SLICE-001 plan, stack, stand-ins, launch preconditions) | repository | 2026-11-27 | high | Plan of an earlier initiative; its decisions bind the existing platform |
| SRC-006 | apps/academy (models.py, services.py) at base SHA caa931d8: SMS tips, approval, content rule, empty consultant attribute | repository | 2026-11-27 | high | Same word "academy" as the request |
| SRC-007 | apps/web (urls.py, views.py), config/urls.py, apps/core/middleware.py, templates/web at base SHA caa931d8 | repository | 2026-11-27 | high | Public routes today: front page, sign-in, terms, health, SMS webhook; no blog |
| SRC-008 | docs/runbooks/hosted-staging.md at base SHA caa931d8 | repository | 2026-11-27 | high | Hosted test copy, made-up data only |
| SRC-009 | apps/core/buildchecks.py and apps/core/policy.py at base SHA caa931d8 | repository | 2026-11-27 | high | No-fee, no-money-path and scoped-read checks scan all code and templates |
| SRC-010 | apps/farmers/registration.py at base SHA caa931d8 | repository | 2026-11-27 | high | Eligibility: any Kenyan county; mainly relevant to I-002 and Q-011 |
| SRC-011 | 14 TikTok images of a 1,500-layer house concept, 30 m x 10 m, from a third-party poultry-farm account, shown by the owner | web | 2026-11-27 | low | Moved to I-002; not used in I-001; never copied or reproduced; account handle kept in the lead's dispatch, not repeated here |
| SRC-012 | Lead's dispatch constraints and project CLAUDE.md (made-up data only outside production, no integrations, existing tests unchanged, owner non-technical on a tablet) | document | 2026-11-27 | high | Constraints, not stakeholder wishes |
| SRC-013 | apps/core/switches.py at base SHA caa931d8 | repository | 2026-11-27 | high | Release 1: only group buying on; SMS tips off |
| SRC-014 | Sponsor's split choice B: I-001 is a public blog and web academy only (any farmer in Kenya, web pages, free, no farmer details entered or kept, no building plans); planner to I-002; profile standard, triggers none ("confirmed, I-002 now") | interview | 2026-11-27 | high | MANIFEST.md Profile and Framing receipts |
| SRC-015 | Q-006 answer: "Farmers ask me weekly." | interview | 2026-11-27 | medium | Given to the pre-split question about plans; topics and count not stated (PQ-15) |
| SRC-016 | Q-013 answer: "No deadline" | interview | 2026-11-27 | high | MANIFEST.md Questions |
| SRC-017 | Search of apps, config and templates at base SHA caa931d8 for analytics, page-visit counting and cookies | repository | 2026-11-27 | high | No analytics or visit counting; cookies are sign-in session and form protection only (config/settings) |
