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
> Qatar facts are not yet researched (RN-05); a node marked "Qatar: pending
> RN-05" may change once Qatar's rules are known. Open questions: Q- ids are
> recorded in MANIFEST.md; PQ-NN are proposed below and await a Q- id.

## Country applicability
komy plans both countries and wants two separate repositories (Q-004,
CON-001). Unless a node says otherwise, every business rule and feature
applies to both the Kenya build and the Qatar build. Differences known today:

| Area | Kenya build | Qatar build |
| --- | --- | --- |
| Who may use it | anyone, anywhere in Kenya (Q-002) | unknown (PQ-22) |
| Same 16 features and fee rules | yes (Q-018, Q-005, Q-017) | assumed by the analyst only; to confirm (PQ-22) |
| Personal data rules | Data Protection Act 2019 (CON-002, low to medium confidence) | not researched (RN-05, RISK-010) |
| Misleading claims | Consumer Protection Act 2012 s.12 (CON-003) | not researched (RN-05) |
| Estate agent rules | possible, unconfirmed (RISK-005) | not researched (RN-05) |
| Payment authorisation | possible, unconfirmed (RISK-004) | not researched (RN-05) |
| Breach notice | 72 hours to the regulator, unconfirmed (NFR-004) | not researched (RN-05) |
| Currency, languages | unknown (PQ-21, PQ-28) | unknown (PQ-21, PQ-28) |
| Which counts toward 50 reservations a month | unknown (PQ-22) | unknown (PQ-22) |

## Feature coverage
komy kept all 16 candidate features and added measurements for each area
(Q-018). Each maps to a requirement:

| Q-018 item | Feature | Requirement |
| --- | --- | --- |
| 1 | In-app-only filming with date and location stamp | FR-005 |
| 2 | Verified landlord badge | FR-002 |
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
| 14 | Fewer wasted viewings for landlords | BR-012 (what the app does for it is PQ-27) |
| 15 | Guided listing | FR-004 |
| 16 | Digital contract and move-in photos | FR-023 |
| added | Measurements for each area (rooms, hall, kitchen, living room and so on) | BR-010, FR-008, NFR-005 |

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
   host that lead nowhere: unknown (no landlord consulted; PQ-27).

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
Applies to both builds unless marked; Qatar steps may change after RN-05 and
PQ-22. Step numbers are for reference only.

Landlord side:

1. The landlord signs up with phone and ID (FR-001). Whether agents,
   property managers or caretakers may also list is open (Q-006).
2. The ID is checked; a landlord who passes shows a verified landlord badge
   (FR-002). Who checks and what the badge requires is PQ-19.
3. The landlord pays the listing fee (FR-003); amount PQ-21.
4. The app guides the landlord through the listing (FR-004): filming the tour
   of about 5 minutes inside the app only, stamped with date and location
   (FR-005, NFR-002), following the show-me checklist (FR-006); a street and
   neighbourhood clip (FR-007); measurements for each area (FR-008); living
   facts (FR-009). For homes someone lives in, the rules are open (Q-014).
5. "We" check that the home really matches the video before renters see it
   (FR-010). Who and how is PQ-19.
6. The listing is published. Its tour stays valid until the home is rented
   (FR-011).

Renter side:

7. Anyone browses listings without an account (FR-012): tour, area
   measurements and room sizes from the video (FR-013), living facts, street
   clip, badge, past-tenant reviews (FR-014), commute check (FR-015). The
   renter can ask the home questions (FR-016), shortlist and share homes
   (FR-017), and book a live video viewing (FR-018).
8. To reserve, the renter opens an account (FR-019) and pays the reservation
   fee; the home is held for 3 days (FR-020, NFR-001).
9. The renter goes to see the home. If it matches, the renter confirms and
   the fee is released to the landlord and counts toward the first rent
   (FR-021). If the renter changes their mind, there is no refund (FR-021). If
   the home does not match, the renter raises a mismatch alert and is refunded
   (FR-022); the listing is re-checked.
10. Landlord and renter finish with a digital contract and move-in photos
    (FR-023). The home is marked rented, the listing closes and its tour stops
    counting as recent (FR-011).

## Exceptions and manual fallbacks
Recorded answers do not yet say what happens in most exceptions. Each is
listed with what is known and the question that settles it. No manual fallback
exists yet, because there is no service; today renters fall back on portals,
social media, agents and in-person viewings (SRC-007).

| Exception | What is known | Open |
| --- | --- | --- |
| Landlord's ID cannot be checked or fails | Landlords sign up with ID (Q-007) | what happens, who decides (PQ-19) |
| Someone other than the landlord wants to list (agent, caretaker) | not allowed or allowed: open | Q-006 |
| Home is occupied when filmed | open | Q-014 |
| Video fails the match check | the check exists (Q-003) | what fails a check, resubmission (PQ-19) |
| Checker is unavailable or checks pile up | open | PQ-19, Q-012, RISK-011 |
| Landlord's phone cannot film in the app, or upload fails on a weak signal | in-app-only filming kept (Q-018 item 1) | fallback for weak signal (PQ-29) |
| Renter's payment fails or is reversed | open | PQ-20 |
| Home is no longer available during the hold (rented elsewhere, landlord withdraws) | refund is the general rule except change of mind (Q-005) | whether this is a refund case (PQ-20) |
| Renter cannot view within the 3-day hold, or landlord does not show up | 3-day hold (Q-017) | what happens to the fee (PQ-20) |
| Renter says the home does not match; landlord disagrees | refund on mismatch implied by Q-005 and Q-018 items 3 and 12 | who decides, how fast (PQ-20) |
| Renter changes their mind | no refund (Q-005); fee "paid to landlord" (Q-017) | confirm landlord keeps it (PQ-20) |
| A stated area size proves larger than the real one | guardrail: never looks better (Q-011) | tolerance and remedy (PQ-23) |
| False or abusive past-tenant review | open | PQ-26 |
| Payment provider or the app is down during a hold | open | PQ-20, PQ-29 |
| Personal-data breach | Kenya: 72-hour notice, unconfirmed (SRC-008) | Q-015, RN-05 |

## BR-001 - Every listing has a landlord-filmed tour checked against the real home
Owning-gate: 2
Links: OUTCOME-001
Applies-to: Kenya and Qatar
Statement: No listing is shown to renters until its tour, filmed by the landlord, has been checked to confirm the home really matches the video.
Source: SRC-001, SRC-010 (Q-003)
Rationale: The checked tour is the promise that makes the app different; no competitor found checks a landlord's video against the home (SRC-007).
Owner: product-owner
Priority: must
Consequence-of-omission: Renters see the same unchecked videos as on other portals and still travel to homes that do not match.
Example: Given a landlord who filmed a tour, when the check has not passed, then no renter can find the listing.
Acceptance-oracle: (1) A listing whose check has not passed never appears to renters. (2) Every published listing records that its check passed and when. (3) Every published listing's tour was filmed by its landlord in the app.
Assumptions: none
Dependencies: FR-004, FR-005, FR-010
Open-questions: Q-006, PQ-19

