# Stakeholders, authority, glossary, sources

> Author: business analyst. Agents may *identify* stakeholders; they never
> speak for them. A capacity with no confirmed human stays visibly unassigned
> and is recorded in MANIFEST.md only through `pex.sh capacity` with a direct
> human receipt. Q- ids are recorded questions (MANIFEST.md); PQ-NN are new
> proposed questions listed in `02-requirements.md` ("Proposed questions").

## Stakeholder map
| Stakeholder | Interest | Affected how | Consulted how | Represented by |
| --- | --- | --- | --- | --- |
| Renters in Kenya: anyone, anywhere in Kenya (Q-002) | unknown: not yet asked; komy's own account of the pain (SRC-002) | Primary users; browse without an account, open an account and pay a reservation fee to hold a home for 3 days (Q-007, Q-005, Q-017); data subjects of their accounts | not yet; no renter consulted | unassigned (komy speaks as product-owner, not for renters in general) |
| Renters in Qatar | unknown | Users of the separate Qatar build (Q-004); who they are is unknown (PQ-22) | not yet | unassigned |
| Landlords in Kenya and Qatar | unknown | Sign up with phone and ID, pay to list, film the tour, receive the reservation fee (Q-003, Q-005, Q-007, Q-017); data subjects of ID and property details, which Kenyan law may treat as sensitive (SRC-008) | not yet; no landlord consulted | unassigned |
| Agents, property managers, caretakers | unknown | May or may not be allowed to list or film (Q-006, open) | not yet | unassigned |
| Whoever does the "we check" match check | unknown | Confirms the home really matches the video (Q-003); who and how is unknown (PQ-19) | not yet | unassigned |
| People living in a home when it is filmed (current tenants and household) | unknown | Data subjects: their home, belongings and possibly faces could appear in a tour or live video viewing (Q-003, Q-018 items 1 and 5); what happens is open (Q-014) | not yet | unassigned |
| Neighbours of filmed homes | unknown | May appear in the street and neighbourhood clip (Q-018 item 6); Kenyan data protection decisions have treated filming of neighbours as personal data processing (SRC-008, low) | not yet | unassigned |
| Past tenants who write reviews | unknown | Contributors and data subjects of past-tenant reviews (Q-018 item 9); who may review is unknown (PQ-26) | not yet | unassigned |
| People a renter shares a shortlist with (family, friends) | unknown | Receive shared homes (Q-018 item 13) | not yet | unassigned |
| komy as operator, payer and support contact | stated by komy as owner (SRC-001) | Runs the service, answers users and settles fee disputes, as far as is known; budget and staffing unknown (Q-012) | interview (lead session) | komy |
| Payment providers | carry money for the app | Now affected: landlords' listing fees and renters' reservation fees pass through the app (Q-005); which provider is a Gate 3 choice | not applicable until Gate 3 | not applicable |
| Kenyan regulators: data protection office, Estate Agents Registration Board, Central Bank of Kenya, consumer protection | not applicable: regulators, not consulted | May set rules the Kenya build must follow; points found are low confidence and unconfirmed (SRC-008) | not applicable | not applicable |
| Qatari regulators (data protection, real estate, payments, consumer protection) | not applicable: regulators, not consulted | May set rules the Qatar build must follow; not yet researched (RN-05); SRC-007 mentions a real estate regulator's app listing licensed participants and a Ministry of Interior scam alert | not applicable | not applicable |
| Human legal or privacy specialist (Kenya, Qatar) | not yet named | Would confirm the open legal points before launch if komy requires it (Q-015; SRC-008 lists six points) | not yet | unassigned |
| Competing platforms (SRC-007) | not applicable: competitors, not consulted | Set renters' expectations; none found checks that a landlord's video matches the home | not applicable | not applicable |
| Building team (planner, builder, reviewer, tester agents) | receive an approved packet | Execute slices later, in two separate repositories (Q-004) | through the execution handoff | komy as delivery-rep |

## Decision rights
| Capacity | Decision scope | Human | Authority confirmed |
| --- | --- | --- | --- |
| sponsor | whether this is worth doing, priority, go/no-go, profile, fee amounts (PQ-21), Qatar differences (PQ-22), budget (Q-012) | komy | user-turn:2026-12-18/"Yes. Both." (SRC-003) |
| product-owner | scope, users, what "checked" means and who checks (PQ-19), who may list (Q-006), features (Q-018), requirement and slice approval, handoff authorization | komy | same receipt (SRC-003) |
| architect | system boundaries and technology choices, including tour format, payment route and any AI, at Gate 3 | komy | same receipt (SRC-003) |
| data-owner | what data about renters, landlords, occupants, neighbours and reviewers may be collected, kept and used (Q-014, PQ-24) | komy | same receipt (SRC-003) |
| risk-owner | whether remaining scam, privacy, payment, estate-agent and Qatar-unknown risks are acceptable (Q-015) | komy | same receipt (SRC-003) |
| delivery-rep | whether slices are feasible to execute | komy | same receipt (SRC-003) |

Data handling policy: project defaults confirmed by komy for I-003 (SRC-004):
allowed provider anthropic; prohibited content secrets, credentials, personal
data, payment data and confidential-marked; no compliance framework named. No
specialist consultation is recorded; whether one is required is Q-015.

