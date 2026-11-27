# Stakeholders, authority, glossary, sources

> Author: business analyst. Agents may *identify* stakeholders; they never
> speak for them. A capacity with no confirmed human stays visibly unassigned
> and is recorded in MANIFEST.md only through `pex.sh capacity` with a direct
> human receipt. PQ-NN are proposed questions; the lead assigns Q- ids.

## Stakeholder map
| Stakeholder | Interest | Affected how | Consulted how | Represented by |
| --- | --- | --- | --- | --- |
| Farmers in Kenya planning a poultry farm (any county, signed in or not) | unknown: not yet asked (PQ-01) | Primary users of the planner; may build from its plans | not yet | unassigned (komy speaks as product-owner, not as a farmer) |
| Readers of the blog and web academy (farmers and the public) | unknown (PQ-07) | Read content published by the platform | not yet | unassigned |
| Registered group-buying farmers | unknown | Must not be affected; may also see the new pages (PQ-09) | not yet | unassigned |
| Helpers, suppliers and pick-up points (existing parties) | unknown | Must not be affected; their pages and SMS stay as they are (SRC-001) | not yet | unassigned |
| komy as operator, content author and support contact | stated by komy (SRC-001, SRC-002) | Writes or approves blog and academy content; answers support about plans | interview (lead session) | komy |
| Builders or contractors (fundis) who build from a plan | unknown | Receive and interpret the plan's dimensions and specifications | not yet | unassigned |
| Building, livestock-housing or veterinary specialists who could check the plan rules | unknown (PQ-03) | Their knowledge would set dimensions, densities and specifications | not yet | unassigned; no specialist consultation recorded |
| Neighbours and the local public | unknown | Possibly affected by manure handling and disease spread (biosecurity) of farms built from plans | not yet | unassigned |
| Regulators: building approval, livestock, environment, data protection (county and national) | unknown (PQ-06) | May have rules that apply to the plans, the warning or kept farmer inputs | not yet | unassigned |
| Third-party TikTok poultry creator whose images inspired the request | rights in their own content | Their content must not be copied or reproduced (SRC-011) | not applicable: inspiration only, nothing taken | not applicable |
| Building team (planner, builder, reviewer, tester agents) | receive an approved packet | Execute the Now slice later | through the execution handoff | komy as delivery-rep |

## Decision rights
| Capacity | Decision scope | Human | Authority confirmed |
| --- | --- | --- | --- |
| sponsor | whether this is worth doing, priority, go/no-go, profile | komy | user-turn:2026-11-27/1. Correct 2.the default as they are 3. Fuller and add warning message (SRC-003) |
| product-owner | scope, requirement and slice approval, handoff authorization | komy | same receipt (SRC-003) |
| architect | system boundaries, significant technology choices | komy | same receipt (SRC-003) |
| data-owner | what farmer inputs and plans may be used for, retention, access | komy | same receipt (SRC-003) |
| risk-owner | whether a remaining risk (for example a wrong plan) is acceptable | komy | same receipt (SRC-003) |
| delivery-rep | whether slices are feasible to execute | komy | same receipt (SRC-003) |

Data handling policy: project defaults confirmed by komy (SRC-003):
allowed provider anthropic; prohibited content secrets, credentials,
personal data, payment data and confidential-marked; no compliance framework
named.