## BR-002 - A home never looks better in the tour or listing than in reality
Owning-gate: 2
Links: OUTCOME-001
Verification: VER-021
Applies-to: Kenya and Qatar
Statement: Nothing in a listing (tour, area measurements, living facts, clips) may make the home look better than it is; a confirmed mismatch is corrected or the listing is withdrawn, and the renter is refunded.
Source: SRC-010 (Q-011, Q-018 items 3 and 12)
Rationale: This is komy's guardrail for the outcome; in Kenya, misleading representations may also be unlawful (CON-003).
Owner: risk-owner
Priority: must
Consequence-of-omission: The app repeats the problem it set out to fix, renters lose trust, and the reservation fee becomes a scam risk.
Example: Given a tour that hides a broken window, when the renter reports it at the viewing and the report is confirmed, then the renter is refunded and the listing is hidden until fixed or re-filmed.
Acceptance-oracle: (1) Every confirmed mismatch leads to a refund to the renter. (2) Every confirmed mismatch hides the listing until it is corrected and re-checked. (3) The count of confirmed mismatches is reported monthly.
Assumptions: none
Dependencies: FR-022, FR-008
Open-questions: PQ-20, PQ-23

## BR-003 - A tour stays valid until the home is rented
Owning-gate: 2
Links: OUTCOME-001
Applies-to: Kenya and Qatar
Statement: A checked tour counts as recent until the home is rented; after that it no longer counts, and the home needs a new tour to be listed again.
Source: SRC-010 (Q-016)
Rationale: komy set the age rule as "until home is rented".
Owner: product-owner
Priority: must
Consequence-of-omission: Old tours of homes since changed would be shown as current.
Example: Given a home rented through the app, when the landlord lists it again a year later, then a new tour and check are needed.
Acceptance-oracle: (1) A listed home's tour shows no expiry date while unrented. (2) Once a home is marked rented, its old tour is never shown as current. (3) Relisting requires a new tour and a new check.
Assumptions: That relisting needs a new tour is the analyst's reading of "until home is rented" (Q-016); komy to confirm (PQ-20).
Dependencies: FR-011
Open-questions: PQ-20

## BR-004 - Renting and reserving only
Owning-gate: 2
Links: OUTCOME-001
Verification: VER-028
Applies-to: Kenya and Qatar
Statement: The service covers finding a home to rent, reserving it with a small fee, and finishing the rental agreement; it does not cover buying or selling homes, collecting rent or managing property.
Source: SRC-009 (Q-001), SRC-010 (Q-018 item 16)
Rationale: komy narrowed the earlier "super app" (SRC-005) to renting and reserving.
Owner: product-owner
Priority: must
Consequence-of-omission: Scope creeps into sales and rent collection, adding money handling and rules not planned for.
Example: Given a landlord who wants to sell a house, when they try to list it for sale, then the app offers only rental listings.
Acceptance-oracle: (1) The app offers no for-sale listing. (2) The app collects no rent beyond the reservation fee counted toward the first rent. (3) The app offers no property management service.
Assumptions: none
Dependencies: none
Open-questions: PQ-25

## BR-005 - Renters browse freely and need an account only to reserve
Owning-gate: 2
Links: OUTCOME-001
Applies-to: Kenya and Qatar
Statement: Anyone may browse listings without an account; an account is required to reserve a home.
Source: SRC-010 (Q-007), SRC-009 (Q-002)
Rationale: Lets anyone, anywhere look before committing, while tying each payment to a known renter.
Owner: product-owner
Priority: must
Consequence-of-omission: Either renters are turned away before seeing homes, or reservations cannot be tied to a person for refunds.
Example: Given a visitor with no account, when they open a listing, then they can watch the tour; when they press reserve, then they are asked to open an account.
Acceptance-oracle: (1) Every listing page and tour opens without an account. (2) Reserving is refused without an account.
Assumptions: none
Dependencies: FR-012, FR-019
Open-questions: PQ-24

## BR-006 - Landlords are identified by phone and ID
Owning-gate: 2
Links: OUTCOME-001
Applies-to: Kenya and Qatar (Qatar ID rules: pending RN-05)
Statement: Every landlord who lists signs up with a phone number and an ID, and the ID is checked before any listing goes live.
Source: SRC-010 (Q-007, Q-018 item 2)
Rationale: Copied listings and fake landlords are the most reported rental scams in Kenya and Qatar (SRC-007).
Owner: product-owner
Priority: must
Consequence-of-omission: Scammers can list homes they do not control and collect reservation fees.
Example: Given a person who signs up with a phone number but no ID, when they try to publish a listing, then it is refused.
Acceptance-oracle: (1) No listing is published by a landlord without a checked ID. (2) Every published listing names a landlord account with a phone number.
Assumptions: none
Dependencies: FR-001, FR-002
Open-questions: Q-006, PQ-19, PQ-24

## BR-007 - Landlords pay to list
Owning-gate: 2
Links: OUTCOME-001
Applies-to: Kenya and Qatar (currency and amount per country: PQ-21)
Statement: A landlord pays a listing fee to list a home.
Source: SRC-010 (Q-005)
Rationale: komy chose landlords paying to list as one of the app's money flows.
Owner: sponsor
Priority: must
Consequence-of-omission: The service has no income from listings as komy planned.
Example: Given a landlord whose tour passed the check, when they have not paid the listing fee, then the listing is not published.
Acceptance-oracle: (1) No listing is published without its listing fee paid. (2) Each paid fee is recorded against its listing.
Assumptions: none
Dependencies: FR-003
Open-questions: PQ-21

## BR-008 - A small reservation fee holds a home for 3 days
Owning-gate: 2
Links: OUTCOME-001
Applies-to: Kenya and Qatar (Kenya payment rules: RISK-004; Qatar: pending RN-05)
Statement: A renter with an account may pay a reservation fee that holds the home for 3 days; if the renter goes ahead, the fee is paid to the landlord and counts toward the first rent; the fee is refunded, except when the renter changes their mind.
Source: SRC-009 (Q-001), SRC-010 (Q-005, Q-017)
Rationale: Lets a renter who decided from the tour secure the home while travelling to see it once.
Owner: product-owner
Priority: must
Consequence-of-omission: No reservations, so the outcome (50 reservations a month) cannot be met.
Example: Given a renter who reserves on Monday morning, when they view on Wednesday and confirm the home matches, then the fee goes to the landlord and is counted toward the first rent.
Acceptance-oracle: (1) A reserved home cannot be reserved by anyone else during its hold. (2) The hold lasts 3 days. (3) On the renter's confirmation, the fee goes to the landlord as part of the first rent. (4) On change of mind, the renter gets no refund. (5) In every other ending set by PQ-20, the renter is refunded.
Assumptions: That on change of mind the fee is paid to the landlord is the analyst's reading of Q-017 ("paid to landlord"); komy to confirm (PQ-20).
Dependencies: FR-019, FR-020, FR-021, FR-022
Open-questions: PQ-20, PQ-21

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
Acceptance-oracle: (1) Every published listing shows its tour, area measurements, living facts and street clip. (2) Every published listing offers commute check, questions, reviews, shortlist and live viewing booking.
Assumptions: none
Dependencies: FR-007, FR-008, FR-009, FR-013, FR-014, FR-015, FR-016, FR-017, FR-018
Open-questions: Q-013, PQ-27

