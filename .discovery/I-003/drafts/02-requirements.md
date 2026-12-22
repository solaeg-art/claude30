# Requirements

> Author: business analyst. Every graph node is a level-two heading with its
> machine fields on the lines directly below it (no blank line in between).
> `Links` and `Verification` take comma-separated exact ids. Prose mentions do
> not create edges. NFRs are measurable scenarios: `Measure` names a number.
>
> Priorities are proposals for the product-owner (komy) to confirm; komy kept
> all 16 features (Q-018), so features are proposed `must` unless a recorded
> answer says otherwise. Likelihood and impact on risks are analyst estimates.
> Each node carries `Applies-to:` saying which country build it binds (Q-004).
> komy confirmed Qatar gets the same features and fee rules (Q-022), but
> Qatar's laws are not yet researched (RN-05); a node marked "Qatar: pending
> RN-05" may change once they are known. Q- ids are recorded in MANIFEST.md;
> PQ-NN are new questions proposed at the end of this file, awaiting a Q- id.
> komy's answers of 2026-12-21 are cited as SRC-012 and those of 2026-12-22
> (Q-033, Q-034, Q-038 to Q-042) as SRC-013 (see `01-stakeholders.md`).
> Rework pass for review requirements-001 (F-001 to F-012). Where a rule still
> needs komy's decision it is marked **Proposal** or listed under "Readings
> awaiting komy's confirmation" (R-NN) and asked as a proposed question; no
> must-level oracle below rests on an unconfirmed reading without saying so.

## Country applicability
komy plans both countries and wants two separate repositories (Q-004,
CON-001). Every business rule and feature applies to both the Kenya build and
the Qatar build unless a node says otherwise.

| Area | Kenya build | Qatar build |
| --- | --- | --- |
| Who may use it | anyone, anywhere in Kenya (Q-002) | anyone in Qatar (Q-022) |
| Same 16 features and fee rules | yes (Q-018, Q-005, Q-017) | yes (Q-022) |
| Languages | English and Swahili (Q-028) | English and Arabic (Q-028) |
| Fee amounts | share of monthly rent and monthly subscription; amounts open (Q-021, Q-030) | same rule; amounts open (Q-021, Q-030) |
| Personal data rules | Data Protection Act 2019 (CON-002, low to medium confidence) | not researched (RN-05, RISK-010) |
| Misleading claims | Consumer Protection Act 2012 s.12 (CON-003) | not researched (RN-05) |
| Estate agent rules | possible, unconfirmed (RISK-005) | not researched (RN-05) |
| Payment authorisation | possible, unconfirmed (RISK-004) | not researched (RN-05) |
| Breach notice | 72 hours to the regulator, unconfirmed (NFR-004) | not researched (RN-05) |
| Counts toward 50 reservations a month | yes, together with Qatar (Q-022) | yes, together with Kenya (Q-022) |

## Feature coverage
komy kept all 16 candidate features and added measurements for each area
(Q-018). Each maps to a requirement:

| Q-018 item | Feature | Requirement |
| --- | --- | --- |
| 1 | In-app-only filming with date and location stamp | FR-005 |
| 2 | Verified landlord badge | FR-002, FR-024 |
| 3 | Fee held until renter confirms match | FR-021, FR-029, CON-004 |
| 4 | Show-me checklist | FR-006 |
| 5 | Live video viewing in app | FR-018 |
| 6 | Street and neighbourhood clip | FR-007 |
| 7 | Commute check | FR-015 |
| 8 | Living facts (water, power, security, signal) | FR-009 |
| 9 | Past-tenant reviews | FR-014 |
| 10 | Ask-the-home questions | FR-016 |
| 11 | Room sizes from video | FR-013 |
| 12 | Mismatch alert | FR-022, FR-031, FR-033 |
| 13 | Shortlist and share | FR-017 |
| 14 | Fewer wasted viewings for landlords | BR-012 (what the app does for it is Q-027) |
| 15 | Guided listing | FR-004 |
| 16 | Digital contract and move-in photos | FR-023, FR-032 |
| added | Measurements for each area (all rooms, bathrooms, balcony, hall, kitchen, living room) | BR-010, FR-008, FR-013, NFR-005 |

## Current process
Kenya (SRC-007 unless marked; confidence low to medium):

1. A renter finds homes on rental portals (BuyRentKenya, Property24 Kenya,
   Jiji, Reemio) and, heavily, on TikTok, Facebook, Instagram, YouTube and
   WhatsApp groups.
2. Some listings carry pre-recorded virtual tours. Checks found are of the
   agent or seller ("verified agencies", "verified sellers"); no platform was
   found that checks a landlord's video against the real home. One platform
   says it takes its own photos.
3. The renter contacts an agent or landlord, often pays a viewing fee of about
   KSh 1,500 to 3,000, and travels to see the home. komy's own account: two
   weeks of searching, two or three trips a day of about 30 minutes each, and
   homes that did not match their online photos (SRC-002, low; Q-008).
4. Scammers copy real listings, invent homes, and push renters to pay a
   deposit "to secure the house" by mobile money. Consumer advice says never
   pay a booking or viewing fee before seeing the home and signing.
5. No Kenyan platform was found that offers a paid online reservation that
   counts toward rent.
6. How landlords list today, what it costs them, and how many viewings they
   host that lead nowhere: unknown (no landlord consulted; Q-027).

Qatar (SRC-007; medium for Property Finder, low otherwise; rules not
researched, RN-05):

1. Renters use Property Finder (with a "Verified" listing badge and
   government-linked verified companies), Qatar Living, smaller portals and
   government real estate platforms.
2. Live viewing happens informally over WhatsApp video calls; advice is never
   to sign purely on video.
3. The Ministry of Interior has warned about fake rental adverts and pressure
   to pay a deposit or booking fee before viewing.

## Target process
Applies to both builds; Qatar steps may change after RN-05. Step numbers are
for reference only.

Lister side (a lister is the landlord, or an agent or caretaker acting for the
landlord, Q-006):

1. The lister signs up with a phone number and an ID (FR-001). Every lister
   must also show a licence or ownership proof to list at all, which gives the
   verified badge: an agent shows an estate-agent licence, a private landlord
   shows proof of owning the building, and a caretaker shows a signed letter
   from the landlord plus the landlord's proof of owning the building (FR-002,
   Q-019, Q-031, Q-032). No one lists with an ID alone.
2. The person in komy's team who approves new registrations (the
   registration approver) reviews the ID and proof and approves or refuses the
   registration (FR-024, Q-024). Only that person may open lister IDs
   (NFR-003). How fast, and who covers when the approver is away, is open
   (PQ-45).
3. The lister account pays one monthly subscription, also when an agent lists
   many homes (FR-003, Q-034); amounts and any tiers Q-030; grace period for
   an unpaid subscription Q-043.
4. When an agent or caretaker lists, the landlord also has their own account
   with phone and ID, and approves each listing in the app before it goes
   live (FR-028, Q-040).
5. The app guides the lister through registering the home (FR-004): filming
   a tour of 3 to 8 minutes inside the app only, stamped with date and
   location (FR-005, NFR-002), following the show-me checklist (FR-006); the
   app camera measuring every room, the bathrooms and the balcony while the
   lister films (FR-008, FR-013, NFR-005); a street and neighbourhood clip
   (FR-007); living facts (FR-009). A home where a tenant lives is filmed only
   when the tenant is not there and only after the tenant gave permission
   (FR-004, Q-014).
6. The landlord's contract is attached to the listing: their own uploaded
   contract, or the app's generic contract, which the landlord may amend
   (FR-023, Q-025). Its full terms (rent, deposit, notice period, house rules)
   are shown to renters before they pay (FR-032, Q-041).
7. The listing is published. There is no team check of the home before the
   first renter (Q-019). The listing shows renters its check history (FR-033;
   exactly what it shows is PQ-46). The tour stays valid until the home is
   rented (FR-011).

Renter side:

8. Anyone browses listings without an account (FR-012), in the build's two
   languages (FR-027): tour, area measurements (FR-008), living facts, street
   clip, badge, check history (FR-033), contract terms (FR-032), past-tenant
   reviews (FR-014), commute check (FR-015). The exact address is hidden until
   the renter pays the reservation fee (FR-026). The renter can ask the home
   questions (FR-016), shortlist and share homes (FR-017), and ask for a live
   video viewing before paying (FR-018, Q-019).
9. To reserve, the renter opens an account with name and phone number, no ID
   (FR-019), and pays the reservation fee, a share of the monthly rent; the
   home is held for 3 days (FR-020, NFR-001). The money is held by a licensed
   payment provider, not by the app, until the outcome is clear (CON-004,
   Q-039).
10. The renter books a viewing time in the app; the landlord confirms the time
    in the app within 12 hours; at the viewing the renter checks in with the
    phone's location (FR-029, Q-039).
11. At the in-person viewing, the renter checks that the home matches its
    tour, measurements and facts, and records the result in the app; renters
    who do the check earn rewards (FR-010, Q-019).
12. The hold ends in one of the outcomes in "Hold end states" below: the fee
    goes to the landlord, directly and never to an agent or caretaker
    (Q-040), and counts toward the first rent; or the renter is refunded
    within 3 days (FR-021, FR-022, NFR-006). The app support team settles
    disagreements (Q-020); a mismatch alert is checked within 24 hours
    (NFR-007, Q-042). A landlord who refuses to rent after a match, or whose
    mismatch is confirmed, gets a strike; 3 strikes and the landlord is
    removed (FR-031, Q-039, Q-042).
13. The renter takes move-in photos and keeps them in the app (FR-023). The
    home is marked rented, the listing closes, and listing it again needs a
    new tour (FR-011).
14. Data is kept and deleted per kind of data, as set out in FR-025 (Q-024,
    Q-038); some keeping periods are still open (PQ-53).

## Exceptions and manual fallbacks
No manual fallback exists yet, because there is no service; today renters fall
back on portals, social media, agents and in-person viewings (SRC-007).

| Exception | What happens | Open |
| --- | --- | --- |
| Lister's ID or proof cannot be checked or fails | registration approver refuses the registration; no listing, no badge (FR-024, Q-032) | none |
| Agent or caretaker wants to list | allowed, acting for the landlord (Q-006); agent shows licence, caretaker shows the landlord's signed letter plus the landlord's ownership proof (Q-031, Q-032); the landlord has their own account and approves each listing before it goes live (FR-028, Q-040); the lister account pays one subscription (Q-034); the fee goes to the landlord, never to the agent or caretaker (Q-040) | whether the landlord's in-app approval also counts as agreement to someone else uploading their ownership proof (PQ-49) |
| Landlord does not approve, or refuses, a listing made for them | listing does not go live (FR-028, Q-040) | none |
| Home is occupied when filmed | film only when the tenant is not there, after the tenant's permission (Q-014) | how permission is recorded so it can be shown later, live viewings, neighbours (Q-036); whether that blocks the occupied-home flow, and a tenant withdrawing permission (PQ-49) |
| Home does not match at the viewing | renter raises a mismatch alert; listing shows "under review" and new reservations pause; support checks within 24 hours; confirmed: refund within 3 days, listing hidden until corrected with a new tour, landlord strike; false report: renter loses reward points (FR-022, FR-031, Q-042) | what happens to the hold after an alert is rejected (PQ-44) |
| Lister disputes the renter's mismatch report | the app support team decides within 24 hours (Q-020, Q-042, NFR-007) | none |
| Other disagreement over a hold outcome (for example, who was at the viewing) | the app support team decides (Q-020) | time limit for these decisions (PQ-45) |
| Registration approver unavailable, approvals pile up | open: no time limit and no backup set | time limit and backup approver who may open IDs (PQ-45); staffing (Q-012); RISK-011 |
| App support team unavailable | open | PQ-45, Q-012 |
| Home cannot be covered in a tour of at most 8 minutes | open | PQ-50 |
| Lister's phone cannot film or measure in the app, or upload fails on a weak signal | in-app-only filming and camera measurement kept (Q-018 item 1, Q-023); today such a lister cannot finish the listing (reading R-08) | fallback (PQ-50); weak signal (Q-029); measurement feasibility (RISK-017) |
| The Gate 3 measurement spike shows a phone camera cannot reach 5% | open | PQ-50, RISK-017 |
| Renter's payment fails or is reversed | open | Q-043 |
| Payment provider or the app is down during a hold | open | Q-043, Q-029 |
| A measurement is more than 5% off the real size | counts as a mismatch (NFR-005, Q-023) | what the 5% is measured on, the unit and how a breach is established (PQ-48) |
| Subscription not paid | listing stops being shown; deleted 6 months after it stops being paid for (Q-038) | grace period before listings stop (Q-043) |
| Lister or landlord gets 3 strikes | removed (FR-031, Q-039, Q-042) | holds on their other listings (PQ-44); expiry of strikes, fraud outside strikes, re-registration (PQ-52) |
| Renter's tenancy is not renewed and the home becomes available again | open | available-again feature (Q-043) |
| Someone asks to see, correct or delete their personal data | open | CON-006, PQ-49 |
| False or abusive past-tenant review | open | Q-026 |
| Personal-data breach | Kenya: 72-hour notice, unconfirmed (SRC-008) | Q-015, RN-05 |

## Hold end states
Every way a reservation hold can end (review finding F-001), who gets the fee,
and who decides when the parties disagree. The fee is held by a licensed
payment provider, not the app, until the outcome is clear (CON-004, Q-039).
Refunds are sent within 3 days (NFR-006). Disagreements: the app support team
decides (Q-020).

| # | How the hold ends | Fee goes to | Source | Open |
| --- | --- | --- | --- | --- |
| E1 | Renter checks in, records a match and confirms | landlord, directly, counted toward the first rent | Q-017, Q-039, Q-040 | the moment the fee is released, given E8 (PQ-44) |
| E2 | Renter changes their mind | landlord keeps it; no refund | Q-005, Q-033 | when it is released (PQ-44) |
| E3 | Renter refuses the same contract terms that were shown before paying | counts as change of mind: landlord keeps it | Q-041 | none |
| E4 | Landlord changes the contract terms after the renter paid, and the renter does not accept | renter refunded | Q-039, Q-041 | none |
| E5 | Landlord confirmed a viewing time in the app and the renter did not come (no check-in) | landlord keeps it; no refund | Q-039 | none |
| E6 | Renter asked for a viewing time and the landlord never confirmed one | renter refunded | Q-039 | whether 12 hours without confirmation already counts as "never confirmed" (PQ-44) |
| E7 | Renter checked in at the confirmed time and the landlord was absent | renter refunded | Q-039 | none |
| E8 | Renter confirmed a match and the landlord then refuses to rent | renter gets a full refund; landlord gets a strike | Q-039 | none |
| E9 | Landlord rents the home to someone else during the hold | renter refunded | Q-020 | none |
| E10 | Mismatch confirmed by the support team | renter refunded; landlord gets a strike | Q-020, Q-042 | none |
| E11 | Mismatch alert rejected by the support team | not decided | Q-042 (rejection rule only) | PQ-44 |
| E12 | Renter never asks for a viewing time during the hold | not decided | none | PQ-44 |
| E13 | Renter checked in, landlord present, and the renter records neither match nor mismatch before the hold ends | not decided | none | PQ-44 |
| E14 | The only viewing time the landlord offers or confirms is after the hold ends | not decided | none | PQ-44 |
| E15 | Landlord removed after 3 strikes while another of their homes is on hold | not decided | none | PQ-44 |
| E16 | Payment fails or is reversed, or the app or payment service is down | not decided | none | Q-043 |

