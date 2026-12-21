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
> komy's answers of 2026-12-21 are cited as SRC-012 (see `01-stakeholders.md`).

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
| 3 | Fee held until renter confirms match | FR-021 |
| 4 | Show-me checklist | FR-006 |
| 5 | Live video viewing in app | FR-018 |
| 6 | Street and neighbourhood clip | FR-007 |
| 7 | Commute check | FR-015 |
| 8 | Living facts (water, power, security, signal) | FR-009 |
| 9 | Past-tenant reviews | FR-014 |
| 10 | Ask-the-home questions | FR-016 |
| 11 | Room sizes from video | FR-013 |
| 12 | Mismatch alert | FR-022 |
| 13 | Shortlist and share | FR-017 |
| 14 | Fewer wasted viewings for landlords | BR-012 (what the app does for it is Q-027) |
| 15 | Guided listing | FR-004 |
| 16 | Digital contract and move-in photos | FR-023 |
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

1. The lister signs up with a phone number and an ID (FR-001). To get the
   verified badge, an agent also shows an estate-agent licence and a private
   landlord shows proof of owning the building (FR-002, Q-019, Q-031). What a
   caretaker shows is open (PQ-32).
2. The person in komy's team who approves new registrations (the
   registration approver) reviews the ID and proof and approves or refuses the
   registration (FR-024, Q-024). Only that person may open lister IDs
   (NFR-003).
3. The landlord pays a monthly subscription to list (FR-003); amounts Q-030.
4. The app guides the lister through registering the home (FR-004): filming
   a tour of 3 to 8 minutes inside the app only, stamped with date and
   location (FR-005, NFR-002), following the show-me checklist (FR-006); the
   app camera measuring every room, the bathrooms and the balcony while the
   lister films (FR-008, FR-013, NFR-005); a street and neighbourhood clip
   (FR-007); living facts (FR-009). A home where a tenant lives is filmed only
   when the tenant is not there and only after the tenant gave permission
   (FR-004, Q-014).
5. The listing is published. There is no team check of the home before the
   first renter (Q-019). The tour stays valid until the home is rented
   (FR-011).

Renter side:

6. Anyone browses listings without an account (FR-012), in the build's two
   languages (FR-027): tour, area measurements (FR-008), living facts, street
   clip, badge, past-tenant reviews (FR-014), commute check (FR-015). The
   exact address is hidden until the renter pays the reservation fee (FR-026).
   The renter can ask the home questions (FR-016), shortlist and share homes
   (FR-017), and ask for a live video viewing before paying (FR-018, Q-019).
7. To reserve, the renter opens an account with name and phone number, no ID
   (FR-019), and pays the reservation fee, a share of the monthly rent; the
   home is held for 3 days (FR-020, NFR-001).
8. At the in-person viewing, the renter checks that the home matches its tour,
   measurements and facts, and records the result in the app; renters who do
   the check earn rewards (FR-010, Q-019).
9. If it matches, the renter confirms and the fee is paid to the landlord and
   counts toward the first rent (FR-021). If the renter changes their mind,
   there is no refund (FR-021). The renter is refunded within 3 days if the
   home does not match, if the landlord rents elsewhere or does not show up, or
   if the renter cannot view within the 3 days (FR-021, FR-022, NFR-006). The
   app support team settles disagreements (FR-022, Q-020).
10. The lister uploads their own contract or uses the app's generic contract,
    which the landlord may amend (FR-023, Q-025). The renter takes move-in
    photos and keeps them in the app (FR-023). The home is marked rented, the
    listing closes, and listing it again needs a new tour (FR-011).
11. Data is kept for one year when a home is rented, and unrented or lapsed
    listings are deleted after 6 months (FR-025, Q-024).

## Exceptions and manual fallbacks
No manual fallback exists yet, because there is no service; today renters fall
back on portals, social media, agents and in-person viewings (SRC-007).