## BR-010 - Every listing shows the size of each area of the home
Owning-gate: 2
Links: OUTCOME-001
Applies-to: Kenya and Qatar
Statement: Every listing shows a measurement for each area of the home: each room, the hall, the kitchen, the living room and every other area the home has.
Source: SRC-010 (Q-018: "also add measurement for each area rooms, hall, kitchen and living room etc.")
Rationale: Size is hard to judge from a video; komy added it explicitly.
Owner: product-owner
Priority: must
Consequence-of-omission: Renters cannot tell from the tour whether their furniture or family fits, and travel to check.
Example: Given a two-bedroom flat, when it is listed, then the listing shows a measurement for bedroom 1, bedroom 2, the hall, the kitchen, the living room and the bathroom.
Acceptance-oracle: (1) No listing is published with an area missing its measurement. (2) Every measurement shows its unit. (3) Every listed area appears in the tour.
Assumptions: none
Dependencies: FR-008, NFR-005
Open-questions: PQ-23

## BR-011 - Who can use each country's build
Owning-gate: 2
Links: OUTCOME-001
Verification: VER-037
Applies-to: Kenya (Qatar audience unknown: PQ-22)
Statement: In Kenya, anyone, anywhere in Kenya, may look for and reserve a rental home; the app is not limited to one city, budget or kind of home. Who the Qatar build serves is not yet decided.
Source: SRC-009 (Q-002, Q-004)
Rationale: komy chose a nationwide audience for Kenya.
Owner: product-owner
Priority: must
Consequence-of-omission: The app might be built for one city and fail renters elsewhere in Kenya.
Example: Given a landlord in Kisumu and a renter in Eldoret, when each uses the Kenya build, then the landlord can list and the renter can find and reserve the home.
Acceptance-oracle: (1) The Kenya build accepts listings from any Kenyan county. (2) Renters can search any Kenyan county.
Assumptions: none
Dependencies: none
Open-questions: PQ-22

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
Acceptance-oracle: (1) For each listing, the landlord can see how many in-person viewings came from reservations. (2) The baseline and target for fewer wasted viewings are set by komy (PQ-27) before launch.
Assumptions: none
Dependencies: FR-020
Open-questions: PQ-27

## BR-013 - Rentals finish with a digital contract and move-in photos
Owning-gate: 2
Links: OUTCOME-001
Applies-to: Kenya and Qatar (contract law: pending specialist, Q-015, and RN-05)
Statement: After a reservation is confirmed, landlord and renter can finish with a digital contract and record move-in photos of the home's condition.
Source: SRC-009 (Q-001 "finalize the process later"), SRC-010 (Q-018 item 16)
Rationale: Closes the deal in one place and records the home's condition at move-in.
Owner: product-owner
Priority: must
Consequence-of-omission: The deal moves off the app, and disputes over the home's condition have no record.
Example: Given a confirmed reservation, when landlord and renter both sign the contract in the app, then both can see the signed contract and the dated move-in photos.
Acceptance-oracle: (1) Both parties can see the signed contract. (2) Both parties can see the dated move-in photos.
Assumptions: none
Dependencies: FR-023
Open-questions: PQ-25

## FR-001 - Landlord sign-up with phone and ID
Owning-gate: 2
Links: BR-006
Verification: VER-001
Applies-to: Kenya and Qatar (accepted ID kinds per country: PQ-19; Qatar pending RN-05)
Statement: A landlord signs up with a phone number and an ID document; the account cannot publish a listing until the ID check passes.
Source: SRC-010 (Q-007)
Rationale: Ties every listing to an identified person.
Owner: product-owner
Priority: must
Consequence-of-omission: Anonymous listings, the main scam route (SRC-007).
Example: Given a new landlord, when they enter a phone number and submit an ID, then their account shows "ID check pending" and publishing is blocked.
Acceptance-oracle: (1) Sign-up needs a phone number and an ID document. (2) Publishing is blocked until the ID check passes. (3) The phone number is confirmed by the landlord before the account is usable.
Assumptions: none
Dependencies: none
Open-questions: Q-006, PQ-19, PQ-24

## FR-002 - Verified landlord badge
Owning-gate: 2
Links: BR-006
Verification: VER-002
Applies-to: Kenya and Qatar
Statement: Listings of a landlord whose ID check passed show a verified landlord badge, with the date of the check; the badge never appears for an unchecked landlord.
Source: SRC-010 (Q-018 item 2)
Rationale: Lets renters see at a glance that the landlord was checked.
Owner: product-owner
Priority: must
Consequence-of-omission: Renters cannot tell checked landlords from others.
Example: Given a landlord whose ID check passed on 2027-03-01, when a renter opens their listing, then the badge shows "verified 2027-03-01".
Acceptance-oracle: (1) The badge appears only for landlords whose check passed. (2) The badge shows the check date. (3) The badge is removed if the check is withdrawn.
Assumptions: none
Dependencies: FR-001
Open-questions: PQ-19

## FR-003 - Listing fee payment
Owning-gate: 2
Links: BR-007
Verification: VER-003
Applies-to: Kenya and Qatar (amount, currency and payment route per country: PQ-21; Kenya payment rules RISK-004)
Statement: A landlord pays the listing fee in the app; a listing is published only after its fee is paid and its check passed.
Source: SRC-010 (Q-005)
Rationale: Carries out BR-007.
Owner: sponsor
Priority: must
Consequence-of-omission: No listing income.
Example: Given a checked listing, when the landlord pays the listing fee, then the listing is published and the payment shows in the landlord's history.
Acceptance-oracle: (1) Unpaid listings are never published. (2) Each payment shows in the landlord's history with amount and date. (3) A failed payment leaves the listing unpublished and says so.
Assumptions: none
Dependencies: FR-010
Open-questions: PQ-21

## FR-004 - Guided listing
Owning-gate: 2
Links: BR-001, BR-009
Verification: VER-004
Applies-to: Kenya and Qatar
Statement: The app guides the landlord step by step through a listing: tour, show-me checklist, each area and its measurement, street and neighbourhood clip, living facts; it will not submit a listing for the check until every step is done.
Source: SRC-010 (Q-018 item 15)
Rationale: Landlords are not filmmakers; guidance makes tours complete and comparable.
Owner: product-owner
Priority: must
Consequence-of-omission: Incomplete listings fail the check or mislead renters.
Example: Given a landlord who filmed the tour but skipped the kitchen measurement, when they press submit, then the app points to the missing kitchen measurement.
Acceptance-oracle: (1) Every step is shown in order. (2) Submit is refused while any step is missing, naming the missing step.
Assumptions: none
Dependencies: FR-005, FR-006, FR-007, FR-008, FR-009
Open-questions: Q-014, PQ-27, PQ-28

