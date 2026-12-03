# Stakeholders, authority, glossary, sources

> Author: business analyst. Gate 1 framing draft (2026-12-03). Agents may
> *identify* stakeholders; they never speak for them. Nobody below except the
> requester has been consulted, and no column records what a stakeholder
> wants. PQ-NN ids refer to the proposed questions at the end of `00-brief.md`.

## Stakeholder map
| Stakeholder | Interest | Affected how | Consulted how | Represented by |
| --- | --- | --- | --- | --- |
| Requester | Holds every decision capacity; wants a worth-it verdict, mainly for learning, spending at most USD 1,000 before deciding (Q-004) | Bears the cost, effort, and legal accountability of any build | Direct conversation with the lead (Q-001..Q-007, 2026-12-03) | requester |
| Dietitians and nutritionists in small private clinics, Qatar | Would be the main daily users (Q-001, Q-002); licensed by MOPH (SRC-003) | Their record-keeping and planning work would change | not before the verdict: sponsor cannot arrange conversations (Q-007); desk research only | unassigned |
| Dietitians and nutritionists in small private clinics, Kenya | Would be the main daily users (Q-001, Q-002); registered with KNDI (SRC-003) | Their record-keeping and planning work would change | not before the verdict: sponsor cannot arrange conversations (Q-007); desk research only | unassigned |
| Clinic owners or managers, both countries | Would pay (confirmed restated idea); in Kenya also data controllers who must register with the ODPC (SRC-004) | New recurring cost; compliance duties for their own records | not before the verdict: sponsor cannot arrange conversations (Q-007); desk research only | unassigned |
| Clinic front-desk or admin staff | unknown whether they would use it (PQ-08); SRC-003 assumes some clinics have one, unmeasured | Possibly booking, invoicing, or record handling | not yet | unassigned |
| Clinic patients (data subjects) | Their health and nutrition records would be held; health data is a protected category in both countries (SRC-004) | Privacy exposure; possible direct use (PQ-08); possible harm from wrong advice (PQ-07) | not yet | unassigned |
| Parents or guardians of child patients | unknown whether this group exists in target clinics (PQ-09); children's data is a special category in Qatar (SRC-004) | Would act for the patient | not yet | unassigned |
| Qatar Ministry of Public Health (MOPH) | Licenses dietitians and diet centres; issued a directive on in-country hosting of health data (SRC-003, SRC-004) | Could require approvals, enforce hosting, or close a non-compliant centre (SRC-003) | not yet; desk research only | unassigned |
| Qatar personal-data permit authority | Grants permits to process health data under Law No. 13 of 2016; name conflicts across sources (SRC-004) | Permit needed; fines reported up to QAR 5 million | not yet; desk research only | unassigned |
| Kenya Office of the Data Protection Commissioner (ODPC) | Registers data controllers and processors (SRC-004) | Registration of clinics and very likely of the software provider | not yet; desk research only | unassigned |
| Kenya Digital Health Agency | Certifies digital health solutions and custodian of health data under the Digital Health Act 2023 (SRC-004) | Product would very likely need certification and national-exchange onboarding | not yet; desk research only | unassigned |
| Kenya Nutritionists and Dieticians Institute (KNDI) | Registers and licenses nutritionists and dietitians (SRC-003) | May shape professional record standards (unknown) | not yet | unassigned |
| Kenya Pharmacy and Poisons Board | Regulates medical device software (SRC-004) | Relevant only if the product counts as a medical device (PQ-07) | not yet | unassigned |
| Kenya SHA | Named in SRC-004 in connection with provider systems; role for nutrition clinics unknown | unknown | not yet | unassigned |
| Builder, operator, and support for the product | unknown who this is (PQ-04) | Would run separate setups per country if SRC-004's reading holds | not yet | unassigned |
| Payment counterparties | unknown; card-payment limits in both countries and M-Pesa in Kenya noted (SRC-002) | Contract and payment-data exposure | not yet | unassigned |
| Menu Logistics (owner of the reference product) | Hospital-focused clinical dietetics vendor; claims Middle East deployments (SRC-001) | Potential competitor in Qatar; trademark and content boundaries | not yet; desk research SRC-001 | unassigned |
| Existing dietitian-software vendors | Nutrium, Practice Better, Healthie, Carepatron and others serve small practices globally (SRC-002) | Set the price and feature bar a new product meets | not yet; desk research SRC-002 | unassigned |

## Decision rights
| Capacity | Decision scope | Human | Authority confirmed |
| --- | --- | --- | --- |
| sponsor | Whether this is worth doing, priority, go/no-go verdict, profile | requester | user-turn:2026-12-03 I hold all six (MANIFEST Capacities) |
| product-owner | What is in scope, requirement and slice approval, handoff authorization | requester | user-turn:2026-12-03 I hold all six (MANIFEST Capacities) |
| architect | System boundaries and significant technology choices | requester | user-turn:2026-12-03 I hold all six (MANIFEST Capacities) |
| data-owner | What patient and clinic data may be used for, retention, access | requester | user-turn:2026-12-03 I hold all six (MANIFEST Capacities) |
| risk-owner | Whether a remaining risk is acceptable | requester | user-turn:2026-12-03 I hold all six (MANIFEST Capacities) |
| delivery-rep | Whether slices are feasible to execute | requester | user-turn:2026-12-03 I hold all six (MANIFEST Capacities) |