| Exception | What happens | Open |
| --- | --- | --- |
| Lister's ID or proof cannot be checked or fails | registration approver refuses the registration; no listing, no badge (FR-024) | what a caretaker shows; whether a lister without the badge may list (PQ-32) |
| Agent or caretaker wants to list | allowed, acting for the landlord (Q-006) | caretaker proof (PQ-32); who pays the subscription (PQ-34) |
| Home is occupied when filmed | film only when the tenant is not there, after the tenant's permission (Q-014) | how permission is recorded; live viewings; neighbours (PQ-36) |
| Home does not match at the viewing | renter raises a mismatch alert; refund within 3 days; listing hidden until corrected (FR-022) | none |
| Lister disputes the renter's mismatch report | the app support team decides (Q-020) | none |
| Registration approver unavailable, approvals pile up | open | Q-012, RISK-011 |
| Lister's phone cannot film or measure in the app, or upload fails on a weak signal | in-app-only filming and camera measurement kept (Q-018 item 1, Q-023) | weak signal (Q-029); measurement feasibility (RISK-017) |
| Renter's payment fails or is reversed | open | PQ-33 |
| Landlord rents elsewhere or does not show up during the hold | renter refunded within 3 days (Q-020) | none |
| Renter cannot view within the 3-day hold | renter refunded within 3 days (Q-020) | none |
| Renter changes their mind | no refund (Q-005) | who keeps the fee (PQ-33) |
| A measurement is more than 5% off the real size | counts as a mismatch (NFR-005, Q-023) | none |
| Subscription not paid | listing lapses; deleted after 6 months (Q-024) | when a lapsed listing stops showing (PQ-34) |
| False or abusive past-tenant review | open | Q-026 |
| Payment provider or the app is down during a hold | open | PQ-33, Q-029 |
| Personal-data breach | Kenya: 72-hour notice, unconfirmed (SRC-008) | Q-015, RN-05 |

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
Acceptance-oracle: (1) Every published listing's tour was filmed in the app by an approved lister account. (2) Every viewing after a reservation ends with a recorded renter result: match, mismatch, or a refund case. (3) Every listing keeps the date and result of every renter check. (4) No team check of the home is required before a listing is first published.
Assumptions: That Q-019 option (c), "the first renter may request a live video call before paying", is met by the live video viewing any renter may book (FR-018); the lead's dispatch worded it as "any renter".
Dependencies: FR-004, FR-005, FR-010, FR-018, FR-022
Open-questions: PQ-37

## BR-002 - A home never looks better in the tour or listing than in reality
Owning-gate: 2
Links: OUTCOME-001
Verification: VER-021
Applies-to: Kenya and Qatar
Statement: Nothing in a listing (tour, area measurements, living facts, clips) may make the home look better than it is; a confirmed mismatch is refunded to the renter within 3 days, and the listing is withdrawn until corrected.
Source: SRC-010 (Q-011, Q-018 items 3 and 12), SRC-012 (Q-020, Q-023)
Rationale: This is komy's guardrail for the outcome; in Kenya, misleading representations may also be unlawful (CON-003).
Owner: risk-owner
Priority: must
Consequence-of-omission: The app repeats the problem it set out to fix, renters lose trust, and the reservation fee becomes a scam risk.
Example: Given a tour that hides a broken window, when the renter reports it at the viewing and the report is confirmed, then the renter is refunded within 3 days and the listing is hidden until fixed and re-filmed.
Acceptance-oracle: (1) Every confirmed mismatch refunds the renter within 3 days. (2) Every confirmed mismatch hides the listing until it is corrected with a new tour. (3) The count of confirmed mismatches is reported monthly.
Assumptions: none
Dependencies: FR-022, FR-008, NFR-005, NFR-006
Open-questions: none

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
Acceptance-oracle: (1) A listed home's tour shows no expiry date while unrented. (2) Once a home is marked rented, its old tour is never shown as current. (3) Relisting requires a new tour.
Assumptions: none
Dependencies: FR-011
Open-questions: PQ-38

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
Statement: A home may be listed by its landlord, or by an agent or caretaker acting for the landlord; every lister signs up with a phone number and an ID, and the registration approver in komy's team approves the registration before any listing goes live. The verified badge needs the ID plus an estate-agent licence for agents, or proof of owning the building for private landlords.
Source: SRC-010 (Q-007, Q-018 item 2), SRC-012 (Q-006, Q-019, Q-024, Q-031)
Rationale: Copied listings and fake landlords are the most reported rental scams in Kenya and Qatar (SRC-007).
Owner: product-owner
Priority: must
Consequence-of-omission: Scammers can list homes they do not control and collect reservation fees.
Example: Given an agent who signs up with a phone number and ID and uploads an estate-agent licence, when the registration approver approves both, then the agent can publish listings that show the verified badge.
Acceptance-oracle: (1) No listing is published by a lister whose registration was not approved. (2) Every published listing names a lister account with a phone number. (3) The badge shows only for agents with an approved licence and private landlords with approved proof of ownership.
Assumptions: none
Dependencies: FR-001, FR-002, FR-024
Open-questions: PQ-32

## BR-007 - Landlords pay a monthly subscription to list
Owning-gate: 2
Links: OUTCOME-001
Applies-to: Kenya and Qatar (amount per country: Q-030)
Statement: Each landlord pays a monthly subscription to list homes in the app.
Source: SRC-010 (Q-005), SRC-012 (Q-021)
Rationale: komy chose a monthly subscription per landlord as the listing income.
Owner: sponsor
Priority: must
Consequence-of-omission: The service has no income from listings as komy planned.
Example: Given a landlord whose subscription is paid for May, when they register a home in May, then it can be published.
Acceptance-oracle: (1) No listing is published unless its landlord's subscription is paid for the current month. (2) Each subscription payment is recorded against the landlord.
Assumptions: That a listing whose subscription is not paid stops being shown ("lapsed", Q-024) is the analyst's reading; komy to confirm (PQ-34).
Dependencies: FR-003
Open-questions: Q-030, PQ-34