## FR-005 - Tour filmed only in the app, with date and location stamp
Owning-gate: 2
Links: BR-001, BR-002
Verification: VER-005
Applies-to: Kenya and Qatar
Statement: A tour can only be filmed inside the app, not uploaded from elsewhere; each tour records the date and the location where it was filmed.
Source: SRC-010 (Q-003, Q-018 item 1)
Rationale: Stops copied or old videos being reused as tours, a known scam pattern (SRC-007).
Owner: product-owner
Priority: must
Consequence-of-omission: Scammers upload other homes' videos.
Example: Given a landlord with a video already on their phone, when they try to add it as the tour, then the app refuses and opens the in-app camera.
Acceptance-oracle: (1) No tour can be added from a stored file. (2) Every tour has a filming date and location. (3) The check (FR-010) can see the filming location against the listing's address.
Assumptions: none
Dependencies: none
Open-questions: Q-014, PQ-24, PQ-29

## FR-006 - Show-me checklist
Owning-gate: 2
Links: BR-001, BR-002
Verification: VER-004
Applies-to: Kenya and Qatar
Statement: The guided listing includes a checklist of things the tour must show; the landlord confirms each item is shown before submitting.
Source: SRC-010 (Q-018 item 4)
Rationale: Makes sure tours show what renters need to see, not only the best angles.
Owner: product-owner
Priority: must
Consequence-of-omission: Tours leave out the parts of the home that disappoint renters at viewings.
Example: Given a checklist item "every area of the home", when the landlord has not ticked it, then the listing cannot be submitted.
Acceptance-oracle: (1) Every checklist item must be confirmed before submit. (2) The checker (FR-010) sees the checklist with the tour.
Assumptions: That "show-me checklist" means a list of things the tour must show is the analyst's reading of the feature name; komy to confirm, with the list's contents (PQ-27).
Dependencies: FR-004
Open-questions: PQ-27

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
Open-questions: Q-014, PQ-24

## FR-008 - Measurements for each area
Owning-gate: 2
Links: BR-010, BR-002
Verification: VER-007
Applies-to: Kenya and Qatar
Statement: For every area of the home (each room, hall, kitchen, living room and any other area), the listing records and shows its measurement with a unit; the checker confirms the measurements against the home.
Source: SRC-010 (Q-018)
Rationale: Carries out BR-010; part of the guardrail that the home never looks better than reality.
Owner: product-owner
Priority: must
Consequence-of-omission: Renters cannot judge size; a home could look bigger than it is.
Example: Given a listing with a kitchen, when a renter opens it, then the kitchen shows its measurement and unit next to its part of the tour.
Acceptance-oracle: (1) Every area has a measurement and unit. (2) Every area links to where it appears in the tour. (3) Measurements are part of the match check.
Assumptions: none
Dependencies: FR-004, FR-010
Open-questions: PQ-23, Q-013

## FR-009 - Living facts
Owning-gate: 2
Links: BR-009, BR-002
Verification: VER-008
Applies-to: Kenya and Qatar
Statement: Each listing shows living facts about water, power, security and phone signal, entered by the landlord and covered by the check.
Source: SRC-010 (Q-018 item 8)
Rationale: These are things renters cannot see in a video but affect daily life.
Owner: product-owner
Priority: must
Consequence-of-omission: Renters travel to ask about water and power.
Example: Given a listing, when a renter opens it, then they see a fact for each of water, power, security and signal.
Acceptance-oracle: (1) No listing is submitted without all four facts. (2) Each fact is shown to renters.
Assumptions: none
Dependencies: FR-004
Open-questions: PQ-19, PQ-27

## FR-010 - Match check before publishing
Owning-gate: 2
Links: BR-001, BR-002
Verification: VER-009
Applies-to: Kenya and Qatar
Statement: Before a listing is published, "we" check that the home really matches its tour, measurements and facts; the result (pass or fail with reason) and date are recorded and the landlord is told.
Source: SRC-010 (Q-003)
Rationale: Carries out BR-001; who checks and how is not yet decided.
Owner: product-owner
Priority: must
Consequence-of-omission: "Checked" means nothing, and the guardrail fails.
Example: Given a submitted listing, when the checker finds a bedroom in the tour missing from the home, then the check fails with that reason and the landlord is told.
Acceptance-oracle: (1) Every published listing has a passed check with date. (2) A failed check records its reason and blocks publishing. (3) The landlord is told the result.
Assumptions: none
Dependencies: FR-004
Open-questions: PQ-19, Q-012, Q-014

## FR-011 - Tour valid until the home is rented
Owning-gate: 2
Links: BR-003
Verification: VER-010
Applies-to: Kenya and Qatar
Statement: A listing stays published with its tour until it is marked rented; then it closes, and listing the home again starts a new tour and check.
Source: SRC-010 (Q-016)
Rationale: Carries out BR-003.
Owner: product-owner
Priority: must
Consequence-of-omission: Rented homes stay visible, or old tours are reused.
Example: Given a listing whose reservation was confirmed and contract signed, when the home is marked rented, then renters no longer find it.
Acceptance-oracle: (1) A rented home disappears from search. (2) Relisting requires a new tour and check. (3) Who may mark a home rented is recorded.
Assumptions: That relisting needs a new tour (see BR-003).
Dependencies: FR-010
Open-questions: PQ-20

## FR-012 - Browse without an account
Owning-gate: 2
Links: BR-005, BR-009
Verification: VER-011
Applies-to: Kenya and Qatar
Statement: Anyone can search listings and open any published listing, with its tour and details, without an account.
Source: SRC-010 (Q-007)
Rationale: Carries out BR-005.
Owner: product-owner
Priority: must
Consequence-of-omission: Renters leave before seeing a home.
Example: Given a first-time visitor, when they search for two-bedroom homes, then they see results and can play tours.
Acceptance-oracle: (1) Search, listings and tours open without an account. (2) The only things needing an account are reserving and the features PQ-24 names.
Assumptions: none
Dependencies: none
Open-questions: PQ-24

## FR-013 - Room sizes from video
Owning-gate: 2
Links: BR-009, BR-010
Verification: VER-012
Applies-to: Kenya and Qatar
Statement: The app shows room sizes worked out from the tour video, alongside the stated measurements.
Source: SRC-010 (Q-018 item 11)
Rationale: Gives renters a second view of size; how it is worked out, and whether AI is used, is a Gate 3 choice informed by Q-013.
Owner: product-owner
Priority: must
Consequence-of-omission: Renters rely only on stated sizes.
Example: Given a tour, when a renter opens a bedroom, then they see the size from the video next to the stated measurement.
Acceptance-oracle: (1) Every area with a stated measurement also shows a size from the video, or says it could not be worked out. (2) If the two differ by more than the tolerance set in PQ-23, the listing is flagged for re-check.
Assumptions: none
Dependencies: FR-005, FR-008
Open-questions: Q-013, PQ-23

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
Acceptance-oracle: (1) Reviews show on the home's listing with dates. (2) Only people allowed by PQ-26 can post a review. (3) A review can be reported and removed under the rules set in PQ-26.
Assumptions: none
Dependencies: none
Open-questions: PQ-26

