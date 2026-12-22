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
> komy's answers of 2026-12-21 are cited as SRC-012, those of 2026-12-22 to
> Q-033, Q-034 and Q-038 to Q-042 as SRC-013, and those of 2026-12-22 to
> Q-044 to Q-053 as SRC-014, and komy's answer to Q-054 (signing time limit,
> E17) as SRC-015, and komy's answers to Q-056 to Q-061, with Q-051 and the
> R-01 to R-14 table, as SRC-016, and komy's answers to Q-062 and Q-063
> (readings R-21 to R-24 confirmed as worded) as SRC-017, and komy's answer
> to Q-064 (a landlord listing their own home also gets a strike in E6 and E7,
> changing R-21) as SRC-018, and komy's answers to Q-065 to Q-068 (viewing
> timing in the hold, renting elsewhere during the signing days, a lapsed
> subscription, one strike for a landlord listing their own home, fourth
> review) as SRC-019, and komy's answers to Q-069 and Q-070 (a different
> viewing time offered inside the hold, when a change-of-mind hold ends, a
> report of renting elsewhere) as SRC-020, and komy's answers to Q-071 and
> Q-072 (an offered time left unanswered, a one-time 24-hour hold extension,
> handling a report of renting elsewhere) as SRC-021 (see `01-stakeholders.md`).
> Rework pass for review requirements-003 (F-020 to F-025): komy's answers to
> Q-065 to Q-067 are applied (SRC-019); the gaps they left were asked as
> Q-069 and Q-070 and are applied (SRC-020), and the gaps those left were
> asked as Q-071 and Q-072 and are applied (SRC-021); the small gaps left
> after that are proposed as PQ-73 (non-blocking) at the end of this file.
> Rework pass for review requirements-002 (F-013 to F-019): komy's answers to
> Q-056 to Q-060 are applied (SRC-016). Readings this round could not avoid
> were R-21 to R-24; komy confirmed them as worded in Q-062 and Q-063 (SRC-017).
> Earlier rework pass for review requirements-001 (F-001 to F-012):
> komy's answers to Q-044 to Q-053 are applied. The readings R-01 to R-14 are
> confirmed (R-08 corrected, Q-051). The few new readings this round needed
> are listed as R-15 to R-20 and asked in Q-055 (non-blocking); no must-level
> oracle depends on them unless it says so. Answers marked "lawyer to confirm"
> are komy's working rules, with the legal point kept as a CON or RISK tied to
> Q-015, not settled law.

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
   registration within 2 working days (FR-024, NFR-008, Q-024, Q-045). Only
   that person, or one named backup person when the approver is away, may
   open lister IDs (NFR-003, Q-045). The approver also checks the landlord's
   own ID when an agent or caretaker lists (Q-049).
3. The lister account pays one monthly subscription, also when an agent lists
   many homes (FR-003, Q-034); amounts and any tiers Q-030; grace period for
   an unpaid subscription Q-043. If it lapses, a hold and signing days
   already running carry on to their end, and the home takes no new
   reservations (Q-066).
4. When an agent or caretaker lists, the landlord also has their own account
   with phone and ID, and approves each listing in the app before it goes
   live (FR-028, Q-040); that approval also counts as the landlord's
   agreement to the ownership proof the agent or caretaker uploaded (Q-049).
5. The app guides the lister through registering the home (FR-004): filming
   a tour of 3 to 8 minutes inside the app only, or up to 12 minutes for a
   home with more than 4 bedrooms, stamped with date and location (FR-005,
   NFR-002, Q-050), following the show-me checklist (FR-006); the app camera
   measuring the floor area of every room, the bathrooms and the balcony in
   square metres while the lister films, or, where the phone cannot measure,
   a size measured by tape and labelled "measured by hand" (FR-008, FR-013,
   NFR-005, Q-048, Q-050, Q-051); a street and neighbourhood clip (FR-007);
   living facts (FR-009). A home where a tenant lives is filmed only when the
   tenant is not there and only after the tenant confirmed permission in the
   app with a code sent to their phone; no occupied home is listed before
   that (FR-035, Q-014, Q-049).
6. The landlord's contract is attached to the listing by the lister (the
   agent or caretaker who listed, when there is one, Q-059): the landlord's
   own uploaded contract, or the app's generic contract, which the landlord
   may amend (FR-023, Q-025). Its full terms (rent, deposit, notice period, house rules)
   are shown to renters before they pay (FR-032, Q-041).
7. The listing is published. There is no team check of the home before the
   first renter (Q-019). The listing shows "Not yet checked by a renter"
   until the first renter check, then the date of the last check and how many
   renters confirmed a match (FR-033, Q-046). The tour stays valid until the
   home is rented (FR-011). If the tenant withdraws filming permission, the
   tour is removed within 24 hours and the home is filmed again when empty
   (FR-035, Q-049).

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
10. The renter books a viewing time in the app, at least 24 hours before
    the hold ends and for a time before the hold ends; a later request
    counts as change of mind (Q-065); the lister (the landlord, or
    the agent or caretaker who listed the home, Q-059) confirms the time in
    the app within 12 hours of the request; if not, the renter may ask
    again or cancel with a full refund; a different time the lister offers
    inside the hold within those 12 hours counts as answering the request;
    if the renter turns it down, the lister has 12 hours to offer a second
    time, and a lister who does not refunds the renter and gets a strike;
    a renter who turns down both has changed their mind (Q-065, Q-069); if
    the lister offers only a time
    after the hold ends, the renter may accept it, which extends the hold to
    that time, or cancel with a full refund; at the viewing the renter checks
    in with the phone's location, and the lister taps "I'm here" with the
    phone's location; a check-in counts only within 30 minutes of the
    confirmed viewing time (FR-029, Q-039, Q-044, Q-057).
11. At the in-person viewing, the renter checks that the home matches its
    tour, measurements and facts, and records the result in the app; renters
    who do the check earn rewards (FR-010, Q-019).
12. The hold ends in one of the outcomes in "Hold end states" below: the fee
    goes to the landlord, directly and never to an agent or caretaker
    (Q-040), and counts toward the first rent; or the renter is refunded
    within 3 days (FR-021, FR-022, NFR-006). After a match, the fee is paid
    out only when both landlord and renter have signed the contract in the
    app (Q-044, Q-051 R-13); on change of mind it goes to the landlord at
    once (Q-044). The app support team settles disagreements (Q-020): a
    mismatch alert within 24 hours (NFR-007, Q-042), any other disagreement
    within 48 hours (NFR-009, Q-045); a disagreement not decided in time
    refunds the renter (Q-045). After a match the home stays held for the
    renter until both sign or the 5-day signing deadline passes (Q-056). A
    landlord who refuses to rent after a match, including renting the home
    to someone else during the signing days (Q-066),
    or whose mismatch is confirmed, gets a strike, and so does the agent or
    caretaker who listed the home; when an agent or caretaker fails a duty
    they carry for the landlord, both they and the landlord get a strike
    (Q-059); a landlord who lists their own home gets one strike for the same
    failures, E6 and E7 (Q-064, Q-067); strikes expire after 12 months; 3 strikes
    and the person is removed; forged documents mean removal at once
    (FR-031, Q-039, Q-042, Q-052).
13. The renter takes move-in photos and keeps them in the app (FR-023). The
    home is marked rented, the listing closes, and listing it again needs a
    new tour (FR-011).
14. Data is kept and deleted per kind of data, as set out in FR-025 (Q-024,
    Q-038, Q-053). The support team answers a person's request to see,
    correct or delete their data within 14 days (NFR-010, Q-049).
15. Each month, per country, the confirmed mismatches per 20 in-person
    viewings and the in-person viewings per rental are reported; if the
    guardrail threshold is crossed in a month with at least 20 in-person
    viewings, new listings in that country pause while komy reviews; below
    20 viewings no pause applies and each mismatch is reviewed one by one
    (FR-034, Q-047, Q-060).

## Exceptions and manual fallbacks
No manual fallback exists yet, because there is no service; today renters fall
back on portals, social media, agents and in-person viewings (SRC-007).

