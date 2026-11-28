# Stakeholders, authority, glossary, sources

> Author: business analyst. Agents may *identify* stakeholders; they never
> speak for them. A capacity with no confirmed human stays visibly unassigned
> and is recorded in MANIFEST.md only through `pex.sh capacity` with a direct
> human receipt. PQ-NN are proposed questions listed in `00-brief.md`; the
> lead assigns Q- ids.

## Stakeholder map
| Stakeholder | Interest | Affected how | Consulted how | Represented by |
| --- | --- | --- | --- | --- |
| Farmers in Kenya using the planner page, not signed in | unknown: not yet asked; komy reports farmers ask weekly (SRC-006, Q-014) | Primary users; enter land size, money and other inputs; receive a preliminary plan, then a final design and roadmap after confirming; act on it at their own risk under the warning (SRC-001, SRC-002) | not yet | unassigned (komy speaks as product-owner, not as a farmer) |
| komy as operator, rule owner and support contact | stated by komy (SRC-001, SRC-002) | Runs the service, pays its running cost (Q-012), owns the plan rules (Q-002), answers farmers when a plan is wrong or fails | interview (lead session) | komy |
| Builders and contractors (fundis) who build from a plan | unknown | Read and build from plans; structural detail depends on Q-009 | not yet | unassigned |
| Workers and family on farms built from plans | unknown | Work inside the structures; affected if a structure, ventilation or layout fails (Q-009) | not yet | unassigned |
| Neighbours of farms built from plans | unknown | Affected by siting, manure and smell (SRC-005); rules open (Q-004) | not yet | unassigned |
| Birds housed under a plan (welfare) | not applicable: represented through rules | Density, ventilation and water needs set by plan rules (Q-002) | not applicable | unassigned (no welfare specialist named) |
| Registered vets and para-professionals | unknown | The existing tip rule refers health problems to them; whether the roadmap does too is open (SRC-013, Q-011) | not yet | unassigned |
| Building, livestock-housing and veterinary specialists who would check plan rules | unknown | A qualified Kenyan livestock officer or vet writes or checks the fixed rules once; a qualified fundi or quantity surveyor checks the materials rules once; komy approves (Q-002, Q-031) | not yet | unassigned (not yet named) |
| Legal reviewer for the warning and data handling | unknown | A Kenyan lawyer checks the warning wording once before launch (Q-004); data handling review open (Q-016) | not yet | unassigned (not yet named) |
| Kenyan authorities for building approval, environment, livestock and data protection | not applicable: regulators, not consulted | May require approvals or set rules plans must respect (Q-004) | not applicable | not applicable |
| AI service provider (Anthropic's Claude, Q-007) | not applicable: an outside service, not consulted | Receives farmer inputs (no name, no phone, county only) to write plans and roadmaps around checked numbers (Q-007, Q-008) | not applicable | not applicable |
| Third-party creator of the 14 TikTok reference images | not applicable: not consulted | Owns the images komy used as inspiration; never reproduced (SRC-007) | not applicable | not applicable |
| Registered group-buying farmers, helpers, suppliers and pick-up points | unknown | Must not be affected; their pages, SMS and rules stay as they are (SRC-001) | not yet | unassigned |
| Building team (planner, builder, reviewer, tester agents) | receive an approved packet | Execute the Now slice later; handoff refused while sensitive work is fail-closed (`pex.config`) | through the execution handoff | komy as delivery-rep |

## Decision rights
| Capacity | Decision scope | Human | Authority confirmed |
| --- | --- | --- | --- |
| sponsor | whether the planner is worth doing, priority, go/no-go, running-cost budget (Q-012), profile | komy | user-turn:2026-11-27/"for this I-002 too, as for I-001 confirmed" (SRC-003) |
| product-owner | scope, plan contents, inputs collected, requirement and slice approval, handoff authorization | komy | same receipt (SRC-003) |
| architect | system boundaries and technology choices, including any AI provider at Gate 3 | komy | same receipt (SRC-003) |
| data-owner | which farmer inputs may be collected, kept, sent to an AI service, and for how long (Q-003, Q-007, Q-010) | komy | same receipt (SRC-003) |
| risk-owner | whether remaining safety, legal and wrong-plan risks are acceptable (Q-004, Q-009) | komy | same receipt (SRC-003) |
| delivery-rep | whether slices are feasible to execute | komy | same receipt (SRC-003) |

Data handling policy: project defaults confirmed by komy for I-002 (SRC-004):
allowed provider anthropic; prohibited content secrets, credentials,
personal data, payment data and confidential-marked; no compliance framework
named. No specialist consultation is recorded.

## Glossary
| Term | Meaning | Source |
| --- | --- | --- |
| Farm planner | The free public AI page where a farmer enters what he has and receives a plan | SRC-001 |
| Farmer inputs | What the farmer enters: the area he can build on, his money, exactly: land size, county, budget band, target number of layers, water source and power; fixed choices and numbers only (Q-021, Q-032) | SRC-001 |
| Preliminary plan | The first, rough design and plan shown after the farmer enters his inputs | SRC-002 |
| Confirm | The farmer saying yes to his preliminary plan so the final design can follow; he returns by his private link (Q-010) | SRC-002, SRC-017 |
| Final design | The fuller design prepared after the farmer confirms; a printable layout drawing with sizes, a materials list and the full roadmap, no prices (Q-005) | SRC-002 |
| Roadmap | The step-by-step path to start, prepared by AI; follows the SMS tips rule (Q-011) | SRC-001 |
| Warning | The message on every plan: the platform is "not responsible for any failures in the implementation"; wording fixed by Q-004 in English and Swahili, checked once by a Kenyan lawyer before launch | SRC-002 |
| Plan rules | Checked facts a plan must respect (house sizes, bird densities, feed, water, materials quantities); checked by a livestock officer or vet and a fundi or quantity surveyor, approved by komy | SRC-019, SRC-021 (Q-002, Q-031) |
| Structural parts | Parts of a building that carry weight: foundations, posts, roof, walls; plans do not design them (Q-009) | SRC-017 |
| Biosecurity entry | The controlled way into a poultry house that keeps disease out, named in earlier framing | SRC-005 |
| Fundi | A local builder or craftsman | SRC-005 |
| Layer, broiler, kienyeji | Egg-laying hens, meat chickens, and improved indigenous chickens; the planner covers layers only at first (Q-006) | SRC-011, SRC-019 |
| AI service | An outside computer service that writes text from what it is given; here Anthropic's Claude only, explaining numbers set by checked rules (Q-007, Q-008) | SRC-017 |
| Add-on | New pages beside the existing platform; nothing existing changes | SRC-001 |
| Group buying | The existing SMS-first service where helpers place joint orders of feed and other items for farmers | SRC-009 |
| Made-up data | Invented people, numbers and farms used in every copy except production | SRC-008, SRC-009 |
| Profile | How much human interaction the planning gates need: routine, standard or sensitive; the sponsor sets it | Toolkit SYSTEM.md |
| Private link | A web address given only to the farmer that opens his plan without signing in; works until 30 days after the last visit | SRC-017 (Q-010) |
| Monthly cap | The most komy pays for the AI in a month, KES 5,000; at the cap the planner pauses until next month | SRC-017 (Q-012) |
| Structure note | The clear note on every plan to have the structure designed and checked by a qualified fundi or engineer | SRC-017 (Q-009) |
| Budget band | One of three money ranges the farmer picks (under KES 200,000; KES 200,000 to 500,000; over KES 500,000) that shapes the suggested flock size; no prices shown | SRC-021 (Q-032) |
| Fail-closed | Project setting under which a sensitive initiative cannot be handed to the building team until the project enables it | `.discovery/pex.config` |

## Source register
| Source | Title | Type | Date | Confidence | Notes |
| --- | --- | --- | --- | --- | --- |
| SRC-001 | Owner's idea for I-002 (user-turn "what i need to do about the design of the poultry is to have a AI service"), as restated in MANIFEST.md Latest-handoff and the lead's dispatch: farmer adds area, money and other inputs; AI prepares design, plan and full roadmap; free public web page, any farmer in Kenya, add-on, group buying unchanged | interview | 2026-11-27 | high | Restated by the lead; read back to the owner per MANIFEST transition log |
| SRC-002 | Q-001 answer: "preliminary then once confirmed by the farmer a final design / 3. Fuller and add warning message we are not responsible for any failures in the implementation" | interview | 2026-11-27 | high | MANIFEST.md Questions |
| SRC-003 | Capacities receipt for I-002: "for this I-002 too, as for I-001 confirmed" | interview | 2026-11-27 | high | MANIFEST.md Capacities |
| SRC-004 | Data handling policy receipt: "I-002 same defaults" | interview | 2026-11-27 | high | MANIFEST.md Data handling policy; governs planning artifacts and model use |
| SRC-005 | I-001 drafts, "Moved to I-002" sections of `00-brief.md` and `01-stakeholders.md`, and the sponsor's split recorded there (I-001 SRC-014) | document | 2026-11-27 | medium | Earlier analyst framing; plan-content list (house, stores, water, manure shed, biosecurity entry, cages, ventilation, dimensioned floor plan) came from the original idea, not re-confirmed for I-002 |
| SRC-006 | I-001 Q-006 answer "Farmers ask me weekly", given before the split to "who struggles today without such plans" (I-001 SRC-015) | interview | 2026-11-27 | medium | No count, no topic list (Q-014) |
| SRC-007 | 14 TikTok images of a 1,500-layer house concept, 30 m x 10 m, from a third-party poultry-farm account, shown by the owner (I-001 SRC-011) | web | 2026-11-27 | low | Inspiration only; third-party content; never copied or reproduced; not a source of plan rules; account handle not repeated here |
| SRC-008 | Lead's dispatch constraints and project CLAUDE.md: made-up data only outside production, no real personal data, no SMS-provider, payment, credit-bureau or messaging-app integration, existing tests unchanged unless a packet allows it, owner non-technical on a tablet | document | 2026-11-27 | high | Constraints, not stakeholder wishes |
| SRC-009 | README.md and docs/execution-plan.md at base SHA caa931d8: stack, worker, stand-ins, environments, launch preconditions LP-1 to LP-11, 100 KB report-only budget | repository | 2026-11-27 | high | Plan of an earlier initiative; binds the existing platform |
| SRC-010 | apps/core/buildchecks.py at base SHA caa931d8: policy-module reads, no-fee words, money-path and messaging-app words, bilingual SMS catalogue | repository | 2026-11-27 | high | Checks scan all code and templates |
| SRC-011 | apps/farmers/models.py and registration.py at base SHA caa931d8: farmer fields (county, location, segment broiler/layer/kienyeji, flock size, language, retain-until), notice versions with lawful basis, 500-bird broiler pilot limit | repository | 2026-11-27 | high | Group-buying registration, not the planner |
| SRC-012 | config/urls.py, apps/web/urls.py, config/settings/base.py and the file tree at base SHA caa931d8: public routes (front, sign-in, terms, health, SMS webhook), everything else behind sign-in, 14-day session cookie; no planner, plan or design feature | repository | 2026-11-27 | high | |
| SRC-013 | apps/academy/services.py at base SHA caa931d8: tip content rule "General husbandry only: no medicine, vaccine product, dose or diagnosis, and health problems are referred to a registered vet or para-professional" | repository | 2026-11-27 | high | Binds SMS tips; binding on the planner is open (Q-011) |
| SRC-014 | apps/privacy (rights, deletion, retention, support) and apps/core/retention.py at base SHA caa931d8 | repository | 2026-11-27 | high | Existing privacy regime for registered parties |
| SRC-015 | requirements.txt and a search of apps and config at base SHA caa931d8 for AI libraries and outbound web clients | repository | 2026-11-27 | high | Dependencies: Django, django-otp, gunicorn, psycopg, pytest, pytest-django, qrcode; no AI or outbound web client found |
| SRC-016 | Profile and framing receipt for I-002: "Sensitive. Yes" (profile sensitive, triggers safety, customer-data, compliance, security-privacy; problem worth planning further) | interview | 2026-11-27 | high | MANIFEST.md Profile |
| SRC-017 | Answers "a, yes I-002 too" to Q-003, Q-007, Q-008, Q-009, Q-010 and Q-012: private link, no name or phone, deleted after 30 days; Anthropic's Claude only, county only; checked rules set the numbers, AI explains; layout and sizes only plus a structure-check note; komy pays, KES 5,000 a month cap, planner pauses with a polite message | interview | 2026-11-28 | high | MANIFEST.md Questions; "all suggestions" style answer, read-back advisable at Gate 2 approval |
| SRC-018 | I-001 Q-030 and Q-052 answers: blog and academy built inside the main platform as a new menu tab, one website, public only at launch; komy runs it; existing pages, texts and SMS rules unchanged | interview | 2026-11-28 | high | I-001 MANIFEST.md; binds I-001 only; planner placement open (Q-019) |
| SRC-019 | Answers "Q-063 suggestion, I-002 all suggestions" to Q-002 (livestock officer or vet writes or checks the rules once, komy approves), Q-004 (warning wording in English and Swahili, Kenyan lawyer checks once before launch), Q-006 (layers only at first), Q-011 (roadmap follows the SMS tips rule; may say "plan your vaccinations with a vet"), Q-019 (inside the main platform as a tab, one website, same sign-in and backups) | interview | 2026-11-28 | high | MANIFEST.md Questions; "all suggestions" style answer, read-back advisable at Gate 2 approval |
| SRC-020 | Answers "Q-064 suggestions, I-002 all suggestions" to Q-005 (final design adds a printable layout drawing with sizes, a materials list and the full roadmap; no prices), Q-013 (20 final designs a month within 3 months of launch), Q-020 (polite "The planner is busy, please try again later"; nothing that failed the check shown), Q-021 (no free-text box; fixed choices and numbers only), Q-022 (30 days from the farmer's last visit), Q-029 ("Farm planner" link on the public front page for everyone; tab for every signed-in role) | interview | 2026-11-28 | high | MANIFEST.md Questions; "all suggestions" style answer, read-back advisable at Gate 2 approval; the no-prices answer leaves the money input's use open (Q-032) |
| SRC-021 | Answers "all suggestions (I-002 Q-023, Q-031, Q-032)": Q-023 komy sees only counts and totals, never an individual plan; Q-031 a qualified fundi or quantity surveyor checks the materials-quantity rules once and komy approves, until then "approximate; confirm with your fundi"; Q-032 budget bands (under KES 200,000; KES 200,000-500,000; over KES 500,000) suggest a flock size without prices, form asks only land size, county, budget band, target layers, water source (piped, borehole, rain tank, none), power (mains, solar, none) | interview | 2026-11-28 | high | MANIFEST.md Questions; "all suggestions" style answer, read-back advisable at Gate 2 approval |