## FR-015 - Commute check
Owning-gate: 2
Links: BR-009
Verification: VER-014
Applies-to: Kenya and Qatar
Statement: A renter can enter a place they travel to (for example work) and see the commute from the home.
Source: SRC-010 (Q-018 item 7)
Rationale: Commute was part of komy's own pain (SRC-002).
Owner: product-owner
Priority: must
Consequence-of-omission: Renters travel to test the commute.
Example: Given a renter who works in Upper Hill, when they enter it on a listing in Kilimani, then they see the commute estimate.
Acceptance-oracle: (1) The renter can enter a destination on any listing. (2) A commute estimate is shown. (3) The home's exact address is not revealed beyond what PQ-24 allows.
Assumptions: none
Dependencies: none
Open-questions: PQ-24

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
Open-questions: Q-013, PQ-27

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
Acceptance-oracle: (1) A renter can add and remove homes from a shortlist. (2) A shared home or shortlist opens for the recipient. (3) Sharing never shares the renter's account details.
Assumptions: none
Dependencies: FR-012
Open-questions: PQ-24

## FR-018 - Live video viewing in the app
Owning-gate: 2
Links: BR-009
Verification: VER-017
Applies-to: Kenya and Qatar (occupants and recording: Q-014, PQ-27)
Statement: A renter can book and join a live video viewing in the app, in which the landlord walks the home in real time.
Source: SRC-010 (Q-018 item 5)
Rationale: A live tour is harder to fake than a recorded one (SRC-007).
Owner: product-owner
Priority: must
Consequence-of-omission: Renters use WhatsApp calls outside the app, as today in Qatar (SRC-007).
Example: Given a renter who books a live viewing for 18:00, when the landlord starts it, then both join in the app and the renter can ask to see a room.
Acceptance-oracle: (1) A renter can book a live viewing on any listing. (2) Both parties can join in the app at the booked time. (3) Whether it is recorded follows PQ-27.
Assumptions: none
Dependencies: none
Open-questions: Q-014, PQ-27

## FR-019 - Renter account to reserve
Owning-gate: 2
Links: BR-005, BR-008
Verification: VER-018
Applies-to: Kenya and Qatar
Statement: A renter opens an account before reserving; the details asked are those the data-owner allows.
Source: SRC-010 (Q-007)
Rationale: Ties each reservation fee to a person for release or refund.
Owner: data-owner
Priority: must
Consequence-of-omission: Refunds and disputes cannot be traced.
Example: Given a visitor who presses reserve, when they open an account, then they return to the same listing to pay.
Acceptance-oracle: (1) Reserving is refused without an account. (2) The account form asks only for the details PQ-24 allows.
Assumptions: none
Dependencies: none
Open-questions: PQ-24

## FR-020 - Pay the reservation fee and hold the home for 3 days
Owning-gate: 2
Links: BR-008, BR-012
Verification: VER-019
Applies-to: Kenya and Qatar (amount and currency: PQ-21; Kenya payment rules RISK-004; Qatar pending RN-05)
Statement: A renter with an account pays the reservation fee; the home is held for them for 3 days, during which no one else can reserve it; renter and landlord both see when the hold ends.
Source: SRC-010 (Q-005, Q-017)
Rationale: Carries out BR-008.
Owner: product-owner
Priority: must
Consequence-of-omission: No reservations; the outcome fails.
Example: Given a renter who pays at 10:00 on 2027-05-03, when another renter tries to reserve the same home on 2027-05-05, then they are told it is held until 2027-05-06.
Acceptance-oracle: (1) Payment starts the hold. (2) A held home cannot be reserved by another renter. (3) Both parties see the hold end time. (4) The hold ends after 3 days.
Assumptions: none
Dependencies: FR-019
Open-questions: PQ-20, PQ-21

## FR-021 - Fee held until the renter confirms the match
Owning-gate: 2
Links: BR-008
Verification: VER-020
Applies-to: Kenya and Qatar (holding money: RISK-004; Qatar pending RN-05)
Statement: The reservation fee is not passed to the landlord until the renter confirms the home matches; on confirmation it is paid to the landlord and counted toward the first rent; if the renter changes their mind, there is no refund.
Source: SRC-010 (Q-005, Q-017, Q-018 item 3)
Rationale: Protects renters from paying for a home that is not as shown, and answers the "never pay before viewing" distrust (RISK-001).
Owner: product-owner
Priority: must
Consequence-of-omission: Renters' fees reach landlords before the home is seen, the pattern scams use.
Example: Given a held fee, when the renter confirms the match after viewing, then the landlord receives it and the receipt says it counts toward the first rent.
Acceptance-oracle: (1) The landlord does not receive the fee before the renter confirms or the hold ends under PQ-20 rules. (2) On confirmation, the landlord receives it, marked as part of the first rent. (3) On change of mind, the renter is not refunded. (4) Both parties get a record of the outcome.
Assumptions: Who receives the fee on change of mind follows the analyst's reading of Q-017 (see BR-008).
Dependencies: FR-020
Open-questions: PQ-20

## FR-022 - Mismatch alert and refund
Owning-gate: 2
Links: BR-002, BR-008
Verification: VER-021
Applies-to: Kenya and Qatar
Statement: A renter can raise a mismatch alert when the home does not match its tour or listing; the listing is flagged for re-check, and a confirmed mismatch refunds the renter's reservation fee.
Source: SRC-010 (Q-005, Q-011, Q-018 item 12)
Rationale: Carries out the guardrail (BR-002) and the refund rule (BR-008).
Owner: risk-owner
Priority: must
Consequence-of-omission: Mismatches go unrecorded and renters lose money.
Example: Given a renter who finds the kitchen smaller than stated, when they raise a mismatch alert with a photo, then the listing is flagged and, once confirmed, the renter is refunded.
Acceptance-oracle: (1) A renter can raise an alert during the hold. (2) The alert flags the listing for re-check. (3) A confirmed mismatch refunds the fee. (4) Confirmed mismatches are counted for the guardrail.
Assumptions: none
Dependencies: FR-010, FR-021
Open-questions: PQ-20

## FR-023 - Digital contract and move-in photos
Owning-gate: 2
Links: BR-013, BR-004
Verification: VER-022
Applies-to: Kenya and Qatar (contract law: pending Q-015, RN-05; estate-agent exposure RISK-005)
Statement: After the renter confirms the match, landlord and renter can sign a digital rental contract in the app and record dated move-in photos of the home's condition.
Source: SRC-010 (Q-018 item 16)
Rationale: Carries out BR-013.
Owner: product-owner
Priority: must
Consequence-of-omission: The deal finishes off the app with no record of the home's condition.
Example: Given a confirmed reservation, when both sign and the renter uploads move-in photos, then both can open the signed contract and the dated photos.
Acceptance-oracle: (1) Signing is possible only after a confirmed reservation. (2) Both parties can open the signed contract. (3) Move-in photos are dated and visible to both.
Assumptions: none
Dependencies: FR-021
Open-questions: PQ-25, Q-015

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