## BR-008 - A reservation fee holds a home for 3 days
Owning-gate: 2
Links: OUTCOME-001
Applies-to: Kenya and Qatar (Kenya payment rules: RISK-004; Qatar: pending RN-05)
Statement: A renter with an account may pay a reservation fee, a share of the monthly rent, that holds the home for 3 days; if the renter goes ahead, the fee is paid to the landlord and counts toward the first rent; if the renter changes their mind, there is no refund; the renter is refunded within 3 days if the home does not match, the landlord rents elsewhere or does not show up, or the renter cannot view within the 3 days; the app support team settles disagreements.
Source: SRC-009 (Q-001), SRC-010 (Q-005, Q-017), SRC-012 (Q-020, Q-021)
Rationale: Lets a renter who decided from the tour secure the home while travelling to see it once.
Owner: product-owner
Priority: must
Consequence-of-omission: No reservations, so the outcome (50 reservations a month) cannot be met.
Example: Given a renter who reserves on Monday morning, when they view on Wednesday and confirm the home matches, then the fee goes to the landlord and is counted toward the first rent.
Acceptance-oracle: (1) A reserved home cannot be reserved by anyone else during its hold. (2) The hold lasts 3 days. (3) The fee is a set share of the monthly rent shown before paying. (4) On the renter's confirmation, the fee goes to the landlord as part of the first rent. (5) On change of mind, the renter gets no refund. (6) On no match, landlord renting elsewhere or not showing up, or the renter being unable to view within the hold, the renter is refunded within 3 days.
Assumptions: Who keeps the fee when the renter changes their mind was not covered by the Q-020 answer; the analyst's reading of Q-017 ("paid to landlord") is that the landlord keeps it (PQ-33).
Dependencies: FR-019, FR-020, FR-021, FR-022, NFR-006
Open-questions: Q-030, PQ-33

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
Statement: Every listing shows a measurement for every room, every bathroom and the balcony, as well as the hall, kitchen and living room, measured by the app camera while the lister registers the home, within 5% of the real size.
Source: SRC-010 (Q-018), SRC-012 (Q-023)
Rationale: Size is hard to judge from a video; komy added it explicitly and set the method and tolerance.
Owner: product-owner
Priority: must
Consequence-of-omission: Renters cannot tell from the tour whether their furniture or family fits, and travel to check.
Example: Given a two-bedroom flat with one bathroom and a balcony, when it is listed, then the listing shows a measurement for bedroom 1, bedroom 2, the bathroom, the balcony, the hall, the kitchen and the living room.
Acceptance-oracle: (1) No listing is published with a room, bathroom or balcony missing its measurement. (2) Every measurement shows its unit. (3) Every measurement was taken by the app camera during registration. (4) Every measured area appears in the tour.
Assumptions: The unit is metres (square metres for floor area). komy did not state a unit (Q-023); the lead suggested metres to komy; not confirmed. Whether a phone camera can measure within 5% is a Gate 3 question (RISK-017).
Dependencies: FR-008, FR-013, NFR-005
Open-questions: none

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
Statement: After a reservation is confirmed, the landlord either uploads their own contract or uses the app's generic contract, which the landlord may amend; the generic contract is drafted by Claude; the renter takes move-in photos of the home's condition and keeps them in the app.
Source: SRC-009 (Q-001 "finalize the process later"), SRC-010 (Q-018 item 16), SRC-012 (Q-025)
Rationale: Closes the deal in one place and gives the renter a record of the home's condition at move-in.
Owner: product-owner
Priority: must
Consequence-of-omission: The deal moves off the app, and disputes over the home's condition have no record.
Example: Given a confirmed reservation, when the landlord chooses the generic contract and changes the notice period, then the renter sees the amended contract; when the renter moves in, they take dated photos that stay in their account.
Acceptance-oracle: (1) The landlord can upload their own contract or start from the generic one. (2) The landlord can amend the generic contract. (3) The renter can take dated move-in photos in the app and find them later in their account.
Assumptions: That the "digital contract" is signed by both parties in the app is the analyst's reading of the feature name (PQ-35).
Dependencies: FR-023
Open-questions: Q-015, PQ-35