| Exception | What happens | Open |
| --- | --- | --- |
| Lister's ID or proof cannot be checked or fails | registration approver refuses the registration; no listing, no badge (FR-024, Q-032) | none |
| Agent or caretaker wants to list | allowed, acting for the landlord (Q-006); agent shows licence, caretaker shows the landlord's signed letter plus the landlord's ownership proof (Q-031, Q-032); the landlord has their own account, whose ID the registration approver checks, and approves each listing before it goes live; that approval counts as the landlord's agreement to the uploaded ownership proof (FR-028, Q-040, Q-049); the lister account pays one subscription and the landlord's own account pays none (Q-034, Q-051 R-07); the fee goes to the landlord, never to the agent or caretaker (Q-040) | none |
| Landlord does not approve, or refuses, a listing made for them | listing does not go live (FR-028, Q-040) | none |
| Home is occupied when filmed | film only when the tenant is not there, after the tenant confirmed permission in the app with a code sent to their phone; no occupied home is listed before that (FR-035, Q-014, Q-049) | live viewings of occupied homes and neighbours in street clips (Q-036); how a tenant withdraws, how long the permission record is kept, a hold on a home whose tour is removed (Q-055) |
| Tenant withdraws filming permission | tour removed within 24 hours; home filmed again when empty (FR-035, Q-049) | see the row above (Q-055) |
| Home does not match at the viewing | renter raises a mismatch alert; listing shows "under review" and new reservations pause; support checks within 24 hours; confirmed: refund within 3 days, listing hidden until corrected with a new tour, strike for the landlord and for the agent or caretaker who listed; false report: renter loses reward points; rejected: the hold continues for its remaining time plus the review time (FR-022, FR-031, Q-042, Q-044, Q-052) | none |
| Lister disputes the renter's mismatch report | the app support team decides within 24 hours (Q-020, Q-042, NFR-007) | none |
| Other disagreement over a hold outcome (for example, a party says the other's check-in or "I'm here" record is wrong) | until a disagreement is raised, the check-in records decide the end state (FR-029, Q-057); either party may raise it, and the app support team decides within 48 hours (Q-020, Q-045, NFR-009) | none |
| Neither renter nor lister checks in within 30 minutes of a confirmed viewing time | R-22, confirmed by komy (Q-062, SRC-017): E5 applies; the landlord keeps the fee | none |
| The support team does not decide a disagreement in time | the renter is refunded (Q-045, NFR-009) | whether this also covers mismatch alerts not decided in 24 hours (reading R-20, Q-055) |
| Registration approver away | one named backup person may approve registrations and open IDs (FR-024, NFR-003, Q-045); registrations are decided within 2 working days (NFR-008) | who the people are (Q-012); RISK-011 |
| App support team unavailable | the time limits above apply; a missed limit on a disagreement refunds the renter (Q-045) | staffing (Q-012) |
| Home cannot be covered in a tour of at most 8 minutes | a home with more than 4 bedrooms may use a tour of up to 12 minutes (NFR-002, Q-050) | none |
| Lister's phone cannot measure an area | the area does not block the listing: the size is measured by tape, entered, and labelled "measured by hand" (FR-013, Q-050, Q-051 R-08) | whether an agent or caretaker who registers the home enters it (reading R-15, Q-055) |
| Lister's phone cannot film in the app, or upload fails on a weak signal | in-app-only filming kept (Q-018 item 1); such a lister cannot finish the listing | weak signal (Q-029) |
| The Gate 3 measurement spike shows a phone camera cannot reach 5% | hand measurement becomes the normal method and the 5% rule applies to the stated sizes (Q-050, RISK-017) | none |
| Renter's payment fails or is reversed | open | Q-043 |
| Payment provider or the app is down during a hold | open | Q-043, Q-029 |
| A floor area is more than 5% off the real size (the 5% is a share of the tape-measured floor area, Q-060) | counts as a mismatch; shown with photos of a tape measure along the length and width; odd-shaped rooms are measured on their main rectangle, with a note (NFR-005, Q-023, Q-048) | none |
| Subscription not paid | listing stops being shown; deleted 6 months after it stops being paid for (Q-038); a hold or signing days already running on one of its homes carry on to their end under "Hold end states", and the home takes no new reservations (Q-066, SRC-019) | grace period before listings stop (Q-043) |
| A landlord, agent or caretaker gets 3 strikes within 12 months | removed; cannot sign up again with the same ID, enforced by a scrambled marker of the ID number kept 5 years (FR-025, Q-058); a home of a removed landlord on hold is refunded in full (FR-031, Q-039, Q-042, Q-044, Q-052) | none |
| Forged documents found | removal at once, decided by the registration approver and checked by the backup person (FR-031, Q-052) | none |
| Confirmed mismatches reach 1 per 20 in-person viewings in a month in one country | if the country had at least 20 in-person viewings that month, new listings in that country pause while komy reviews; below 20, no pause and each mismatch is reviewed one by one; strikes still apply (FR-034, Q-047, Q-060) | none |
| Renter's tenancy is not renewed and the home becomes available again | open | available-again feature (Q-043) |
| Someone asks to see, correct or delete their personal data | the app support team handles it within 14 days (NFR-010, Q-049); the legal time limit is for a lawyer to confirm (CON-006, Q-015) | Q-015 |
| False or abusive past-tenant review | open | Q-026 |
| Personal-data breach | Kenya: 72-hour notice, unconfirmed (SRC-008) | Q-015, RN-05 |

## Hold end states
Every way a reservation hold can end (review finding F-001), who gets the fee,
and who decides when the parties disagree. The fee is held by a licensed
payment provider, not the app, until the outcome is clear (CON-004, Q-039).
After a match, the fee is paid out to the landlord only when both landlord
and renter have signed the contract in the app (Q-044 (g), which settles how
Q-017 "paid to landlord" fits with the Q-039 refund when the landlord then
refuses). On change of mind (E2, E3, E12, E13) the fee goes to the landlord
at once (Q-044 (h)). Viewing timing (Q-065, SRC-019): the renter must ask
for a viewing at least 24 hours before the hold ends, and only for a time
before the hold ends; a later request is not booked and counts as change of
mind (E12); with the request at least 24 hours before the end, the lister's
12 hours to confirm always fit inside the hold. A time the lister offers
that the renter accepts is the confirmed viewing time. Different time
offered (Q-069, SRC-020): a different time the lister offers inside the
hold within the 12 hours counts as answering the request, so it is not E6;
if the renter turns it down, the lister has 12 hours to offer a second
time; a lister who does not ends the hold in E6; a renter who turns down
both has changed their mind (E12). When the renter turns down the first
offered time, the hold extends once by 24 hours so the second offer and the
viewing fit; the lister still has 12 hours to offer the second time, or the
hold ends in E6 (Q-071, SRC-021). A renter who neither accepts nor turns
down an offered time before the hold ends has changed their mind, no
refund (E12, Q-071, SRC-021). A change-of-mind hold in E12 ends at
once, at the 24-hour mark or at the second refusal, so others can reserve
sooner (Q-070, SRC-020). Renting elsewhere (Q-066, SRC-019): the app learns that the landlord
rented the home to someone else when the landlord marks the home rented, or
when the renter or the support team reports it; a report names the
reservation and says what happened, and the support team checks it with
the landlord (Q-070, SRC-020). A report pauses the home at once for new
reservations, while the current renter's hold stays in place during the
check; the support team decides within 3 days of the report; a landlord who
stays silent during the check: the report counts as true, the renter is
refunded and the landlord gets a strike; a landlord who disputes it: the
support team decides on the evidence. For these reports the 48 hours is the
time to raise a disagreement and the 3 days is the time to decide (Q-072,
SRC-021). What follows a report found false is open (PQ-73). Before a match
this is E9; after a match it is backing out, E8. E8 and E17 (a) give the
same outcome (refund and one landlord strike); whichever is recorded first
ends the hold, so one hold never gives the landlord two strikes, and E17 (a)
applies only when no E8 was recorded in the 5 days. Subscription lapse
(Q-066): a hold or signing days already running carry on to their end in
this table, and the home takes no new reservations. Refunds are sent within 3 days (NFR-006). After the
renter confirms a match, landlord and renter have 5 days to sign; if either
has not signed by then, the hold ends in E17 (Q-054, SRC-015). If those 5
days run past the 3-day hold, the home stays held for that renter until the
signing deadline and nobody else can reserve it (Q-056, SRC-016).

Who acts for the home: in E5, E6, E7, E13 and E14, "lister" means the
landlord when the landlord listed the home, or the agent or caretaker who
listed it; that person confirms viewing times and attends (Q-059). When the
landlord listed the home, landlord and lister are one person, so each E6 or
E7 gives one strike, not two (Q-067, SRC-019). The
landlord still approves the listing, signs the contract and receives the fee
(Q-059). Presence at a viewing is recorded by check-in: the renter checks in
with the phone's location and the lister taps "I'm here" with the phone's
location; a check-in counts only if made within 30 minutes of the confirmed
viewing time (Q-057). These records decide E5, E7 and E13 by default; either
party may then raise a disagreement, which the support team decides.
Disagreements: the app support team decides, within 24 hours for a mismatch
alert and 48 hours otherwise (3 days for a report of renting elsewhere,
Q-072); a disagreement not decided in time refunds the renter (Q-020,
Q-042, Q-045).

| # | How the hold ends | Fee goes to | Source | Open |
| --- | --- | --- | --- | --- |
| E1 | Renter checks in, records a match, and both landlord and renter sign the contract in the app | landlord, directly, counted toward the first rent, when the second signature is recorded | Q-017, Q-039, Q-040, Q-044 (g), Q-051 (R-13) | none |
| E2 | Renter changes their mind | landlord, at once; no refund | Q-005, Q-033, Q-044 (h) | none |
| E3 | Renter refuses the same contract terms that were shown before paying | counts as change of mind: landlord, at once | Q-041, Q-044 (h) | none |
| E4 | Landlord changes the contract terms after the renter paid, and the renter does not accept | renter refunded | Q-039, Q-041 | none |
| E5 | Lister confirmed a viewing time in the app and the renter did not check in within 30 minutes of it | landlord, when the missed viewing is recorded; no refund | Q-039, Q-057, Q-062 (R-22) | none; this also applies when the lister did not check in either (R-22, confirmed Q-062) |
| E6 | Lister did not confirm a requested viewing time, or offer a different time inside the hold, within 12 hours of the request and the renter cancels, or the lister never confirmed any time before the hold ended, or the renter turned down the lister's first offered time and the lister did not offer a second time within 12 hours (Q-069); that refusal extends the hold once by 24 hours so the second offer and the viewing fit (Q-071) | renter gets a full refund (the renter may instead ask for another time, and the hold goes on); when an agent or caretaker listed the home, R-21 gives them and the landlord a strike (Q-059, confirmed Q-062); when the landlord listed it, the landlord gets one strike (Q-064, Q-067) | Q-039, Q-044 (e), Q-051 (R-10), Q-059, Q-062 (R-21), Q-064, Q-065, Q-067, Q-069, Q-071 | reading R-25: the second offered time must fall inside the extended hold (PQ-73) |
| E7 | Renter checked in within 30 minutes of the confirmed time and the lister did not tap "I'm here" within those 30 minutes (lister absent) | renter refunded; when an agent or caretaker listed the home, R-21 gives them and the landlord a strike (Q-059, confirmed Q-062); when the landlord listed it, the landlord gets one strike (Q-064, Q-067) | Q-039, Q-057, Q-059, Q-062 (R-21), Q-064, Q-067 | none |
| E8 | Renter confirmed a match and the landlord then refuses to rent, including renting the home to someone else during the signing days (backing out, Q-066); a report of it is checked as in E9 (Q-072) | renter gets a full refund; landlord gets one strike; recorded first, it ends the hold before E17 (a) can; a report the landlord is silent on during the 3-day check counts as true (Q-072) | Q-039, Q-066, Q-072 | none |
| E9 | Before the renter confirmed a match, the landlord rents the home to someone else during the hold; no other renter can reserve it in the app meanwhile; after a match the same facts are E8 (Q-066); a report of it names the reservation and says what happened; it pauses the home at once for new reservations, the renter's hold stays during the check, and the support team decides within 3 days (Q-070, Q-072) | renter refunded; when the landlord stayed silent during the check, the landlord also gets a strike (Q-072); a disputed report is decided by the support team on the evidence | Q-020, Q-066, Q-070, Q-072 | what follows a report found false, and whether a report found true after a dispute also gives a strike (PQ-73) |
| E10 | Mismatch confirmed by the support team | renter refunded; landlord gets a strike, and so does the agent or caretaker who listed the home | Q-020, Q-042, Q-052 | none |
| E11 | Mismatch alert rejected by the support team | not an end by itself: the hold continues for its remaining time plus the time the review took, then ends in another state from this table | Q-042, Q-044 (a) | none |
| E12 | (a) Renter has not asked for a viewing time at least 24 hours before the hold ends (a later request is not booked), or (b) renter turned down both viewing times the lister offered inside the hold (the first, and a second offered within 12 hours of the first refusal), or (c) renter neither accepted nor turned down an offered time before the hold (as extended, Q-071) ends | counts as change of mind: landlord, at once; the hold ends right away at the 24-hour mark in (a), at the second refusal in (b), or at the hold end in (c), and others can reserve the home (Q-070, Q-071) | Q-044 (b), Q-065, Q-069, Q-070, Q-071 | none |
| E13 | Renter and lister both checked in within 30 minutes of the confirmed time, and the renter records neither match nor mismatch before the hold ends | counts as change of mind: landlord, at once when the hold ends | Q-044 (c), Q-057 | none |
| E14 | The only viewing time the lister offers is after the hold would end | the renter either accepts it, and the hold extends to that time and then ends in another state from this table, or cancels and gets a full refund | Q-044 (d) | none |
| E15 | Landlord removed (3 strikes or forged documents) while one of their homes is on hold | renter gets a full refund | Q-044 (f), Q-052 | whether the same applies when the agent or caretaker who listed the home is removed (Q-055) |
| E16 | Payment fails or is reversed, or the app or payment service is down | not decided | none | Q-043 |
| E17 | Renter confirmed a match, and 5 days after that confirmation landlord, renter, or both have not signed the contract in the app | (a) landlord did not sign, renter did: renter gets a full refund; landlord gets a strike. (b) renter did not sign, landlord did: counts as change of mind: landlord, at once when the 5 days end. (c) neither signed: renter refunded; no strike. The home stays held for the renter throughout the 5 days (Q-056) | Q-044 (g), Q-054, Q-056 | none |

"Renter cannot view within the 3 days" (Q-020) is shown through E5 to E7
and E14 (Q-039, Q-044), not by the renter's word.

## Readings confirmed by komy
komy confirmed R-01 to R-14 in Q-051, correcting R-08 (SRC-014, SRC-016).
Q-051 pointed at the working draft of that time, so the "Rule as confirmed"
column below gives the exact wording of that draft (commit 6b6403c,
`.discovery/I-003/drafts/02-requirements.md`), with R-08 as komy corrected
it, and with only the "Recorded words" column left out. Where a later owner
answer changed or extended a rule, the last column names that answer; any
change no recorded answer supported was asked in Q-063 (R-24, confirmed, SRC-017). Note: SRC-016 Source B
quotes the later v003 wording, not the 6b6403c wording given here.

| Id | Rule as confirmed (Q-051) | Used in | Later owner answers that refine it |
| --- | --- | --- | --- |
| R-01 | Any renter, not only the first, may book a live video viewing before paying | BR-001, FR-018 | none |
| R-02 | "Show-me checklist" means a list of things the tour must show, confirmed by the lister | FR-006 | contents still open (Q-027) |
| R-03 | Measurements are in metres (square metres for area) | BR-010, FR-008, FR-013 | Q-048: the area is each room's floor area in square metres |
| R-04 | The one-year keeping period for a rented home's tour and move-in photos counts from the date it is marked rented | FR-025 | Q-053: move-in photos are kept until the tenancy ends plus one year, replacing R-04 for photos (R-19); applying the one year also to the rented home's listing is not in R-04 and is R-24, confirmed by komy in Q-063 (SRC-017) |
| R-05 | A "false report" (renter loses reward points) is one the support team marks as false, not every rejected alert | FR-022 | none |
| R-06 | A listing cannot take reservations until its contract is attached, because the renter must see the full contract before paying | FR-032 | none |
| R-07 | When an agent or caretaker lists, the landlord's own account (used to approve listings and receive fees) pays no subscription | FR-003, FR-028 | none |
| R-08 | Corrected by komy: an area the app camera cannot measure does not block the listing; the landlord enters the size measured by tape and it is labelled "measured by hand" | FR-013 | none (who enters it when an agent registers the home: R-15, Q-055) |
| R-09 | Q-020: refund in the three named cases, support team settles disputes, refund within 3 days, new tour to relist; Q-021: fee is a share of monthly rent, subscription monthly; Q-022: same features and fees in Qatar, target counted across both countries | BR-008, BR-011, FR-020, OUTCOME-001 | none |
| R-10 | The landlord's 12 hours to confirm a viewing time count from the renter's request | FR-029 | Q-059: when an agent or caretaker listed the home, they confirm the time |
| R-11 | The strike goes to the landlord even when an agent or caretaker listed the home | FR-031 | Q-052: the agent or caretaker who listed also gets their own strike; Q-059: when they fail a duty, both get a strike |
| R-12 | "Removed" after 3 strikes means the landlord's approval is withdrawn and their listings stop being shown | FR-031, FR-002 | Q-052: agents and caretakers also get strikes and can be removed, and forged documents mean removal at once without strikes; Q-058: the ban on signing up again is kept by a scrambled ID-number marker. The badge also goes, because FR-002 shows it only while the approval stands; this adds no rule |
| R-13 | The digital contract is signed by both parties in the app | BR-013, FR-023 | Q-044 (g): the fee is paid out on the second signature; Q-054: 5 days to sign |
| R-14 | The goal's "checked tour" means a tour checked by renters at their viewings, and a listing no renter has checked yet is shown as not yet checked | GOAL-001, FR-033 | Q-046: the wording of what the listing shows |

komy confirmed R-21 and R-22 in Q-062 and R-23 and R-24 in Q-063, exactly as
worded below (SRC-017).

| Id | Rule as confirmed (Q-062, Q-063) | Used in | Recorded words |
| --- | --- | --- | --- |
| R-21 | "If the agent fails" means an agent or caretaker who listed the home caused E6 (no confirmation within 12 hours, renter cancels, or no time ever confirmed) or E7 (absent at the confirmed viewing); each such end adds one strike to them and one to the landlord. Changed by Q-064 (SRC-018): a landlord who lists their own home and causes E6 or E7 gets one strike, the same as an agent (this replaces "gets no strike in E6 or E7, as before"); Q-067 (SRC-019) confirms that is one strike, not two, because landlord and lister are one person | FR-031, E6, E7 | Q-059 "If the agent fails, both the agent and the landlord get a strike"; Q-064 "No, give a strike"; Q-067 "Approve all, continue" (one strike, not two) |
| R-22 | When neither renter nor lister checks in within 30 minutes of a confirmed viewing time, the hold ends in E5 (fee to the landlord) | FR-029, E5 | Q-039 "the renter did not come = no refund"; Q-057 does not cover this case (SRC-016) |
| R-23 | The 5 years for the scrambled ID-number marker count from the date the person is removed | FR-025, FR-031 | Q-058 "kept for 5 years, lawyer to confirm the period" |
| R-24 | A rented home's listing, not only its tour, is kept one year from the rented date | FR-025, BR-014 | R-04 names "tour and move-in photos"; Q-024 "keep one year mentioned if rented" |

## Readings awaiting komy's confirmation
Small readings the analyst made where the answers leave room. None is a
decision. R-15 to R-20 are asked in Q-055 (non-blocking, Gate 3). No
must-level oracle depends on one unless it says so.

| Id | Reading | Used in | Recorded words |
| --- | --- | --- | --- |
| R-15 | When an agent or caretaker registers the home, they enter a hand-measured size, as they would film and measure with the camera | FR-013 | Q-050 and Q-051 say "landlord"; Q-023 says "the landlord or its real estate agent" |
| R-16 | Strike and mismatch records are kept 2 years from the date of the strike or mismatch decision | FR-025 | Q-053 "kept 2 years" |
| R-17 | The guardrail's "viewings" are in-person viewings recorded in the app by renter check-in | FR-034, OUTCOME-001 | Q-047 "per 20 viewings" |
| R-18 | An agent's or caretaker's own strikes follow the same rule as a landlord's: 3 unexpired strikes and they are removed | FR-031 | Q-052 "also get their own strikes" |
| R-19 | A rented home's tour is still kept one year from the rented date (R-04), while its move-in photos follow Q-053 | FR-025 | Q-024, Q-053 |
| R-20 | "A dispute not decided in time = renter refunded" also covers a mismatch alert not decided within 24 hours | NFR-009, FR-022 | Q-045 |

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
Acceptance-oracle: (1) Every published listing's tour was filmed in the app by an approved lister account. (2) Every hold ends in one of the end states E1 to E15 or E17 in "Hold end states", and the end state is recorded; E16 (Q-043) is excluded from this oracle until answered. (3) Every listing keeps the date and result of every renter check. (4) No team check of the home is required before a listing is first published.
Assumptions: none (R-01, any renter may book a live viewing, confirmed in Q-051)
Dependencies: FR-004, FR-005, FR-010, FR-018, FR-022, FR-029
Open-questions: Q-037, Q-043

## BR-002 - A home never looks better in the tour or listing than in reality
Owning-gate: 2
Links: OUTCOME-001
Verification: VER-021, VER-049
Applies-to: Kenya and Qatar
Statement: Nothing in a listing (tour, area measurements, living facts, clips) may make the home look better than it is; a confirmed mismatch is refunded to the renter within 3 days, the listing is hidden until corrected with a new tour, and the landlord, and the agent or caretaker who listed the home, each get a strike. The guardrail counts as broken in a country when confirmed mismatches reach 1 or more per 20 in-person viewings in a month; then, if the country had at least 20 in-person viewings that month, new listings in that country pause while komy reviews, and strikes still apply; in a month with fewer than 20 in-person viewings no pause applies and each mismatch is reviewed one by one.
Source: SRC-010 (Q-011, Q-018 items 3 and 12), SRC-012 (Q-020, Q-023), SRC-013 (Q-042), SRC-014 (Q-047, Q-052), SRC-016 (Q-060)
Rationale: This is komy's guardrail for the outcome; in Kenya, misleading representations may also be unlawful (CON-003).
Owner: risk-owner
Priority: must
Consequence-of-omission: The app repeats the problem it set out to fix, renters lose trust, and the reservation fee becomes a scam risk.
Example: Given a tour that hides a broken window, when the renter reports it at the viewing and the support team confirms it within 24 hours, then the renter is refunded within 3 days, the listing is hidden until fixed and re-filmed, and the landlord gets a strike.
Acceptance-oracle: (1) Every confirmed mismatch refunds the renter within 3 days. (2) Every confirmed mismatch hides the listing until it is corrected with a new tour. (3) Every confirmed mismatch adds one strike to the landlord and, when an agent or caretaker listed the home, one to them. (4) Confirmed mismatches per 20 in-person viewings are reported monthly per country. (5) In a month where a country has at least 20 in-person viewings and reaches 1 or more confirmed mismatches per 20 of them, no new listing is published in that country until komy lifts the pause; in a month with fewer than 20 in-person viewings, no pause happens.
Assumptions: Reading R-17: the viewings counted are in-person viewings recorded by renter check-in; komy to confirm (Q-055).
Dependencies: FR-022, FR-008, FR-031, FR-034, NFR-005, NFR-006, NFR-007
Open-questions: Q-055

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
Statement: A home may be listed by its landlord, or by an agent or caretaker acting for the landlord; every lister signs up with a phone number and an ID and shows a licence or ownership proof (an estate-agent licence for agents, proof of owning the building for private landlords, a signed letter from the landlord plus the landlord's proof of owning the building for caretakers), and the registration approver in komy's team, or one named backup person when the approver is away, approves or refuses the registration within 2 working days, before any listing goes live. No one lists with an ID alone; every approved lister carries the verified badge. When an agent or caretaker lists, the landlord has their own account with phone and ID, whose ID the approver also checks, and approves each listing in the app before it goes live; that approval counts as the landlord's agreement to the ownership proof the agent or caretaker uploaded. A landlord, agent or caretaker with 3 strikes within 12 months, or found to have forged documents, is removed and cannot sign up again with the same ID; to enforce this the app keeps only a scrambled marker of the removed person's ID number for 5 years, lawyer to confirm the period (FR-031, FR-025, Q-058).
Source: SRC-010 (Q-007, Q-018 item 2), SRC-012 (Q-006, Q-019, Q-024, Q-031, Q-032), SRC-013 (Q-039, Q-040, Q-042), SRC-014 (Q-045, Q-049, Q-052), SRC-016 (Q-058), SRC-017 (Q-063)
Rationale: Copied listings and fake landlords are the most reported rental scams in Kenya and Qatar (SRC-007).
Owner: product-owner
Priority: must
Consequence-of-omission: Scammers can list homes they do not control and collect reservation fees.
Example: Given an agent who signs up with a phone number and ID and uploads an estate-agent licence, when the registration approver approves both, then the agent can publish listings that show the verified badge.
Acceptance-oracle: (1) No listing is published by a lister whose registration was not approved. (2) Every published listing names a lister account with a phone number. (3) The badge shows only for agents with an approved licence, private landlords with approved proof of ownership, and caretakers with an approved landlord letter plus the landlord's proof of ownership. (4) No registration is approved on an ID alone. (5) No listing made by an agent or caretaker goes live before the landlord, whose own ID was checked by the approver, approved it in the app from their own account. (6) Every registration is decided within 2 working days (NFR-008). (7) A sign-up with the ID number of a person removed in the last 5 years is refused, checked against the scrambled marker in FR-025 (Q-058).
Assumptions: R-23, confirmed by komy (Q-063, SRC-017): the 5 years count from removal.
Dependencies: FR-001, FR-002, FR-024, FR-025, FR-028, FR-031, NFR-008
Open-questions: Q-012

## BR-007 - Each lister account pays one monthly subscription to list
Owning-gate: 2
Links: OUTCOME-001
Applies-to: Kenya and Qatar (amount per country: Q-030)
Statement: Each lister account (a landlord listing their own home, or the agent or caretaker listing for landlords) pays one monthly subscription to list homes in the app; an agent with many homes pays one subscription, not one per home or per landlord; listings stop being shown when the subscription is not paid.
Source: SRC-010 (Q-005), SRC-012 (Q-021), SRC-013 (Q-034, Q-038), SRC-019 (Q-066)
Rationale: komy chose a monthly subscription as the listing income and approved one subscription per lister account (Q-034).
Owner: sponsor
Priority: must
Consequence-of-omission: The service has no income from listings as komy planned, and it is unclear who pays when an agent lists.
Example: Given an agent who lists homes for three landlords and whose subscription is paid for May, when they register a fourth home in May and its landlord approves it, then it can be published with no further subscription.
Acceptance-oracle: (1) No listing is published unless the subscription of the lister account that registered it is paid for the current month. (2) Each subscription payment is recorded against the lister account. (3) An agent account with several homes pays one subscription. (4) Whether a grace period applies before listings stop is excluded until Q-043 is answered. (5) When the subscription lapses, a hold or signing days already running on one of the account's homes carry on to their end, and no new reservation of that home is accepted (Q-066).
Assumptions: Q-034 said the subscription is "possibly tiered by number of homes"; whether tiers exist and their amounts are not decided (Q-030). The landlord's own account, when used only to approve an agent's or caretaker's listings, pays no subscription (R-07, confirmed Q-051).
Dependencies: FR-003, FR-028
Open-questions: Q-030, Q-043

## BR-008 - A reservation fee holds a home for 3 days
Owning-gate: 2
Links: OUTCOME-001
Applies-to: Kenya and Qatar (Kenya payment rules: RISK-004; Qatar: pending RN-05)
Statement: A renter with an account may pay a reservation fee, a share of the monthly rent, that holds the home for 3 days, extended only in the cases komy set (a rejected mismatch alert, E11; a viewing time after the hold that the renter accepts, E14; once by 24 hours when the renter turns down the first offered viewing time, Q-071; during the support team's check of a report of renting elsewhere, Q-072; and, after the renter confirms a match, until both sign or the 5-day signing deadline passes, during which nobody else can reserve it, Q-056); the money is held by a licensed payment provider, not the app, until the outcome is clear; the fee goes only to the landlord, never to an agent or caretaker; each way the hold can end has the outcome set out in "Hold end states" (E1 to E15, E17): in short, the landlord gets the fee, counted toward the first rent, when the renter confirms a match and both sides then sign the contract; the landlord gets it at once when the renter changes their mind, refuses the contract terms shown before paying, does not ask for a viewing at least 24 hours before the hold ends or turns down both viewing times offered inside the hold (Q-065, Q-069), the hold then ending at once (Q-070), neither accepts nor turns down an offered time before the hold ends (Q-071), or views but gives no verdict by the end of the hold, and when the renter does not come to a confirmed viewing; the renter is refunded within 3 days when the lister (the landlord, or the agent or caretaker who listed the home, Q-059) does not confirm a viewing time within 12 hours and the renter cancels, never confirms one, does not offer a second time within 12 hours after the renter turned down the first (Q-069), or is absent at the viewing (only the renter checked in within 30 minutes of the viewing time, Q-057), when the landlord rents elsewhere before a match (with a strike when the landlord stays silent during the support team's 3-day check of a report, Q-072), refuses to rent after a match (renting elsewhere during the signing days counts as refusing, with a strike, Q-066), changes the contract terms after payment, or is removed during the hold, when a mismatch is confirmed, when the renter cancels because the only time offered is after the hold, and when the support team does not decide a disagreement in time; after a match both sides have 5 days to sign: a landlord who has not signed by then refunds the renter in full and gets a strike, a renter who has not signed counts as change of mind, and if neither signed the renter is refunded with no strike (E17); the app support team settles disagreements.
Source: SRC-009 (Q-001), SRC-010 (Q-005, Q-017), SRC-012 (Q-020, Q-021), SRC-013 (Q-033, Q-039, Q-040, Q-041, Q-042), SRC-014 (Q-044, Q-045), SRC-015 (Q-054), SRC-016 (Q-056, Q-057, Q-059), SRC-017 (Q-062), SRC-019 (Q-065, Q-066), SRC-020 (Q-069, Q-070), SRC-021 (Q-071, Q-072)
Rationale: Lets a renter who decided from the tour secure the home while travelling to see it once, with a defined end for every hold so no money is left without an owner.
Owner: product-owner
Priority: must
Consequence-of-omission: No reservations, so the outcome (50 reservations a month) cannot be met; or fees are held with no rule for who gets them.
Example: Given a renter who reserves on Monday at 10:00 and books a viewing that the lister confirms within 12 hours for Wednesday at 17:00, when the renter checks in at 17:10 and the lister has not tapped "I'm here" by 17:30, then the renter is refunded within 3 days. Given instead a renter who confirms a match on Wednesday at 18:00, then the home stays held for them until both sign or Monday at 18:00, past the 3-day hold, and no one else can reserve it.
Acceptance-oracle: (1) A reserved home cannot be reserved by anyone else during its hold. (2) The hold lasts 3 days, and longer only in E11, E14, by 24 hours once after the renter turns down the first offered time (Q-071), during the check of a report of renting elsewhere, which pauses the home for new reservations at once (Q-072), and after a match until both sign or the 5 signing days end (Q-056). (3) The fee is a set share of the monthly rent shown before paying. (4) For each of the end states E1 to E15 and E17, the fee goes to the party named in "Hold end states" and any strike named there is given, and one set of facts matches only one end state (E8 before E17 (a), E9 only before a match); E16 (Q-043) is excluded until answered. (5) The fee is never paid to an agent or caretaker account. (6) The app itself never holds the fee; a licensed payment provider does (CON-004). (7) After a match, the landlord receives nothing until both signatures are recorded or the 5 days end with only the landlord's signature (E17 (b)).
Assumptions: R-22, confirmed by komy (Q-062, SRC-017): neither party checked in means E5.
Dependencies: FR-019, FR-020, FR-021, FR-022, FR-029, FR-031, FR-032, NFR-006, NFR-009, CON-004
Open-questions: Q-030, Q-043, PQ-73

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
Statement: Every listing shows the floor area, in square metres, of each area of the home: every room, including the hall, kitchen and living room, every bathroom and every balcony that the home has; an area the home does not have is simply not listed. Each floor area is measured by the app camera while the lister registers the home; where the phone cannot measure an area, the size is measured by tape and labelled "measured by hand". Each shown floor area is within 5% of the real floor area, the 5% being a share of the real floor area worked out from the tape measure (Q-060). An odd-shaped room is measured on its main rectangle, with a note saying so. A breach is shown by photos of a tape measure along the length and width. If the design-stage test shows phone cameras cannot reach 5%, hand measurement becomes the normal method and the 5% rule applies to the stated sizes.
Source: SRC-010 (Q-018), SRC-012 (Q-023), SRC-014 (Q-048, Q-050, Q-051), SRC-016 (Q-060)
Rationale: Size is hard to judge from a video; komy added it explicitly and set the method, unit, tolerance and how a breach is shown.
Owner: product-owner
Priority: must
Consequence-of-omission: Renters cannot tell from the tour whether their furniture or family fits, and travel to check.
Example: Given a two-bedroom flat with a hall, a kitchen, a living room, one bathroom and a balcony, when it is listed, then the listing shows a floor area in square metres for bedroom 1, bedroom 2, the hall, the kitchen, the living room, the bathroom and the balcony; a flat with no balcony shows no balcony entry. Given a bedroom whose tape photos show 4.0 m by 3.0 m (real floor area 12.0 square metres, so the limit is 0.6 square metres either way), when the listing shows 12.6 square metres (5.0% above) or 11.4 square metres (5.0% below), then it is within the limit; when it shows 12.7 square metres (5.8% above) or 11.3 square metres (5.8% below), then it is a breach.
Acceptance-oracle: (1) No listing is published with any area the lister recorded for the home (each room including hall, kitchen and living room, each bathroom, each balcony) missing its floor area. (2) Every floor area is shown in square metres. (3) Every floor area is recorded either as taken by the app camera during registration or as "measured by hand", and the label is shown to renters. (4) Every measured area appears in the tour. (5) A shown floor area more than 5% above or below the floor area worked out from tape photos along its length and width (main rectangle for odd-shaped rooms), the 5% taken of that tape floor area, counts as a mismatch; exactly 5% does not.
Assumptions: Whether a phone camera can measure within 5% is a Gate 3 question (RISK-017); komy set the fallback (Q-050).
Dependencies: FR-008, FR-013, NFR-005
Open-questions: Q-055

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
Statement: The contract attached to the listing is either the landlord's own contract or the app's generic contract, which the landlord may amend; when an agent or caretaker listed the home, they attach it, while the landlord signs it (Q-059); the generic contract is drafted by Claude; the renter sees the full contract (rent, deposit, notice period, house rules) before paying the reservation fee; refusing those same terms after paying counts as change of mind (no refund), while a landlord who changes the terms after payment refunds the renter; landlord and renter both sign the contract in the app within 5 days after the renter confirms the match, and the reservation fee is paid out to the landlord only when both have signed (a missing signature after 5 days ends the hold in E17); the renter takes move-in photos of the home's condition and keeps them in the app.
Source: SRC-009 (Q-001 "finalize the process later"), SRC-010 (Q-018 item 16), SRC-012 (Q-025), SRC-013 (Q-039, Q-041), SRC-014 (Q-044, Q-051), SRC-015 (Q-054), SRC-016 (Q-059)
Rationale: Closes the deal in one place, lets the renter know the terms before paying (the "pay before you know" pattern, SRC-007), and gives the renter a record of the home's condition at move-in.
Owner: product-owner
Priority: must
Consequence-of-omission: The deal moves off the app, renters lose fees over terms they could not see, and disputes over the home's condition have no record.
Example: Given a listing whose landlord chose the generic contract and changed the notice period, when a renter opens the listing before paying, then they see the amended contract; when the renter moves in, they take dated photos that stay in their account.
Acceptance-oracle: (1) The lister (landlord, or the agent or caretaker who listed) can attach the landlord's own contract or start from the generic one. (2) The landlord can amend the generic contract. (3) The renter can read the full contract before paying. (4) Landlord and renter can each sign the contract in the app, and each signature is recorded with its date. (5) The renter can take dated move-in photos in the app and find them later in their account.
Assumptions: Signing in the app (R-13) confirmed in Q-051; the 5-day signing limit is set by Q-054. Whether the landlord sees the move-in photos is still open (Q-035).
Dependencies: FR-023, FR-032
Open-questions: Q-015, Q-035

## BR-014 - Personal and location data is limited, seen by few, and kept for set times
Owning-gate: 2
Links: OUTCOME-001
Applies-to: Kenya and Qatar (Kenya law: CON-002; Qatar pending RN-05)
Statement: Renters give name and phone number, no ID; only the registration approver, or the one named backup person when the approver is away, may open lister IDs; a renter sees a home's exact address only after paying the reservation fee; nothing about a live listing is deleted; an unrented listing is deleted 6 months after it is removed or stops being paid for; a lister's ID and ownership proofs are kept while the lister has live listings and deleted one year after their last listing ends; for a removed person, only a scrambled marker of their ID number, which cannot be turned back into the number, is kept for 5 years to block a new sign-up, lawyer to confirm the period (Q-058); a rented home's tour is kept one year; move-in photos are kept until the tenancy ends plus one year; renter accounts are deleted one year after last use; strike and mismatch records are kept 2 years; payment, dispute and deletion records are kept as long as Kenyan or Qatari law requires (period for a lawyer to confirm, CON-005); the app support team answers a person's request to see, correct or delete their data within 14 days (the legal limit is for a lawyer to confirm, CON-006); a tenant's permission to film is confirmed by the tenant in the app with a code sent to their phone, and a withdrawn permission removes the tour within 24 hours.
Source: SRC-012 (Q-024), SRC-013 (Q-038), SRC-014 (Q-045, Q-049, Q-051, Q-053), SRC-016 (Q-058), SRC-017 (Q-063)
Rationale: komy's data-owner choices; Kenyan law may treat property details as sensitive personal data (SRC-008).
Owner: data-owner
Priority: must
Consequence-of-omission: More personal data is collected, seen and kept than needed, raising breach and legal exposure (RISK-006, RISK-007, RISK-013); or records still needed (badge, legal duties) are deleted too early.
Example: Given a visitor browsing a listing, when they look for the address, then they see only the general area; once they pay the reservation fee, they see the exact address.
Acceptance-oracle: (1) The renter account form asks for no ID. (2) Only the registration approver and the named backup can open lister IDs. (3) The exact address is shown only to renters who paid a reservation fee for that home. (4) Data is deleted on the schedule in FR-025, and nothing of a removed person's ID is kept beyond the scrambled marker once their ID copy's own period ends. (5) Every data request is answered within 14 days (NFR-010). (6) No occupied home is listed without the tenant's in-app permission (FR-035).
Assumptions: none
Dependencies: FR-019, FR-025, FR-026, FR-035, NFR-003, NFR-010, CON-005, CON-006
Open-questions: Q-015, Q-055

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
Open-questions: none

## FR-003 - Monthly listing subscription
Owning-gate: 2
Links: BR-007
Verification: VER-003
Applies-to: Kenya and Qatar (amount and currency per country: Q-030; Kenya payment rules RISK-004)
Statement: Each lister account (landlord listing their own home, agent or caretaker) pays one monthly subscription in the app; the listings it registered are published only while that subscription is paid.
Source: SRC-010 (Q-005), SRC-012 (Q-021), SRC-013 (Q-034), SRC-019 (Q-066)
Rationale: Carries out BR-007.
Owner: sponsor
Priority: must
Consequence-of-omission: No listing income.
Example: Given an agent with an approved registration, when they pay the month's subscription, then each of their landlord-approved listings is published and the payment shows in the agent's history.
Acceptance-oracle: (1) Listings registered by a lister account with no paid subscription for the current month are not shown (grace period excluded until Q-043). (2) Each payment shows in the lister account's history with amount and date. (3) A failed subscription payment leaves listings unpublished and says so. (4) One paid subscription covers all homes of that lister account. (5) When the subscription lapses, a hold or signing days already running on one of its homes carry on to their end, and the home accepts no new reservation (Q-066).
Assumptions: See BR-007 (tiers; R-07 confirmed in Q-051).
Dependencies: FR-024, FR-028
Open-questions: Q-030, Q-043

## FR-004 - Guided listing
Owning-gate: 2
Links: BR-001, BR-009, BR-010
Verification: VER-004, VER-031
Applies-to: Kenya and Qatar
Statement: The app guides the lister step by step through registering a home: tour, show-me checklist, floor area of each area (app camera, or measured by hand where the phone cannot measure), street and neighbourhood clip, living facts, the contract (FR-032); for a home where a tenant lives, filming cannot start until the tenant has confirmed permission in the app (FR-035) and the lister confirms the tenant is not there; it will not publish a listing until every step is done and, when an agent or caretaker lists, the landlord has approved it (FR-028).
Source: SRC-010 (Q-018 item 15), SRC-012 (Q-014, Q-023), SRC-014 (Q-049, Q-050)
Rationale: Listers are not filmmakers; guidance makes tours complete and comparable, and applies komy's rule for occupied homes.
Owner: product-owner
Priority: must
Consequence-of-omission: Incomplete listings mislead renters, and tenants are filmed without permission.
Example: Given a lister who filmed the tour but the bathroom has no measurement, when they press submit, then the app points to the missing bathroom measurement.
Acceptance-oracle: (1) Every step is shown in order. (2) Submit is refused while any step is missing, naming the missing step. (3) For an occupied home, filming cannot start until the tenant's in-app permission is recorded (FR-035) and the lister confirms the tenant is absent.
Assumptions: none
Dependencies: FR-005, FR-006, FR-007, FR-008, FR-009, FR-013, FR-028, FR-032, FR-035
Open-questions: Q-027, Q-036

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
Assumptions: R-02, "show-me checklist" means a list of things the tour must show, confirmed in Q-051; the list's contents are Q-027.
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
Open-questions: Q-036

## FR-008 - Measurements for each area
Owning-gate: 2
Links: BR-010, BR-002
Verification: VER-007
Applies-to: Kenya and Qatar
Statement: For each area of the home (every room, including the hall, kitchen and living room, every bathroom and every balcony the home has), the listing shows its floor area in square metres, labelled "measured by hand" where it was not taken by the app camera and with a note for an odd-shaped room measured on its main rectangle, next to where the area appears in the tour; the renter's match check at the viewing covers the measurements.
Source: SRC-010 (Q-018), SRC-012 (Q-023), SRC-014 (Q-048, Q-050, Q-051)
Rationale: Carries out BR-010; part of the guardrail that the home never looks better than reality.
Owner: product-owner
Priority: must
Consequence-of-omission: Renters cannot judge size; a home could look bigger than it is.
Example: Given a listing with a balcony, when a renter opens it, then the balcony shows its floor area in square metres next to its part of the tour.
Acceptance-oracle: (1) Every area the lister recorded for the home (each room including hall, kitchen and living room, each bathroom, each balcony) has a floor area in square metres. (2) Every measured area links to where it appears in the tour. (3) Every hand-measured floor area shows the label "measured by hand", and every odd-shaped room measured on its main rectangle shows a note saying so. (4) The renter's match check (FR-010) includes the measurements, and a mismatch alert about size can carry photos of a tape measure along the length and width.
Assumptions: none
Dependencies: FR-004, FR-010, FR-013
Open-questions: none

## FR-013 - Room sizes measured by the app camera, or by hand where the phone cannot
Owning-gate: 2
Links: BR-010, BR-009
Verification: VER-012
Applies-to: Kenya and Qatar
Statement: The floor area of each area is taken by the app camera while the landlord or their agent registers the home in the app. Where the phone cannot measure an area, the area does not block the listing: the landlord enters the size measured by tape, and it is labelled "measured by hand". If the design-stage test (VER-039) shows phone cameras cannot reach 5%, hand measurement becomes the normal method for every area and the 5% rule applies to the stated sizes.
Source: SRC-010 (Q-018 item 11), SRC-012 (Q-023), SRC-014 (Q-050, Q-051)
Rationale: komy chose the app camera as the way areas are measured, with hand measurement as the fallback; how the camera does it, and whether AI is used, is a Gate 3 choice (Q-013, RISK-017).
Owner: product-owner
Priority: must
Consequence-of-omission: Sizes would be typed in by listers with no label and could be inflated, or listers whose phones cannot measure would be shut out.
Example: Given a lister filming bedroom 1, when the app camera finishes measuring it, then the floor area is stored against bedroom 1 with the filming date; given a phone that cannot measure the balcony, when the landlord enters 4.5 square metres measured by tape, then the listing shows "4.5 square metres, measured by hand".
Acceptance-oracle: (1) Every shown floor area is recorded either as taken by the app camera during registration, with its date, or as "measured by hand". (2) An area the camera could not measure is named to the lister and can be completed by a hand-measured size. (3) A hand-measured size is never shown without its label. (4) A listing is not blocked only because the camera could not measure an area.
Assumptions: Reading R-15: when an agent or caretaker registers the home, they enter the hand-measured size (Q-050 and Q-051 say "landlord"); komy to confirm (Q-055).
Dependencies: FR-005
Open-questions: Q-013, Q-055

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
Assumptions: What counts as a false report: R-05, confirmed in Q-051 (see FR-022).
Dependencies: FR-020, FR-029
Open-questions: Q-037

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
Statement: A renter can ask a question about a home and see the answer in the app; the lister answers it (the landlord, or the agent or caretaker who listed the home, Q-059).
Source: SRC-010 (Q-018 item 10), SRC-016 (Q-059)
Rationale: Answers what the tour and facts leave out, without a trip.
Owner: product-owner
Priority: must
Consequence-of-omission: Questions move to phone calls off the app, where scams start (SRC-007).
Example: Given a renter who asks "is parking included?", when it is answered, then the renter sees the answer on the listing.
Acceptance-oracle: (1) A renter can submit a question on any listing. (2) The answer is shown to the renter in the app. (3) The question goes to the account that listed the home, and for an agent's or caretaker's listing that account can answer it.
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
Assumptions: R-01, any renter may book, confirmed in Q-051.
Dependencies: none
Open-questions: Q-027, Q-036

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
Statement: A renter with an account pays the reservation fee, a set share of the home's monthly rent; the home is held for them for 3 days, during which no one else can reserve it; the hold is extended only after a rejected mismatch alert, by the time the review took (E11), to a viewing time after the hold that the renter accepted (E14), or, once the renter confirms a match, until both sign or the 5-day signing deadline passes (Q-056); renter and lister both see when the hold ends, including after an extension.
Source: SRC-010 (Q-005, Q-017), SRC-012 (Q-021), SRC-014 (Q-044), SRC-016 (Q-056)
Rationale: Carries out BR-008.
Owner: product-owner
Priority: must
Consequence-of-omission: No reservations; the outcome fails.
Example: Given a renter who pays at 10:00 on 2027-05-03, when another renter tries to reserve the same home on 2027-05-05, then they are told it is held until 10:00 on 2027-05-06; given that the first renter confirms a match at 09:00 on 2027-05-06, then the home stays held for them until both sign or 09:00 on 2027-05-11.
Acceptance-oracle: (1) The fee shown equals the set share of the listed monthly rent. (2) Payment starts the hold. (3) A held home cannot be reserved by another renter. (4) Both parties see the hold end time, updated after any extension. (5) The hold ends after 3 days unless extended under E11, E14 or the signing days after a match (Q-056), and is never extended otherwise; during the signing days no other renter can reserve the home.
Assumptions: none
Dependencies: FR-019
Open-questions: Q-030

## FR-021 - Fee held until the outcome is clear, then paid or refunded per hold end state
Owning-gate: 2
Links: BR-008
Verification: VER-020
Applies-to: Kenya and Qatar (holding money: RISK-004, CON-004; Qatar pending RN-05)
Statement: The reservation fee is held by a licensed payment provider, not the app, until the outcome is clear; the app records which end state in "Hold end states" ended the hold and instructs the payment provider accordingly: the fee is paid to the landlord's own account, counted toward the first rent, in E1 when the second contract signature is recorded, at once in the change-of-mind states E2, E3, E12 and E13, and when the missed viewing is recorded in E5; it is refunded to the renter within 3 days in E4, E6, E7, E8, E9, E10, E14 (when the renter cancels) and E15, and when the support team does not decide a disagreement in time; when 5 days pass after the renter confirmed a match without both signatures (E17), it is refunded to the renter if the landlord has not signed (with a strike to the landlord, FR-031) or if neither has signed (no strike), and paid to the landlord at once if only the renter has not signed (change of mind); it is never paid to an agent or caretaker.
Source: SRC-010 (Q-005, Q-017, Q-018 item 3), SRC-012 (Q-020), SRC-013 (Q-033, Q-039, Q-040, Q-041, Q-042), SRC-014 (Q-044, Q-045), SRC-015 (Q-054), SRC-017 (Q-062)
Rationale: Protects renters from paying for a home that is not as shown, answers the "never pay before viewing" distrust (RISK-001), and gives every hold an end with a named recipient.
Owner: product-owner
Priority: must
Consequence-of-omission: Renters' fees reach landlords before the home is seen, the pattern scams use, or money is held with no rule for who gets it.
Example: Given a held fee and a viewing time the landlord confirmed in the app, when the renter does not check in at that time, then the hold ends in E5 and the fee is paid to the landlord; given instead that the renter checks in and the landlord is absent, then the hold ends in E7 and the renter is refunded within 3 days; given a renter who records a match at 11:00 on day 2, when the landlord signs at 15:00 and the renter signs at 18:00 the same day, then the fee is paid to the landlord at 18:00 and not before.
Acceptance-oracle: (1) After a match, the landlord receives nothing until both landlord and renter have signed the contract in the app, or the 5 days end with only the renter's signature missing (E17). (2) In E1, E2, E3, E5, E12 and E13, the landlord's own account receives the fee, marked as part of the first rent, at the moment named in "Hold end states". (3) In E4, E6, E7, E8, E9, E10, E14 (renter cancels) and E15, and when a disagreement is not decided in time, the renter is refunded within 3 days. (4) No fee is ever paid to an agent or caretaker account. (5) Both parties get a record of the end state and where the fee went; E16 (Q-043) is excluded from this oracle until answered. (6) E11 and an accepted E14 extend the hold and then end in another listed state. (7) In E17, 5 days after the match: landlord unsigned and renter signed gives a refund within 3 days and one landlord strike; renter unsigned and landlord signed pays the landlord at once; neither signed gives a refund within 3 days and no strike.
Assumptions: Q-044 (g) settles the earlier conflict between Q-017 (fee paid to the landlord on a match) and Q-039 (full refund when the landlord refuses after a match): the fee is paid only when both sides sign, so a landlord refusal after a match (E8) refunds money still held. Q-054 sets the 5-day signing limit and its outcomes (E17).
Dependencies: FR-020, FR-023, FR-029, FR-031, FR-032, NFR-006, NFR-009, CON-004
Open-questions: Q-043

## FR-022 - Mismatch alert and refund
Owning-gate: 2
Links: BR-002, BR-008
Verification: VER-021
Applies-to: Kenya and Qatar
Statement: A renter can raise a mismatch alert when the home does not match its tour or listing, with photos of a tape measure along the length and width when the alert is about size; the listing is not hidden at once: it shows "under review" and new reservations pause while the app support team checks the alert within 24 hours; a confirmed mismatch hides the listing until corrected with a new tour, refunds the renter's fee within 3 days and gives a strike to the landlord and to the agent or caretaker who listed the home; a rejected alert returns the listing to normal and continues the renter's hold for its remaining time plus the time the review took; a report the support team finds false costs the renter reward points.
Source: SRC-010 (Q-005, Q-011, Q-018 item 12), SRC-012 (Q-020), SRC-013 (Q-042), SRC-014 (Q-044, Q-048, Q-052)
Rationale: Carries out the guardrail (BR-002) and the refund rule (BR-008), without letting one renter take down a listing by raising a false alert (review finding F-011).
Owner: risk-owner
Priority: must
Consequence-of-omission: Mismatches go unrecorded and renters lose money.
Example: Given a renter who finds the kitchen clearly smaller than shown, when they raise a mismatch alert with a photo at 15:00, then the listing shows "under review" and takes no new reservations; when the support team confirms it by 15:00 the next day, then the listing is hidden, the renter is refunded within 3 days and the landlord gets a strike.
Acceptance-oracle: (1) A renter can raise an alert during the hold, and can attach tape-measure photos. (2) On an alert, the listing stays visible marked "under review" and refuses new reservations. (3) Each alert is decided by a support team account within 24 hours, and the decision is recorded. (4) A confirmed mismatch hides the listing until corrected with a new tour, refunds the fee within 3 days and adds one strike to the landlord and, when an agent or caretaker listed the home, one to them (FR-031). (5) A rejected alert removes the "under review" mark, reopens reservations to others only once the renter's hold ends, and extends the renter's hold by the time the review took. (6) A report marked false removes reward points from the renter. (7) Confirmed mismatches are counted for the guardrail (FR-034).
Assumptions: A "false report" is one the support team marks as false, not every rejected alert (R-05, confirmed Q-051). Reading R-20: an alert not decided within 24 hours refunds the renter, as Q-045 says for disputes; komy to confirm (Q-055).
Dependencies: FR-010, FR-021, FR-031, FR-034, NFR-006, NFR-007
Open-questions: Q-037, Q-055

## FR-023 - Contract and move-in photos
Owning-gate: 2
Links: BR-013, BR-004
Verification: VER-022
Applies-to: Kenya and Qatar (contract law: pending Q-015, RN-05; estate-agent exposure RISK-005; template RISK-016)
Statement: The lister attaches to the listing the landlord's own rental contract or the app's generic contract, which the landlord may amend (shown to renters before paying, FR-032); when an agent or caretaker listed the home, they attach it, and the landlord signs it (Q-059); after the renter confirms the match, landlord and renter each sign that contract in the app within 5 days, and the second signature releases the reservation fee to the landlord (E1), while a signature still missing after 5 days ends the hold in E17; the renter can take dated move-in photos of the home's condition, kept in the app until the tenancy ends plus one year.
Source: SRC-010 (Q-018 item 16), SRC-012 (Q-025), SRC-013 (Q-041), SRC-014 (Q-044, Q-051, Q-053), SRC-015 (Q-054), SRC-016 (Q-059)
Rationale: Carries out BR-013.
Owner: product-owner
Priority: must
Consequence-of-omission: The deal finishes off the app with no record of the home's condition.
Example: Given a listing whose landlord uploaded their own contract, when a renter opens the listing, then they can read it; when the renter later takes move-in photos, then they are stored in the renter's account with dates.
Acceptance-oracle: (1) The lister can upload the landlord's contract or choose the generic contract; for an agent's or caretaker's listing, the agent or caretaker can attach it and only the landlord's account signs it. (2) The landlord can edit the generic contract before attaching it. (3) The renter can open the contract. (4) After a match, landlord and renter can each sign the contract in the app; each signature is recorded with its date, and the second one triggers the payout in E1. (5) Move-in photos are dated and kept in the renter's account. (6) Signing stays open for 5 days after the renter confirms the match; when they end with a signature missing, the hold is recorded as E17 and handled by FR-021.
Assumptions: Signing in the app (R-13) confirmed in Q-051; the 5-day limit is set by Q-054. Whether the landlord sees the photos is open (Q-035). How the app learns the date a tenancy ends, which the move-in photo period needs, is asked in Q-055.
Dependencies: FR-021, FR-032
Open-questions: Q-015, Q-035, Q-055

## FR-024 - Registration approval by komy's team
Owning-gate: 2
Links: BR-006
Verification: VER-040
Applies-to: Kenya and Qatar
Statement: The registration approver in komy's team reviews each new lister's ID together with their estate-agent licence (agents), proof of owning the building (private landlords), or signed landlord letter plus the landlord's proof of owning the building (caretakers), and, when an agent or caretaker lists, the landlord's own ID; the approver approves or refuses the registration with a reason within 2 working days; a registration with an ID alone is refused; the lister is told the result. When the approver is away, one named backup person may approve registrations and open IDs.
Source: SRC-012 (Q-019, Q-024, Q-031, Q-032), SRC-014 (Q-045, Q-049)
Rationale: komy named the person who approves new registrations as the only one allowed to open IDs, with one named backup so approvals do not stop when that person is away; their approval is what makes a lister trusted.
Owner: product-owner
Priority: must
Consequence-of-omission: Unchecked listers publish, and the badge means nothing.
Example: Given a private landlord who uploaded an ID and a document showing they own the building, when the approver approves both, then the account can publish and the badge appears.
Acceptance-oracle: (1) Every registration has a recorded decision, date, the person who decided (approver or backup) and, if refused, reason. (2) Only the registration approver and the one named backup can record the decision. (3) The lister sees the result. (4) Every registration is decided within 2 working days (NFR-008). (5) For an agent's or caretaker's listing, the landlord's own ID has a recorded approver check.
Assumptions: none
Dependencies: FR-001, FR-028, NFR-008
Open-questions: Q-012

## FR-025 - Data kept and deleted on schedule
Owning-gate: 2
Links: BR-014
Verification: VER-041
Applies-to: Kenya and Qatar (Qatar pending RN-05)
Statement: Each kind of data is kept and deleted as follows. Live listings and their tours: never deleted while live (Q-038). Unrented listings and their tours, clips and measurements: deleted 6 months after the listing is removed or stops being paid for (Q-038). Lister IDs, licences, ownership proofs and landlord letters: kept while the lister has any live listing, deleted one year after their last listing ends (Q-038). A rented home's tour: kept one year from the date the home is marked rented (Q-024, R-04 confirmed Q-051); reading R-24: the same for its listing. For a removed person: instead of the ID copy, only a scrambled marker of their ID number, enough to refuse a new sign-up with that number but not readable back as the number, kept 5 years, the period for a lawyer to confirm (Q-058); the marker is not an ID document, nobody opens it, and only the automatic sign-up check uses it; reading R-23: the 5 years count from the removal date. Move-in photos: kept until the tenancy ends plus one year (Q-053). Renter accounts, including renters who never reserve: deleted one year after last use (Q-053). Strike and mismatch records: kept 2 years (Q-053). Payment, refund, dispute and deletion records: kept as long as Kenyan or Qatari law requires; the period is for a lawyer to confirm and is not yet known (CON-005, Q-015).
Source: SRC-012 (Q-024), SRC-013 (Q-038), SRC-014 (Q-051, Q-053), SRC-016 (Q-058), SRC-017 (Q-063)
Rationale: komy's data-owner choices; limits what could leak (RISK-007) while keeping what the badge, the strike rule and legal duties need.
Owner: data-owner
Priority: must
Consequence-of-omission: Personal data and home videos pile up with no end, or records still in use are deleted.
Example: Given an agent whose last listing ends on 2027-06-01 and who has no other live listing, when 2028-06-01 passes, then the agent's ID copy and licence are deleted; given an agent who still has another live listing on that date, then nothing of theirs is deleted; given a caretaker removed on 2027-06-01, then from then on only a scrambled marker of their ID number is kept for the ban, a sign-up with that number on 2031-01-10 is refused, and the marker is deleted on 2032-06-01.
Acceptance-oracle: (1) No data of a live listing is deleted, and a lister's ID and proofs are never deleted while they have a live listing. (2) An unrented listing's data is deleted 6 months after it is removed or stops being paid for; a rented home's listing and tour one year after the rented date. (3) A lister's ID and proofs are deleted one year after their last listing ends. (4) Move-in photos are deleted one year after the tenancy end date, and never before a tenancy end date is known; a renter account is deleted one year after its last use. (5) A strike or mismatch record is deleted 2 years after it was recorded. (6) For each removed person, the only record kept for the ban is a scrambled marker of the ID number that cannot be turned back into the number; it refuses a sign-up with that number, no person can open it, and it is deleted 5 years after the removal. (7) No payment, refund, dispute or deletion record is deleted until the legal period is known (CON-005), and each deletion is logged without the deleted content.
Assumptions: Reading R-16: the 2 years for strike and mismatch records count from the date of the strike or mismatch decision; reading R-19: Q-053's move-in photo period replaces the one year in Q-024 for photos only. How the app learns the tenancy end date is open. All three are asked in Q-055. R-23 (marker period counts from removal) and R-24 (the rented home's listing, not only its tour, kept one year) are confirmed by komy (Q-063, SRC-017). The 5-year marker period is for a lawyer to confirm (Q-015).
Dependencies: FR-011, FR-031, CON-005
Open-questions: Q-015, Q-055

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
Statement: When an agent or caretaker lists a home, the landlord has their own account opened with phone number and ID, and the registration approver checks that ID; the landlord approves each listing in the app before it goes live, and that approval also counts as the landlord's agreement to the ownership proof the agent or caretaker uploaded for them; the reservation fee for that home is paid only to the landlord's own account; the landlord's own account pays no subscription.
Source: SRC-013 (Q-040), SRC-014 (Q-049, Q-051)
Rationale: Makes the landlord, not a go-between, the payee (the scam pattern in SRC-007 and the agent exposure in RISK-005) and gives the landlord a say before their home is listed.
Owner: product-owner
Priority: must
Consequence-of-omission: A caretaker or agent could list a home and collect fees without the landlord knowing.
Example: Given a caretaker who completed a listing for a landlord, when the landlord has not yet approved it in their own account, then the listing is not shown; when the landlord approves it, then it goes live and any reservation fee for it is paid to the landlord's account.
Acceptance-oracle: (1) A listing made by an agent or caretaker names a landlord account opened with phone number and ID. (2) It does not go live until that landlord account approves it, and the approval and its date are recorded. (3) Every fee paid out for that home goes to the landlord's account. (4) A listing the landlord refuses never goes live. (5) The landlord's ID has a recorded check by the approver or backup before the listing goes live. (6) The landlord's approval is recorded as covering the ownership proof uploaded for that listing.
Assumptions: none (R-07, the landlord's account pays no subscription when used only to approve, confirmed in Q-051)
Dependencies: FR-001, FR-024
Open-questions: none

## FR-029 - Viewing booked in the app, confirmed by the lister, and check-in by both sides
Owning-gate: 2
Links: BR-008, BR-001
Verification: VER-044
Applies-to: Kenya and Qatar
Statement: During a hold, the renter books a viewing time in the app, at least 24 hours before the hold ends and only for a time before it ends; a later request is not booked and counts as change of mind (E12, Q-065); the lister (the landlord, or the agent or caretaker who listed the home, Q-059) confirms the time in the app within 12 hours of the request; if 12 hours pass without confirmation or a different offered time, the renter may ask again or cancel with a full refund (E6); a different time the lister offers inside the hold within the 12 hours counts as answering the request, and one the renter accepts is the confirmed time (Q-069); if the renter turns it down, the hold extends once by 24 hours so the second offer and the viewing fit, and the lister has 12 hours to offer a second time, and a lister who does not ends the hold in E6 (renter refunded, strike) (Q-071); a renter who turns down both offered times has changed their mind (E12, Q-065, Q-069), and so has a renter who neither accepts nor turns down an offered time before the hold ends (E12, Q-071); an E12 hold ends at once, at the 24-hour mark or the second refusal (Q-070); if the only time the lister offers is after the hold would end, the renter may accept it, extending the hold to that time, or cancel with a full refund (E14); at the viewing, the renter checks in with the phone's location and the lister taps "I'm here" with the phone's location; a check-in counts only within 30 minutes of the confirmed viewing time; only the renter checked in means the lister was absent (E7, renter refunded), both checked in with no renter verdict by the hold end means change of mind (E13), and the renter not checked in means E5 (Q-057); the app records the request, the confirmation (or its absence), any offered time and both check-ins with times and locations, so the end states E5, E6, E7, E12, E13 and E14 follow from these records without relying on either party's word; either party may dispute a record, and the support team decides within 48 hours (NFR-009).
Source: SRC-013 (Q-039), SRC-014 (Q-044, Q-051), SRC-016 (Q-057, Q-059), SRC-017 (Q-062), SRC-019 (Q-065), SRC-020 (Q-069, Q-070), SRC-021 (Q-071)
Rationale: komy chose these records as the proof that separates "could not view" (refund) from "changed my mind" or "did not come" (no refund) (review finding F-001).
Owner: product-owner
Priority: must
Consequence-of-omission: Refund disputes turn on one person's word against another's.
Example: Given a renter who requests a viewing at 09:00 for 17:00 the same day, when the lister confirms at 10:30, the renter checks in at 17:02 and the lister taps "I'm here" at 16:55, then both are recorded as present; given instead that the renter checks in at 17:02 and the lister taps "I'm here" only at 17:31, then the lister counts as absent and the hold ends in E7 with a refund.
Acceptance-oracle: (1) A viewing time can only be booked and confirmed in the app, by the renter and by the account that listed the home. (2) The lister's confirmation is recorded with its time, and the 12-hour limit is visible to both parties. (3) The renter's check-in and the lister's "I'm here" each record time and phone location, and one made more than 30 minutes before or after the confirmed viewing time does not count. (4) For every hold with a confirmed viewing time: renter checked in and lister not gives E7; both checked in and no renter verdict by the hold end gives E13; renter not checked in gives E5; E6, E12 and E14 follow from the request and confirmation records. (5) Once 12 hours pass without confirmation, the renter is offered "ask again" and "cancel with full refund". (6) When the only offered time is after the hold would end, the renter is offered "accept and extend the hold" and "cancel with full refund", and an accepted time moves the hold end to that time. (7) The app does not book a viewing request made less than 24 hours before the hold ends, or one for a time after the hold ends, and such a late request, with no earlier request, ends in E12 at the 24-hour mark; a different time offered inside the hold within 12 hours of the request is recorded as an answer (no E6); after the renter turns down the first offered time, the hold end moves 24 hours later, once only; a second offered within 12 hours that the renter also turns down ends the hold in E12 at that refusal, and no second offer within those 12 hours ends it in E6 with a refund and a strike; an offered time the renter neither accepts nor turns down by the hold end ends it in E12 at the hold end.
Assumptions: The 12 hours count from the renter's request (R-10, confirmed Q-051). R-22, confirmed by komy (Q-062, SRC-017): when neither checks in, E5 applies. How close the phone must be to the home to count as checked in is a Gate 3 detail; RISK-018 covers location failures and faking. Reading R-25: the second offered time must fall inside the extended hold (Q-071: the extension is "so the second offer and the viewing fit"); komy to confirm (PQ-73).
Dependencies: FR-020, NFR-009
Open-questions: PQ-73

## FR-031 - Strikes and removal of landlords, agents and caretakers
Owning-gate: 2
Links: BR-006, BR-002
Verification: VER-045
Applies-to: Kenya and Qatar
Statement: A landlord gets a strike when a mismatch on their home is confirmed, when they refuse to rent after the renter confirmed a match (including renting the home to someone else during the signing days, Q-066), or when they have not signed the contract 5 days after the match while the renter has (E17), or when they stay silent during the support team's 3-day check of a report that they rented the home elsewhere (E9, Q-072), also when an agent or caretaker listed the home; the agent or caretaker who listed the home also gets their own strike for a confirmed mismatch on it; when the agent or caretaker who listed the home fails the duties they carry for the landlord (confirming viewing times, attending, answering questions, attaching the contract), both they and the landlord get a strike (Q-059; reading R-21: such a failure is an E6 or E7 they caused); a landlord who listed their own home and causes E6 or E7 gets one strike, not two (R-21 as changed by Q-064 and Q-067); strikes expire after 12 months; at 3 strikes the person is removed: their approval is withdrawn, the badge removed and their listings stop being shown; a renter holding one of a removed landlord's homes gets a full refund (E15). Forged documents mean removal at once, without strikes, decided by the registration approver and checked by the backup person. A removed person cannot sign up again with the same ID: a sign-up whose ID number matches the scrambled marker kept for 5 years after removal (FR-025, Q-058) is refused.
Source: SRC-013 (Q-039, Q-042), SRC-014 (Q-044, Q-051, Q-052), SRC-015 (Q-054), SRC-016 (Q-058, Q-059), SRC-017 (Q-062, Q-063), SRC-018 (Q-064), SRC-019 (Q-066, Q-067), SRC-021 (Q-072)
Rationale: Gives RISK-002 (fake listings) a step that stops a bad landlord or go-between, not only one listing, and a fast stop for forgery (review finding F-009).
Owner: product-owner
Priority: must
Consequence-of-omission: A landlord or go-between proven to mislead renters, or caught forging documents, could keep listing or sign up again.
Example: Given a landlord with 2 strikes from the last 12 months, when the support team confirms a mismatch on another of their homes, then the landlord has 3 strikes and is removed, their listings stop being shown, and a renter holding one of their homes is refunded in full; given a landlord whose only strike is 13 months old, then it no longer counts.
Acceptance-oracle: (1) Each confirmed mismatch, each refusal to rent after a match (E8, including renting elsewhere during the signing days), each E17 where only the landlord did not sign, and each E9 report the landlord stayed silent on during the 3-day check (Q-072) adds one strike to the landlord, with date and reason recorded; an E17 where neither signed adds none. (2) On a home an agent or caretaker listed, each confirmed mismatch also adds one strike to that agent or caretaker, and each E6 or E7 they caused (reading R-21) adds one strike to them and one to the landlord; on a home the landlord listed, each E6 or E7 adds exactly one strike to the landlord (Q-064, Q-067); no hold adds two strikes to the landlord for E8 and E17 (a). (3) A strike older than 12 months no longer counts. (4) At 3 counting strikes the person is removed: approval withdrawn, badge removed, listings no longer shown. (5) Every hold on a removed landlord's home ends in E15 with a full refund. (6) A forgery removal is recorded with the approver's decision and the backup person's check. (7) Sign-up with the ID number of a person removed in the last 5 years is refused.
Assumptions: Reading R-18: an agent's or caretaker's own strikes follow the same 3-strike rule; komy to confirm (Q-055). R-21 (which agent failures give strikes) is confirmed by komy in Q-062 and changed in Q-064 (SRC-018) so a landlord who lists their own home also gets a strike in E6 and E7, and R-23 (5 years count from removal) in Q-063 (SRC-017). Whether E15 also applies when the agent or caretaker of a home on hold is removed is asked in Q-055.
Dependencies: FR-022, FR-021, FR-002, FR-024, FR-025, FR-029
Open-questions: Q-055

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
Assumptions: A listing cannot take reservations until its contract is attached (R-06, confirmed Q-051).
Dependencies: FR-023, FR-020
Open-questions: Q-015, Q-035

## FR-033 - What the listing shows renters about its checks
Owning-gate: 2
Links: BR-001, BR-002
Verification: VER-047
Applies-to: Kenya and Qatar (Kenya misleading claims: CON-003)
Statement: Before any renter check, the listing shows "Not yet checked by a renter". After renter checks, it shows the date of the last check and how many renters confirmed a match. After a confirmed mismatch, once the home is re-filmed, it shows "Re-filmed after a mismatch" with the date, until the next renter confirms a match.
Source: SRC-012 (Q-019), SRC-013 (Q-042), SRC-014 (Q-046, Q-051); review finding F-004
Rationale: The goal promises a checked tour, but under Q-019 the first renter sees a tour nobody has checked; showing the status honestly keeps the promise true (CON-003).
Owner: product-owner
Priority: must
Consequence-of-omission: Renters may believe an unchecked tour was checked, which may be a misleading representation in Kenya (CON-003) and weakens trust (RISK-001).
Example: Given a new listing that no renter has viewed, when a renter opens it, then it shows "Not yet checked by a renter"; given a listing that 3 renters confirmed, the last on 2027-04-10, then it shows that date and "3 renters confirmed a match"; given a home re-filmed on 2027-05-02 after a confirmed mismatch, then it shows "Re-filmed after a mismatch, 2027-05-02" until the next renter confirms a match.
Acceptance-oracle: (1) A listing no renter has checked shows "Not yet checked by a renter" and is never described as checked. (2) A checked listing shows the date of the last check and the number of renters who confirmed a match. (3) A listing re-filmed after a confirmed mismatch shows "Re-filmed after a mismatch" with its date, and the label disappears when the next renter confirms a match.
Assumptions: none (R-14, meaning of "checked" in the goal, confirmed in Q-051 and Q-046)
Dependencies: FR-010, FR-022
Open-questions: none

## FR-034 - Monthly guardrail report and pause of new listings per country
Owning-gate: 2
Links: BR-002, BR-009
Verification: VER-049
Applies-to: Kenya and Qatar, each counted on its own
Statement: Each month, for each country, the app reports the number of confirmed mismatches per 20 in-person viewings and the number of in-person viewings per rental. When a country has had at least 20 in-person viewings in a month and its confirmed mismatches reach 1 or more per 20 of them, new listings in that country are paused (none is published) while komy reviews, until komy lifts the pause; listings already live stay live, and strikes still apply. In a month with fewer than 20 in-person viewings in a country, no pause applies, and each confirmed mismatch is reviewed one by one, so the report lists each one (Q-060). In-person viewings per rental are tracked only, with an aim of under 2, and block nothing.
Source: SRC-014 (Q-047); SRC-010 (Q-011); SRC-016 (Q-060)
Rationale: komy set the guardrail threshold and the action when it is crossed, and added a measure of whether renters travel less (review finding F-006).
Owner: sponsor
Priority: must
Consequence-of-omission: The guardrail "a home never looks better in the tour than in reality" could be broken for months with nobody noticing and nothing changing.
Example: Given Kenya in May with 60 in-person viewings and 3 confirmed mismatches (1 per 20), when the month's report runs, then new Kenyan listings pause until komy lifts the pause, while Qatar is unaffected; given 60 viewings and 2 confirmed mismatches, then nothing pauses; given Kenya in a month with 20 viewings and 1 confirmed mismatch, then new Kenyan listings pause; given 15 viewings and 1 confirmed mismatch, then nothing pauses and the mismatch is listed in the report for review.
Acceptance-oracle: (1) A monthly report per country shows confirmed mismatches, in-person viewings, the rate per 20 viewings, rentals, and in-person viewings per rental. (2) In a month with at least 20 in-person viewings in a country, at 1 or more confirmed mismatches per 20 of them, no new listing is published in that country until komy lifts the pause, and the pause and its lifting are recorded with dates. (3) Listings already live in that country stay live during the pause. (4) Viewings per rental never pause or block anything. (5) In a month with fewer than 20 in-person viewings in a country, no pause happens whatever the number of confirmed mismatches, and the report lists each confirmed mismatch of that month.
Assumptions: Reading R-17: the in-person viewings counted are those recorded by renter check-in (FR-029); komy to confirm (Q-055). Baseline for viewings per rental is unknown (Q-008, RN-01).
Dependencies: FR-022, FR-029, FR-011
Open-questions: Q-008, Q-055

## FR-035 - Tenant's filming permission confirmed in the app, and its withdrawal
Owning-gate: 2
Links: BR-014, BR-001
Verification: VER-050
Applies-to: Kenya and Qatar (Kenya consent rules: CON-006; Qatar pending RN-05)
Statement: For a home where a tenant lives, the tenant confirms permission to film in the app with a code sent to the tenant's phone; no occupied home is filmed or listed until that confirmation is recorded; filming takes place only when the tenant is not there. If the tenant withdraws permission, the tour is removed within 24 hours, and the home is filmed again when it is empty.
Source: SRC-012 (Q-014), SRC-014 (Q-049)
Rationale: Makes the tenant's permission something that can be shown later rather than the lister's word (review finding F-010); Kenyan decisions have required express consent for filming (SRC-008, low to medium).
Owner: data-owner
Priority: must
Consequence-of-omission: Tenants are filmed on the lister's word alone, and there is no proof of consent if a tenant or the regulator complains.
Example: Given a lister registering an occupied flat, when the tenant enters the code sent to their phone, then the permission is recorded with its date and filming can start; given a tenant who withdraws permission on 2027-06-01 at 09:00, then the tour is gone from the listing by 2027-06-02 at 09:00.
Acceptance-oracle: (1) Filming of a home marked occupied cannot start until the tenant's code confirmation is recorded with its date. (2) No occupied home is listed without that record. (3) After a withdrawal, the tour is no longer shown within 24 hours. (4) A home whose tour was removed is not shown with a tour again until it is re-filmed.
Assumptions: How the tenant withdraws, how long the permission record and the tenant's phone number are kept, and what happens to a renter's hold on a home whose tour is removed are open (Q-055). Live viewings of occupied homes and neighbours in street clips are open (Q-036).
Dependencies: FR-004, FR-005
Open-questions: Q-036, Q-055

## NFR-001 - The hold lasts exactly 3 days unless extended under E11, E14 or the signing days
Owning-gate: 2
Links: FR-020
Verification: VER-019
Applies-to: Kenya and Qatar
Quality: correctness (timing)
Source: SRC-010 (Q-017), SRC-014 (Q-044), SRC-016 (Q-056)
Owner: product-owner
Priority: must
Scenario: A renter (source) pays a reservation fee (stimulus) in the live service (environment) on a listing (artifact); the home is held and released automatically at the end (response).
Measure: hold ends 3 days (72 hours) after payment is confirmed, plus any E11 review time or up to an E14 accepted viewing time, or, after a match, at the second signature or 5 days (120 hours) after the match, whichever comes first (Q-056), within 5 minutes; 0 holds end early or run past that
Verification-method: automated test with a controlled clock

## NFR-002 - A tour lasts 3 to 8 minutes, or up to 12 for homes with more than 4 bedrooms
Owning-gate: 2
Links: FR-005
Verification: VER-024
Applies-to: Kenya and Qatar
Quality: usability (tour length)
Source: SRC-010 (Q-003), SRC-012 (Q-023), SRC-014 (Q-050)
Owner: product-owner
Priority: must
Scenario: A lister (source) films a tour (stimulus) in the app (environment) for a listing (artifact); the app accepts only tours within komy's limits (response).
Measure: 100% of accepted tours last at least 3 minutes and at most 8 minutes, or at most 12 minutes for a home with more than 4 bedrooms; 0 tours outside those ranges accepted
Verification-method: automated test with tours shorter than, within and longer than the limits

## NFR-003 - Lister ID documents are seen only by the registration approver and the named backup
Owning-gate: 2
Links: FR-001, FR-002, FR-024
Verification: VER-025
Applies-to: Kenya and Qatar
Quality: security and privacy
Source: SRC-010 (Q-007), SRC-012 (Q-024), SRC-014 (Q-045), SRC-008 (property and identity data may be sensitive in Kenya)
Owner: data-owner
Priority: must
Scenario: A renter, a lister, an anonymous visitor or a team member who is neither the registration approver nor the one named backup (source) tries to open a lister's or landlord's ID document (stimulus) in a test copy with made-up data (environment) through any page or link (artifact); access is refused (response).
Measure: 0 ID documents reachable by any role other than the registration approver and the one named backup across every page and link tested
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

## NFR-005 - Shown floor areas within 5% of the real floor area
Owning-gate: 2
Links: FR-008, FR-013, BR-002
Verification: VER-007, VER-039
Applies-to: Kenya and Qatar
Quality: accuracy
Source: SRC-010 (Q-011, Q-018), SRC-012 (Q-023), SRC-014 (Q-048, Q-050), SRC-016 (Q-060)
Owner: risk-owner
Priority: must
Scenario: A tester, or a renter at a viewing (source), measures the length and width of an area of a listed home with a tape and photographs the tape (stimulus) during a test, a sample re-measurement or a mismatch report (environment) for its listing (artifact); the floor area shown on the listing, whether taken by the app camera or measured by hand, is close to the floor area worked out from the tape (response).
Measure: every shown floor area, in square metres, is within 5% above or below the floor area worked out from tape length times tape width (main rectangle for odd-shaped rooms), the 5% taken of that tape floor area (Q-060); for a tape area of 12.0 square metres, 11.4 to 12.6 passes and 11.3 or 12.7 fails; 0 confirmed listings outside 5%
Verification-method: Gate 3 spike on sample rooms, then sample re-measurement after launch and review of mismatch reports with tape photos

## NFR-006 - Refunds paid within 3 days
Owning-gate: 2
Links: FR-021, FR-022
Verification: VER-020, VER-021
Applies-to: Kenya and Qatar
Quality: timeliness
Source: SRC-012 (Q-020), SRC-014 (Q-044, Q-045)
Owner: product-owner
Priority: must
Scenario: A renter (source) becomes due a refund through one of the end states E4, E6, E7, E8, E9, E10, E14 (renter cancels) or E15, or because a disagreement was not decided in time (stimulus) in the live service (environment) for a reservation (artifact); the fee is returned (response).
Measure: 100% of refunds sent within 3 days (72 hours) of the end state being recorded, of the support team's decision, or of the decision time limit passing; the support team's own decision time is 24 hours for mismatch alerts (NFR-007) and 48 hours for other disagreements (NFR-009)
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

## NFR-008 - Registrations decided within 2 working days
Owning-gate: 2
Links: FR-024, BR-006
Verification: VER-051
Applies-to: Kenya and Qatar
Quality: timeliness
Source: SRC-014 (Q-045)
Owner: product-owner
Priority: must
Scenario: A new lister, or a landlord whose agent or caretaker lists for them (source), submits a registration (stimulus) in the live service (environment) to the registration approval queue (artifact); the registration approver, or the named backup when the approver is away, approves or refuses it (response).
Measure: 100% of registrations approved or refused within 2 working days of submission; decision times reported monthly
Verification-method: automated test with a controlled clock that the age of each waiting registration is tracked and shown to the approver and backup; monthly report of decision times after launch

## NFR-009 - Other disagreements decided within 48 hours, or the renter is refunded
Owning-gate: 2
Links: FR-021, BR-008
Verification: VER-052
Applies-to: Kenya and Qatar
Quality: timeliness
Source: SRC-012 (Q-020), SRC-014 (Q-045)
Owner: product-owner
Priority: must
Scenario: A landlord or renter (source) raises a disagreement about a hold outcome other than a mismatch alert or a report of renting elsewhere (decided within 3 days, Q-072, SRC-021), for example who was at the viewing (stimulus), in the live service (environment) for a reservation (artifact); the app support team records a decision, and if it does not decide in time the renter is refunded (response).
Measure: 100% of such disagreements decided within 48 hours of being raised; 100% of disagreements not decided within 48 hours end in a refund to the renter, sent within 3 days (NFR-006)
Verification-method: automated test with a controlled clock: a disagreement decided at 47 hours follows the decision; one still open at 48 hours refunds the renter; monthly report of decision times after launch

## NFR-010 - Data requests answered within 14 days
Owning-gate: 2
Links: BR-014
Verification: VER-053
Applies-to: Kenya and Qatar (legal limit: CON-006, Q-015; Qatar pending RN-05)
Quality: privacy (data-subject requests)
Source: SRC-014 (Q-049 "support team handles data requests within 14 days, lawyer to confirm the legal limit")
Owner: data-owner
Priority: must
Scenario: A renter, lister, landlord or tenant (source) asks to see, correct or delete their personal data (stimulus) in the live service (environment) through the app or the support team (artifact); the app support team answers and carries out the request (response).
Measure: 100% of data requests answered within 14 days of receipt; whether the law sets a different limit is for a lawyer to confirm (CON-006, Q-015)
Verification-method: drill with made-up requests timed against a written procedure before launch; monthly report of answer times after launch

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

## CON-005 - Payment, refund, dispute and deletion records are kept as long as the law requires
Owning-gate: 2
Links: BR-014, FR-025
Verification: VER-027
Applies-to: Kenya and Qatar
Statement: Records of subscriptions, reservation fees, payouts, refunds and support decisions, and the log of deletions, are kept for as long as Kenyan or Qatari law requires (tax, anti-money-laundering, consumer, data protection or other duties); the period is not known and must be confirmed by a lawyer before any such record is deleted.
Source: SRC-013 (Q-038 "Payment and dispute records kept as long as Kenyan or Qatari law requires, lawyer to confirm the period"); SRC-014 (Q-053 "Deletion records kept as long as the law requires, lawyer to confirm"); SRC-008 points c and f
Owner: data-owner
Rationale: komy's decision; deleting money records early may break a legal duty (review finding F-002).
Open-questions: Q-015, RN-05, RN-06

## CON-006 - Privacy notices, data-subject requests and provable consent: duties to be confirmed
Owning-gate: 2
Links: BR-014, FR-001, FR-019, FR-004, FR-028, FR-035, NFR-010
Verification: VER-027
Applies-to: Kenya (Qatar pending RN-05)
Statement: Open constraint. The Kenya build processes personal data of listers, landlords, renters, tenants and neighbours under the Data Protection Act 2019 (CON-002). komy has set the working rules: the app support team answers requests to see, correct or delete data within 14 days (NFR-010); a tenant confirms filming permission in the app with a code sent to their phone (FR-035); a landlord's in-app approval of a listing counts as agreement to the ownership proof an agent or caretaker uploaded (FR-028) (Q-049). Whether the Act requires privacy notices, a different time limit for requests, or a different form of consent, and whether these working rules meet it, is not established by the evidence: SRC-008 did not read those sections, though its point b says express consent has been required for filming. A lawyer must confirm (Q-015); these are not settled law.
Source: SRC-008 (points a and b; "Not found: exact s.25/30/31/41 text"); SRC-014 (Q-049, "lawyer to confirm the legal limit"); review finding F-010
Owner: data-owner
Rationale: The profile is sensitive (SRC-011); building without these rules risks a breach of the Act and rework.
Open-questions: Q-015, Q-036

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
Treatment: proposed reduce: registration approval of ID and licence or ownership proof (FR-024), in-app filming with location stamp (FR-005), fee held until both sides sign the contract (FR-021), live viewing before paying (FR-018); every lister, caretakers included, must show a licence or ownership proof to list (Q-032); the landlord approves each listing made for them, has their own ID checked, and is the only payee (FR-028, Q-040, Q-049); 3 strikes within 12 months remove a landlord, agent or caretaker, forged documents mean removal at once, and a removed person cannot sign up again with the same ID (FR-031, Q-052); acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-003 - Tenants or neighbours filmed without agreement
Owning-gate: 2
Links: FR-004, FR-005, FR-007, FR-018, FR-035
Verification: VER-031, VER-050
Applies-to: Kenya and Qatar (Qatar pending RN-05)
Statement: Tours, street clips or live viewings show people, faces, belongings or documents of tenants or neighbours without their consent; Kenyan courts and the data protection office have required express consent and penalised unconsented filming (SRC-008, low to medium).
Likelihood: medium
Impact: high
Treatment: proposed reduce: komy's rule (Q-014) that an occupied home is filmed only when the tenant is absent, after the tenant confirmed permission in the app with a code sent to their phone, with the tour removed within 24 hours if permission is withdrawn (FR-004, FR-035, Q-049); still open: live viewings of occupied homes and neighbours in street clips (Q-036), and whether this form of consent meets Kenyan law (CON-006, Q-015); acceptance is the risk-owner's decision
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
Statement: With no team check before the first renter (Q-019), the first renter of a home that does not match travels for nothing; the refund returns the fee but not the trip. Rewards for checking may tempt false confirmations or false mismatch reports. Abuse path (review finding F-011): a renter who reserves could raise a false alert to pause a competitor's or a disliked listing; under komy's rule (Q-042) the listing stays visible "under review" and takes no new reservations for up to 24 hours. Registration approvals rest on one approver and one named backup (Q-045), who may not keep to 2 working days at 50 reservations a month (Q-012).
Likelihood: medium
Impact: high
Treatment: proposed reduce: live viewing before paying (FR-018), refund within 3 days (NFR-006), support team decides alerts within 24 hours (FR-022, NFR-007), false reports cost reward points (Q-042), a rejected alert does not cost the alerting renter their hold time (Q-044), reward rules that do not pay for a particular result (Q-037); registrations decided within 2 working days with a named backup (NFR-008, Q-045); "Not yet checked by a renter" shown honestly (FR-033); size approvals against the 50-a-month target (Q-012); acceptance is the risk-owner's decision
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
Treatment: proposed reduce: Gate 3 spike measuring sample rooms on typical phones against tape measurements before the method is chosen; komy set the fallbacks (Q-050): where a phone cannot measure, the size is measured by tape and labelled "measured by hand", and if the spike shows phones cannot reach 5%, hand measurement becomes the normal method with the 5% rule on stated sizes; hand-measured sizes may still be inflated, which the renter's match check and the strike rule address; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-018 - Viewing check-in by phone location can fail or be faked
Owning-gate: 2
Links: FR-029, BR-008
Verification: VER-044
Applies-to: Kenya and Qatar
Statement: The end states E5, E7 and E13 (Q-039, Q-057) decide who gets the fee from in-app records: the renter's check-in and the lister's "I'm here", each with phone location and within 30 minutes of the viewing time. Location may be off, imprecise indoors, or faked, a phone may be out of battery or signal, and either side may tap from somewhere else; a wrong record moves money to the wrong party.
Likelihood: medium
Impact: medium
Treatment: proposed reduce: the records decide by default, either side may dispute them, the support team decides contested cases (Q-020) within 48 hours, and an undecided case refunds the renter (NFR-009, Q-045); the Gate 3 design sets how check-in is confirmed; acceptance is the risk-owner's decision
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
Method: automated test with a payment stand-in returning success and failure, and a month with no payment; an agent account with several landlord-approved homes paying one subscription; a subscription that lapses while one home is on hold and another is in its signing days: both run to their end and neither home accepts a new reservation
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
Method: automated test that every recorded area (each room including hall, kitchen and living room, each bathroom, each balcony) has a floor area in square metres, that hand-measured areas carry the "measured by hand" label and odd-shaped rooms their note; after launch, sample re-measurement of listed homes by tape length times width (main rectangle for odd shapes) against the 5% limit on floor area, and review of size mismatch reports with tape photos; boundary cases against a tape area of 4.0 m by 3.0 m (12.0 square metres): shown 12.6 and 11.4 pass, shown 12.7 and 11.3 count as a mismatch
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
Method: automated check that every stored floor area is marked either as taken by the app camera with a date or as "measured by hand"; test that an area the camera could not measure can be completed with a hand-measured size, that the listing is then not blocked, and that the label always shows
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
Method: automated test with a controlled clock: fee equals the set share of rent, hold ends after 3 days, a second renter cannot reserve; a rejected alert extends the hold by the review time (E11); an accepted later viewing time extends it to that time (E14); after a match it runs until the second signature or 5 days after the match, and a second renter cannot reserve meanwhile (Q-056); no other case extends it
Environment: test copy with made-up data and a payment stand-in
Evidence-owner: tester (building team)

## VER-020 - Fee release and refund cases
Owning-gate: 2
Method: automated test over each decided end state E1 to E15 in "Hold end states", checking the fee goes to the named party at the named moment (landlord's own account, never an agent or caretaker; in E1 only after both signatures; at once on change of mind) and refunds are timed against 3 days with a controlled clock; E17 run for all three cases (landlord unsigned, renter unsigned, neither) at the end of the 5 days after a match, checking the landlord strike only in the first; E16 added once Q-043 is answered
Environment: test copy with made-up data and a payment stand-in
Evidence-owner: tester (building team)

## VER-021 - Mismatch alert, support decision and refund
Owning-gate: 2
Method: automated test raising an alert with tape photos (listing shows "under review", new reservations refused), then confirming it (listing hidden, refund timed against 3 days, strike for the landlord and for the agent or caretaker who listed), rejecting it (listing back to normal, renter's hold extended by the review time) and marking it false (reward points removed), with the 24-hour decision limit on a controlled clock; monthly count of confirmed mismatches and decision times after launch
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

## VER-024 - Tour length between 3 and 8 minutes, or up to 12 for large homes
Owning-gate: 2
Method: automated test filming tours of 2 min 59 s, 3 min, 8 min and 8 min 1 s for a home with up to 4 bedrooms, and 8 min 1 s, 12 min and 12 min 1 s for a home with more than 4 bedrooms
Environment: test copy with made-up data on a test phone
Evidence-owner: tester (building team)

## VER-025 - ID documents reachable only by the registration approver and the named backup
Owning-gate: 2
Method: automated access test across every page and link as anonymous, renter, lister, landlord, support team, registration approver and backup approver accounts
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
Method: automated test that filming an occupied home cannot start until the tenant's in-app permission is recorded and the lister confirms the tenant is absent; further checks once Q-036 is answered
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

## VER-040 - Registration approval recorded by the approver or the named backup only
Owning-gate: 2
Method: automated test approving and refusing registrations as the approver and as the backup, and attempting it as other roles; check decision, date, decider and reason are stored and shown to the lister; check the landlord's own ID is checked for an agent's or caretaker's listing
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-041 - Data deleted on schedule
Owning-gate: 2
Method: automated test with a controlled clock: a live listing is never deleted; an unrented listing removed or unpaid is deleted after 6 months; a lister's ID and proofs survive while any listing is live and are deleted one year after the last ends; a rented home's listing and tour are deleted one year after the rented date; move-in photos are deleted one year after the tenancy end date and never while none is known; a renter account is deleted one year after last use; strike and mismatch records are deleted after 2 years; for a removed person only a scrambled ID-number marker is kept, it refuses a sign-up with that number, cannot be read back as the number, and is deleted 5 years after removal; payment, dispute and deletion records are not deleted; deletion logs hold no deleted content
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
Method: automated test with a controlled clock and simulated phone location: request, confirmation within and after 12 hours by the landlord and by an agent or caretaker who listed, renter check-in and lister "I'm here" at and away from the home and at 29 and 31 minutes from the viewing time; check that renter-only gives E7, both with no verdict gives E13, renter absent gives E5, and E6, E12 and E14 follow from the records alone; after 12 hours without confirmation the renter can ask again or cancel with a full refund; a time offered after the hold can be accepted (hold extended) or refused (full refund); a request at 25 hours before the hold end is booked and one at 23 hours is not and leads to E12; a request for a time after the hold end is not booked; a different time offered inside the hold within 12 hours of the request is not E6; one turned-down offer does not end in E12, a second offered within 12 hours and turned down ends the hold in E12 at that refusal and frees the home, and no second offer within those 12 hours gives E6 (refund and strike); the first refusal moves the hold end 24 hours later and a second refusal does not move it again (Q-071); an offered time left unanswered at the hold end gives E12 at the hold end; a missing request by the 24-hour mark ends the hold in E12 at that mark; manual check-in test on a real phone
Environment: test copy with made-up data on test phones
Evidence-owner: tester (building team)

## VER-045 - Strikes counted, expired and acted on
Owning-gate: 2
Method: automated test with a controlled clock adding strikes through a confirmed mismatch, a refusal after match, a landlord marking the home rented during the signing days (E8, one strike, and no further strike at the 5-day deadline), a renter report of renting elsewhere before a match (E9, refund, no strike when the landlord answers the check; with the landlord silent through the 3-day check, refund and one strike, and the home paused for new reservations from the report, Q-072) and a landlord who has not signed 5 days after a match (E17; none when neither signed), checking the date and reason are recorded, that an agent or caretaker who listed the home also gets a strike for a confirmed mismatch, that an E6 or E7 they caused gives one strike to them and one to the landlord, that an E6 or E7 on a home the landlord listed gives the landlord one strike, that a strike older than 12 months stops counting, that the third counting strike removes the person and refunds any hold on a removed landlord's home, that a forgery removal records the approver's decision and the backup's check, and that sign-up with a removed person's ID number is refused through the scrambled marker within 5 years of removal
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-046 - Contract shown before paying and later changes detected
Owning-gate: 2
Method: automated test: the pay button is unavailable until the contract is shown; the shown version is stored with the reservation; a landlord change after payment is flagged and leads to E4 if not accepted; refusing the unchanged version is recorded as E3
Environment: test copy with made-up data and a payment stand-in
Evidence-owner: tester (building team)

## VER-047 - Check history never overstates checks
Owning-gate: 2
Method: inspection and automated test that a listing with no renter check shows "Not yet checked by a renter" and is never described as checked; that a checked listing shows the last check date and the number of renters who confirmed a match; that "Re-filmed after a mismatch" with its date shows after a confirmed mismatch and re-filming and disappears at the next renter match
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-048 - The app never holds reservation fees itself
Owning-gate: 2
Method: inspection of the Gate 3 payment design and of test payments that every reservation fee is collected, held and paid out or refunded by the licensed payment provider on the app's instruction
Environment: design review at Gate 3; test copy with a payment stand-in
Evidence-owner: architect

## VER-049 - Monthly guardrail report and per-country pause
Owning-gate: 2
Method: automated test with made-up months: a country at 3 confirmed mismatches in 60 in-person viewings pauses new listings and the other country does not; a country at 2 in 60 does not pause; a country at 1 in 20 pauses; a country at 1 in 15 does not pause and its mismatch is listed for review; live listings stay live during a pause; the pause lifts only when komy lifts it, with dates recorded; viewings per rental are reported and never block anything; monthly report reviewed after launch
Environment: test copy with made-up data; live monthly report after launch
Evidence-owner: tester (building team); monthly review by sponsor

## VER-050 - Tenant permission by phone code, and withdrawal
Owning-gate: 2
Method: automated test with a controlled clock: filming an occupied home is refused until the tenant's code confirmation is recorded; an occupied home cannot be listed without it; after a withdrawal the tour is gone within 24 hours and does not return until re-filmed
Environment: test copy with made-up data and a stand-in for the phone code
Evidence-owner: tester (building team); rule by data-owner

## VER-051 - Registration decision times
Owning-gate: 2
Method: automated test with a controlled clock that each waiting registration's age in working days is tracked and shown to the approver and backup; monthly report of decision times against 2 working days after launch
Environment: test copy with made-up data; live report after launch
Evidence-owner: tester (building team); monthly report by product-owner

## VER-052 - Other disagreements decided within 48 hours or refunded
Owning-gate: 2
Method: automated test with a controlled clock and a payment stand-in: a disagreement decided at 47 hours follows the decision; one still open at 48 hours refunds the renter within 3 days; monthly report of decision times after launch
Environment: test copy with made-up data; live report after launch
Evidence-owner: tester (building team); monthly report by product-owner

## VER-053 - Data requests answered within 14 days
Owning-gate: 2
Method: drill with made-up requests to see, correct and delete data, timed from receipt to answer against a written procedure; monthly report of answer times after launch
Environment: tabletop drill before launch; live report after launch
Evidence-owner: data-owner

## Proposed questions
For the lead to record and ask. Ranked by decision impact. Resolution owner:
the lead. Answer owner for every question: komy (capacity named per
question). Answered since the last pass and applied in this rework: Q-056
to Q-061 (komy, 2026-12-22, cited as SRC-016), so the earlier proposal on
the signing days (now Q-056) is removed. Still open in the register: Q-008, Q-010, Q-012, Q-013, Q-015,
Q-026, Q-027, Q-029 (Gate 2, non-blocking) and Q-030, Q-035, Q-036, Q-037,
Q-043, Q-055 (Gate 3, non-blocking). Q-062 and Q-063 (komy, 2026-12-22, cited as SRC-017) are answered and
applied, so PQ-62 and PQ-63 are removed. Q-064 to Q-068 (komy, 2026-12-22,
cited as SRC-018 and SRC-019) are answered and applied. Q-069 and Q-070
(komy, 2026-12-22, cited as SRC-020) are answered and applied, so PQ-69 and
PQ-70 are removed. Q-071 and Q-072 (komy, 2026-12-22, cited as SRC-021)
are answered and applied, so PQ-71 and PQ-72 are removed. One small
non-blocking question follows from gaps those answers leave (noted in
SRC-021's analysis); none of it stops a builder building or testing the
money and strike outcomes already set.

| Id | Class | Gate | Question | Why it matters | Example answers | Answer owner | Due |
| --- | --- | --- | --- | --- | --- | --- | --- |
| PQ-73 | non-blocking | 3 | (a) When the support team finds a report of renting elsewhere false, does the pause on new reservations lift and the renter's hold carry on, and does it get back the time the check took (as in E11)? Does a false reporter face anything? (b) Before a match, when a report is found true after the landlord disputes it, or the landlord admits it, does the landlord get a strike as a silent landlord does (Q-072), or only the refund (E9 as recorded)? (c) Reading R-25: after the renter turns down the first offered time, the second offered time must fall inside the hold as extended by 24 hours (Q-071); is that right, or does E14 apply to a second time after the extended end? | Settles the remaining edges of E6, E9 and E14 (FR-029, FR-031); the rest of the money and strike outcomes are already set | a) pause lifts, hold carries on with the check time added, no consequence for one false report; b) a strike whenever the report is found true; c) yes, inside the extended hold | komy (product-owner) | before design approval |

