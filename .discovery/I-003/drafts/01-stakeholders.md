# Stakeholders, authority, glossary, sources

> Author: business analyst. Agents may *identify* stakeholders; they never
> speak for them. A capacity with no confirmed human stays visibly unassigned
> and is recorded in MANIFEST.md only through `pex.sh capacity` with a direct
> human receipt. PQ-NN are proposed questions listed in `00-brief.md`
> ("Proposed questions"); the lead assigns Q- ids.

## Stakeholder map
| Stakeholder | Interest | Affected how | Consulted how | Represented by |
| --- | --- | --- | --- | --- |
| People looking for a home to rent in Kenya | unknown: not yet asked; komy's own account of the pain (SRC-002) | Primary users; would choose a home from a recent, checked tour instead of travelling to many places (SRC-001); which people, where, and at what budget is unknown (PQ-02) | not yet; no renter consulted | unassigned (komy speaks as product-owner, and from their own experience, not for renters in general) |
| People who list homes for rent (landlords, agents, property managers, caretakers) | unknown | Would supply listings and possibly tours; their part is unknown (PQ-06); data subjects of any account or contact data (PQ-07) | not yet | unassigned |
| Whoever films and checks the tours | unknown | Makes the tour "recent" and "checked"; who this is is unknown (PQ-03, PQ-06) | not yet | unassigned |
| People living in a home when it is filmed (current tenants and household) | unknown | Data subjects: their home, belongings and possibly faces could appear in a tour (SRC-001; PQ-14) | not yet | unassigned |
| Neighbours of filmed homes | unknown | May appear in outdoor footage or be affected by an exact location being shown (PQ-14) | not yet | unassigned |
| People looking for a home to rent in Qatar, and listers there | unknown | Later users (SRC-001); in or out of this initiative is PQ-04 | not yet | unassigned |
| komy as operator, payer and support contact | stated by komy as owner (SRC-001) | Runs the service and answers users, as far as is known; budget and staffing unknown (PQ-12) | interview (lead session) | komy |
| Payment providers | not applicable unless money passes through the app (PQ-05) | Would carry deposits, rent or fees if in scope | not applicable | not applicable |
| Regulators in Kenya (and Qatar if in scope) for data protection, property agents, and filming | not applicable: regulators, not consulted | May set rules the service must follow; which rules is unknown and needs research (RN-04, RN-05) | not applicable | not applicable |
| Human legal or privacy specialist | not yet named | Would check the rules before launch if komy requires it (PQ-15) | not yet | unassigned |
| Outside services named as research leads (SRC-006) | not applicable: possible competitors or tools, not consulted | Unverified; research leads only (RN-03) | not applicable | not applicable |
| Building team (planner, builder, reviewer, tester agents) | receive an approved packet | Execute the Now slice later | through the execution handoff | komy as delivery-rep |

## Decision rights
| Capacity | Decision scope | Human | Authority confirmed |
| --- | --- | --- | --- |
| sponsor | whether this is worth doing, priority, go/no-go, profile, Qatar timing (PQ-04), budget (PQ-12) | komy | user-turn:2026-12-18/"Yes. Both." (SRC-003) |
| product-owner | scope (PQ-01), users (PQ-02), what "checked" means (PQ-03), requirement and slice approval, handoff authorization | komy | same receipt (SRC-003) |
| architect | system boundaries and technology choices, including app form, tour format and any AI, at Gate 3 | komy | same receipt (SRC-003) |
| data-owner | what data about renters, listers and people in filmed homes may be collected, kept and used (PQ-07, PQ-14) | komy | same receipt (SRC-003) |
| risk-owner | whether remaining privacy, scam, legal and wrong-tour risks are acceptable (PQ-11, PQ-15) | komy | same receipt (SRC-003) |
| delivery-rep | whether slices are feasible to execute | komy | same receipt (SRC-003) |

Data handling policy: project defaults confirmed by komy for I-003 (SRC-004):
allowed provider anthropic; prohibited content secrets, credentials, personal
data, payment data and confidential-marked; no compliance framework named. No
specialist consultation is recorded; whether one is required is PQ-15.

## Glossary
| Term | Meaning | Source |
| --- | --- | --- |
| Renter | A person looking for a home to rent; who exactly is PQ-02 | SRC-001 |
| Listing | A home offered for rent in the app; what it contains beyond its tour is unknown | SRC-001 |
| Lister | Whoever puts a listing in the app (landlord, agent, or other); unknown, PQ-06 | analyst term, to confirm (PQ-06) |
| Tour | A video or 3D walk-through of the inside of a home; every listing has one | SRC-001 |
| 3D tour | A tour the renter can move around in rather than only watch; exact meaning to komy unknown, form decided at Gate 3 | SRC-001 |
| Recent | How new a tour must be; number of days unknown (PQ-03) | SRC-001 |
| Checked | Confirmed true by someone before it is shown; by whom and for what is unknown (PQ-03) | SRC-001 |
| Viewing | Travelling to see a home in person | SRC-002 |
| Super app | komy's earlier wording for a wider service (search, buy, rent, manage, services); not the confirmed scope | SRC-005 |

## Source register
| Source | Title | Type | Date | Confidence | Notes |
| --- | --- | --- | --- | --- | --- |
| SRC-001 | Requester's confirmation of the restated idea, Kenya first then Qatar, own project (MANIFEST.md transition log and Latest-handoff, user-turn:2026-12-18) | interview | 2026-12-18 | high | Direct human receipt for the idea; "really a disaster" is komy's opinion, low confidence as evidence of the problem |
| SRC-002 | komy's account of their own house hunt, from a voice conversation, as summarized by the lead in the Gate 1 dispatch | interview | 2026-12-18 | low | One person's experience, relayed second-hand as a summary, not a receipt; place and date unknown (PQ-08); not verified |
| SRC-003 | komy holds all six capacities (MANIFEST.md Capacities, user-turn:2026-12-18/"Yes. Both.") | interview | 2026-12-18 | high | Direct human receipt |
| SRC-004 | Data handling policy confirmed (MANIFEST.md Policy-receipt, user-turn:2026-12-18/"Yes. Both.") | interview | 2026-12-18 | high | Direct human receipt |
| SRC-005 | komy's earlier "real estate super app" framing (search, buy, rent, manage, services), as reported by the lead | interview | 2026-12-18 | medium | Superseded in scope by SRC-001; whether any part returns is PQ-01 |
| SRC-006 | Names mentioned by a voice assistant: Property Finder Qatar, Qatar VR Home, Matterport, Zillow, Bayut 3D tours, WhatsApp live video viewing | tool-output | 2026-12-18 | low | Machine-generated, unverified; research leads only (RN-03), never evidence; possible vendor and competitor bias |

No `evidence/SRC-*.md` files exist yet; these entries register lead-session
records. The researcher writes evidence files if research is dispatched.