## BR-014 - Personal and location data is limited, seen by few, and kept for set times
Owning-gate: 2
Links: OUTCOME-001
Applies-to: Kenya and Qatar (Kenya law: CON-002; Qatar pending RN-05)
Statement: Renters give name and phone number, no ID; only the registration approver may open lister IDs; a renter sees a home's exact address only after paying the reservation fee; data is kept for one year when a home is rented, and unrented or lapsed listings are deleted after 6 months.
Source: SRC-012 (Q-024)
Rationale: komy's data-owner choices; Kenyan law may treat property details as sensitive personal data (SRC-008).
Owner: data-owner
Priority: must
Consequence-of-omission: More personal data is collected, seen and kept than needed, raising breach and legal exposure (RISK-006, RISK-007, RISK-013).
Example: Given a visitor browsing a listing, when they look for the address, then they see only the general area; once they pay the reservation fee, they see the exact address.
Acceptance-oracle: (1) The renter account form asks for no ID. (2) Only the registration approver role can open lister IDs. (3) The exact address is shown only to renters who paid a reservation fee for that home. (4) Data is deleted on the schedule in FR-025.
Assumptions: Which data the one-year and 6-month periods cover, and when each period starts, are the analyst's reading (PQ-38).
Dependencies: FR-019, FR-025, FR-026, NFR-003
Open-questions: PQ-38

## FR-001 - Lister sign-up with phone and ID
Owning-gate: 2
Links: BR-006
Verification: VER-001
Applies-to: Kenya and Qatar (accepted ID kinds per country: Gate 3; Qatar pending RN-05)
Statement: A landlord, or an agent or caretaker acting for a landlord, signs up with a phone number and an ID document; the account cannot publish a listing until the registration approver approves it.
Source: SRC-010 (Q-007), SRC-012 (Q-006, Q-024)
Rationale: Ties every listing to an identified person.
Owner: product-owner
Priority: must
Consequence-of-omission: Anonymous listings, the main scam route (SRC-007).
Example: Given a new caretaker acting for a landlord, when they enter a phone number and submit an ID, then their account shows "awaiting approval" and publishing is blocked.
Acceptance-oracle: (1) Sign-up needs a phone number and an ID document. (2) The lister says whether they are the landlord, an agent or a caretaker. (3) Publishing is blocked until the registration is approved. (4) The phone number is confirmed by the lister before the account is usable.
Assumptions: none
Dependencies: FR-024
Open-questions: PQ-32

## FR-002 - Verified landlord badge
Owning-gate: 2
Links: BR-006
Verification: VER-002
Applies-to: Kenya and Qatar (Qatar licence and ownership documents: pending RN-05)
Statement: Listings of a lister whose ID and proof were approved show a verified badge with the approval date: agents need an approved estate-agent licence, private landlords an approved proof of owning the building; the badge never appears otherwise.
Source: SRC-010 (Q-018 item 2), SRC-012 (Q-019, Q-031)
Rationale: Lets renters see at a glance that the lister was checked and may rent the home out.
Owner: product-owner
Priority: must
Consequence-of-omission: Renters cannot tell checked listers from others.
Example: Given a private landlord whose ID and proof of ownership were approved on 2027-03-01, when a renter opens their listing, then the badge shows "verified 2027-03-01".
Acceptance-oracle: (1) The badge appears only when both the ID and the licence or proof of ownership were approved. (2) The badge shows the approval date. (3) The badge is removed if the approval is withdrawn.
Assumptions: none
Dependencies: FR-001, FR-024
Open-questions: PQ-32

## FR-003 - Monthly listing subscription
Owning-gate: 2
Links: BR-007
Verification: VER-003
Applies-to: Kenya and Qatar (amount and currency per country: Q-030; Kenya payment rules RISK-004)
Statement: A landlord pays a monthly subscription in the app; their listings are published only while the subscription is paid.
Source: SRC-010 (Q-005), SRC-012 (Q-021)
Rationale: Carries out BR-007.
Owner: sponsor
Priority: must
Consequence-of-omission: No listing income.
Example: Given a landlord with an approved registration, when they pay the month's subscription, then their listing is published and the payment shows in their history.
Acceptance-oracle: (1) Listings of a landlord with no paid subscription for the current month are not shown. (2) Each payment shows in the landlord's history with amount and date. (3) A failed payment leaves listings unpublished and says so.
Assumptions: See BR-007 on lapsed listings.
Dependencies: FR-024
Open-questions: Q-030, PQ-34