## NFR-002 - A tour is about 5 minutes long
Owning-gate: 2
Links: FR-005
Verification: VER-024
Applies-to: Kenya and Qatar
Quality: usability (tour length)
Source: SRC-010 (Q-003: "5 min mean tour length")
Owner: product-owner
Priority: must
Scenario: A landlord (source) films a tour (stimulus) in the app (environment) for a listing (artifact); the app accepts tours of the agreed length (response).
Measure: about 5 minutes per tour; the shortest and longest accepted length are unknown until komy sets them (PQ-23)
Verification-method: inspection of accepted tours against the limits komy sets

## NFR-003 - Landlord ID documents are never visible to renters or the public
Owning-gate: 2
Links: FR-001, FR-002
Verification: VER-025
Applies-to: Kenya and Qatar
Quality: security and privacy
Source: SRC-010 (Q-007), SRC-008 (property and identity data may be sensitive in Kenya)
Owner: data-owner
Priority: must
Scenario: A renter or anonymous visitor (source) tries to reach a landlord's ID document (stimulus) in a test copy with made-up data (environment) through any page or link (artifact); access is refused (response).
Measure: 0 ID documents reachable by renter or anonymous accounts across every page and link tested; only the roles the data-owner names (PQ-24) can open them
Verification-method: automated access test plus inspection

## NFR-004 - Personal-data breach reported within 72 hours (Kenya)
Owning-gate: 2
Links: CON-002
Verification: VER-026
Applies-to: Kenya (Qatar pending RN-05)
Quality: security and privacy (incident response)
Source: SRC-008 Q6 (low confidence; specialist to confirm, Q-015)
Owner: data-owner
Priority: must
Scenario: A breach of renters' or landlords' personal data (source) is discovered (stimulus) in the live Kenya service (environment), affecting accounts, IDs or videos (artifact); the regulator and affected people are told (response).
Measure: regulator notified within 72 hours of discovery; affected people told without undue delay
Verification-method: drill against a written breach procedure

## NFR-005 - Stated area sizes never exceed real sizes beyond the agreed tolerance
Owning-gate: 2
Links: FR-008, BR-002
Verification: VER-007
Applies-to: Kenya and Qatar
Quality: accuracy
Source: SRC-010 (Q-011, Q-018)
Owner: risk-owner
Priority: must
Scenario: A checker or renter (source) measures an area of a published home (stimulus) during a check or viewing (environment) for its listing (artifact); the stated measurement is within tolerance (response).
Measure: 0 confirmed listings where a stated area is larger than the real area by more than the tolerance komy sets (PQ-23)
Verification-method: sample re-measurement during checks and mismatch reports

## CON-001 - Kenya and Qatar are two separate repositories
Owning-gate: 2
Links: BR-011, OUTCOME-001
Verification: VER-028
Applies-to: Kenya and Qatar
Statement: The Kenya service and the Qatar service are planned in this initiative and built as two different repositories.
Source: SRC-009 (Q-004)
Owner: sponsor
Rationale: komy's decision: "plan both and build both 2 differnet repo."
Open-questions: PQ-22

## CON-002 - Kenya build handles personal data under Kenya's Data Protection Act 2019
Owning-gate: 2
Links: FR-001, FR-005, FR-019, BR-006
Verification: VER-027
Applies-to: Kenya
Statement: The Kenya build collects and uses personal data of landlords, renters, occupants and neighbours within Kenya's Data Protection Act 2019; which specific duties apply (registration, sensitive-data grounds, impact assessment, breach notice) is not settled and must be confirmed by a Kenyan specialist.
Source: SRC-008 (Act in force since 2019: medium; specifics: low)
Owner: data-owner
Rationale: The Act is in force and the app handles IDs, phone numbers, property details and home videos.
Open-questions: Q-015, PQ-24

## CON-003 - Kenya build makes no misleading claims about homes or fees
Owning-gate: 2
Links: BR-002, BR-008
Verification: VER-027
Applies-to: Kenya (Qatar pending RN-05)
Statement: In Kenya, false or misleading representations, including about rights and remedies, are unfair practices; tours, listings and the description of refund and no-refund rules must not mislead.
Source: SRC-008 (Consumer Protection Act 2012 s.12; rule medium confidence, application low)
Owner: risk-owner
Rationale: Matches komy's guardrail and bears on how the reservation fee terms are worded.
Open-questions: Q-015, PQ-20