Note for the lead: no capacity is unassigned. SRC-004 states that a human
lawyer is needed in Qatar and in Kenya, and the data-owner and risk-owner
(the requester) have no field background (Q-003). Whether to record a
specialist requirement with `pex.sh specialist require` is the lead's and the
humans' call; PQ-06 asks the timing.

## Glossary
Plain-language glosses written by the analyst for a requester new to the
field, each traced to where the term comes from.

| Term | Meaning | Source |
| --- | --- | --- |
| Small private nutrition clinic | A privately run clinic where a dietitian sees patients about food and nutrition; no kitchen or meal production | requester (Q-001) |
| Dietitian / nutritionist | A health professional who assesses diet and health and plans what a person should eat; licensed by MOPH in Qatar and registered with KNDI in Kenya | SRC-003 |
| RD (registered dietitian) | A dietitian with recognised registration; used in the productivity claim | AI summary; SRC-001 |
| Clinical dietetics | The patient-care side of dietitian work: assessment, nutrition diagnosis, plans, follow-up | SRC-001 |
| Nutrition Care Process (NCP) | A standard four-step method for dietitian care (assess, diagnose, intervene, monitor), set by the US Academy of Nutrition and Dietetics; Menu Logistics is built on it | SRC-001 |
| Food service | The kitchen side: menus, meal ordering, meal production; excluded here | requester (Q-001); SRC-001 |
| Workbench | Software a dietitian uses day to day to record and plan patient care | SRC-001 |
| Length of stay / readmission | Days a patient stays in hospital / returning to hospital soon after leaving; hospital measures | AI summary (unverified); SRC-001 |
| Reimbursement | Money an insurer or payer pays back for care given; in SRC-001 mainly hospital malnutrition coding | AI summary (unverified); SRC-001 |
| Data subject | The person the data is about; here, the clinic's patients | stakeholder-discovery skill |
| Data controller / processor | Controller decides why personal data is used (the clinic); processor handles it on the controller's behalf (very likely the software provider) | SRC-004 |
| Special-nature / sensitive personal data | Legal categories, including health and (in Qatar) children's data, with stricter rules | SRC-004 |
| Data residency | A rule that data must be stored or processed inside a given country | SRC-004 |
| Digital health solution certification (Kenya) | Approval by Kenya's Digital Health Agency that a health facility's software meets national requirements | SRC-004 |
| Software as a medical device | Software regulated like a medical device because it diagnoses or treats; plain record-keeping usually is not | SRC-004 |
| M-Pesa | Mobile-money payment service widely used in Kenya | SRC-002 |
| GCC | Gulf Cooperation Council: six Gulf states, Qatar among them | AI summary |
| Profile / sensitive trigger | Review depth (routine, standard, sensitive) / an objective feature, such as health data, that forces sensitive | SYSTEM.md |
| Worth-it verdict | The sponsor's recorded go or no-go decision on building | requester (confirmed restated idea) |
| Local angle | What would set the product apart: local language, local foods and local payments, rather than a lower price | requester (Q-005) |
| Desk research | Finding facts from published sources only, without talking to clinics; gives lower confidence | requester (Q-007); SRC-002, SRC-003 |

## Source register
| Source | Title | Type | Date | Confidence | Notes |
| --- | --- | --- | --- | --- | --- |
| Requester | Confirmed restated idea, answers Q-001..Q-007, and profile decision | interview | 2026-12-03 | high | Recorded in MANIFEST with receipts; states intent, not market facts |
| AI summary | Third-party AI summary of Menu Logistics benefits, pasted by the requester | document | unknown | low | Origin and incentives unknown; its four benefit claims were checked by SRC-001 and remain unverified; never cited as evidence |
| SRC-001 | Menu Logistics Clinical Dietetic Workbench: offer, audience, price, deployment, outcome claims | web | retrieved 2026-12-03 | low | Primary pages not reachable; search excerpts only; outcome claims are vendor advocacy; company founding facts conflict |
| SRC-002 | Competitor scan: small-clinic dietitian software, prices, languages, Qatar and Kenya availability | web | retrieved 2026-12-03 | medium | Prices conflict between aggregators; review sites earn from vendors; absence of local competitors is an absence-of-results finding |
| SRC-003 | Market size for small private nutrition clinics in Qatar and Kenya | web | retrieved 2026-12-03 | low | Kenya counts conflict (KNDI has an interest in showing scale); clinic counts and revenue ceilings are researcher assumptions |
| SRC-004 | Rules for cloud software holding patient records in Qatar and Kenya | web | retrieved 2026-12-03 | medium | Search excerpts only; Kenya regulation texts may be drafts; Qatar authority naming conflicts; vendor and law-firm incentives to stress strictness; not legal advice |