## FR-004 - Guided listing
Owning-gate: 2
Links: BR-001, BR-009, BR-010
Verification: VER-004, VER-031
Applies-to: Kenya and Qatar
Statement: The app guides the lister step by step through registering a home: tour, show-me checklist, app-camera measurement of each area, street and neighbourhood clip, living facts; for a home where a tenant lives, the lister confirms the tenant is not there and has given permission before filming; it will not publish a listing until every step is done.
Source: SRC-010 (Q-018 item 15), SRC-012 (Q-014, Q-023)
Rationale: Listers are not filmmakers; guidance makes tours complete and comparable, and applies komy's rule for occupied homes.
Owner: product-owner
Priority: must
Consequence-of-omission: Incomplete listings mislead renters, and tenants are filmed without permission.
Example: Given a lister who filmed the tour but the bathroom has no measurement, when they press submit, then the app points to the missing bathroom measurement.
Acceptance-oracle: (1) Every step is shown in order. (2) Submit is refused while any step is missing, naming the missing step. (3) For an occupied home, filming cannot start until the lister confirms the tenant is absent and has given permission.
Assumptions: none
Dependencies: FR-005, FR-006, FR-007, FR-008, FR-009, FR-013
Open-questions: Q-027, PQ-36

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
Assumptions: That "show-me checklist" means a list of things the tour must show is the analyst's reading of the feature name; komy to confirm, with the list's contents (Q-027).
Dependencies: FR-004
Open-questions: Q-027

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
Open-questions: PQ-36

## FR-008 - Measurements for each area
Owning-gate: 2
Links: BR-010, BR-002
Verification: VER-007
Applies-to: Kenya and Qatar
Statement: For every room, every bathroom and the balcony, as well as the hall, kitchen and living room, the listing shows its measurement with a unit, next to where the area appears in the tour; the renter's match check at the viewing covers the measurements.
Source: SRC-010 (Q-018), SRC-012 (Q-023)
Rationale: Carries out BR-010; part of the guardrail that the home never looks better than reality.
Owner: product-owner
Priority: must
Consequence-of-omission: Renters cannot judge size; a home could look bigger than it is.
Example: Given a listing with a balcony, when a renter opens it, then the balcony shows its measurement and unit next to its part of the tour.
Acceptance-oracle: (1) Every room, bathroom and balcony has a measurement and unit. (2) Every measured area links to where it appears in the tour. (3) The renter's match check (FR-010) includes the measurements.
Assumptions: Unit is metres (see BR-010).
Dependencies: FR-004, FR-010, FR-013
Open-questions: none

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
Acceptance-oracle: (1) Every shown measurement is recorded as taken by the app camera during registration, with its date. (2) An area the camera could not measure blocks submission and is named.
Assumptions: Unit is metres (see BR-010).
Dependencies: FR-005
Open-questions: Q-013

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
Statement: At the in-person viewing, the renter holding the reservation checks the home against its tour, measurements and living facts and records the result in the app: match (FR-021) or mismatch (FR-022); renters who complete the check earn a reward; there is no team check of the home before the first renter.
Source: SRC-010 (Q-003), SRC-012 (Q-019)
Rationale: komy chose renters, encouraged by game-like rewards, as the people who check, and to rely on the refund if a home does not match (Q-019).
Owner: product-owner
Priority: must
Consequence-of-omission: "Checked" means nothing, and the guardrail fails.
Example: Given a renter with an active hold, when they finish the viewing and record "match" for every item, then the result and date are stored on the listing and the renter receives a reward.
Acceptance-oracle: (1) Only the renter with the active hold can record a result for that viewing. (2) The result and its date are stored on the listing. (3) A completed check gives the renter the reward set by komy (PQ-37). (4) A listing is published without any earlier team check of the home.
Assumptions: none
Dependencies: FR-020
Open-questions: PQ-37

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
Applies-to: Kenya and Qatar (occupied homes: PQ-36; recording: Q-027)
Statement: Any renter can ask for and join a live video viewing in the app before paying the reservation fee, in which the lister walks the home in real time.
Source: SRC-010 (Q-018 item 5), SRC-012 (Q-019)
Rationale: A live tour is harder to fake than a recorded one (SRC-007), and komy chose it as the renter's way to check before paying (Q-019).
Owner: product-owner
Priority: must
Consequence-of-omission: Renters use WhatsApp calls outside the app, as today in Qatar (SRC-007).
Example: Given a renter who books a live viewing for 18:00, when the lister starts it, then both join in the app and the renter can ask to see a room.
Acceptance-oracle: (1) A renter can book a live viewing on any listing without having paid. (2) Both parties can join in the app at the booked time. (3) Whether it is recorded follows Q-027.
Assumptions: none
Dependencies: none
Open-questions: Q-027, PQ-36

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