## RISK-001 - Renters distrust paying before viewing, and scammers imitate the reservation flow
Owning-gate: 2
Links: BR-008, FR-020, OUTCOME-001
Verification: VER-029
Applies-to: Kenya and Qatar
Statement: Consumer advice in Kenya and Qatar, and Qatar's Ministry of Interior, tell renters never to pay a booking fee before seeing a home (SRC-007); renters may refuse to reserve, missing the 50-a-month target, and scammers may copy the app's look to collect "reservation fees" off the app.
Likelihood: high
Impact: high
Treatment: proposed reduce: fee held until the renter confirms the match (FR-021), refund on mismatch (FR-022), verified badge (FR-002), clear fee terms (CON-003); test renters' willingness before launch; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-002 - Fake or copied listings get through
Owning-gate: 2
Links: BR-001, BR-006
Verification: VER-009, VER-001
Applies-to: Kenya and Qatar
Statement: Someone lists a home they do not control, using a real ID or a copied home, and collects reservation fees (SRC-007 scam patterns).
Likelihood: medium
Impact: high
Treatment: proposed reduce: ID check (FR-001), in-app filming with location stamp (FR-005), match check (FR-010), fee held until confirmation (FR-021); whether the check confirms the landlord may rent the home out is PQ-19; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-003 - Occupants or neighbours filmed without agreement
Owning-gate: 2
Links: FR-005, FR-007, FR-018
Verification: VER-031
Applies-to: Kenya and Qatar (Qatar pending RN-05)
Statement: Tours, street clips or live viewings show people, faces, belongings or documents of occupants or neighbours without their consent; Kenyan courts and the data protection office have required express consent and penalised unconsented filming (SRC-008, low to medium).
Likelihood: medium
Impact: high
Treatment: open until Q-014 is answered; proposed options for komy: only empty homes, written occupant consent, or blurring; acceptance is the risk-owner's decision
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
Statement: Acting "in connection with the letting" of property may require registration under the Estate Agents Act, with anti-money-laundering duties added in 2025; a platform that checks homes, takes reservation fees and offers a contract may fall within it; unregistered practice is an offence (SRC-008, low).
Likelihood: medium
Impact: high
Treatment: proposed reduce: Kenyan specialist to confirm (Q-015); the contract feature's form (PQ-25) affects the exposure; acceptance is the risk-owner's decision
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
Treatment: proposed reduce: Kenyan specialist to confirm (Q-015); data-owner decides what is collected and kept (PQ-24); acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-007 - Breach of IDs, accounts or home videos
Owning-gate: 2
Links: FR-001, FR-005, NFR-003
Verification: VER-025, VER-026
Applies-to: Kenya and Qatar
Statement: Landlord IDs, renter accounts, or videos and stamps revealing a home's exact location and contents leak, exposing people to fraud or burglary.
Likelihood: medium
Impact: high
Treatment: proposed reduce: ID access limits (NFR-003), breach procedure (NFR-004), data-owner limits on what is kept and for how long (PQ-24); acceptance is the risk-owner's decision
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
Treatment: proposed reduce: settle refund cases (PQ-20), have the wording checked (Q-015); acceptance is the risk-owner's decision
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
Statement: Nothing is known yet about Qatar's rules on personal data, filming inside homes, property brokerage and listing platforms, payments and consumer protection (RN-05); SRC-007 only shows a real estate regulator listing licensed participants and a scam alert. The Qatar build may need changes to fees, checks or features once known.
Likelihood: high
Impact: high
Treatment: proposed reduce: research RN-05 and a Qatari specialist before the Qatar build's requirements are relied on (Q-015 covers Kenya only); acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-011 - The match check cannot keep up or costs too much
Owning-gate: 2
Links: BR-001, FR-010
Verification: VER-033
Applies-to: Kenya and Qatar
Statement: Checks of every home, nationwide in Kenya (Q-002) and in Qatar, may be too slow or costly for the people doing them, delaying listings or tempting shortcuts; who checks and the budget are unknown (PQ-19, Q-012).
Likelihood: medium
Impact: high
Treatment: proposed reduce: settle who checks and how (PQ-19) and the budget (Q-012), then size checks against the 50-a-month target; acceptance is the risk-owner's decision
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
Treatment: proposed reduce: rules on who may review and how reviews are removed (PQ-26); acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-013 - Exact home locations exposed
Owning-gate: 2
Links: FR-005, FR-007, FR-015
Verification: VER-035
Applies-to: Kenya and Qatar
Statement: Location stamps, street clips and commute checks could reveal the exact address of homes, some occupied, to anyone browsing without an account (FR-012), helping scammers or burglars.
Likelihood: medium
Impact: medium
Treatment: proposed reduce: data-owner decides when the exact address is shown (PQ-24); acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-014 - Tax treatment of fees not researched
Owning-gate: 2
Links: FR-003, FR-021
Verification: VER-027
Applies-to: Kenya and Qatar
Statement: How listing fees and reservation fees passed to landlords are taxed is unknown in both countries (SRC-008 point f; RN-06).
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
Statement: Landlords must pay to list, film the tour themselves and pass a check; no landlord has been consulted, so whether enough will list to support 50 reservations a month by end of 2027 is untested.
Likelihood: medium
Impact: high
Treatment: proposed reduce: talk to landlords before building, and settle the listing fee (PQ-21) and the landlord benefit (BR-012, PQ-27); acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## VER-001 - Landlord sign-up needs phone and checked ID
Owning-gate: 2
Method: automated test: sign up with and without ID, try to publish before and after the check
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-002 - Badge only for checked landlords, with date
Owning-gate: 2
Method: automated test over checked, unchecked and withdrawn landlords
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-003 - Listing fee gates publishing
Owning-gate: 2
Method: automated test with a payment stand-in returning success and failure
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

## VER-007 - Area measurements complete and within tolerance
Owning-gate: 2
Method: automated test that every area has a measurement and unit; sample re-measurement of checked homes against the tolerance komy sets
Environment: test copy with made-up data; live sample after launch
Evidence-owner: tester (building team); sample by the checker named in PQ-19

## VER-008 - Living facts present on every listing
Owning-gate: 2
Method: automated test submitting listings missing each fact
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-009 - Only listings with a passed check are visible
Owning-gate: 2
Method: automated test over pending, failed and passed listings; inspection of the check record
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

## VER-012 - Room sizes from video shown and differences flagged
Owning-gate: 2
Method: automated test with fixture tours whose video sizes match and differ from stated sizes
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-013 - Reviews follow the review rules
Owning-gate: 2
Method: automated test posting reviews as allowed and disallowed users and removing a reported review
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-014 - Commute check shows an estimate without revealing the address
Owning-gate: 2
Method: automated test with a fixture destination; inspection of what location is shown
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-015 - Questions and answers appear on the listing
Owning-gate: 2
Method: automated test asking and answering a question
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-016 - Shortlist and share
Owning-gate: 2
Method: automated test saving, removing and sharing homes; check shared link carries no account details
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-017 - Live video viewing can be booked and joined
Owning-gate: 2
Method: manual test with two test devices
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-018 - Reserving needs an account with only allowed details
Owning-gate: 2
Method: automated test reserving with and without an account; inspection of the account form against PQ-24
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-019 - Reservation holds the home for exactly 3 days
Owning-gate: 2
Method: automated test with a controlled clock and a second renter trying to reserve
Environment: test copy with made-up data and a payment stand-in
Evidence-owner: tester (building team)

## VER-020 - Fee released only on confirmation; no refund on change of mind
Owning-gate: 2
Method: automated test over each ending: confirm, change of mind, and the other endings PQ-20 sets
Environment: test copy with made-up data and a payment stand-in
Evidence-owner: tester (building team)

## VER-021 - Mismatch alert flags the listing and refunds on confirmation
Owning-gate: 2
Method: automated test raising and confirming a mismatch; monthly count of confirmed mismatches after launch
Environment: test copy with made-up data; live report after launch
Evidence-owner: tester (building team); monthly count by product-owner

## VER-022 - Contract and move-in photos visible to both parties
Owning-gate: 2
Method: automated test signing after a confirmed reservation and refusing before
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-023 - Landlord viewing count recorded against a target
Owning-gate: 2
Method: automated test of the per-listing viewing count; product-owner sets the baseline and target (PQ-27)
Environment: test copy with made-up data
Evidence-owner: tester (building team); target by product-owner

## VER-024 - Tour length within the limits komy sets
Owning-gate: 2
Method: automated test filming tours shorter than, within and longer than the limits
Environment: test copy with made-up data on a test phone
Evidence-owner: tester (building team)

## VER-025 - ID documents unreachable by renters and the public
Owning-gate: 2
Method: automated access test across every page and link as anonymous, renter and landlord accounts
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
Method: test of the fee wording with a small group of renters before launch, recording whether they would reserve and whether they read the refund rules correctly
Environment: prototype or test copy with made-up data
Evidence-owner: product-owner

## VER-031 - Occupied-home filming follows the rule komy sets
Owning-gate: 2
Method: test of the rule chosen in Q-014 (for example a consent step or blurring), once answered
Environment: test copy with made-up data
Evidence-owner: tester (building team); rule by data-owner

## VER-032 - Qatar rules researched before the Qatar build relies on its requirements
Owning-gate: 2
Method: research RN-05 recorded as evidence, then review by a Qatari specialist if komy decides
Environment: before Qatar requirements are frozen for build
Evidence-owner: risk-owner

## VER-033 - Check capacity sized against the target
Owning-gate: 2
Method: dry run timing checks of sample homes, compared with checks needed for 50 reservations a month
Environment: pilot before launch
Evidence-owner: delivery-rep

## VER-035 - Exact address shown only as the data-owner allows
Owning-gate: 2
Method: inspection of listing pages, stamps, clips and commute results as an anonymous visitor
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-036 - Landlord willingness checked before build
Owning-gate: 2
Method: conversations with landlords in Kenya about paying to list and filming tours, summarised as evidence
Environment: before Gate 3
Evidence-owner: product-owner