"Renter cannot view within the 3 days" (Q-020) is now shown through E5 to E7
and E14 (Q-039), not by the renter's word.

## Readings awaiting komy's confirmation
Readings the analyst or lead made where komy's recorded words leave room
(review finding F-011). None is a decision; each is asked in PQ-51. Until komy
confirms, the oracles that use them are flagged as resting on a reading.

| Id | Reading | Used in | Recorded words |
| --- | --- | --- | --- |
| R-01 | Any renter, not only the first, may book a live video viewing before paying | BR-001, FR-018 | Q-019 "the first renter may request a live video call before paying" |
| R-02 | "Show-me checklist" means a list of things the tour must show, confirmed by the lister | FR-006 | Q-018 item 4 (feature name only); contents Q-027 |
| R-03 | Measurements are in metres (square metres for area) | BR-010, FR-008, FR-013 | Q-023 (no unit stated); see PQ-48 |
| R-04 | The one-year keeping period for a rented home's tour and move-in photos counts from the date it is marked rented | FR-025 | Q-024 "keep one year mentioned if rented"; Q-038 did not restate it |
| R-05 | A "false report" (renter loses reward points) is one the support team marks as false, not every rejected alert | FR-022 | Q-042 "False report = renter loses reward points" |
| R-06 | A listing cannot take reservations until its contract is attached, because the renter must see the full contract before paying | FR-032 | Q-041 |
| R-07 | When an agent or caretaker lists, the landlord's own account (used to approve listings and receive fees) pays no subscription | FR-003, FR-028 | Q-034 "one subscription per lister account" |
| R-08 | An area the app camera cannot measure blocks the listing | FR-013 | Q-023 (camera measures); fallback PQ-50 |
| R-09 | Q-020: refund in the three named cases, support team settles disputes, refund within 3 days, new tour to relist; Q-021: fee is a share of monthly rent, subscription monthly; Q-022: same features and fees in Qatar, target counted across both countries | BR-008, BR-011, FR-020, OUTCOME-001 | recorded in the register as the lead's "read as" |
| R-10 | The landlord's 12 hours to confirm a viewing time count from the renter's request | FR-029 | Q-039 "landlord confirms time within 12 hours" |
| R-11 | The strike goes to the landlord even when an agent or caretaker listed the home | FR-031 | Q-039, Q-042 "landlord gets a strike" |
| R-12 | "Removed" after 3 strikes means the landlord's approval is withdrawn and their listings stop being shown | FR-031, FR-002 | Q-039 "3 strikes = removed" |
| R-13 | The digital contract is signed by both parties in the app | BR-013 | feature name only; Q-035 open |
| R-14 | The goal's "checked tour" means a tour checked by renters at their viewings, and a listing no renter has checked yet is shown as not yet checked | GOAL-001, FR-033 | Q-019 |

## BR-001 - Every listing has a tour filmed in the app by its lister, and renters check it against the real home
Owning-gate: 2
Links: OUTCOME-001
Applies-to: Kenya and Qatar
Statement: Every listing's tour is filmed in the app by the landlord, or by the agent or caretaker acting for the landlord, while registering the home; there is no team check of the home before the first renter; renters check that the home matches its tour at the in-person viewing, any renter may ask for a live video viewing before paying, and a home that does not match is refunded.
Source: SRC-001, SRC-010 (Q-003), SRC-012 (Q-006, Q-019, Q-023)
Rationale: The checked tour is the promise that makes the app different; no competitor found checks a landlord's video against the home (SRC-007). komy chose renters, rewarded for it, as the checkers, relying on the refund when a home does not match (Q-019).
Owner: product-owner
Priority: must
Consequence-of-omission: Renters see the same unchecked videos as on other portals and still travel to homes that do not match.
Example: Given a lister who filmed a tour in the app, when the listing is published and the first renter views the home, then the renter records match or mismatch in the app and the result is kept with the listing.
Acceptance-oracle: (1) Every published listing's tour was filmed in the app by an approved lister account. (2) Every hold ends in one of the end states E1 to E10 in "Hold end states", and the end state is recorded; the undecided end states E11 to E16 are excluded from this oracle until PQ-44 and Q-043 are answered. (3) Every listing keeps the date and result of every renter check. (4) No team check of the home is required before a listing is first published.
Assumptions: Reading R-01: any renter, not only the first, may book a live video viewing before paying (Q-019 said "the first renter"); komy to confirm (PQ-51).
Dependencies: FR-004, FR-005, FR-010, FR-018, FR-022, FR-029
Open-questions: Q-037, PQ-44, PQ-51

## BR-002 - A home never looks better in the tour or listing than in reality
Owning-gate: 2
Links: OUTCOME-001
Verification: VER-021
Applies-to: Kenya and Qatar
Statement: Nothing in a listing (tour, area measurements, living facts, clips) may make the home look better than it is; a confirmed mismatch is refunded to the renter within 3 days, the listing is hidden until corrected with a new tour, and the landlord gets a strike.
Source: SRC-010 (Q-011, Q-018 items 3 and 12), SRC-012 (Q-020, Q-023), SRC-013 (Q-042)
Rationale: This is komy's guardrail for the outcome; in Kenya, misleading representations may also be unlawful (CON-003).
Owner: risk-owner
Priority: must
Consequence-of-omission: The app repeats the problem it set out to fix, renters lose trust, and the reservation fee becomes a scam risk.
Example: Given a tour that hides a broken window, when the renter reports it at the viewing and the support team confirms it within 24 hours, then the renter is refunded within 3 days, the listing is hidden until fixed and re-filmed, and the landlord gets a strike.
Acceptance-oracle: (1) Every confirmed mismatch refunds the renter within 3 days. (2) Every confirmed mismatch hides the listing until it is corrected with a new tour. (3) Every confirmed mismatch adds one strike to the landlord. (4) The count of confirmed mismatches is reported monthly. (5) The threshold at which the guardrail counts as breached is set by komy (PQ-47) before launch.
Assumptions: none
Dependencies: FR-022, FR-008, FR-031, NFR-005, NFR-006, NFR-007
Open-questions: PQ-47, PQ-48

## BR-003 - A tour stays valid until the home is rented
Owning-gate: 2
Links: OUTCOME-001
Applies-to: Kenya and Qatar
Statement: A tour counts as recent until the home is rented; after that it no longer counts, and the home needs a new tour to be listed again.
Source: SRC-010 (Q-016), SRC-012 (Q-020)
Rationale: komy set the age rule as "until home is rented" and confirmed a new tour is needed to relist.
Owner: product-owner
Priority: must
Consequence-of-omission: Old tours of homes since changed would be shown as current.
Example: Given a home rented through the app, when the landlord lists it again a year later, then a new tour is needed.
Acceptance-oracle: (1) A listed home's tour shows no expiry date while unrented, and no listing or tour is deleted while it is live (Q-038). (2) Once a home is marked rented, its old tour is never shown as current. (3) Relisting requires a new tour.
Assumptions: none
Dependencies: FR-011, FR-025
Open-questions: Q-043

## BR-004 - Renting and reserving only
Owning-gate: 2
Links: OUTCOME-001
Verification: VER-028
Applies-to: Kenya and Qatar
Statement: The service covers finding a home to rent, reserving it with a fee, and finishing the rental agreement; it does not cover buying or selling homes, collecting rent or managing property.
Source: SRC-009 (Q-001), SRC-010 (Q-018 item 16)
Rationale: komy narrowed the earlier "super app" (SRC-005) to renting and reserving.
Owner: product-owner
Priority: must
Consequence-of-omission: Scope creeps into sales and rent collection, adding money handling and rules not planned for.
Example: Given a landlord who wants to sell a house, when they try to list it for sale, then the app offers only rental listings.
Acceptance-oracle: (1) The app offers no for-sale listing. (2) The app collects no rent beyond the reservation fee counted toward the first rent. (3) The app offers no property management service.
Assumptions: none
Dependencies: none
Open-questions: none

## BR-005 - Renters browse freely and need an account only to reserve
Owning-gate: 2
Links: OUTCOME-001
Applies-to: Kenya and Qatar
Statement: Anyone may browse listings without an account; an account, opened with name and phone number and no ID, is required to reserve a home.
Source: SRC-010 (Q-007), SRC-009 (Q-002), SRC-012 (Q-024)
Rationale: Lets anyone look before committing, while tying each payment to a known renter.
Owner: product-owner
Priority: must
Consequence-of-omission: Either renters are turned away before seeing homes, or reservations cannot be tied to a person for refunds.
Example: Given a visitor with no account, when they open a listing, then they can watch the tour; when they press reserve, then they are asked to open an account.
Acceptance-oracle: (1) Every listing page and tour opens without an account. (2) Reserving is refused without an account.
Assumptions: none
Dependencies: FR-012, FR-019
Open-questions: none