## FR-021 - Fee held until the renter confirms the match, and refund cases
Owning-gate: 2
Links: BR-008
Verification: VER-020
Applies-to: Kenya and Qatar (holding money: RISK-004; Qatar pending RN-05)
Statement: The reservation fee is not passed to the landlord until the renter confirms the home matches; on confirmation it is paid to the landlord and counted toward the first rent; if the renter changes their mind, there is no refund; if the landlord rents elsewhere or does not show up, or the renter cannot view within the hold, the renter is refunded within 3 days.
Source: SRC-010 (Q-005, Q-017, Q-018 item 3), SRC-012 (Q-020)
Rationale: Protects renters from paying for a home that is not as shown, and answers the "never pay before viewing" distrust (RISK-001).
Owner: product-owner
Priority: must
Consequence-of-omission: Renters' fees reach landlords before the home is seen, the pattern scams use.
Example: Given a held fee, when the landlord does not show up for the viewing and the renter reports it, then the renter is refunded within 3 days.
Acceptance-oracle: (1) The landlord does not receive the fee before the renter confirms. (2) On confirmation, the landlord receives it, marked as part of the first rent. (3) On change of mind, the renter is not refunded. (4) On landlord renting elsewhere, landlord no-show, or the renter being unable to view within the hold, the renter is refunded within 3 days. (5) Both parties get a record of the outcome.
Assumptions: Who keeps the fee on change of mind (see BR-008).
Dependencies: FR-020, NFR-006
Open-questions: PQ-33

## FR-022 - Mismatch alert and refund
Owning-gate: 2
Links: BR-002, BR-008
Verification: VER-021
Applies-to: Kenya and Qatar
Statement: A renter can raise a mismatch alert when the home does not match its tour or listing; the listing is hidden until corrected with a new tour; if the lister disagrees, the app support team decides; a confirmed mismatch refunds the renter's fee within 3 days.
Source: SRC-010 (Q-005, Q-011, Q-018 item 12), SRC-012 (Q-020)
Rationale: Carries out the guardrail (BR-002) and the refund rule (BR-008).
Owner: risk-owner
Priority: must
Consequence-of-omission: Mismatches go unrecorded and renters lose money.
Example: Given a renter who finds the kitchen clearly smaller than shown, when they raise a mismatch alert with a photo and the lister disputes it, then the support team decides and, if confirmed, the renter is refunded within 3 days.
Acceptance-oracle: (1) A renter can raise an alert during the hold. (2) The alert hides the listing until it is corrected or the support team rejects the alert. (3) A disputed alert is decided by a support team account, and the decision is recorded. (4) A confirmed mismatch refunds the fee within 3 days. (5) Confirmed mismatches are counted for the guardrail.
Assumptions: That the listing is hidden as soon as the alert is raised, rather than only once confirmed, is the analyst's proposal for the product-owner to confirm when approving.
Dependencies: FR-010, FR-021, NFR-006
Open-questions: none

## FR-023 - Contract and move-in photos
Owning-gate: 2
Links: BR-013, BR-004
Verification: VER-022
Applies-to: Kenya and Qatar (contract law: pending Q-015, RN-05; estate-agent exposure RISK-005; template RISK-016)
Statement: After the renter confirms the match, the landlord uploads their own rental contract or uses the app's generic contract, which the landlord may amend; the renter can take dated move-in photos of the home's condition, kept in the app.
Source: SRC-010 (Q-018 item 16), SRC-012 (Q-025)
Rationale: Carries out BR-013.
Owner: product-owner
Priority: must
Consequence-of-omission: The deal finishes off the app with no record of the home's condition.
Example: Given a confirmed reservation, when the landlord uploads their own contract, then the renter can open it; when the renter takes move-in photos, then they are stored in the renter's account with dates.
Acceptance-oracle: (1) The contract step is available only after a confirmed reservation. (2) The landlord can upload a contract or choose the generic contract. (3) The landlord can edit the generic contract before sending it. (4) The renter can open the contract. (5) Move-in photos are dated and kept in the renter's account.
Assumptions: Signing in the app, and whether the landlord sees the photos (PQ-35).
Dependencies: FR-021
Open-questions: Q-015, PQ-35

## FR-024 - Registration approval by komy's team
Owning-gate: 2
Links: BR-006
Verification: VER-040
Applies-to: Kenya and Qatar
Statement: The registration approver in komy's team reviews each new lister's ID and, where given, estate-agent licence or proof of owning the building, and approves or refuses the registration with a reason; the lister is told the result.
Source: SRC-012 (Q-019, Q-024, Q-031)
Rationale: komy named the person who approves new registrations as the only one allowed to open IDs; their approval is what makes a lister trusted.
Owner: product-owner
Priority: must
Consequence-of-omission: Unchecked listers publish, and the badge means nothing.
Example: Given a private landlord who uploaded an ID and a document showing they own the building, when the approver approves both, then the account can publish and the badge appears.
Acceptance-oracle: (1) Every registration has a recorded decision, date and, if refused, reason. (2) Only the registration approver role can record the decision. (3) The lister sees the result.
Assumptions: none
Dependencies: FR-001
Open-questions: PQ-32, Q-012