## Glossary
| Term | Meaning | Source |
| --- | --- | --- |
| Renter | A person looking for a home to rent; in Kenya anyone, anywhere (Q-002) | SRC-001, SRC-009 |
| Landlord | The person who lists a home, films its tour and receives the reservation fee; signs up with phone and ID | SRC-010 (Q-003, Q-005, Q-007) |
| Lister | Whoever may put a listing in the app; landlords today, others open (Q-006) | analyst term |
| Listing | A home offered for rent in the app, with its tour, area measurements and the other details in `02-requirements.md` | SRC-001, SRC-010 (Q-018) |
| Tour | A video of the home, about 5 minutes long, filmed by the landlord in the app | SRC-010 (Q-003, Q-018 item 1) |
| Checked | "We" confirmed that the home really matches the video; who and how is PQ-19 | SRC-010 (Q-003) |
| Recent | A tour counts as recent until the home is rented | SRC-010 (Q-016) |
| Area measurements | The size of each area of the home: each room, hall, kitchen, living room and so on; how measured is PQ-23 | SRC-010 (Q-018) |
| Listing fee | What a landlord pays to list a home; amount unknown (PQ-21) | SRC-010 (Q-005) |
| Reservation fee | A small amount a renter pays to hold a home; counts toward the first rent and is paid to the landlord; refunded except when the renter changes their mind; amount unknown (PQ-21) | SRC-009, SRC-010 (Q-001, Q-005, Q-017) |
| Hold | The 3 days a reserved home is kept for the renter | SRC-010 (Q-017) |
| Mismatch | The home in reality is worse than, or different from, its tour or listing | SRC-010 (Q-011, Q-018 item 12) |
| Verified landlord badge | A mark on listings whose landlord passed the ID check; what it requires is PQ-19 | SRC-010 (Q-018 item 2) |
| Viewing | Travelling to see a home in person | SRC-002 |
| Kenya build, Qatar build | The two separate repositories komy wants, one per country | SRC-009 (Q-004) |

## Source register
| Source | Title | Type | Date | Confidence | Notes |
| --- | --- | --- | --- | --- | --- |
| SRC-001 | Requester's confirmation of the restated idea, Kenya first then Qatar, own project (MANIFEST.md transition log and Latest-handoff, user-turn:2026-12-18) | interview | 2026-12-18 | high | Direct human receipt for the idea; "really a disaster" is komy's opinion, low confidence as evidence of the problem |
| SRC-002 | komy's account of their own house hunt, from a voice conversation, as summarized by the lead in the Gate 1 dispatch | interview | 2026-12-18 | low | One person's experience, relayed as a summary; place and date unknown (Q-008). Not to be confused with the withdrawn file evidence/SRC-002.md, whose content moved to SRC-008 |
| SRC-003 | komy holds all six capacities (MANIFEST.md Capacities, user-turn:2026-12-18/"Yes. Both.") | interview | 2026-12-18 | high | Direct human receipt |
| SRC-004 | Data handling policy confirmed (MANIFEST.md Policy-receipt, user-turn:2026-12-18/"Yes. Both.") | interview | 2026-12-18 | high | Direct human receipt |
| SRC-005 | komy's earlier "real estate super app" framing (search, buy, rent, manage, services), as reported by the lead | interview | 2026-12-18 | medium | Superseded by Q-001 (renting and reserving only) |
| SRC-006 | Names mentioned by a voice assistant: Property Finder Qatar, Qatar VR Home, Matterport, Zillow, Bayut 3D tours, WhatsApp live video viewing | tool-output | 2026-12-18 | low | Research leads only; checked by SRC-007 ("Qatar VR Home" not found; Bayut not found in Qatar) |
| SRC-007 | evidence/SRC-007.md: rental platforms in Kenya and Qatar, remote-decision features, listing verification, scams | web | 2026-12-19 | medium (scams are common; Property Finder Verified badge); low (feature lists, company figures) | Snippets only, pages not read in full; vendor bias noted. Records the conflict that consumer advice says never pay before viewing |
| SRC-008 | evidence/SRC-008.md: Kenyan laws likely to apply (data protection, filming, estate agents, payments, consumer protection) | web | 2026-12-19 | low | Search snippets only; primary legal texts not opened; laws changing; not legal advice. Points are treated as constraints and risks for a specialist, not settled law |
| SRC-009 | komy's answers of 2026-12-18 recorded in MANIFEST.md Questions: Q-001 (renting and reserving only), Q-002 (anyone, anywhere in Kenya), Q-004 (plan and build both countries, two repositories), first part of Q-005 | interview | 2026-12-18 | high | Direct human receipts in the register |
| SRC-010 | komy's answers of 2026-12-19 recorded in MANIFEST.md Questions: Q-003, rest of Q-005, Q-007, Q-009, Q-011, Q-016, Q-017, Q-018 | interview | 2026-12-19 | high | Direct human receipts; Q-009 and Q-017 share the receipt "End of 2027, 3 days" |
| SRC-011 | Profile `sensitive` and framing confirmed (MANIFEST.md Profile-receipt and Framing-receipt, user-turn:2026-12-19/"Yes to both") | interview | 2026-12-19 | high | Direct human receipt |

`evidence/SRC-002.md` is a withdrawn, misnumbered notice and is not a source.
