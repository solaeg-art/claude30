# Stakeholders, authority, glossary, sources

> Author: business analyst. Agents may *identify* stakeholders; they never
> speak for them. A capacity with no confirmed human stays visibly unassigned
> and is recorded in MANIFEST.md only through `pex.sh capacity` with a direct
> human receipt. Q- ids are recorded questions (MANIFEST.md); PQ-NN are new
> proposed questions listed in `02-requirements.md` ("Proposed questions").

## Stakeholder map
| Stakeholder | Interest | Affected how | Consulted how | Represented by |
| --- | --- | --- | --- | --- |
| Renters in Kenya: anyone, anywhere in Kenya (Q-002) | unknown: not yet asked; komy's own account of the pain (SRC-002) | Primary users; browse without an account, open an account with name and phone (no ID) and pay a reservation fee, a share of the monthly rent, to hold a home for 3 days (Q-007, Q-017, Q-021, Q-024); do the match check at the viewing for rewards (Q-019); take and keep move-in photos (Q-025); data subjects of their accounts | not yet; no renter consulted | unassigned (komy speaks as product-owner, not for renters in general) |
| Renters in Qatar: anyone in Qatar (Q-022) | unknown | Same as Kenyan renters, in the separate Qatar build (Q-004, Q-022) | not yet | unassigned |
| Landlords in Kenya and Qatar | unknown | Sign up with phone and ID, show proof of owning the building for the badge, pay a monthly subscription when they list themselves, film and measure the home in the app, confirm viewing times within 12 hours, receive the reservation fee directly, attach a contract shown to renters before paying (Q-005, Q-007, Q-021, Q-023, Q-025, Q-031, Q-034, Q-039, Q-041); when an agent or caretaker lists, have their own account, whose ID the approver checks, and approve each listing, which counts as agreement to the ownership proof uploaded for them (Q-040, Q-049); get the fee only when both sides sign the contract after a match (Q-044); get strikes that expire after 12 months, removed at 3 or at once for forged documents, no re-registration with the same ID (Q-039, Q-042, Q-052); data subjects of ID and property details, which Kenyan law may treat as sensitive (SRC-008), including proofs uploaded by others | not yet; no landlord consulted | unassigned |
| Agents and caretakers acting for landlords | unknown | May list and film for the landlord (Q-006); must show proof to list: agents an estate-agent licence (Q-031), caretakers a signed letter from the landlord plus the landlord's proof of owning the building (Q-032); pay one subscription per lister account (Q-034); never receive the reservation fee (Q-040); get their own strike for a confirmed mismatch on a home they listed, with the same expiry, removal and no re-registration rules (Q-052); data subjects of their ID, licence and letter | not yet | unassigned |
| Registration approver (a person in komy's team) | unknown | Approves or refuses new listers within 2 working days, also checking the landlord's own ID when an agent or caretaker lists; the only person who may open lister IDs (Q-024, Q-045, Q-049); decides removal for forged documents (Q-052) | not yet; person not named | unassigned |
| Backup approver (one named person in komy's team) | unknown | May approve registrations and open IDs when the approver is away (Q-045); checks the approver's forgery removals (Q-052) | not yet; person not named | unassigned |
| App support team (komy's team) | unknown | Settles disagreements over reservation fees and mismatches (Q-020); checks mismatch alerts within 24 hours (Q-042); decides other disagreements within 48 hours, or the renter is refunded (Q-045); answers requests to see, correct or delete data within 14 days (Q-049) | not yet; people not named | unassigned |
| Licensed payment provider | carries and holds money for the app | Holds renters' reservation fees until the outcome is clear, then pays the landlord or refunds the renter (Q-039); which provider is a Gate 3 choice | not applicable until Gate 3 | not applicable |
| Tenants living in a home when it is filmed | unknown | Data subjects: home and belongings appear in the tour; filming only when they are absent and after they confirm permission in the app with a code sent to their phone, which makes their phone number data the app holds; withdrawing permission removes the tour within 24 hours (Q-014, Q-049); live viewings of occupied homes are open (Q-036); how they withdraw and how long their record is kept (Q-055) | not yet | unassigned |
| Neighbours of filmed homes | unknown | May appear in the street and neighbourhood clip (Q-018 item 6); Kenyan data protection decisions have treated filming of neighbours as personal data processing (SRC-008, low); open (Q-036) | not yet | unassigned |
| Past tenants who write reviews | unknown | Contributors and data subjects of past-tenant reviews (Q-018 item 9); who may review is unknown (Q-026) | not yet | unassigned |
| People a renter shares a shortlist with (family, friends) | unknown | Receive shared homes (Q-018 item 13) | not yet | unassigned |
| komy as operator and payer | stated by komy as owner (SRC-001) | Runs the service with a team (registration approver, support team); budget and staffing unknown (Q-012) | interview (lead session) | komy |
| Payment providers | carry money for the app | Landlords' subscriptions and renters' reservation fees and refunds pass through the app (Q-005, Q-020, Q-021); which provider is a Gate 3 choice | not applicable until Gate 3 | not applicable |
| Kenyan regulators: data protection office, Estate Agents Registration Board, Central Bank of Kenya, consumer protection | not applicable: regulators, not consulted | May set rules the Kenya build must follow; points found are low confidence and unconfirmed (SRC-008) | not applicable | not applicable |
| Qatari regulators (data protection, real estate, payments, consumer protection) | not applicable: regulators, not consulted | May set rules the Qatar build must follow; not yet researched (RN-05); SRC-007 mentions a real estate regulator's app listing licensed participants and a Ministry of Interior scam alert | not applicable | not applicable |
| Human legal or privacy specialist (Kenya, Qatar) | not yet named | Would confirm the open legal points before launch, including the Claude-drafted generic contract (RISK-016), if komy requires it (Q-015; SRC-008 lists six points) | not yet | unassigned |
| Competing platforms (SRC-007) | not applicable: competitors, not consulted | Set renters' expectations; none found checks that a landlord's video matches the home | not applicable | not applicable |
| Building team (planner, builder, reviewer, tester agents) | receive an approved packet | Execute slices later, in two separate repositories (Q-004) | through the execution handoff | komy as delivery-rep |

## Decision rights
| Capacity | Decision scope | Human | Authority confirmed |
| --- | --- | --- | --- |
| sponsor | whether this is worth doing, priority, go/no-go, profile, fee amounts (Q-030), budget (Q-012) | komy | user-turn:2026-12-18/"Yes. Both." (SRC-003) |
| product-owner | scope, users, who checks (Q-019), who may list (Q-006, Q-032), features (Q-018), requirement and slice approval, handoff authorization | komy | same receipt (SRC-003) |
| architect | system boundaries and technology choices, including tour format, camera measurement method, payment route and any AI, at Gate 3 | komy | same receipt (SRC-003) |
| data-owner | what data about renters, listers, tenants, neighbours and reviewers may be collected, kept and used (Q-014, Q-024, Q-036, Q-038) | komy | same receipt (SRC-003) |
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
| Landlord | The owner who rents out a home; the only one who receives the reservation fee; has their own account with phone and ID and approves each listing an agent or caretaker makes for them | SRC-010 (Q-005, Q-017), SRC-012 (Q-021), SRC-013 (Q-040) |
| Lister | Whoever registers a home in the app: the landlord, or an agent or caretaker acting for the landlord; signs up with phone and ID; each lister account pays one monthly subscription | SRC-012 (Q-006), SRC-013 (Q-034); analyst term |
| Strike | A mark against a landlord for a confirmed mismatch, for refusing to rent after a match, or for not signing the contract within 5 days of a match while the renter signed (Q-054), and against the agent or caretaker who listed a home with a confirmed mismatch; expires after 12 months; 3 strikes and the person is removed | SRC-013 (Q-039, Q-042), SRC-014 (Q-052) |
| Removed | The person's approval is withdrawn, the badge removed and their listings stop being shown; they cannot sign up again with the same ID; happens at 3 strikes or at once for forged documents | SRC-014 (Q-051 R-12, Q-052) |
| Measured by hand | The label on a floor area entered from a tape measurement, where the app camera could not measure it | SRC-014 (Q-050, Q-051) |
| Under review | What a listing shows while the support team checks a mismatch alert (up to 24 hours); new reservations pause | SRC-013 (Q-042) |
| Check-in | The renter's record, with the phone's location, of arriving at a viewing whose time the landlord confirmed in the app | SRC-013 (Q-039) |
| Hold end state | One of the ways a 3-day hold can end, each with a named recipient of the fee (E1 to E17 in `02-requirements.md`; E16 still open) | SRC-013 (Q-039), SRC-014 (Q-044), SRC-015 (Q-054); analyst term |
| Registration approver | The person in komy's team who approves new listers within 2 working days; the only one who may open lister IDs, apart from the backup approver | SRC-012 (Q-024), SRC-014 (Q-045) |
| Backup approver | One named person who may approve registrations and open IDs when the registration approver is away | SRC-014 (Q-045) |
| App support team | komy's team that settles disagreements over fees and mismatches and answers data requests | SRC-012 (Q-020), SRC-014 (Q-045, Q-049) |
| Listing | A home offered for rent in the app, with its tour, area measurements and the other details in `02-requirements.md` | SRC-001, SRC-010 (Q-018) |
| Tour | A video of the home, 3 to 8 minutes long, or up to 12 minutes for a home with more than 4 bedrooms, filmed in the app by the lister while registering the home | SRC-010 (Q-003, Q-018 item 1), SRC-012 (Q-023), SRC-014 (Q-050) |
| Checked | The renter, at the in-person viewing, confirmed that the home matches its tour; no team check happens before the first renter, so a new listing shows "Not yet checked by a renter". This replaces any sense of a team check | SRC-012 (Q-019), refining SRC-010 (Q-003); SRC-014 (Q-046, Q-051) |
| Recent | A tour counts as recent until the home is rented | SRC-010 (Q-016) |
| Area measurements | The floor area, in square metres, of each area the home has (every room including hall, kitchen and living room, every bathroom, every balcony), measured by the app camera, or by tape and labelled "measured by hand" where the phone cannot; each shown floor area within 5% of the real one; odd-shaped rooms measured on their main rectangle, with a note | SRC-010 (Q-018), SRC-012 (Q-023), SRC-014 (Q-048, Q-050, Q-051) |
| Subscription | What each lister account pays each month to list, one per account however many homes; amount and any tiers open (Q-030) | SRC-012 (Q-021), SRC-013 (Q-034) |
| Reservation fee | A share of the monthly rent a renter pays to hold a home; held by a licensed payment provider until the outcome is clear; paid only to the landlord and counted toward the first rent (after a match, only once both sides sign the contract; on change of mind, at once), or refunded within 3 days, depending on how the hold ends (hold end states); share open (Q-030) | SRC-009, SRC-010 (Q-001, Q-005, Q-017), SRC-012 (Q-020, Q-021), SRC-013 (Q-033, Q-039, Q-040), SRC-014 (Q-044) |
| Hold | The 3 days a reserved home is kept for the renter, extended only after a rejected mismatch alert (by the review time) or to a later viewing time the renter accepted | SRC-010 (Q-017), SRC-014 (Q-044) |
| Mismatch | The home in reality is worse than, or different from, its tour or listing, including a measurement more than 5% off | SRC-010 (Q-011, Q-018 item 12), SRC-012 (Q-023) |
| Verified landlord badge | A mark on listings whose lister's ID plus estate-agent licence (agents), proof of owning the building (private landlords), or signed landlord letter plus the landlord's proof of owning the building (caretakers) was approved; every lister needs it to list | SRC-010 (Q-018 item 2), SRC-012 (Q-019, Q-031, Q-032) |
| Generic contract | The app's standard rental contract, drafted by Claude, which a landlord may amend; not legal advice | SRC-012 (Q-025) |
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
| SRC-012 | komy's answers of 2026-12-21 recorded in MANIFEST.md Questions: Q-006, Q-014, Q-019 to Q-025, Q-028, Q-031, Q-032 | interview | 2026-12-21 | high | Direct human receipts; several answers carry the lead's recorded reading (Q-014, Q-019 to Q-024), and the Q-023 unit was not stated; the readings relied on were confirmed by komy in Q-051 (SRC-014) |
| SRC-014 | komy's answers of 2026-12-22 recorded in MANIFEST.md Questions: Q-044 to Q-053, approving the lead's recommendations ("Approve all", second and third batches) | interview | 2026-12-22 | high | Direct human receipts for the lead's written recommendations. Points marked "lawyer to confirm" (Q-049 data request limit, Q-053 deletion records) are komy's working rules, not settled law (Q-015) |
| SRC-015 | komy's answer of 2026-12-22 recorded in MANIFEST.md Questions: Q-054 (5 days to sign after a match and who gets the fee when a signature is missing, E17), approving the lead's recommendation ("Approve"); evidence record `evidence/SRC-015.md` | interview | 2026-12-22 | high | Direct human receipt for the lead's written recommendation. Whether the home stays held during the 5 days is not covered (PQ-56) |
| SRC-013 | komy's answers of 2026-12-22 recorded in MANIFEST.md Questions: Q-033, Q-034, Q-038, Q-039, Q-040, Q-041, Q-042, approving the lead's recommendations ("Approve all") | interview | 2026-12-22 | high | Direct human receipt for the lead's written recommendations; leftovers recorded as Q-043. Some details (for example "possibly tiered", "such as M-Pesa", "lawyer to confirm") are left open, not read as decisions |
| SRC-011 | Profile `sensitive` and framing confirmed (MANIFEST.md Profile-receipt and Framing-receipt, user-turn:2026-12-19/"Yes to both") | interview | 2026-12-19 | high | Direct human receipt |

`evidence/SRC-002.md` is a withdrawn, misnumbered notice and is not a source.