## FR-025 - Data kept and deleted on schedule
Owning-gate: 2
Links: BR-014
Verification: VER-041
Applies-to: Kenya and Qatar (Qatar pending RN-05)
Statement: Data about a rented home's listing (lister ID, tour, move-in photos, accounts involved) is kept for one year after the home is rented, then deleted; data of a listing that was never rented, or whose subscription lapsed, is deleted after 6 months.
Source: SRC-012 (Q-024)
Rationale: komy's data-owner choice; limits what could leak (RISK-007).
Owner: data-owner
Priority: must
Consequence-of-omission: Personal data and home videos pile up with no end, raising breach and legal exposure.
Example: Given a home marked rented on 2027-06-01, when 2028-06-01 passes, then its tour, the lister's ID copy and the move-in photos are deleted.
Acceptance-oracle: (1) Rented-listing data is deleted one year after the rented date. (2) Unrented or lapsed listing data is deleted 6 months after the listing stops being shown. (3) Each deletion is logged without the deleted content.
Assumptions: What the periods cover and when they start are the analyst's reading (PQ-38).
Dependencies: FR-011
Open-questions: PQ-38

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
Measure: every shown measurement is within 5% of the real measurement, above or below; 0 confirmed listings outside 5%
Verification-method: Gate 3 spike on sample rooms, then sample re-measurement after launch and review of mismatch reports

## NFR-006 - Refunds paid within 3 days
Owning-gate: 2
Links: FR-021, FR-022
Verification: VER-020, VER-021
Applies-to: Kenya and Qatar
Quality: timeliness
Source: SRC-012 (Q-020)
Owner: product-owner
Priority: must
Scenario: A renter (source) becomes due a refund through mismatch, landlord no-show or renting elsewhere, or not being able to view (stimulus) in the live service (environment) for a reservation (artifact); the fee is returned (response).
Measure: 100% of refunds sent within 3 days (72 hours) of the refund case being established or the support team's decision
Verification-method: automated test with a controlled clock and a payment stand-in; monthly report after launch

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
Treatment: proposed reduce: registration approval of ID and licence or ownership proof (FR-024), in-app filming with location stamp (FR-005), fee held until confirmation (FR-021), live viewing before paying (FR-018); what caretakers must show is open (PQ-32); acceptance is the risk-owner's decision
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
Treatment: proposed reduce: komy's rule (Q-014) that an occupied home is filmed only when the tenant is absent and after the tenant's permission (FR-004); still open: how permission is recorded, live viewings of occupied homes, and neighbours in street clips (PQ-36); acceptance is the risk-owner's decision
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
Statement: With no team check before the first renter (Q-019), the first renter of a home that does not match travels for nothing; the refund returns the fee but not the trip. Rewards for checking may tempt false confirmations or false mismatch reports. Registration approvals by one person may also pile up (Q-012).
Likelihood: medium
Impact: high
Treatment: proposed reduce: live viewing before paying (FR-018), refund within 3 days (NFR-006), support team decides disputes (FR-022), reward rules that do not pay for a particular result (PQ-37); size approvals against the 50-a-month target (Q-012); acceptance is the risk-owner's decision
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
Treatment: proposed reduce: Gate 3 spike measuring sample rooms on typical phones against tape measurements before the method is chosen; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## VER-001 - Lister sign-up needs phone and ID, and approval before publishing
Owning-gate: 2
Method: automated test: sign up as landlord, agent and caretaker with and without ID; try to publish before and after approval
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-002 - Badge only with approved ID plus licence or ownership proof
Owning-gate: 2
Method: automated test over agents with and without an approved licence, private landlords with and without approved ownership proof, and withdrawn approvals
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-003 - Monthly subscription gates publishing
Owning-gate: 2
Method: automated test with a payment stand-in returning success and failure, and a month with no payment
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
Method: automated test that every room, bathroom and balcony has a measurement and unit; after launch, sample re-measurement of listed homes with a tape against the 5% limit, and review of measurement mismatch reports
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
Method: automated test over each ending: confirm, change of mind, landlord rents elsewhere, landlord no-show, renter cannot view; refunds timed against 3 days with a controlled clock
Environment: test copy with made-up data and a payment stand-in
Evidence-owner: tester (building team)

## VER-021 - Mismatch alert, support decision and refund
Owning-gate: 2
Method: automated test raising, disputing and confirming a mismatch, with the refund timed against 3 days; monthly count of confirmed mismatches after launch
Environment: test copy with made-up data; live report after launch
Evidence-owner: tester (building team); monthly count by product-owner

## VER-022 - Contract options and renter move-in photos
Owning-gate: 2
Method: automated test: upload a contract, choose and amend the generic one, refuse the step before a confirmed reservation; renter takes dated photos and finds them in their account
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
Method: automated test that filming an occupied home cannot start until the lister confirms the tenant is absent and gave permission; further checks once PQ-36 is answered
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
Method: automated test with a controlled clock over a rented listing (one year) and an unrented and a lapsed listing (6 months); check deletion logs hold no deleted content
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-042 - Both languages complete in each build
Owning-gate: 2
Method: inspection that every screen, message and the fee terms exist in English and Swahili (Kenya) and English and Arabic (Qatar); automated check for missing text
Environment: test copies of both builds
Evidence-owner: tester (building team)