## VER-037 - Listings and search cover every Kenyan county
Owning-gate: 2
Method: automated test listing and searching made-up homes in several counties
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## Proposed questions
For the lead to record and ask. Ranked by decision impact; the first five are
the next batch (question_batch_size=5). Resolution owner: the lead. Still open
from the register and blocking at Gate 2: Q-006 (who may list) and Q-014
(occupied homes). Q-013 (AI role) is open and non-blocking; it now bears on
FR-013 (room sizes from video) and FR-016 (ask-the-home). Q-015 (specialist)
is open and non-blocking; SRC-008 lists six points for a Kenyan specialist.

### PQ-19 - Who does "we check", and how
Class: blocking. Gate: 2. Answer owner: komy (product-owner). Due: before requirements freeze.
Question: You said "we check the home really matches the video". Who does the check (you, someone you hire, the renter at the viewing), and how: by visiting, by a live video call, or another way? What makes a check fail? And for the verified landlord badge, is an ID enough, or must the landlord also show they may rent the home out?
Why it matters: the core promise (BR-001), the badge (FR-002), the cost of running the service (Q-012) and the fake-listing risk (RISK-002) all depend on it.
Example answers: "I visit each home before it goes live"; "A local helper checks by live video call"; "ID plus a utility bill in the landlord's name".

### PQ-20 - Refund and release rules for the reservation fee
Class: blocking. Gate: 2. Answer owner: komy (product-owner, risk-owner). Due: before requirements freeze.
Question: Besides change of mind (no refund), in which cases is the fee refunded: the home does not match, the landlord rents to someone else or does not show up, the renter cannot view within 3 days? Who decides when renter and landlord disagree, and how fast is a refund paid? When the renter changes their mind, does the landlord keep the fee? Does a rented home need a new tour to be listed again?
Why it matters: sets BR-008, FR-020 to FR-022, the fee wording (CON-003, RISK-008), and confirms two analyst readings.
Example answers: "Refund if mismatch or landlord fault; I decide disputes within 2 days; landlord keeps it on change of mind; yes, new tour".

### PQ-21 - How much are the fees
Class: blocking. Gate: 2. Answer owner: komy (sponsor). Due: before requirements freeze.
Question: How much is the reservation fee (a fixed amount, or a share of the monthly rent) and the listing fee (per listing, per month), in Kenya and in Qatar?
Why it matters: "a little amount" (Q-001) decides renter trust (RISK-001), landlord take-up (RISK-015) and possibly legal duties (RISK-004).
Example answers: "KSh 1,000 to reserve, KSh 500 per listing"; "10% of one month's rent".

### PQ-22 - What is different in Qatar
Class: blocking. Gate: 2. Answer owner: komy (sponsor). Due: before requirements freeze.
Question: Should Qatar have the same 16 features and fee rules as Kenya? Who are the Qatar renters (anyone in Qatar, or a group)? Does the target of 50 reservations a month by end of 2027 count Kenya only, or both countries?
Why it matters: every node marked "Qatar" depends on it, and the outcome cannot be measured without knowing what counts.
Example answers: "Same features; anyone in Qatar; 50 is Kenya only, Qatar target later".

### PQ-23 - How area measurements are taken and checked
Class: blocking. Gate: 2. Answer owner: komy (product-owner). Due: before requirements freeze.
Question: Who measures each area (the landlord with a tape, the checker, worked out from the video), in what unit (metres or feet, length and width or total area), which areas are required (bedrooms, hall, kitchen, living room, bathrooms, balcony, outside space), how big a difference between stated and real size is acceptable, and what are the shortest and longest tour lengths you accept around "about 5 minutes"?
Why it matters: BR-010, FR-008, FR-013, NFR-002 and NFR-005 cannot be tested without it.
Example answers: "Landlord measures length and width in metres, checker confirms; no more than 5% bigger; tours 3 to 7 minutes".

### PQ-24 - What data the app keeps and who sees the address
Class: blocking. Gate: 2. Answer owner: komy (data-owner). Due: before requirements freeze.
Question: What details does a renter give when opening an account, and must renters show ID too? How long are landlord IDs, tours, move-in photos and accounts kept after a home is rented? Who in your team may open landlord IDs? When does a renter see the exact address: before reserving, or only after?
Why it matters: Kenyan law may treat property details as sensitive (CON-002, RISK-006); sets FR-019, NFR-003, RISK-007, RISK-013.
Example answers: "Renters give name and phone, no ID; IDs deleted 1 year after last listing; address only after reserving".

### PQ-25 - What the digital contract is
Class: blocking. Gate: 2. Answer owner: komy (product-owner). Due: before requirements freeze.
Question: For the digital contract, does the app give a standard contract template that landlord and renter sign, or do landlords upload their own? Who writes the template? Who takes the move-in photos, and who keeps them?
Why it matters: affects whether the app may count as an estate agent (RISK-005) and contract law in each country.
Example answers: "Standard template checked by a lawyer; renter takes photos, both keep them".

### PQ-26 - Rules for past-tenant reviews
Class: non-blocking. Gate: 2. Answer owner: komy (product-owner). Due: before requirements freeze.
Question: Who may write a review (only renters who rented through the app, or anyone who says they lived there), can landlords reply, and who removes false or abusive reviews?
Why it matters: sets FR-014 and RISK-012; until the app has rentals, there may be no reviews.
Example answers: "Only renters who rented through the app, after 3 months; landlords may reply; I remove abusive ones".

### PQ-27 - What four features mean in practice
Class: non-blocking. Gate: 2. Answer owner: komy (product-owner). Due: before requirements freeze.
Question: (a) Show-me checklist: what must every tour show? (b) Ask-the-home: who answers renters' questions, and are answers visible to everyone? (c) Live video viewing: is it recorded? (d) Fewer wasted viewings for landlords: what should the app do for this, and how would you know it worked?
Why it matters: FR-006, FR-016, FR-018 and BR-012 rest on the analyst's reading of short feature names.
Example answers: "(a) every room, taps running, lights on, view from windows; (b) landlord answers, public; (c) not recorded; (d) landlords only meet renters who reserved".

### PQ-28 - Languages
Class: non-blocking. Gate: 2. Answer owner: komy (product-owner). Due: before requirements freeze.
Question: Which languages should each build use (for example English and Swahili in Kenya, English and Arabic in Qatar)?
Why it matters: affects guided listing (FR-004), fee wording (CON-003) and contracts.
Example answers: "English only at first"; "English and Swahili in Kenya".

### PQ-29 - Weak signal, speed and uptime
Class: non-blocking. Gate: 2. Answer owner: komy (product-owner). Due: before requirements freeze.
Question: Should tours be filmable and watchable on a phone with a weak mobile signal, and do you have numbers in mind for how fast a tour should start playing and how often the app may be down?
Why it matters: no measurable speed or uptime requirement can be written without a number from you.
Example answers: "Tour starts within 5 seconds on 3G; down at most a few hours a month"; "No view yet".