## BR-006 - Listers are identified and approved before they list
Owning-gate: 2
Links: OUTCOME-001
Applies-to: Kenya and Qatar (Qatar ID and licence rules: pending RN-05)
Statement: A home may be listed by its landlord, or by an agent or caretaker acting for the landlord; every lister signs up with a phone number and an ID and shows a licence or ownership proof (an estate-agent licence for agents, proof of owning the building for private landlords, a signed letter from the landlord plus the landlord's proof of owning the building for caretakers), and the registration approver in komy's team approves the registration before any listing goes live. No one lists with an ID alone; every approved lister carries the verified badge. When an agent or caretaker lists, the landlord has their own account with phone and ID and approves each listing in the app before it goes live. A landlord with 3 strikes is removed (FR-031).
Source: SRC-010 (Q-007, Q-018 item 2), SRC-012 (Q-006, Q-019, Q-024, Q-031, Q-032), SRC-013 (Q-039, Q-040, Q-042)
Rationale: Copied listings and fake landlords are the most reported rental scams in Kenya and Qatar (SRC-007).
Owner: product-owner
Priority: must
Consequence-of-omission: Scammers can list homes they do not control and collect reservation fees.
Example: Given an agent who signs up with a phone number and ID and uploads an estate-agent licence, when the registration approver approves both, then the agent can publish listings that show the verified badge.
Acceptance-oracle: (1) No listing is published by a lister whose registration was not approved. (2) Every published listing names a lister account with a phone number. (3) The badge shows only for agents with an approved licence, private landlords with approved proof of ownership, and caretakers with an approved landlord letter plus the landlord's proof of ownership. (4) No registration is approved on an ID alone. (5) No listing made by an agent or caretaker goes live before the landlord approved it in the app from their own account.
Assumptions: none
Dependencies: FR-001, FR-002, FR-024, FR-028, FR-031
Open-questions: PQ-45, PQ-52

## BR-007 - Each lister account pays one monthly subscription to list
Owning-gate: 2
Links: OUTCOME-001
Applies-to: Kenya and Qatar (amount per country: Q-030)
Statement: Each lister account (a landlord listing their own home, or the agent or caretaker listing for landlords) pays one monthly subscription to list homes in the app; an agent with many homes pays one subscription, not one per home or per landlord; listings stop being shown when the subscription is not paid.
Source: SRC-010 (Q-005), SRC-012 (Q-021), SRC-013 (Q-034, Q-038)
Rationale: komy chose a monthly subscription as the listing income and approved one subscription per lister account (Q-034).
Owner: sponsor
Priority: must
Consequence-of-omission: The service has no income from listings as komy planned, and it is unclear who pays when an agent lists.
Example: Given an agent who lists homes for three landlords and whose subscription is paid for May, when they register a fourth home in May and its landlord approves it, then it can be published with no further subscription.
Acceptance-oracle: (1) No listing is published unless the subscription of the lister account that registered it is paid for the current month. (2) Each subscription payment is recorded against the lister account. (3) An agent account with several homes pays one subscription. (4) Whether a grace period applies before listings stop is excluded until Q-043 is answered.
Assumptions: Q-034 said the subscription is "possibly tiered by number of homes"; whether tiers exist and their amounts are not decided (Q-030). Reading R-07: the landlord's own account, when used only to approve an agent's or caretaker's listings, pays no subscription; komy to confirm (PQ-51).
Dependencies: FR-003, FR-028
Open-questions: Q-030, Q-043, PQ-51

## BR-008 - A reservation fee holds a home for 3 days
Owning-gate: 2
Links: OUTCOME-001
Applies-to: Kenya and Qatar (Kenya payment rules: RISK-004; Qatar: pending RN-05)
Statement: A renter with an account may pay a reservation fee, a share of the monthly rent, that holds the home for 3 days; the money is held by a licensed payment provider, not the app, until the outcome is clear; the fee goes only to the landlord, never to an agent or caretaker; each way the hold can end has the outcome set out in "Hold end states" (E1 to E10): in short, the landlord gets the fee, counted toward the first rent, when the renter confirms a match, changes their mind, refuses the contract terms shown before paying, or does not come to a confirmed viewing; the renter is refunded within 3 days when the landlord never confirms a viewing time, is absent at the viewing, rents elsewhere, refuses to rent after a match, or changes the contract terms after payment, or when a mismatch is confirmed; the app support team settles disagreements.
Source: SRC-009 (Q-001), SRC-010 (Q-005, Q-017), SRC-012 (Q-020, Q-021), SRC-013 (Q-033, Q-039, Q-040, Q-041, Q-042)
Rationale: Lets a renter who decided from the tour secure the home while travelling to see it once, with a defined end for every hold so no money is left without an owner.
Owner: product-owner
Priority: must
Consequence-of-omission: No reservations, so the outcome (50 reservations a month) cannot be met; or fees are held with no rule for who gets them.
Example: Given a renter who reserves on Monday morning and books a viewing that the landlord confirms within 12 hours for Wednesday, when the renter checks in on Wednesday and the landlord is absent, then the renter is refunded within 3 days.
Acceptance-oracle: (1) A reserved home cannot be reserved by anyone else during its hold. (2) The hold lasts 3 days. (3) The fee is a set share of the monthly rent shown before paying. (4) For each of the end states E1 to E10, the fee goes to the party named in "Hold end states", and no other end state of the same facts sends it elsewhere. (5) The fee is never paid to an agent or caretaker account. (6) The app itself never holds the fee; a licensed payment provider does (CON-004). (7) End states E11 to E16 are excluded from this oracle until PQ-44 and Q-043 are answered.
Assumptions: none
Dependencies: FR-019, FR-020, FR-021, FR-022, FR-029, FR-031, FR-032, NFR-006, CON-004
Open-questions: Q-030, Q-043, PQ-44

## BR-009 - Renters can judge a home without travelling
Owning-gate: 2
Links: OUTCOME-001
Applies-to: Kenya and Qatar
Statement: A renter can learn enough from the app (tour, area sizes, living facts, surroundings, commute, reviews, answers, live viewing) to decide whether one in-person visit is worth it.
Source: SRC-001, SRC-010 (Q-018)
Rationale: This is the goal (GOAL-001); komy kept all 16 features to serve it.
Owner: product-owner
Priority: must
Consequence-of-omission: Renters still travel to many homes, as today (SRC-002, SRC-007).
Example: Given a renter in Mombasa looking at a Nairobi flat, when they watch the tour, read area sizes and living facts, check the commute and ask a question, then they can decide to reserve without travelling first.
Acceptance-oracle: (1) Every published listing shows its tour, area measurements, living facts and street clip. (2) Every published listing offers commute check, questions, reviews, shortlist and live viewing.
Assumptions: none
Dependencies: FR-007, FR-008, FR-009, FR-013, FR-014, FR-015, FR-016, FR-017, FR-018, FR-027
Open-questions: Q-013, Q-027

## BR-010 - Every listing shows the size of each area of the home
Owning-gate: 2
Links: OUTCOME-001
Applies-to: Kenya and Qatar
Statement: Every listing shows a measurement for each area of the home: every room, including the hall, kitchen and living room, every bathroom and every balcony that the home has, measured by the app camera while the lister registers the home, within 5% of the real size. What the 5% applies to (each length and width, or floor area), the unit, and how a renter or the support team establishes a breach are not yet decided (PQ-48).
Source: SRC-010 (Q-018), SRC-012 (Q-023)
Rationale: Size is hard to judge from a video; komy added it explicitly and set the method and tolerance.
Owner: product-owner
Priority: must
Consequence-of-omission: Renters cannot tell from the tour whether their furniture or family fits, and travel to check.
Example: Given a two-bedroom flat with a hall, a kitchen, a living room, one bathroom and a balcony, when it is listed, then the listing shows a measurement for bedroom 1, bedroom 2, the hall, the kitchen, the living room, the bathroom and the balcony; a flat with no balcony shows no balcony entry.
Acceptance-oracle: (1) No listing is published with any area the lister recorded for the home (each room including hall, kitchen and living room, each bathroom, each balcony) missing its measurement. (2) Every measurement shows its unit. (3) Every measurement was taken by the app camera during registration. (4) Every measured area appears in the tour. (5) Whether a measurement is within 5% is checked only once PQ-48 defines what is measured and how; until then this oracle does not decide refunds on its own.
Assumptions: Reading R-03: the unit is metres (square metres for floor area); komy did not state a unit (Q-023); to be settled in PQ-48. Whether a phone camera can measure within 5% is a Gate 3 question (RISK-017).
Dependencies: FR-008, FR-013, NFR-005
Open-questions: PQ-48, PQ-50

## BR-011 - Who can use each country's build
Owning-gate: 2
Links: OUTCOME-001
Verification: VER-037
Applies-to: Kenya and Qatar
Statement: In Kenya, anyone, anywhere in Kenya, and in Qatar, anyone in Qatar, may look for and reserve a rental home; neither build is limited to one city, budget or kind of home.
Source: SRC-009 (Q-002, Q-004), SRC-012 (Q-022)
Rationale: komy chose a nationwide audience for both countries.
Owner: product-owner
Priority: must
Consequence-of-omission: The app might be built for one city and fail renters elsewhere.
Example: Given a landlord in Kisumu and a renter in Eldoret, when each uses the Kenya build, then the landlord can list and the renter can find and reserve the home.
Acceptance-oracle: (1) The Kenya build accepts listings from any Kenyan county and renters can search any county. (2) The Qatar build accepts listings from anywhere in Qatar and renters can search anywhere in Qatar.
Assumptions: none
Dependencies: none
Open-questions: none

## BR-012 - Landlords host fewer viewings that lead nowhere
Owning-gate: 2
Links: OUTCOME-001
Verification: VER-023
Applies-to: Kenya and Qatar
Statement: Landlords spend less time on in-person viewings that do not end in a rental, because renters arrive already decided from the tour (Q-018 item 14).
Source: SRC-010 (Q-018 item 14)
Rationale: Gives landlords a reason to list and pay.
Owner: product-owner
Priority: should
Consequence-of-omission: Landlords see no benefit beyond other portals and may not list.
Example: Given a landlord whose home is reserved twice, when both renters view, then both viewings come from renters who already paid to hold it.
Acceptance-oracle: (1) For each listing, the landlord can see how many in-person viewings came from reservations. (2) The baseline and target for fewer wasted viewings are set by komy (Q-027) before launch.
Assumptions: none
Dependencies: FR-020
Open-questions: Q-027

## BR-013 - Rentals finish with a contract and the renter's move-in photos
Owning-gate: 2
Links: OUTCOME-001
Applies-to: Kenya and Qatar (contract law: pending specialist, Q-015, and RN-05)
Statement: The landlord either uploads their own contract or uses the app's generic contract, which the landlord may amend; the generic contract is drafted by Claude; the renter sees the full contract (rent, deposit, notice period, house rules) before paying the reservation fee; refusing those same terms after paying counts as change of mind (no refund), while a landlord who changes the terms after payment refunds the renter; the renter takes move-in photos of the home's condition and keeps them in the app.
Source: SRC-009 (Q-001 "finalize the process later"), SRC-010 (Q-018 item 16), SRC-012 (Q-025), SRC-013 (Q-039, Q-041)
Rationale: Closes the deal in one place, lets the renter know the terms before paying (the "pay before you know" pattern, SRC-007), and gives the renter a record of the home's condition at move-in.
Owner: product-owner
Priority: must
Consequence-of-omission: The deal moves off the app, renters lose fees over terms they could not see, and disputes over the home's condition have no record.
Example: Given a listing whose landlord chose the generic contract and changed the notice period, when a renter opens the listing before paying, then they see the amended contract; when the renter moves in, they take dated photos that stay in their account.
Acceptance-oracle: (1) The landlord can upload their own contract or start from the generic one. (2) The landlord can amend the generic contract. (3) The renter can read the full contract before paying. (4) The renter can take dated move-in photos in the app and find them later in their account.
Assumptions: Reading R-13: the "digital contract" is signed by both parties in the app (feature name only; Q-035); komy to confirm (PQ-51).
Dependencies: FR-023, FR-032
Open-questions: Q-015, Q-035, PQ-51

## BR-014 - Personal and location data is limited, seen by few, and kept for set times
Owning-gate: 2
Links: OUTCOME-001
Applies-to: Kenya and Qatar (Kenya law: CON-002; Qatar pending RN-05)
Statement: Renters give name and phone number, no ID; only the registration approver may open lister IDs; a renter sees a home's exact address only after paying the reservation fee; nothing about a live listing is deleted; an unrented listing is deleted 6 months after it is removed or stops being paid for; a lister's ID and ownership proofs are kept while the lister has live listings and deleted one year after their last listing ends; payment and dispute records are kept as long as Kenyan or Qatari law requires; data of a rented home is kept for one year; keeping periods not yet set by komy stay open (PQ-53).
Source: SRC-012 (Q-024), SRC-013 (Q-038)
Rationale: komy's data-owner choices; Kenyan law may treat property details as sensitive personal data (SRC-008).
Owner: data-owner
Priority: must
Consequence-of-omission: More personal data is collected, seen and kept than needed, raising breach and legal exposure (RISK-006, RISK-007, RISK-013); or records still needed (badge, legal duties) are deleted too early.
Example: Given a visitor browsing a listing, when they look for the address, then they see only the general area; once they pay the reservation fee, they see the exact address.
Acceptance-oracle: (1) The renter account form asks for no ID. (2) Only the registration approver role can open lister IDs. (3) The exact address is shown only to renters who paid a reservation fee for that home. (4) Data is deleted on the schedule in FR-025, and only for the kinds of data whose period komy has set.
Assumptions: none
Dependencies: FR-019, FR-025, FR-026, NFR-003, CON-005, CON-006
Open-questions: Q-015, PQ-49, PQ-53

## FR-001 - Lister sign-up with phone and ID
Owning-gate: 2
Links: BR-006
Verification: VER-001
Applies-to: Kenya and Qatar (accepted ID kinds per country: Gate 3; Qatar pending RN-05)
Statement: A landlord, or an agent or caretaker acting for a landlord, signs up with a phone number, an ID document and the licence or ownership proof for their role (FR-002); the account cannot publish a listing until the registration approver approves it.
Source: SRC-010 (Q-007), SRC-012 (Q-006, Q-024, Q-032)
Rationale: Ties every listing to an identified person.
Owner: product-owner
Priority: must
Consequence-of-omission: Anonymous listings, the main scam route (SRC-007).
Example: Given a new caretaker acting for a landlord, when they enter a phone number and submit an ID, a signed letter from the landlord and the landlord's proof of owning the building, then their account shows "awaiting approval" and publishing is blocked.
Acceptance-oracle: (1) Sign-up needs a phone number, an ID document and the licence or ownership proof for the lister's role; it cannot be submitted with an ID alone. (2) The lister says whether they are the landlord, an agent or a caretaker. (3) Publishing is blocked until the registration is approved. (4) The phone number is confirmed by the lister before the account is usable.
Assumptions: none
Dependencies: FR-002, FR-024
Open-questions: none

## FR-002 - Verified landlord badge
Owning-gate: 2
Links: BR-006
Verification: VER-002
Applies-to: Kenya and Qatar (Qatar licence and ownership documents: pending RN-05)
Statement: Listings of a lister whose ID and proof were approved show a verified badge with the approval date: agents need an approved estate-agent licence, private landlords an approved proof of owning the building, caretakers an approved signed letter from the landlord plus the landlord's proof of owning the building; the badge never appears otherwise. Because no one lists without this proof (BR-006), every published listing carries the badge.
Source: SRC-010 (Q-018 item 2), SRC-012 (Q-019, Q-031, Q-032)
Rationale: Lets renters see at a glance that the lister was checked and may rent the home out.
Owner: product-owner
Priority: must
Consequence-of-omission: Renters cannot tell checked listers from others.
Example: Given a private landlord whose ID and proof of ownership were approved on 2027-03-01, when a renter opens their listing, then the badge shows "verified 2027-03-01".
Acceptance-oracle: (1) The badge appears only when both the ID and the licence or proof of ownership were approved. (2) The badge shows the approval date. (3) The badge is removed when the approval is withdrawn under FR-031. (4) A caretaker's badge needs both the landlord's signed letter and the landlord's proof of ownership approved.
Assumptions: none
Dependencies: FR-001, FR-024, FR-031
Open-questions: PQ-52

## FR-003 - Monthly listing subscription
Owning-gate: 2
Links: BR-007
Verification: VER-003
Applies-to: Kenya and Qatar (amount and currency per country: Q-030; Kenya payment rules RISK-004)
Statement: Each lister account (landlord listing their own home, agent or caretaker) pays one monthly subscription in the app; the listings it registered are published only while that subscription is paid.
Source: SRC-010 (Q-005), SRC-012 (Q-021), SRC-013 (Q-034)
Rationale: Carries out BR-007.
Owner: sponsor
Priority: must
Consequence-of-omission: No listing income.
Example: Given an agent with an approved registration, when they pay the month's subscription, then each of their landlord-approved listings is published and the payment shows in the agent's history.
Acceptance-oracle: (1) Listings registered by a lister account with no paid subscription for the current month are not shown (grace period excluded until Q-043). (2) Each payment shows in the lister account's history with amount and date. (3) A failed subscription payment leaves listings unpublished and says so. (4) One paid subscription covers all homes of that lister account.
Assumptions: See BR-007 (tiers, reading R-07).
Dependencies: FR-024, FR-028
Open-questions: Q-030, Q-043, PQ-51

## FR-004 - Guided listing
Owning-gate: 2
Links: BR-001, BR-009, BR-010
Verification: VER-004, VER-031
Applies-to: Kenya and Qatar
Statement: The app guides the lister step by step through registering a home: tour, show-me checklist, app-camera measurement of each area, street and neighbourhood clip, living facts, the contract (FR-032); for a home where a tenant lives, the lister confirms the tenant is not there and has given permission before filming; it will not publish a listing until every step is done and, when an agent or caretaker lists, the landlord has approved it (FR-028).
Source: SRC-010 (Q-018 item 15), SRC-012 (Q-014, Q-023)
Rationale: Listers are not filmmakers; guidance makes tours complete and comparable, and applies komy's rule for occupied homes.
Owner: product-owner
Priority: must
Consequence-of-omission: Incomplete listings mislead renters, and tenants are filmed without permission.
Example: Given a lister who filmed the tour but the bathroom has no measurement, when they press submit, then the app points to the missing bathroom measurement.
Acceptance-oracle: (1) Every step is shown in order. (2) Submit is refused while any step is missing, naming the missing step. (3) For an occupied home, filming cannot start until the lister confirms the tenant is absent and has given permission. Flag: this confirmation is the lister's own claim; how permission is recorded so it can be shown later is open (Q-036, PQ-49).
Assumptions: none
Dependencies: FR-005, FR-006, FR-007, FR-008, FR-009, FR-013, FR-028, FR-032
Open-questions: Q-027, Q-036, PQ-49, PQ-50

## FR-005 - Tour filmed only in the app, with date and location stamp
Owning-gate: 2
Links: BR-001, BR-002
Verification: VER-005
Applies-to: Kenya and Qatar
Statement: A tour can only be filmed inside the app by the lister while registering the home, not uploaded from elsewhere; each tour records the date and the location where it was filmed.
Source: SRC-010 (Q-003, Q-018 item 1), SRC-012 (Q-023)
Rationale: Stops copied or old videos being reused as tours, a known scam pattern (SRC-007).
Owner: product-owner
Priority: must
Consequence-of-omission: Scammers upload other homes' videos.
Example: Given a lister with a video already on their phone, when they try to add it as the tour, then the app refuses and opens the in-app camera.
Acceptance-oracle: (1) No tour can be added from a stored file. (2) Every tour has a filming date and location. (3) The filming location can be compared with the listing's address when a mismatch is disputed.
Assumptions: none
Dependencies: none
Open-questions: Q-029

## FR-006 - Show-me checklist
Owning-gate: 2
Links: BR-001, BR-002
Verification: VER-004
Applies-to: Kenya and Qatar
Statement: The guided listing includes a checklist of things the tour must show; the lister confirms each item is shown before submitting.
Source: SRC-010 (Q-018 item 4)
Rationale: Makes sure tours show what renters need to see, not only the best angles.
Owner: product-owner
Priority: must
Consequence-of-omission: Tours leave out the parts of the home that disappoint renters at viewings.
Example: Given a checklist item "every room, bathroom and the balcony", when the lister has not ticked it, then the listing cannot be submitted.
Acceptance-oracle: (1) Every checklist item must be confirmed before submit. (2) The confirmed checklist is stored with the listing.
Assumptions: Reading R-02: "show-me checklist" means a list of things the tour must show (feature name only); komy to confirm (PQ-51), with the list's contents (Q-027).
Dependencies: FR-004
Open-questions: Q-027, PQ-51

## FR-007 - Street and neighbourhood clip
Owning-gate: 2
Links: BR-009
Verification: VER-006
Applies-to: Kenya and Qatar (filming neighbours: RISK-003; Qatar pending RN-05)
Statement: Each listing includes a short clip of the street and neighbourhood, filmed in the app.
Source: SRC-010 (Q-018 item 6)
Rationale: Renters judge the area, not only the inside.
Owner: product-owner
Priority: must
Consequence-of-omission: Renters travel to check the area.
Example: Given a published listing, when a renter opens it, then the street clip plays next to the tour.
Acceptance-oracle: (1) Every published listing has a street clip filmed in the app. (2) The clip has a filming date.
Assumptions: none
Dependencies: FR-005
Open-questions: Q-036

## FR-008 - Measurements for each area
Owning-gate: 2
Links: BR-010, BR-002
Verification: VER-007
Applies-to: Kenya and Qatar
Statement: For each area of the home (every room, including the hall, kitchen and living room, every bathroom and every balcony the home has), the listing shows its measurement with a unit, next to where the area appears in the tour; the renter's match check at the viewing covers the measurements.
Source: SRC-010 (Q-018), SRC-012 (Q-023)
Rationale: Carries out BR-010; part of the guardrail that the home never looks better than reality.
Owner: product-owner
Priority: must
Consequence-of-omission: Renters cannot judge size; a home could look bigger than it is.
Example: Given a listing with a balcony, when a renter opens it, then the balcony shows its measurement and unit next to its part of the tour.
Acceptance-oracle: (1) Every area the lister recorded for the home (each room including hall, kitchen and living room, each bathroom, each balcony) has a measurement and unit. (2) Every measured area links to where it appears in the tour. (3) The renter's match check (FR-010) includes the measurements.
Assumptions: Reading R-03: unit is metres (see BR-010); what is measured and how a breach is established are PQ-48.
Dependencies: FR-004, FR-010, FR-013
Open-questions: PQ-48

## FR-013 - Room sizes measured by the app camera
Owning-gate: 2
Links: BR-010, BR-009
Verification: VER-012
Applies-to: Kenya and Qatar
Statement: The measurement of each area is taken by the app camera while the landlord or their agent registers the home in the app.
Source: SRC-010 (Q-018 item 11), SRC-012 (Q-023)
Rationale: komy chose the app camera as the way areas are measured; how the camera does it, and whether AI is used, is a Gate 3 choice (Q-013, RISK-017).
Owner: product-owner
Priority: must
Consequence-of-omission: Sizes would be typed in by listers and could be inflated.
Example: Given a lister filming bedroom 1, when the app camera finishes measuring it, then the measurement is stored against bedroom 1 with the filming date.
Acceptance-oracle: (1) Every shown measurement is recorded as taken by the app camera during registration, with its date. (2) An area the camera could not measure is named to the lister. Flag: whether such an area blocks the listing (reading R-08) or has a fallback is open (PQ-50); until answered this part is not a pass condition.
Assumptions: Reading R-03: unit is metres (see BR-010).
Dependencies: FR-005
Open-questions: Q-013, PQ-48, PQ-50

## FR-009 - Living facts
Owning-gate: 2
Links: BR-009, BR-002
Verification: VER-008
Applies-to: Kenya and Qatar
Statement: Each listing shows living facts about water, power, security and phone signal, entered by the lister and covered by the renter's match check at the viewing.
Source: SRC-010 (Q-018 item 8), SRC-012 (Q-019)
Rationale: These are things renters cannot see in a video but affect daily life.
Owner: product-owner
Priority: must
Consequence-of-omission: Renters travel to ask about water and power.
Example: Given a listing, when a renter opens it, then they see a fact for each of water, power, security and signal.
Acceptance-oracle: (1) No listing is submitted without all four facts. (2) Each fact is shown to renters. (3) Each fact is part of the renter's match check.
Assumptions: none
Dependencies: FR-004
Open-questions: Q-027

## FR-010 - Renter match check at the viewing, with rewards
Owning-gate: 2
Links: BR-001, BR-002
Verification: VER-009
Applies-to: Kenya and Qatar
Statement: At the in-person viewing, the renter holding the reservation checks in with the phone's location (FR-029), checks the home against its tour, measurements and living facts and records the result in the app: match (FR-021) or mismatch (FR-022); renters who complete the check earn a reward; a renter whose mismatch report the support team finds false loses reward points (Q-042); there is no team check of the home before the first renter.
Source: SRC-010 (Q-003), SRC-012 (Q-019)
Rationale: komy chose renters, encouraged by game-like rewards, as the people who check, and to rely on the refund if a home does not match (Q-019).
Owner: product-owner
Priority: must
Consequence-of-omission: "Checked" means nothing, and the guardrail fails.
Example: Given a renter with an active hold, when they finish the viewing and record "match" for every item, then the result and date are stored on the listing and the renter receives a reward.
Acceptance-oracle: (1) Only the renter with the active hold can record a result for that viewing. (2) The result and its date are stored on the listing. (3) A completed check gives the renter the reward set by komy (Q-037). (4) A listing is published without any earlier team check of the home. (5) A mismatch report marked false by the support team removes reward points from that renter (amount Q-037).
Assumptions: Reading R-05 (what counts as a false report), see FR-022.
Dependencies: FR-020, FR-029
Open-questions: Q-037, PQ-51

## FR-011 - Tour valid until the home is rented
Owning-gate: 2
Links: BR-003
Verification: VER-010
Applies-to: Kenya and Qatar
Statement: A listing stays published with its tour until it is marked rented; then it closes, and listing the home again needs a new tour.
Source: SRC-010 (Q-016), SRC-012 (Q-020)
Rationale: Carries out BR-003.
Owner: product-owner
Priority: must
Consequence-of-omission: Rented homes stay visible, or old tours are reused.
Example: Given a listing whose reservation was confirmed, when the home is marked rented, then renters no longer find it.
Acceptance-oracle: (1) A rented home disappears from search. (2) Relisting requires a new tour. (3) Who marked a home rented, and when, is recorded.
Assumptions: none
Dependencies: FR-021
Open-questions: none

## FR-012 - Browse without an account
Owning-gate: 2
Links: BR-005, BR-009
Verification: VER-011
Applies-to: Kenya and Qatar
Statement: Anyone can search listings and open any published listing, with its tour and details except the exact address, without an account.
Source: SRC-010 (Q-007), SRC-012 (Q-024)
Rationale: Carries out BR-005.
Owner: product-owner
Priority: must
Consequence-of-omission: Renters leave before seeing a home.
Example: Given a first-time visitor, when they search for two-bedroom homes, then they see results and can play tours.
Acceptance-oracle: (1) Search, listings and tours open without an account. (2) Reserving is refused without an account.
Assumptions: none
Dependencies: FR-026
Open-questions: none

## FR-014 - Past-tenant reviews
Owning-gate: 2
Links: BR-009
Verification: VER-013
Applies-to: Kenya and Qatar (defamation and personal-data rules: pending Q-015, RN-05)
Statement: Renters can read reviews of a home by its past tenants.
Source: SRC-010 (Q-018 item 9)
Rationale: Past tenants know what a tour cannot show.
Owner: product-owner
Priority: must
Consequence-of-omission: Renters miss problems only past tenants know.
Example: Given a home with two past-tenant reviews, when a renter opens it, then both reviews show with their dates.
Acceptance-oracle: (1) Reviews show on the home's listing with dates. (2) Only people allowed by Q-026 can post a review. (3) A review can be reported and removed under the rules set in Q-026.
Assumptions: none
Dependencies: none
Open-questions: Q-026

## FR-015 - Commute check
Owning-gate: 2
Links: BR-009
Verification: VER-014
Applies-to: Kenya and Qatar
Statement: A renter can enter a place they travel to (for example work) and see the commute from the home, without the exact address being revealed before the reservation fee is paid.
Source: SRC-010 (Q-018 item 7), SRC-012 (Q-024)
Rationale: Commute was part of komy's own pain (SRC-002).
Owner: product-owner
Priority: must
Consequence-of-omission: Renters travel to test the commute.
Example: Given a renter who works in Upper Hill, when they enter it on a listing in Kilimani, then they see the commute estimate.
Acceptance-oracle: (1) The renter can enter a destination on any listing. (2) A commute estimate is shown. (3) The result does not reveal the exact address to a renter who has not paid the reservation fee.
Assumptions: none
Dependencies: FR-026
Open-questions: none

## FR-016 - Ask-the-home questions
Owning-gate: 2
Links: BR-009
Verification: VER-015
Applies-to: Kenya and Qatar
Statement: A renter can ask a question about a home and see the answer in the app.
Source: SRC-010 (Q-018 item 10)
Rationale: Answers what the tour and facts leave out, without a trip.
Owner: product-owner
Priority: must
Consequence-of-omission: Questions move to phone calls off the app, where scams start (SRC-007).
Example: Given a renter who asks "is parking included?", when it is answered, then the renter sees the answer on the listing.
Acceptance-oracle: (1) A renter can submit a question on any listing. (2) The answer is shown to the renter in the app.
Assumptions: none
Dependencies: none
Open-questions: Q-013, Q-027

## FR-017 - Shortlist and share
Owning-gate: 2
Links: BR-009
Verification: VER-016
Applies-to: Kenya and Qatar
Statement: A renter can save homes to a shortlist and share a home or the shortlist with someone else.
Source: SRC-010 (Q-018 item 13)
Rationale: Renting is often decided with family.
Owner: product-owner
Priority: must
Consequence-of-omission: Renters cannot compare or decide together.
Example: Given a renter with three saved homes, when they share the shortlist, then the person they share it with can open the three homes.
Acceptance-oracle: (1) A renter can add and remove homes from a shortlist. (2) A shared home or shortlist opens for the recipient. (3) Sharing never shares the renter's name, phone number or the exact address.
Assumptions: none
Dependencies: FR-012
Open-questions: none

## FR-018 - Live video viewing in the app, before paying
Owning-gate: 2
Links: BR-009, BR-001
Verification: VER-017
Applies-to: Kenya and Qatar (occupied homes: Q-036; recording: Q-027)
Statement: Any renter can ask for and join a live video viewing in the app before paying the reservation fee, in which the lister walks the home in real time.
Source: SRC-010 (Q-018 item 5), SRC-012 (Q-019)
Rationale: A live tour is harder to fake than a recorded one (SRC-007), and komy chose it as the renter's way to check before paying (Q-019).
Owner: product-owner
Priority: must
Consequence-of-omission: Renters use WhatsApp calls outside the app, as today in Qatar (SRC-007).
Example: Given a renter who books a live viewing for 18:00, when the lister starts it, then both join in the app and the renter can ask to see a room.
Acceptance-oracle: (1) A renter can book a live viewing on any listing without having paid. (2) Both parties can join in the app at the booked time. (3) Whether it is recorded follows Q-027.
Assumptions: Reading R-01: any renter, not only the first, may book (Q-019 said "the first renter"); komy to confirm (PQ-51).
Dependencies: none
Open-questions: Q-027, Q-036, PQ-51

## FR-019 - Renter account to reserve
Owning-gate: 2
Links: BR-005, BR-008, BR-014
Verification: VER-018
Applies-to: Kenya and Qatar
Statement: A renter opens an account with name and phone number, without ID, before reserving.
Source: SRC-010 (Q-007), SRC-012 (Q-024)
Rationale: Ties each reservation fee to a person for release or refund while asking little.
Owner: data-owner
Priority: must
Consequence-of-omission: Refunds and disputes cannot be traced.
Example: Given a visitor who presses reserve, when they give their name and phone number, then they return to the same listing to pay.
Acceptance-oracle: (1) Reserving is refused without an account. (2) The account form asks for name and phone number and no ID.
Assumptions: none
Dependencies: none
Open-questions: none

## FR-020 - Pay the reservation fee and hold the home for 3 days
Owning-gate: 2
Links: BR-008, BR-012
Verification: VER-019
Applies-to: Kenya and Qatar (share and currency: Q-030; Kenya payment rules RISK-004; Qatar pending RN-05)
Statement: A renter with an account pays the reservation fee, a set share of the home's monthly rent; the home is held for them for 3 days, during which no one else can reserve it; renter and lister both see when the hold ends.
Source: SRC-010 (Q-005, Q-017), SRC-012 (Q-021)
Rationale: Carries out BR-008.
Owner: product-owner
Priority: must
Consequence-of-omission: No reservations; the outcome fails.
Example: Given a renter who pays at 10:00 on 2027-05-03, when another renter tries to reserve the same home on 2027-05-05, then they are told it is held until 10:00 on 2027-05-06.
Acceptance-oracle: (1) The fee shown equals the set share of the listed monthly rent. (2) Payment starts the hold. (3) A held home cannot be reserved by another renter. (4) Both parties see the hold end time. (5) The hold ends after 3 days.
Assumptions: none
Dependencies: FR-019
Open-questions: Q-030

## FR-021 - Fee held until the outcome is clear, then paid or refunded per hold end state
Owning-gate: 2
Links: BR-008
Verification: VER-020
Applies-to: Kenya and Qatar (holding money: RISK-004, CON-004; Qatar pending RN-05)
Statement: The reservation fee is held by a licensed payment provider, not the app, until the outcome is clear; the app records which end state in "Hold end states" ended the hold and instructs the payment provider accordingly: the fee is paid to the landlord's own account, counted toward the first rent, in end states E1, E2, E3 and E5, and refunded to the renter within 3 days in end states E4, E6, E7, E8, E9 and E10; it is never paid to an agent or caretaker.
Source: SRC-010 (Q-005, Q-017, Q-018 item 3), SRC-012 (Q-020), SRC-013 (Q-033, Q-039, Q-040, Q-041, Q-042)
Rationale: Protects renters from paying for a home that is not as shown, answers the "never pay before viewing" distrust (RISK-001), and gives every hold an end with a named recipient.
Owner: product-owner
Priority: must
Consequence-of-omission: Renters' fees reach landlords before the home is seen, the pattern scams use, or money is held with no rule for who gets it.
Example: Given a held fee and a viewing time the landlord confirmed in the app, when the renter does not check in at that time, then the hold ends in E5 and the fee is paid to the landlord; given instead that the renter checks in and the landlord is absent, then the hold ends in E7 and the renter is refunded within 3 days.
Acceptance-oracle: (1) The landlord does not receive the fee before the renter confirms a match or the hold ends in E2, E3 or E5. (2) In E1, E2, E3 and E5, the landlord's own account receives the fee, marked as part of the first rent. (3) In E4, E6, E7, E8, E9 and E10, the renter is refunded within 3 days. (4) No fee is ever paid to an agent or caretaker account. (5) Both parties get a record of the end state and where the fee went. (6) E11 to E16 are excluded from this oracle until PQ-44 and Q-043 are answered.
Assumptions: Conflict to settle in PQ-44: Q-017 and Q-018 item 3 pay the fee to the landlord when the renter confirms the match (E1), but Q-039 gives the renter a full refund if the landlord then refuses to rent (E8). This draft does not choose whether the fee is released at the renter's confirmation or only once the landlord also commits; oracle (1) holds either way.
Dependencies: FR-020, FR-029, FR-031, FR-032, NFR-006, CON-004
Open-questions: Q-043, PQ-44

## FR-022 - Mismatch alert and refund
Owning-gate: 2
Links: BR-002, BR-008
Verification: VER-021
Applies-to: Kenya and Qatar
Statement: A renter can raise a mismatch alert when the home does not match its tour or listing; the listing is not hidden at once: it shows "under review" and new reservations pause while the app support team checks the alert within 24 hours; a confirmed mismatch hides the listing until corrected with a new tour, refunds the renter's fee within 3 days and gives the landlord a strike; a rejected alert returns the listing to normal; a report the support team finds false costs the renter reward points.
Source: SRC-010 (Q-005, Q-011, Q-018 item 12), SRC-012 (Q-020), SRC-013 (Q-042)
Rationale: Carries out the guardrail (BR-002) and the refund rule (BR-008), without letting one renter take down a listing by raising a false alert (review finding F-011).
Owner: risk-owner
Priority: must
Consequence-of-omission: Mismatches go unrecorded and renters lose money.
Example: Given a renter who finds the kitchen clearly smaller than shown, when they raise a mismatch alert with a photo at 15:00, then the listing shows "under review" and takes no new reservations; when the support team confirms it by 15:00 the next day, then the listing is hidden, the renter is refunded within 3 days and the landlord gets a strike.
Acceptance-oracle: (1) A renter can raise an alert during the hold. (2) On an alert, the listing stays visible marked "under review" and refuses new reservations. (3) Each alert is decided by a support team account within 24 hours, and the decision is recorded. (4) A confirmed mismatch hides the listing until corrected with a new tour, refunds the fee within 3 days and adds one strike to the landlord (FR-031). (5) A rejected alert removes the "under review" mark and reopens reservations. (6) A report marked false removes reward points from the renter. (7) Confirmed mismatches are counted for the guardrail.
Assumptions: Reading R-05: a "false report" is one the support team marks as false, not every rejected alert; komy to confirm (PQ-51). What happens to the renter's hold after a rejected alert is open (E11, PQ-44).
Dependencies: FR-010, FR-021, FR-031, NFR-006, NFR-007
Open-questions: Q-037, PQ-44, PQ-51

## FR-023 - Contract and move-in photos
Owning-gate: 2
Links: BR-013, BR-004
Verification: VER-022
Applies-to: Kenya and Qatar (contract law: pending Q-015, RN-05; estate-agent exposure RISK-005; template RISK-016)
Statement: The landlord uploads their own rental contract or uses the app's generic contract, which the landlord may amend, and attaches it to the listing (shown to renters before paying, FR-032); after the renter confirms the match, both parties finish the agreement on that contract; the renter can take dated move-in photos of the home's condition, kept in the app.
Source: SRC-010 (Q-018 item 16), SRC-012 (Q-025), SRC-013 (Q-041)
Rationale: Carries out BR-013.
Owner: product-owner
Priority: must
Consequence-of-omission: The deal finishes off the app with no record of the home's condition.
Example: Given a listing whose landlord uploaded their own contract, when a renter opens the listing, then they can read it; when the renter later takes move-in photos, then they are stored in the renter's account with dates.
Acceptance-oracle: (1) The landlord can upload a contract or choose the generic contract. (2) The landlord can edit the generic contract before attaching it. (3) The renter can open the contract. (4) Move-in photos are dated and kept in the renter's account.
Assumptions: Signing in the app (reading R-13), and whether the landlord sees the photos (Q-035).
Dependencies: FR-021, FR-032
Open-questions: Q-015, Q-035, PQ-51

## FR-024 - Registration approval by komy's team
Owning-gate: 2
Links: BR-006
Verification: VER-040
Applies-to: Kenya and Qatar
Statement: The registration approver in komy's team reviews each new lister's ID together with their estate-agent licence (agents), proof of owning the building (private landlords), or signed landlord letter plus the landlord's proof of owning the building (caretakers), and approves or refuses the registration with a reason; a registration with an ID alone is refused; the lister is told the result.
Source: SRC-012 (Q-019, Q-024, Q-031, Q-032)
Rationale: komy named the person who approves new registrations as the only one allowed to open IDs; their approval is what makes a lister trusted.
Owner: product-owner
Priority: must
Consequence-of-omission: Unchecked listers publish, and the badge means nothing.
Example: Given a private landlord who uploaded an ID and a document showing they own the building, when the approver approves both, then the account can publish and the badge appears.
Acceptance-oracle: (1) Every registration has a recorded decision, date and, if refused, reason. (2) Only the registration approver role can record the decision. (3) The lister sees the result. (4) The time limit for a decision, and who decides when the approver is away, are excluded until PQ-45 is answered.
Assumptions: none
Dependencies: FR-001
Open-questions: Q-012, PQ-45

## FR-025 - Data kept and deleted on schedule
Owning-gate: 2
Links: BR-014
Verification: VER-041
Applies-to: Kenya and Qatar (Qatar pending RN-05)
Statement: Each kind of data is kept and deleted as follows. Live listings and their tours: never deleted while live (Q-038). Unrented listings and their tours, clips and measurements: deleted 6 months after the listing is removed or stops being paid for (Q-038). Lister IDs, licences, ownership proofs and landlord letters: kept while the lister has any live listing, deleted one year after their last listing ends (Q-038). A rented home's listing, tour and move-in photos: kept one year (Q-024), counted from the date the home is marked rented (reading R-04). Payment, refund and dispute records: kept as long as Kenyan or Qatari law requires; the period is not yet known (CON-005). Not yet set by komy, and therefore not deleted by any rule here: renter accounts (including renters who never reserve), strike and mismatch records, and deletion logs (PQ-53); PQ-53 also asks whether move-in photos should be kept longer when a tenancy runs past a year.
Source: SRC-012 (Q-024), SRC-013 (Q-038)
Rationale: komy's data-owner choices; limits what could leak (RISK-007) while keeping what the badge, the strike rule and legal duties need.
Owner: data-owner
Priority: must
Consequence-of-omission: Personal data and home videos pile up with no end, or records still in use are deleted.
Example: Given an agent whose last listing ends on 2027-06-01 and who has no other live listing, when 2028-06-01 passes, then the agent's ID copy and licence are deleted; given an agent who still has another live listing on that date, then nothing of theirs is deleted.
Acceptance-oracle: (1) No data of a live listing is deleted. (2) An unrented listing's data is deleted 6 months after it is removed or stops being paid for. (3) A lister's ID and proofs are deleted one year after their last listing ends, and never while they have a live listing. (4) A rented home's listing, tour and move-in photos are deleted one year after the rented date (reading R-04, flagged until PQ-51). (5) No payment, refund or dispute record is deleted until the legal period is known (CON-005). (6) Each deletion is logged without the deleted content.
Assumptions: Reading R-04, see Statement.
Dependencies: FR-011, CON-005
Open-questions: Q-015, PQ-51, PQ-53

## FR-026 - Exact address shown only after paying
Owning-gate: 2
Links: BR-014
Verification: VER-035
Applies-to: Kenya and Qatar
Statement: Before a renter pays the reservation fee for a home, the app shows only its general area; the exact address is shown to that renter once the fee is paid.
Source: SRC-012 (Q-024)
Rationale: komy's data-owner choice; reduces exposure of home locations (RISK-013).
Owner: data-owner
Priority: must
Consequence-of-omission: Anyone browsing could find homes' exact addresses, helping scammers or burglars.
Example: Given a visitor browsing, when they open a listing, then they see the neighbourhood only; after they pay the reservation fee, they see the exact address.
Acceptance-oracle: (1) No page, clip stamp, commute result or shared link shows the exact address to a renter who has not paid for that home. (2) After payment, the renter sees the exact address.
Assumptions: none
Dependencies: FR-020
Open-questions: none

## FR-027 - Two languages per country
Owning-gate: 2
Links: BR-009, BR-011
Verification: VER-042
Applies-to: Kenya (English and Swahili), Qatar (English and Arabic)
Statement: The Kenya build is available in English and Swahili, and the Qatar build in English and Arabic; the user can choose either language.
Source: SRC-012 (Q-028)
Rationale: komy's choice of languages for each country.
Owner: product-owner
Priority: must
Consequence-of-omission: Renters and listers who do not read English well cannot use the app or understand the fee terms.
Example: Given a renter in Qatar who chooses Arabic, when they open a listing and the fee terms, then the app's text shows in Arabic.
Acceptance-oracle: (1) Every screen, message and the fee terms of the Kenya build exist in English and Swahili. (2) Every screen, message and the fee terms of the Qatar build exist in English and Arabic. (3) The user can switch language at any time.
Assumptions: none
Dependencies: none
Open-questions: none

## FR-028 - Landlord account and approval of each listing made for them
Owning-gate: 2
Links: BR-006, BR-008
Verification: VER-043
Applies-to: Kenya and Qatar (Qatar ID rules: pending RN-05)
Statement: When an agent or caretaker lists a home, the landlord has their own account opened with phone number and ID; the landlord approves each listing in the app before it goes live; the reservation fee for that home is paid only to the landlord's own account.
Source: SRC-013 (Q-040)
Rationale: Makes the landlord, not a go-between, the payee (the scam pattern in SRC-007 and the agent exposure in RISK-005) and gives the landlord a say before their home is listed.
Owner: product-owner
Priority: must
Consequence-of-omission: A caretaker or agent could list a home and collect fees without the landlord knowing.
Example: Given a caretaker who completed a listing for a landlord, when the landlord has not yet approved it in their own account, then the listing is not shown; when the landlord approves it, then it goes live and any reservation fee for it is paid to the landlord's account.
Acceptance-oracle: (1) A listing made by an agent or caretaker names a landlord account opened with phone number and ID. (2) It does not go live until that landlord account approves it, and the approval and its date are recorded. (3) Every fee paid out for that home goes to the landlord's account. (4) A listing the landlord refuses never goes live.
Assumptions: Reading R-07: the landlord's account pays no subscription when used only to approve; komy to confirm (PQ-51). Whether the registration approver also reviews the landlord's own ID, and whether the landlord's approval counts as agreement to the go-between uploading their ownership proof, are open (PQ-49).
Dependencies: FR-001, FR-024
Open-questions: PQ-49, PQ-51

## FR-029 - Viewing booked in the app, confirmed by the landlord, and renter check-in
Owning-gate: 2
Links: BR-008, BR-001
Verification: VER-044
Applies-to: Kenya and Qatar
Statement: During a hold, the renter books a viewing time in the app; the landlord confirms the time in the app within 12 hours; at the viewing, the renter checks in with the phone's location; the app records the request, the confirmation (or its absence) and the check-in with times, so the end states E5, E6 and E7 can be told apart without relying on either party's word.
Source: SRC-013 (Q-039)
Rationale: komy chose these records as the proof that separates "could not view" (refund) from "changed my mind" or "did not come" (no refund) (review finding F-001).
Owner: product-owner
Priority: must
Consequence-of-omission: Refund disputes turn on one person's word against another's.
Example: Given a renter who requests a viewing at 09:00 for 17:00 the same day, when the landlord confirms at 10:30 and the renter checks in at the home at 17:02, then the app stores the request, the confirmation and the check-in with their times and location.
Acceptance-oracle: (1) A viewing time can only be booked and confirmed in the app. (2) The landlord's confirmation is recorded with its time, and the 12-hour limit is visible to both parties. (3) A check-in records time and phone location. (4) For every hold, the app can show which of E5, E6 and E7 applies from these records alone. (5) What happens when 12 hours pass without confirmation, and when the only time is after the hold ends, is excluded until PQ-44 is answered.
Assumptions: Reading R-10: the 12 hours count from the renter's request; komy to confirm (PQ-51). How close the phone must be to the home to count as checked in is a Gate 3 detail; RISK-018 covers location failures and faking.
Dependencies: FR-020
Open-questions: PQ-44, PQ-51

## FR-031 - Strikes and removal of a landlord
Owning-gate: 2
Links: BR-006, BR-002
Verification: VER-045
Applies-to: Kenya and Qatar
Statement: A landlord gets a strike when a mismatch on their home is confirmed or when they refuse to rent after the renter confirmed a match; at 3 strikes the landlord is removed.
Source: SRC-013 (Q-039, Q-042)
Rationale: Gives RISK-002 (fake listings) a step that stops a bad landlord, not only one listing (review finding F-009).
Owner: product-owner
Priority: must
Consequence-of-omission: A landlord proven to mislead renters could keep listing.
Example: Given a landlord with 2 strikes, when the support team confirms a mismatch on another of their homes, then the landlord has 3 strikes and is removed.
Acceptance-oracle: (1) Each confirmed mismatch and each refusal to rent after a match adds one strike to the landlord, with date and reason recorded. (2) At 3 strikes the landlord is removed. (3) The rest of the rule (what "removed" covers, holds on their other homes, strike expiry, strikes for the agent or caretaker, fraud outside strikes, re-registration) is excluded until PQ-44, PQ-51 and PQ-52 are answered.
Assumptions: Reading R-11: the strike goes to the landlord even when an agent or caretaker listed. Reading R-12: "removed" means the approval is withdrawn, the badge removed and their listings stop being shown. komy to confirm both (PQ-51).
Dependencies: FR-022, FR-021, FR-002
Open-questions: PQ-44, PQ-51, PQ-52

## FR-032 - Full contract terms shown before paying
Owning-gate: 2
Links: BR-013, BR-008
Verification: VER-046
Applies-to: Kenya and Qatar (contract law: pending Q-015, RN-05)
Statement: Before paying the reservation fee, the renter can read the full contract attached to the listing, including rent, deposit, notice period and house rules; the version shown when the renter paid is kept with the reservation, so a later change by the landlord can be detected; refusing that same version after paying counts as change of mind (E3), and a landlord change after payment refunds the renter (E4).
Source: SRC-013 (Q-039, Q-041)
Rationale: Removes "pay before you know the terms" (SRC-007, review finding F-005) and gives E3 and E4 a record to rely on.
Owner: product-owner
Priority: must
Consequence-of-omission: Renters lose fees over terms they could not see when they paid.
Example: Given a listing with a contract stating a two-month deposit, when a renter pays and the landlord later changes it to three months, then the change is detected against the version the renter paid on and, if the renter does not accept it, the renter is refunded within 3 days.
Acceptance-oracle: (1) The pay button is available only after the full contract is shown to the renter. (2) The contract shows rent, deposit, notice period and house rules. (3) The version shown at payment is stored with the reservation. (4) A later change is shown to the renter as a change, and E4 applies if they do not accept it. (5) Refusing the unchanged version is recorded as E3.
Assumptions: Reading R-06: a listing cannot take reservations until its contract is attached; komy to confirm (PQ-51).
Dependencies: FR-023, FR-020
Open-questions: Q-015, Q-035, PQ-51

## FR-033 - What the listing shows renters about its checks
Owning-gate: 2
Links: BR-001, BR-002
Verification: VER-047
Applies-to: Kenya and Qatar (Kenya misleading claims: CON-003)
Statement: The listing shows renters its check history; exactly what it shows is komy's decision (PQ-46). **Proposal for komy, not decided:** a listing no renter has checked yet is labelled "not yet checked by a renter"; after that it shows the date of the latest renter check, how many renter checks found a match, and whether a mismatch was confirmed and when the home was re-filmed.
Source: SRC-012 (Q-019), SRC-013 (Q-042); review finding F-004
Rationale: The goal promises a checked tour, but under Q-019 the first renter sees a tour nobody has checked; showing the status honestly keeps the promise true (CON-003).
Owner: product-owner
Priority: must
Consequence-of-omission: Renters may believe an unchecked tour was checked, which may be a misleading representation in Kenya (CON-003) and weakens trust (RISK-001).
Example: Given a new listing that no renter has viewed, when a renter opens it, then it is not described as checked.
Acceptance-oracle: (1) A listing no renter has checked is never described as checked. (2) The remaining content of the check history is excluded until PQ-46 is answered.
Assumptions: Reading R-14 (meaning of "checked" in the goal); komy to confirm (PQ-51).
Dependencies: FR-010, FR-022
Open-questions: PQ-46, PQ-51

## NFR-001 - The hold lasts exactly 3 days
Owning-gate: 2
Links: FR-020
Verification: VER-019
Applies-to: Kenya and Qatar
Quality: correctness (timing)
Source: SRC-010 (Q-017)
Owner: product-owner
Priority: must
Scenario: A renter (source) pays a reservation fee (stimulus) in the live service (environment) on a listing (artifact); the home is held and released automatically at the end (response).
Measure: hold ends 3 days (72 hours) after payment is confirmed, within 5 minutes; 0 holds end early or run past that
Verification-method: automated test with a controlled clock

## NFR-002 - A tour lasts 3 to 8 minutes
Owning-gate: 2
Links: FR-005
Verification: VER-024
Applies-to: Kenya and Qatar
Quality: usability (tour length)
Source: SRC-010 (Q-003), SRC-012 (Q-023)
Owner: product-owner
Priority: must
Scenario: A lister (source) films a tour (stimulus) in the app (environment) for a listing (artifact); the app accepts only tours within komy's limits (response).
Measure: 100% of accepted tours last at least 3 minutes and at most 8 minutes; 0 tours outside that range accepted
Verification-method: automated test with tours shorter than, within and longer than the limits

## NFR-003 - Lister ID documents are seen only by the registration approver
Owning-gate: 2
Links: FR-001, FR-002, FR-024
Verification: VER-025
Applies-to: Kenya and Qatar
Quality: security and privacy
Source: SRC-010 (Q-007), SRC-012 (Q-024), SRC-008 (property and identity data may be sensitive in Kenya)
Owner: data-owner
Priority: must
Scenario: A renter, a lister, an anonymous visitor or a team member who is not the registration approver (source) tries to open a lister's ID document (stimulus) in a test copy with made-up data (environment) through any page or link (artifact); access is refused (response).
Measure: 0 ID documents reachable by any role other than the registration approver across every page and link tested
Verification-method: automated access test plus inspection

## NFR-004 - Personal-data breach reported within 72 hours (Kenya)
Owning-gate: 2
Links: FR-001, FR-019, CON-002
Verification: VER-026
Applies-to: Kenya (Qatar pending RN-05)
Quality: security and privacy (incident response)
Source: SRC-008 Q6 (low confidence; specialist to confirm, Q-015)
Owner: data-owner
Priority: must
Scenario: A breach of renters' or listers' personal data (source) is discovered (stimulus) in the live Kenya service (environment), affecting accounts, IDs or videos (artifact); the regulator and affected people are told (response).
Measure: regulator notified within 72 hours of discovery; affected people told without undue delay
Verification-method: drill against a written breach procedure

## NFR-005 - App-camera measurements within 5% of the real size
Owning-gate: 2
Links: FR-008, FR-013, BR-002
Verification: VER-007, VER-039
Applies-to: Kenya and Qatar
Quality: accuracy
Source: SRC-010 (Q-011, Q-018), SRC-012 (Q-023)
Owner: risk-owner
Priority: must
Scenario: A tester, or a renter at a viewing (source), measures an area of a listed home with a tape (stimulus) during a test, a sample re-measurement or a mismatch report (environment) for its listing (artifact); the shown measurement is close to the real one (response).
Measure: every shown measurement is within 5% of the real measurement, above or below; 0 confirmed listings outside 5%. Flag: what the 5% applies to (each length and width, or floor area), the unit and the reference method are not yet decided (PQ-48); a 5% error on each side gives about 10% on area, so the answer changes which listings pass
Verification-method: Gate 3 spike on sample rooms, then sample re-measurement after launch and review of mismatch reports, using the method komy sets in PQ-48

## NFR-006 - Refunds paid within 3 days
Owning-gate: 2
Links: FR-021, FR-022
Verification: VER-020, VER-021
Applies-to: Kenya and Qatar
Quality: timeliness
Source: SRC-012 (Q-020)
Owner: product-owner
Priority: must
Scenario: A renter (source) becomes due a refund through one of the end states E4, E6, E7, E8, E9 or E10 (stimulus) in the live service (environment) for a reservation (artifact); the fee is returned (response).
Measure: 100% of refunds sent within 3 days (72 hours) of the end state being recorded or of the support team's decision; the support team's own decision time is 24 hours for mismatch alerts (NFR-007) and not yet set for other disagreements (PQ-45)
Verification-method: automated test with a controlled clock and a payment stand-in; monthly report after launch

## NFR-007 - Mismatch alerts are decided within 24 hours
Owning-gate: 2
Links: FR-022
Verification: VER-021
Applies-to: Kenya and Qatar
Quality: timeliness
Source: SRC-013 (Q-042)
Owner: product-owner
Priority: must
Scenario: A renter (source) raises a mismatch alert (stimulus) in the live service (environment) on a listing (artifact); the listing shows "under review", new reservations pause, and the app support team records a decision (response).
Measure: 100% of mismatch alerts decided within 24 hours of being raised; a listing stays "under review" for at most 24 hours
Verification-method: automated test with a controlled clock for the "under review" state; monthly report of decision times after launch

## CON-001 - Kenya and Qatar are two separate repositories
Owning-gate: 2
Links: BR-011, OUTCOME-001
Verification: VER-028
Applies-to: Kenya and Qatar
Statement: The Kenya service and the Qatar service are planned in this initiative and built as two different repositories.
Source: SRC-009 (Q-004)
Owner: sponsor
Rationale: komy's decision: "plan both and build both 2 differnet repo."
Open-questions: none

## CON-002 - Kenya build handles personal data under Kenya's Data Protection Act 2019
Owning-gate: 2
Links: FR-001, FR-005, FR-019, BR-006, BR-014
Verification: VER-027
Applies-to: Kenya
Statement: The Kenya build collects and uses personal data of listers, renters, tenants and neighbours within Kenya's Data Protection Act 2019; which specific duties apply (registration, sensitive-data grounds, impact assessment, breach notice) is not settled and must be confirmed by a Kenyan specialist.
Source: SRC-008 (Act in force since 2019: medium; specifics: low)
Owner: data-owner
Rationale: The Act is in force and the app handles IDs, phone numbers, property details and home videos.
Open-questions: Q-015

## CON-003 - Kenya build makes no misleading claims about homes or fees
Owning-gate: 2
Links: BR-002, BR-008
Verification: VER-027
Applies-to: Kenya (Qatar pending RN-05)
Statement: In Kenya, false or misleading representations, including about rights and remedies, are unfair practices; tours, listings and the description of refund and no-refund rules must not mislead.
Source: SRC-008 (Consumer Protection Act 2012 s.12; rule medium confidence, application low)
Owner: risk-owner
Rationale: Matches komy's guardrail and bears on how the reservation fee terms are worded.
Open-questions: Q-015

## CON-004 - Reservation fees are held by a licensed payment provider, not the app
Owning-gate: 2
Links: BR-008, FR-021
Verification: VER-048, VER-027
Applies-to: Kenya and Qatar (Kenya: RISK-004; Qatar pending RN-05)
Statement: The renter's reservation fee is held by a licensed payment provider, not by the app, until the hold's outcome is clear, and is then paid to the landlord or refunded to the renter on the app's instruction. Which provider is a Gate 3 choice; komy named M-Pesa only as an example. Whether this arrangement is lawful, and whether the app needs its own authorisation, is for a lawyer to confirm.
Source: SRC-013 (Q-039 "Money held by a licensed payment provider such as M-Pesa, not the app, until the outcome is clear, lawyer to confirm"); SRC-008 point 4
Owner: sponsor
Rationale: komy's decision; using an already authorised provider may avoid the app needing payment authorisation in Kenya (SRC-008, low; RISK-004).
Open-questions: Q-015, Q-043

## CON-005 - Payment, refund and dispute records are kept as long as the law requires
Owning-gate: 2
Links: BR-014, FR-025
Verification: VER-027
Applies-to: Kenya and Qatar
Statement: Records of subscriptions, reservation fees, payouts, refunds and support decisions are kept for as long as Kenyan or Qatari law requires (tax, anti-money-laundering, consumer or other duties); the period is not known and must be confirmed by a lawyer before any such record is deleted.
Source: SRC-013 (Q-038 "Payment and dispute records kept as long as Kenyan or Qatari law requires, lawyer to confirm the period"); SRC-008 points c and f
Owner: data-owner
Rationale: komy's decision; deleting money records early may break a legal duty (review finding F-002).
Open-questions: Q-015, RN-05, RN-06

## CON-006 - Privacy notices, data-subject requests and provable consent: duties to be confirmed
Owning-gate: 2
Links: BR-014, FR-001, FR-019, FR-004, FR-028
Verification: VER-027
Applies-to: Kenya (Qatar pending RN-05)
Statement: Open constraint. The Kenya build processes personal data of listers, landlords, renters, tenants and neighbours under the Data Protection Act 2019 (CON-002). Whether the Act requires telling people what is collected and why, handling requests to see, correct or delete their data, and keeping consent that can be shown later (tenant permission to film, a landlord's agreement when someone else uploads their ownership proof), and within what time limits, is not established by the evidence: SRC-008 did not read those sections, though its point b says express consent has been required for filming. A Kenyan specialist must confirm the duties (Q-015); how the team handles them is komy's decision (PQ-49).
Source: SRC-008 (points a and b; "Not found: exact s.25/30/31/41 text"); review finding F-010
Owner: data-owner
Rationale: The profile is sensitive (SRC-011); building without these rules risks a breach of the Act and rework.
Open-questions: Q-015, Q-036, PQ-49

## RISK-001 - Renters distrust paying before viewing, and scammers imitate the reservation flow
Owning-gate: 2
Links: BR-008, FR-020, OUTCOME-001
Verification: VER-029
Applies-to: Kenya and Qatar
Statement: Consumer advice in Kenya and Qatar, and Qatar's Ministry of Interior, tell renters never to pay a booking fee before seeing a home (SRC-007); renters may refuse to reserve, missing the 50-a-month target, and scammers may copy the app's look to collect "reservation fees" off the app.
Likelihood: high
Impact: high
Treatment: proposed reduce: fee held until the renter confirms the match (FR-021), refund within 3 days in the cases komy set (FR-021, FR-022, NFR-006), live video viewing before paying (FR-018), verified badge with licence or ownership proof (FR-002), clear fee terms in two languages (CON-003, FR-027); test renters' willingness before launch; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-002 - Fake or copied listings get through
Owning-gate: 2
Links: BR-001, BR-006
Verification: VER-040, VER-001
Applies-to: Kenya and Qatar
Statement: Someone lists a home they do not control, using a real ID or a copied home, and collects reservation fees (SRC-007 scam patterns); with no team check before the first renter (Q-019), the first renter is the one who finds out.
Likelihood: medium
Impact: high
Treatment: proposed reduce: registration approval of ID and licence or ownership proof (FR-024), in-app filming with location stamp (FR-005), fee held until confirmation (FR-021), live viewing before paying (FR-018); every lister, caretakers included, must show a licence or ownership proof to list (Q-032); the landlord approves each listing made for them and is the only payee (FR-028, Q-040); 3 strikes remove a landlord (FR-031); what happens on fraud outside the strike count is open (PQ-52); acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-003 - Tenants or neighbours filmed without agreement
Owning-gate: 2
Links: FR-004, FR-005, FR-007, FR-018
Verification: VER-031
Applies-to: Kenya and Qatar (Qatar pending RN-05)
Statement: Tours, street clips or live viewings show people, faces, belongings or documents of tenants or neighbours without their consent; Kenyan courts and the data protection office have required express consent and penalised unconsented filming (SRC-008, low to medium).
Likelihood: medium
Impact: high
Treatment: proposed reduce: komy's rule (Q-014) that an occupied home is filmed only when the tenant is absent and after the tenant's permission (FR-004); still open: how permission is recorded, live viewings of occupied homes, and neighbours in street clips (Q-036); acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-004 - Holding and passing on reservation fees may need payment authorisation (Kenya)
Owning-gate: 2
Links: FR-020, FR-021, FR-003
Verification: VER-027
Applies-to: Kenya (Qatar pending RN-05)
Statement: An app that collects a renter's fee, holds it, then pays the landlord or refunds the renter may need Central Bank of Kenya authorisation as a payment service provider; using an already authorised provider may avoid this, but no source confirms where the line is; the draft National Payment System Bill 2026 may change the rules (SRC-008, low).
Likelihood: medium
Impact: high
Treatment: proposed reduce: Kenyan specialist to confirm (Q-015) before the payment route is chosen at Gate 3; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-005 - The app may count as an estate agent (Kenya)
Owning-gate: 2
Links: BR-008, FR-023, BR-004
Verification: VER-027
Applies-to: Kenya (Qatar pending RN-05)
Statement: Acting "in connection with the letting" of property may require registration under the Estate Agents Act, with anti-money-laundering duties added in 2025; a platform that approves listers, takes reservation fees and supplies a generic rental contract may fall within it; unregistered practice is an offence (SRC-008, low).
Likelihood: medium
Impact: high
Treatment: proposed reduce: Kenyan specialist to confirm (Q-015); supplying the generic contract (Q-025) may add to the exposure; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-006 - Registration and sensitive-data duties under Kenyan data protection law
Owning-gate: 2
Links: CON-002, FR-001
Verification: VER-027
Applies-to: Kenya
Statement: The app may need to register with the data protection office regardless of size, and landlords' property details may be sensitive personal data needing stricter grounds and an impact assessment (SRC-008, low to medium).
Likelihood: medium
Impact: medium
Treatment: proposed reduce: Kenyan specialist to confirm (Q-015); data-owner limits already set (BR-014: no renter ID, one approver sees IDs, address after paying, set keeping times); acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-007 - Breach of IDs, accounts or home videos
Owning-gate: 2
Links: FR-001, FR-005, NFR-003
Verification: VER-025, VER-026
Applies-to: Kenya and Qatar
Statement: Lister IDs, licences, ownership documents, renter accounts, or videos and stamps revealing a home's exact location and contents leak, exposing people to fraud or burglary.
Likelihood: medium
Impact: high
Treatment: proposed reduce: only the registration approver opens IDs (NFR-003), breach procedure (NFR-004), deletion on schedule (FR-025); acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-008 - Fee terms are unclear or unlawfully framed
Owning-gate: 2
Links: BR-008, FR-021
Verification: VER-027, VER-029
Applies-to: Kenya and Qatar (Qatar pending RN-05)
Statement: The no-refund-on-change-of-mind rule and the refund cases are unclear to renters or framed in a way Kenyan consumer law treats as misleading; whether a reservation fee carries cancellation or disclosure duties was not found (SRC-008, low).
Likelihood: medium
Impact: medium
Treatment: proposed reduce: refund cases are now set (Q-020); have the wording checked (Q-015) and tested with renters in each language (VER-029, FR-027); acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-009 - Kenyan laws are changing
Owning-gate: 2
Links: CON-002, FR-020
Verification: VER-027
Applies-to: Kenya
Statement: The Estate Agents Act was amended in 2025 and may be repealed; the payment law may be replaced by the 2026 Bill; conclusions drawn now may date before launch (SRC-008).
Likelihood: medium
Impact: medium
Treatment: proposed reduce: re-check the legal points shortly before launch (Q-015); acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-010 - Qatar rules are not yet researched
Owning-gate: 2
Links: CON-001, BR-008, FR-005
Verification: VER-032
Applies-to: Qatar
Statement: Nothing is known yet about Qatar's rules on personal data, filming inside homes, property brokerage and listing platforms, payments and consumer protection (RN-05); SRC-007 only shows a real estate regulator listing licensed participants and a scam alert. komy wants the same features and fee rules in Qatar (Q-022), which may need changes once the rules are known.
Likelihood: high
Impact: high
Treatment: proposed reduce: research RN-05 and a Qatari specialist before the Qatar build's requirements are relied on (Q-015 covers Kenya only); acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-011 - Renter-only checking lets mismatches reach the first renter, and rewards may be gamed
Owning-gate: 2
Links: BR-001, FR-010, FR-024
Verification: VER-033
Applies-to: Kenya and Qatar
Statement: With no team check before the first renter (Q-019), the first renter of a home that does not match travels for nothing; the refund returns the fee but not the trip. Rewards for checking may tempt false confirmations or false mismatch reports. Abuse path (review finding F-011): a renter who reserves could raise a false alert to pause a competitor's or a disliked listing; under komy's rule (Q-042) the listing stays visible "under review" and takes no new reservations for up to 24 hours. Registration approvals by one person may also pile up, with no time limit and no backup (Q-012, PQ-45).
Likelihood: medium
Impact: high
Treatment: proposed reduce: live viewing before paying (FR-018), refund within 3 days (NFR-006), support team decides alerts within 24 hours (FR-022, NFR-007), false reports cost reward points (Q-042), reward rules that do not pay for a particular result (Q-037); approval time limit and backup approver (PQ-45); size approvals against the 50-a-month target (Q-012); acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-012 - False or harmful past-tenant reviews
Owning-gate: 2
Links: FR-014
Verification: VER-013
Applies-to: Kenya and Qatar
Statement: Reviews may be fake, unfair to a landlord, or reveal personal details of past tenants or landlords.
Likelihood: medium
Impact: medium
Treatment: proposed reduce: rules on who may review and how reviews are removed (Q-026); acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-013 - Exact home locations exposed
Owning-gate: 2
Links: FR-005, FR-007, FR-015, FR-026
Verification: VER-035
Applies-to: Kenya and Qatar
Statement: Location stamps, street clips and commute checks could reveal the exact address of homes, some occupied, to anyone browsing without an account (FR-012), helping scammers or burglars.
Likelihood: medium
Impact: medium
Treatment: proposed reduce: exact address only after paying (FR-026, Q-024); a street clip may still show where the home is; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-014 - Tax treatment of fees not researched
Owning-gate: 2
Links: FR-003, FR-021
Verification: VER-027
Applies-to: Kenya and Qatar
Statement: How landlords' subscriptions and reservation fees passed to landlords are taxed is unknown in both countries (SRC-008 point f; RN-06).
Likelihood: medium
Impact: medium
Treatment: proposed reduce: research RN-06 and specialist check; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-015 - Too few landlords list to reach 50 reservations a month
Owning-gate: 2
Links: OUTCOME-001, BR-007
Verification: VER-036
Applies-to: Kenya and Qatar
Statement: Landlords must pay a monthly subscription, film and measure the home themselves (or through an agent or caretaker) and be approved; no landlord has been consulted, so whether enough will list to support 50 reservations a month across both countries by end of 2027 is untested.
Likelihood: medium
Impact: high
Treatment: proposed reduce: talk to landlords before building, and settle the subscription amount (Q-030) and the landlord benefit (BR-012, Q-027); acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-016 - The generic contract is drafted by Claude and is not legal advice
Owning-gate: 2
Links: BR-013, FR-023
Verification: VER-038
Applies-to: Kenya and Qatar (Qatar pending RN-05)
Statement: komy chose Claude to write the app's generic rental contract (Q-025). Claude is not a lawyer; a contract it drafts may miss terms Kenyan or Qatari law requires, include terms that are unenforceable or unfair, or be worded in a way that harms landlords or renters who rely on it. Whether a Kenyan lawyer reviews it is open (Q-015); no Qatari review is planned.
Likelihood: medium
Impact: high
Treatment: proposed reduce: have a lawyer in each country review the template before any renter or landlord uses it (Q-015); acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-017 - A phone camera may not measure rooms within 5%
Owning-gate: 2
Links: BR-010, FR-013, NFR-005
Verification: VER-039
Applies-to: Kenya and Qatar
Statement: komy wants the app camera to measure every room, bathroom and balcony within 5% (Q-023); whether that is possible on the phones listers use, in dim or small rooms, is not known and is a Gate 3 question. If it is not, listings would show sizes that fail the guardrail, or the method would have to change.
Likelihood: medium
Impact: high
Treatment: proposed reduce: Gate 3 spike measuring sample rooms on typical phones against tape measurements before the method is chosen; what happens if it fails, or a lister's phone cannot measure, is open (PQ-50); acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-018 - Viewing check-in by phone location can fail or be faked
Owning-gate: 2
Links: FR-029, BR-008
Verification: VER-044
Applies-to: Kenya and Qatar
Statement: The end states E5 to E7 (Q-039) decide who gets the fee from in-app records, including the renter's check-in by phone location. Location may be off, imprecise indoors, or faked, and a landlord may claim to have been present when the renter checked in alone; a wrong record moves money to the wrong party.
Likelihood: medium
Impact: medium
Treatment: proposed reduce: the support team decides contested cases (Q-020) within a time limit to be set (PQ-45); the Gate 3 design sets how check-in is confirmed; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## VER-001 - Lister sign-up needs phone, ID and proof, and approval before publishing
Owning-gate: 2
Method: automated test: sign up as landlord, agent and caretaker with and without ID, and with an ID alone (no licence or ownership proof); try to publish before and after approval
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-002 - Badge only with approved ID plus licence or ownership proof
Owning-gate: 2
Method: automated test over agents with and without an approved licence, private landlords with and without approved ownership proof, caretakers with and without an approved landlord letter and landlord ownership proof, and withdrawn approvals
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-003 - Monthly subscription gates publishing
Owning-gate: 2
Method: automated test with a payment stand-in returning success and failure, and a month with no payment; an agent account with several landlord-approved homes paying one subscription
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-004 - Guided listing and checklist block incomplete submissions
Owning-gate: 2
Method: automated test skipping each step and checklist item in turn
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-005 - Tours only from the in-app camera, with date and location
Owning-gate: 2
Method: manual test on a phone trying to add a stored video; automated check that every tour has date and location
Environment: test copy with made-up data on a test phone
Evidence-owner: tester (building team)

## VER-006 - Every published listing has a dated street clip
Owning-gate: 2
Method: automated test over the published fixture set
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-007 - Area measurements complete and within 5%
Owning-gate: 2
Method: automated test that every recorded area (each room including hall, kitchen and living room, each bathroom, each balcony) has a measurement and unit; after launch, sample re-measurement of listed homes against the 5% limit using the quantity, unit and method komy sets (PQ-48), and review of measurement mismatch reports
Environment: test copy with made-up data; live sample after launch
Evidence-owner: tester (building team); live sample by product-owner

## VER-008 - Living facts present on every listing
Owning-gate: 2
Method: automated test submitting listings missing each fact
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-009 - Renter match check recorded and rewarded
Owning-gate: 2
Method: automated test: the renter with an active hold records match and mismatch; other users cannot; result and date stored; reward given; listing published with no prior team check
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-010 - Rented homes close; relisting needs a new tour
Owning-gate: 2
Method: automated test marking a home rented and relisting it
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-011 - Browsing works without an account
Owning-gate: 2
Method: automated test with no session opening search, listings and tours
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-012 - Measurements come from the app camera
Owning-gate: 2
Method: automated check that every stored measurement is marked as taken by the app camera with a date; test that an unmeasured area blocks submission
Environment: test copy with made-up data on a test phone
Evidence-owner: tester (building team)

## VER-013 - Reviews follow the review rules
Owning-gate: 2
Method: automated test posting reviews as allowed and disallowed users and removing a reported review
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-014 - Commute check shows an estimate without revealing the address
Owning-gate: 2
Method: automated test with a fixture destination; inspection of what location is shown before payment
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-015 - Questions and answers appear on the listing
Owning-gate: 2
Method: automated test asking and answering a question
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-016 - Shortlist and share
Owning-gate: 2
Method: automated test saving, removing and sharing homes; check shared link carries no name, phone number or exact address
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-017 - Live video viewing can be booked before paying and joined
Owning-gate: 2
Method: manual test with two test devices, booking as a renter who has not paid
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-018 - Reserving needs an account with name and phone only
Owning-gate: 2
Method: automated test reserving with and without an account; inspection that the account form asks for name and phone number and no ID
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-019 - Reservation fee and 3-day hold
Owning-gate: 2
Method: automated test with a controlled clock: fee equals the set share of rent, hold ends after 3 days, a second renter cannot reserve
Environment: test copy with made-up data and a payment stand-in
Evidence-owner: tester (building team)

## VER-020 - Fee release and refund cases
Owning-gate: 2
Method: automated test over each decided end state E1 to E10 in "Hold end states", checking the fee goes to the named party (landlord's own account, never an agent or caretaker) and refunds are timed against 3 days with a controlled clock; E11 to E16 added once PQ-44 and Q-043 are answered
Environment: test copy with made-up data and a payment stand-in
Evidence-owner: tester (building team)

## VER-021 - Mismatch alert, support decision and refund
Owning-gate: 2
Method: automated test raising an alert (listing shows "under review", new reservations refused), then confirming it (listing hidden, refund timed against 3 days, landlord strike), rejecting it (listing back to normal) and marking it false (reward points removed), with the 24-hour decision limit on a controlled clock; monthly count of confirmed mismatches and decision times after launch
Environment: test copy with made-up data; live report after launch
Evidence-owner: tester (building team); monthly count by product-owner

## VER-022 - Contract options and renter move-in photos
Owning-gate: 2
Method: automated test: upload a contract, choose and amend the generic one and attach it to a listing; renter opens it; renter takes dated photos and finds them in their account
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-023 - Landlord viewing count recorded against a target
Owning-gate: 2
Method: automated test of the per-listing viewing count; product-owner sets the baseline and target (Q-027)
Environment: test copy with made-up data
Evidence-owner: tester (building team); target by product-owner

## VER-024 - Tour length between 3 and 8 minutes
Owning-gate: 2
Method: automated test filming tours of 2 min 59 s, 3 min, 8 min and 8 min 1 s
Environment: test copy with made-up data on a test phone
Evidence-owner: tester (building team)

## VER-025 - ID documents reachable only by the registration approver
Owning-gate: 2
Method: automated access test across every page and link as anonymous, renter, lister, support team and registration approver accounts
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-026 - Breach procedure drill
Owning-gate: 2
Method: drill: simulated breach timed from discovery to regulator notice against the written procedure
Environment: tabletop exercise before launch
Evidence-owner: data-owner

## VER-027 - Kenyan legal points confirmed or risk accepted
Owning-gate: 2
Method: review of SRC-008 points (data protection, estate agents, payments, consumer wording, tax) by a Kenyan specialist if komy decides one is needed (Q-015); otherwise the risk-owner's recorded acceptance of each risk
Environment: before the Kenya build launches
Evidence-owner: risk-owner

## VER-028 - Scope and repository boundaries inspected
Owning-gate: 2
Method: inspection that the Kenya and Qatar builds are separate repositories and that neither offers sales, rent collection or property management
Environment: both repositories before launch
Evidence-owner: delivery-rep

## VER-029 - Renters understand and accept the reservation fee terms
Owning-gate: 2
Method: test of the fee wording, in each build's languages, with a small group of renters before launch, recording whether they would reserve and whether they read the refund rules correctly
Environment: prototype or test copy with made-up data
Evidence-owner: product-owner

## VER-031 - Occupied-home filming follows komy's rule
Owning-gate: 2
Method: automated test that filming an occupied home cannot start until the lister confirms the tenant is absent and gave permission; further checks once Q-036 is answered
Environment: test copy with made-up data
Evidence-owner: tester (building team); rule by data-owner

## VER-032 - Qatar rules researched before the Qatar build relies on its requirements
Owning-gate: 2
Method: research RN-05 recorded as evidence, then review by a Qatari specialist if komy decides
Environment: before Qatar requirements are frozen for build
Evidence-owner: risk-owner

## VER-033 - Mismatches at first viewings and approval workload measured in a pilot
Owning-gate: 2
Method: pilot counting how many first viewings end in a confirmed mismatch, how many renter checks look false, and how long registration approvals take, compared with what 50 reservations a month needs
Environment: pilot before launch
Evidence-owner: delivery-rep

## VER-035 - Exact address shown only after paying
Owning-gate: 2
Method: inspection of listing pages, stamps, clips, commute results and shared links as an anonymous visitor and as a renter before and after paying
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-036 - Landlord willingness checked before build
Owning-gate: 2
Method: conversations with landlords and agents in Kenya about paying a monthly subscription and filming tours, summarised as evidence
Environment: before Gate 3
Evidence-owner: product-owner

## VER-037 - Listings and search cover all of Kenya and Qatar
Owning-gate: 2
Method: automated test listing and searching made-up homes in several Kenyan counties and several parts of Qatar
Environment: test copies of both builds with made-up data
Evidence-owner: tester (building team)

## VER-038 - Generic contract reviewed by a lawyer or risk accepted
Owning-gate: 2
Method: review of the Claude-drafted generic contract by a lawyer in each country if komy decides (Q-015); otherwise the risk-owner's recorded acceptance of RISK-016
Environment: before the generic contract is offered to any user
Evidence-owner: risk-owner

## VER-039 - Phone-camera measurement spike
Owning-gate: 2
Method: Gate 3 spike: measure sample rooms, bathrooms and balconies with the chosen method on typical phones and compare with tape measurements against the 5% limit
Environment: real rooms with no people or personal belongings filmed, before the method is chosen
Evidence-owner: architect

## VER-040 - Registration approval recorded by the approver only
Owning-gate: 2
Method: automated test approving and refusing registrations as the approver and attempting it as other roles; check decision, date and reason are stored and shown to the lister
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-041 - Data deleted on schedule
Owning-gate: 2
Method: automated test with a controlled clock: a live listing is never deleted; an unrented listing removed or unpaid is deleted after 6 months; a lister's ID and proofs survive while any listing is live and are deleted one year after the last ends; a rented home's data is deleted one year after the rented date; payment and dispute records are not deleted; deletion logs hold no deleted content
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-042 - Both languages complete in each build
Owning-gate: 2
Method: inspection that every screen, message and the fee terms exist in English and Swahili (Kenya) and English and Arabic (Qatar); automated check for missing text
Environment: test copies of both builds
Evidence-owner: tester (building team)

## VER-043 - Landlord approves each go-between listing and is the only payee
Owning-gate: 2
Method: automated test: an agent and a caretaker each complete a listing; it stays hidden until the landlord account approves it; a refused listing never goes live; every payout for the home goes to the landlord account and none to the agent or caretaker
Environment: test copy with made-up data and a payment stand-in
Evidence-owner: tester (building team)

## VER-044 - Viewing booking, landlord confirmation and check-in recorded
Owning-gate: 2
Method: automated test with a controlled clock and simulated phone location: request, confirmation within and after 12 hours, check-in at and away from the home; check that E5, E6 and E7 are told apart from the records alone; manual check-in test on a real phone
Environment: test copy with made-up data on test phones
Evidence-owner: tester (building team)

## VER-045 - Strikes counted and landlord removed at 3
Owning-gate: 2
Method: automated test adding strikes through a confirmed mismatch and a refusal after match, checking the date and reason are recorded and that the third strike removes the landlord
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-046 - Contract shown before paying and later changes detected
Owning-gate: 2
Method: automated test: the pay button is unavailable until the contract is shown; the shown version is stored with the reservation; a landlord change after payment is flagged and leads to E4 if not accepted; refusing the unchanged version is recorded as E3
Environment: test copy with made-up data and a payment stand-in
Evidence-owner: tester (building team)

## VER-047 - Check history never overstates checks
Owning-gate: 2
Method: inspection and automated test that a listing with no renter check is never described as checked; further checks once PQ-46 sets what the history shows
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-048 - The app never holds reservation fees itself
Owning-gate: 2
Method: inspection of the Gate 3 payment design and of test payments that every reservation fee is collected, held and paid out or refunded by the licensed payment provider on the app's instruction
Environment: design review at Gate 3; test copy with a payment stand-in
Evidence-owner: architect

## Proposed questions
For the lead to record and ask. Ranked by decision impact. Resolution owner:
the lead. Answer owner for every question: komy (capacity named per
question). Recorded since the last pass and used in this rework: Q-033,
Q-034, Q-038 to Q-042 (answered 2026-12-22, cited as SRC-013) and Q-043
(open, non-blocking, Gate 3: failed or reversed payments and outages,
subscription grace period, available-again feature). Still open in the
register: Q-008, Q-010, Q-012, Q-013, Q-015, Q-026, Q-027, Q-029 (Gate 2,
non-blocking) and Q-030, Q-035, Q-036, Q-037, Q-043 (Gate 3, non-blocking).

### PQ-44 - Hold end states not yet covered (F-001, F-009)
- Class: blocking. Gate: 2. Due: before requirements freeze.
- Answer owner: komy (product-owner).
- Question: For each of these, who gets the reservation fee? (a) A mismatch alert is rejected by the support team (E11): does the hold continue, and does the renter then confirm or count as change of mind? (b) The renter never asks for a viewing time during the 3 days (E12). (c) The renter checked in, the landlord was there, but the renter records neither match nor mismatch before the hold ends (E13). (d) The only time the landlord offers is after the 3 days end (E14). (e) The landlord does not confirm within 12 hours: refund at once, or may the renter ask again? (f) A landlord is removed after 3 strikes while another of their homes is on hold (E15). (g) When is the fee paid out to the landlord: as soon as the renter confirms a match, or only once the landlord also commits to rent, since a landlord refusal after a match means a full refund (E1 versus E8)? (h) On change of mind, is the fee paid to the landlord at once or when the hold ends?
- Why it matters: Without these, the builder must invent who keeps money, and the app could hold money with no end (review F-001, RISK-004).
- Example answers: (b) and (c) count as change of mind, landlord keeps the fee; (g) paid only when the landlord confirms they will rent, or 24 hours after the renter's confirmation.

### PQ-51 - Confirm or correct the analyst's readings R-01 to R-14 (F-011)
- Class: blocking. Gate: 2. Due: before requirements approval.
- Answer owner: komy (product-owner; data-owner for R-04).
- Question: Are the readings in "Readings awaiting komy's confirmation" right? Please say yes or correct each one.
- Why it matters: Approving the requirements would otherwise turn these readings into rules without komy deciding them (review F-011).
- Example answers: "R-01 yes, R-07 no: the landlord pays too, all others yes".

### PQ-49 - Privacy notices, data requests and provable consent (F-010)
- Class: blocking. Gate: 2. Due: before requirements freeze.
- Answer owner: komy (data-owner).
- Question: (a) Who in your team handles a person's request to see, correct or delete their data, and in how many days (a lawyer will confirm the legal limit, Q-015)? (b) Should tenant permission to film be recorded in the app in a way that can be shown later, for example the tenant confirms by phone message, and may occupied homes be listed before that is settled (Q-036)? (c) If a tenant withdraws permission after filming, is the tour removed and the home re-filmed? (d) When an agent or caretaker uploads the landlord's ownership proof, does the landlord's in-app approval of the listing (Q-040) also count as the landlord's agreement, or must the landlord upload it themselves? (e) Does the registration approver also check the landlord's own ID?
- Why it matters: The profile is sensitive and Kenyan law may require these (CON-006); today tenant permission is only the lister's word (FR-004).
- Example answers: (a) the support team, within 14 days; (b) tenant confirms in the app by phone number, no occupied homes until then; (d) landlord's approval counts.

### PQ-48 - What the 5% measurement rule measures (F-007)
- Class: blocking. Gate: 2. Due: before requirements freeze.
- Answer owner: komy (product-owner).
- Question: Does the 5% apply to each length and width of an area, or to its floor area? Which unit (metres and square metres, or feet)? How does a renter or the support team show a breach, for example with a tape at floor level wall to wall, with a photo of the tape? How are odd-shaped rooms measured? Is it right that an area the home does not have (no balcony, no hall) is simply not listed?
- Why it matters: A breach means a refund and a strike; 5% on each side is about 10% on area, so the definition decides money outcomes (NFR-005, review F-007).
- Example answers: length and width each within 5%, in metres, measured wall to wall at floor level, shown with a photo of the tape.

### PQ-45 - Time limits and cover for the approver and support team (F-008)
- Class: blocking. Gate: 2. Due: before requirements freeze.
- Answer owner: komy (product-owner; data-owner for who may open IDs).
- Question: (a) Within how long must a new registration be approved or refused? (b) Within how long must the support team decide disagreements other than mismatch alerts (mismatch alerts: 24 hours, Q-042)? (c) When the registration approver is away, may a named backup person approve and open IDs, or do registrations wait? (d) What happens when the support team cannot meet its time limit?
- Why it matters: The 3-day refund promise and the hidden or paused listing both depend on a decision with no time limit, and one person is the only one allowed to open IDs (NFR-003).
- Example answers: (a) 2 working days; (b) 48 hours; (c) one named backup may open IDs; (d) the renter is refunded if no decision is made in time.

### PQ-47 - Guardrail threshold and a travel measure (F-006)
- Class: blocking. Gate: 2. Due: before requirements freeze.
- Answer owner: komy (sponsor).
- Question: How many confirmed mismatches are acceptable before the guardrail "a home never looks better in the tour than in reality" counts as broken, over what period, and what happens then? Do you also want to measure the goal "without travelling to lots of places", for example in-person viewings per rental, or should the outcome measure reservations only?
- Why it matters: Without a number the guardrail cannot be judged at launch or later (OUTCOME-001, review F-006).
- Example answers: fewer than 1 confirmed mismatch per 20 viewings each month, otherwise pause new listings and review; viewings per rental under 2.

### PQ-46 - What a listing shows renters about its checks (F-004)
- Class: blocking. Gate: 2. Due: before requirements freeze.
- Answer owner: komy (product-owner).
- Question: What should a listing show renters about checks: a "not yet checked by a renter" label until the first renter check, the date of the latest check, how many checks matched, and past confirmed mismatches? The proposal in FR-033 is one option. Is the reworded goal ("a recent tour, checked by renters at their viewings") right?
- Why it matters: Saying "checked" about a tour no one has checked may mislead renters (CON-003, review F-004).
- Example answers: show "not yet checked" plus the latest check date and the number of matches; hide mismatches once re-filmed.

### PQ-53 - Keeping periods still unset (F-002)
- Class: non-blocking. Gate: 3. Due: before design approval.
- Answer owner: komy (data-owner).
- Question: How long are these kept: renter accounts (including renters who never reserve), strike and mismatch records, and deletion logs? Should move-in photos be kept longer than one year when the tenancy runs longer?
- Why it matters: Without a period these are kept with no end, against the data limits komy set (BR-014).
- Example answers: renter accounts deleted 1 year after last use; strikes kept 2 years; move-in photos kept until the tenancy ends.

### PQ-52 - Rest of the strike and removal rule (F-009)
- Class: non-blocking. Gate: 3. Due: before design approval.
- Answer owner: komy (product-owner).
- Question: Do strikes ever expire? Does the agent or caretaker who listed also get strikes or removal? Can approval be withdrawn for fraud without 3 strikes (for example a forged ownership proof), and who decides? Can a removed person sign up again?
- Why it matters: RISK-002 needs a way to stop a fraudulent lister quickly (review F-009).
- Example answers: strikes expire after 12 months; forged documents mean immediate removal by the registration approver; no re-registration.

### PQ-50 - Fallbacks for tour length and measurement (F-012)
- Class: non-blocking. Gate: 3. Due: before design approval.
- Answer owner: komy (product-owner; architect for the spike).
- Question: What happens when a home cannot be shown in 8 minutes, when a lister's phone cannot measure, and if the Gate 3 test shows a phone camera cannot reach 5%?
- Why it matters: It may shut out listers (RISK-015) or force the limits to change later (RISK-017).
- Example answers: allow up to 12 minutes for homes with more than 4 bedrooms; a team member visits to measure; measure with a laser tool and enter it in the app.