## Proposed questions
For the lead to record and ask. Ranked by decision impact. Resolution owner:
the lead. Answered since the last pass and removed from this list: PQ-19 to
PQ-25 and PQ-28 (now Q-019 to Q-025 and Q-028). Still open in the register,
all non-blocking: Q-008, Q-010, Q-012, Q-013, Q-015, Q-026, Q-027, Q-029
(Gate 2) and Q-030 (fee amounts, Gate 3). Not a question: the measurement
unit is recorded as an assumption (metres, suggested by the lead, not
confirmed by komy; BR-010).

### PQ-32 - What caretakers show, and listing without the badge
Class: blocking. Gate: 2. Answer owner: komy (product-owner). Due: before requirements freeze.
Question: You said agents show their estate-agent licence and private landlords show proof of owning the building. Caretakers can also list (Q-006) but usually have neither. What must a caretaker show? And can someone who has only an ID approved list a home without the verified badge, or must everyone show a licence or ownership proof to list at all?
Why it matters: BR-006, FR-001, FR-002 and FR-024 cannot be tested for caretakers without it, and it is the main guard against fake listings (RISK-002) now that there is no team check before the first renter.
Example answers: "A caretaker shows the landlord's ownership proof and a signed letter from the landlord; no one lists without the badge"; "ID alone is enough to list; the badge is extra".

### PQ-33 - Change of mind and failed payments
Class: non-blocking. Gate: 3. Answer owner: komy (product-owner). Due: before design approval.
Question: When a renter changes their mind, who keeps the fee: the landlord, the app, or split? And if a renter's payment fails or is reversed, or the app or payment service is down during a hold, what happens to the hold?
Why it matters: the Q-020 answer did not cover who keeps the fee (BR-008 assumption); the payment route is designed at Gate 3.
Example answers: "Landlord keeps it; a failed payment means no hold; downtime extends the hold".

### PQ-34 - Subscription details
Class: non-blocking. Gate: 3. Answer owner: komy (sponsor). Due: before design approval.
Question: When an agent or caretaker lists homes for several landlords, who pays the monthly subscription and how many? When a subscription is not paid, do the listings stop showing at once or after a grace period?
Why it matters: sets BR-007 and FR-003 and the "lapsed listing" reading.
Example answers: "Each landlord pays one subscription; listings hide after 7 days unpaid".

### PQ-35 - Contract signing and move-in photos
Class: non-blocking. Gate: 3. Answer owner: komy (product-owner). Due: before design approval.
Question: Do landlord and renter sign the contract inside the app? Can the landlord see the renter's move-in photos, or only the renter?
Why it matters: FR-023 assumes signing in the app; who sees the photos decides whether they help settle disputes.
Example answers: "Both sign in the app; the landlord sees the photos"; "Signed on paper; only the renter sees the photos".

### PQ-36 - Occupied homes and neighbours
Class: non-blocking. Gate: 3. Answer owner: komy (data-owner). Due: before design approval.
Question: How does a tenant give permission to film (the tenant agrees in the app, or the lister ticks a box)? Does the same rule (tenant away, permission first) apply to live video viewings? What about neighbours or passers-by in the street clip?
Why it matters: Kenyan decisions have required express consent for filming people (SRC-008, RISK-003).
Example answers: "Tenant agrees by text message link; same rule for live viewings; street clips must not show faces".

### PQ-37 - Rewards for renters who check
Class: non-blocking. Gate: 3. Answer owner: komy (sponsor). Due: before design approval.
Question: What reward does a renter get for doing the match check (points, badges, a discount, money), who pays for it, and can a renter lose it for a false report?
Why it matters: FR-010; rewards that pay for a particular result could be gamed (RISK-011), and money rewards add cost.
Example answers: "Points that give a discount on the next reservation fee; lost for false reports".

### PQ-38 - Keeping data: what and from when
Class: non-blocking. Gate: 3. Answer owner: komy (data-owner). Due: before design approval.
Question: The one year for rented homes: does it count from the day the home is rented, and does it cover the lister's ID, the tour, the move-in photos and the accounts? The 6 months for unrented or lapsed listings: from the day the listing stops showing? Your answer also mentioned showing when a rented home will be available again if the renter does not renew; is that a feature you want?
Why it matters: FR-025 and BR-014 rest on the analyst's reading; the last part may be a new feature.
Example answers: "One year from the rented date, everything; 6 months from when it stops showing; yes, show 'available again in about N months'".