## Glossary
| Term | Meaning | Source |
| --- | --- | --- |
| Add-on | New pages added beside the existing platform; nothing existing changes | SRC-001 |
| Farm planner | The free public page where a farmer enters what they have and what they want and gets a plan | SRC-001 |
| What they have | Target flock, land, budget, location, water and power, as entered by the farmer | SRC-001 |
| What they want | The farmer's goals for the farm; exact fields unknown (PQ-04) | SRC-001 |
| Preliminary plan | The first plan and building layout from the farmer's inputs, which the farmer then confirms or not | SRC-002 |
| Final design | The fuller design produced after the farmer confirms the preliminary plan; contents unknown (PQ-04) | SRC-002 |
| Building layout | Poultry house, feed store, egg store, water tank and filtration, manure/compost shed, biosecurity entry, cage system, ventilation, and a floor plan with dimensions and key specifications | SRC-001 |
| Biosecurity entry | The controlled way in to the poultry area that keeps disease out (for example a foot bath and changing point) | SRC-001; example is the analyst's plain-language gloss |
| Warning | The notice on every plan that the platform is not responsible for any failures in the implementation | SRC-002 |
| Blog | Web pages of articles published by the platform | SRC-001 |
| Web academy | Learning pages on the web; distinct from the existing SMS tips academy until PQ-07 says otherwise | SRC-001, SRC-006 |
| SMS tips academy | The existing `apps/academy`: short bilingual tips komy approves, sent by SMS weekly | SRC-006 |
| Group buying | The existing SMS-first service where helpers place joint orders of feed and non-prescription items for farmers | SRC-004 |
| Helper | An existing party who registers farmers and works orders on their behalf | SRC-004 |
| komy | The platform owner's account and role name; holds every capacity | SRC-003, SRC-004 |
| Layer, broiler, kienyeji | The three poultry segments the existing platform records (egg birds, meat birds, indigenous birds) | SRC-010 |
| Made-up data | Invented people, numbers and farms used in every copy except production | SRC-004, SRC-012 |
| Test copy (hosted staging) | A hosted copy of the platform that holds made-up data only | SRC-008 |
| Profile | How much human interaction the planning gates need: routine, standard or sensitive; the sponsor sets it | Toolkit SYSTEM.md |

## Source register
| Source | Title | Type | Date | Confidence | Notes |
| --- | --- | --- | --- | --- | --- |
| SRC-001 | Owner's confirmed idea (user-turn: "yes, web pages, any farmer in Kenya"), as restated in the lead's dispatch | interview | 2026-11-27 | high | The plan-contents list comes from the lead's restatement; that komy confirmed each item is taken from the dispatch |
| SRC-002 | Q-001 answer: preliminary, then final design once confirmed by the farmer; fuller; warning "we are not responsible for any failures in the implementation" | interview | 2026-11-27 | high | Recorded in MANIFEST.md Questions |
| SRC-003 | Capacities and data policy receipt ("1. Correct 2.the default as they are 3. Fuller and add warning message") | interview | 2026-11-27 | high | MANIFEST.md Capacities and Data handling policy |
| SRC-004 | Execution repository README.md at base SHA caa931d8 | repository | 2026-11-27 | high | Still names "Nakuru County" while registration accepts all 47 counties (SRC-010) |
| SRC-005 | docs/execution-plan.md at base SHA caa931d8 (SLICE-001 plan, stack, stand-ins, launch preconditions) | repository | 2026-11-27 | high | Plan of an earlier initiative; its decisions bind the existing platform |
| SRC-006 | apps/academy (models.py, services.py) at base SHA caa931d8: SMS tips, approval, content rule | repository | 2026-11-27 | high | Same word "academy" as the request |
| SRC-007 | apps/web (urls.py, views.py), config/urls.py, apps/core/middleware.py at base SHA caa931d8 | repository | 2026-11-27 | high | Public routes today: front page, sign-in, terms, health, SMS webhook |
| SRC-008 | docs/runbooks/hosted-staging.md at base SHA caa931d8 | repository | 2026-11-27 | high | Hosted test copy, made-up data only |
| SRC-009 | apps/core/buildchecks.py and apps/core/policy.py at base SHA caa931d8 | repository | 2026-11-27 | high | No-fee, no-money-path and scoped-read checks scan all code and templates |
| SRC-010 | apps/farmers/registration.py at base SHA caa931d8 | repository | 2026-11-27 | high | Eligibility: any Kenyan county; broiler limit; flock size required |
| SRC-011 | 14 TikTok images of a 1,500-layer house concept, 30 m x 10 m, from a third-party poultry-farm account, shown by the owner | web | 2026-11-27 | low | Someone else's content: inspiration only, not copied or reproduced, not evidence of farmer needs or of correct design; account handle kept in the lead's dispatch, not repeated here |
| SRC-012 | Lead's dispatch constraints and project CLAUDE.md (made-up data only outside production, no integrations, existing tests unchanged, owner non-technical on a tablet) | document | 2026-11-27 | high | Constraints, not stakeholder wishes |
| SRC-013 | apps/core/switches.py at base SHA caa931d8 | repository | 2026-11-27 | high | Release 1: only group buying on; SMS tips off |
