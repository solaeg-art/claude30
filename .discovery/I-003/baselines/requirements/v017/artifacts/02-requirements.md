# Requirements

> Author: business analyst. Every graph node is a level-two heading with its
> machine fields on the lines directly below it (no blank line in between).
> `Links` and `Verification` take comma-separated exact ids. Prose mentions do
> not create edges. NFRs are measurable scenarios: `Measure` names a number.
>
> Priorities are proposals for the product-owner (komy) to confirm; komy kept
> all 16 features (Q-018), and since Q-146 the other 15 after dropping
> camera measuring (item 11), so features are proposed `must` unless a recorded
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
> handling a report of renting elsewhere) as SRC-021, and komy's answers to
> Q-073 to Q-075 (outcomes of reports of renting elsewhere, which rule wins
> when two apply, and rewriting the hold and fee rules as one ordered table)
> as SRC-022, and komy's answers of 2026-12-23 to Q-076 and Q-077 (outcomes
> of reports of renting elsewhere left open, readings R-25 to R-29
> confirmed) as SRC-023, and komy's answers of 2026-12-23 to Q-078 and
> Q-079 (hold timing moved to design; renter cancel and refuse-contract
> before a match only; false-report cost only for the renter's own reports;
> caretaker report duty) as SRC-024 (see `01-stakeholders.md`), and komy's
> answer of 2026-12-28 to Q-146 (camera measuring dropped) as SRC-041.
> Owner change Q-146 (SRC-041; receipt user-turn:2026-12-28/"Keep sizes by
> hand"): komy dropped camera measuring, "a bit complicated", keeping "the
> other 15 features". Every floor area is measured by tape, typed in and
> labelled "measured by hand"; komy's Q-050 fallback becomes the normal
> method, and the Gate 3 measuring test (SPIKE-001, VER-039) is no longer
> run. Q-018 item 11 (room sizes from video) is dropped; the measurement of
> each area that komy added in Q-018 stays. The tape photos at a mismatch
> (NFR-005) and the in-app camera for filming tours (FR-005) are unchanged.
> That the 5% rule still applies to the typed-in sizes is reading R-34 (Q-050
> said so only for a failed camera test; Q-146 does not say), proposed in
> PQ-147. Q-146 replaces the measuring-test answers Q-082 (pass line), Q-083
> (who runs it) and Q-124 (how the pass line counts), and the trigger of
> Q-116 (a decision record when SPIKE-001 reports) will never come; whether
> komy still wants a decision record is PQ-150. Changed: feature coverage,
> country applicability, target process step 5, the exceptions rows on
> measuring, R-08 (later answers column only), R-15, new reading R-34,
> BR-010, FR-004, FR-008, FR-013, NFR-005, RISK-017 (restated: the camera
> part is gone, the risk of typed-in sizes stays open), VER-012 and VER-039.
> Nothing is removed.
> Rework pass for review requirements-013 (F-055 to F-057): RISK-017 stays
> open with "Residual: yes" for the risk-owner (F-055); BR-010, FR-013 and
> NFR-005 name the assumptions they rely on (listers measure honestly and
> correctly; a renter brings a tape measure to check), and the after-launch
> sample re-measurement is open (PQ-148); the 5% rule on typed-in sizes is
> reading R-34 (F-056, PQ-147); the replaced measuring-test answers are
> named here and in the brief, and SRC-040 is added to the source register
> (F-057).
> Amendment after the owner-approved reopening Q-099 (SRC-034): komy's
> design-stage answers Q-088 to Q-090, Q-092, Q-093 and Q-095 (SRC-032) and
> Q-097 and Q-098 (SRC-034) are applied where they set or change a money,
> strike or time-limit outcome of a hold: E15 now covers the removal of the
> agent or caretaker who listed; E16 is split into (a) payment not confirmed
> in 10 minutes, (b) payment reversed during a hold and (c) an outage, which
> moves deadlines; the new row E24 (the design's "TR") covers a tour removed
> during a hold; E20 covers a mismatch alert not decided in 24 hours; landlord
> money from a row decided by check-in records waits 24 hours; a check-in made
> without signal counts if it arrives within 24 hours. Changed: "Hold end
> states" and its exceptions rows, BR-001, BR-007, BR-008, FR-003, FR-021,
> FR-025, FR-029, FR-031, NFR-001, CON-007 and the checks that test them;
> new: NFR-011 to NFR-013 (Q-095 targets), CON-008 (Q-096, Android first)
> and VER-057 to VER-060. Two readings this needed (R-32, R-33) were
> proposed in PQ-100 and confirmed by komy in Q-100 (SRC-035).
> Scope of the amendment (review requirements-007, F-046): Q-099 (SRC-034)
> reopened the baseline for "a small amendment adding the Q-092, Q-093 and
> Q-097 rows". This draft also takes in Q-088, Q-089, Q-090, Q-095, Q-096
> and Q-098, which komy approved as design-stage (Gate 4) questions
> (SRC-032, SRC-034), so it is wider than Q-099 named. It also changes two
> outcomes komy approved in v008: the landlord's money in E5 and E13 is now
> paid 24 hours after the row is recorded instead of when it is recorded
> (Q-090), and an unpaid listing's 6-month deletion clock now starts when
> the 7-day grace ends instead of when it stops being paid for (Q-098). No
> recorded answer shows komy agreeing to the wider scope as such; komy
> re-approves with it stated here and in the brief.
> Rework pass for review requirements-007 (F-042 to F-047): the brief and
> these nodes are brought in line with the amendment; the effect of a
> check-in made without signal that arrives after E5 or E7 was recorded
> (F-043) is komy's answer to Q-101, option A (SRC-035): E5 and E7 are not
> final, and no money or strike moves, until the 24-hour window closes
> (rule 4, rule 9, E5, E7, FR-029, R-32). komy set NFR-012's pass share and
> "typical 4G" in Q-102 (SRC-035).
> Rework pass for review requirements-008 (F-048, F-049): the brief now
> states Q-100 to Q-102 as answered (SRC-035). komy answered Q-103 (SRC-036;
> receipt user-turn:2026-12-24/Approve all (no-show wait answers, keep
> approach)): during the 24-hour wait before E5 or E7 is final the home
> stays held for the renter, and a late check-in that shows both people were
> there makes the viewing count as done, so the hold carries on as a normal
> viewed hold (rule 4, rule 9, E5, E7, owner time limits, BR-008, FR-029,
> CON-007, R-32, VER-044, VER-056).
> Amendment after the second owner-approved reopening Q-114 (SRC-039;
> receipt user-turn:2026-12-24/Approve all (six design recommendations)):
> komy's design-stage answers Q-109 to Q-113 are applied only where they set
> an outcome or a limit. Added to the hold extensions (rule 3): the home held
> while the support team decides a disagreement about E5 or E7 raised before
> the no-show wait ends; for a hold still running, the hold ends 3 hours
> after support finds both were present (C24); a hold whose facts are lost
> in a restore, held while the
> disagreement the app opens for it is decided, or E20 at 48 hours (C25).
> Also: a report made during the no-show wait is checked after the no-show
> facts are settled (Q-109); only a payment provider that extends the
> holding time on instruction may be chosen (Q-110, CON-004); support limits
> count every day including weekends (Q-111); keeping periods for the data
> kinds FR-025 did not name, with the lawyer to confirm (h) before real data
> (Q-112); a payout due while a payout number change waits goes on time to
> the landlord's previous verified number (Q-113 C26). Changed: owner time
> limits, rules 3, 10 and 11, rows E5, E7, E20 and E22, FR-020, FR-021,
> FR-025, NFR-001, NFR-007, NFR-009, CON-004, CON-007, RISK-019, RISK-020,
> VER-019, VER-020, VER-041, VER-048, VER-052, VER-054, VER-056 and PQ-80.
> Rework pass for review requirements-005 (F-032 to F-039): as komy decided
> in Q-078, "Hold end states" now states komy's outcome for each situation
> (who gets the fee, whether the renter is refunded, who gets strikes) and
> komy's time limits as requirements, and marks the timing mechanics as
> design inputs; the design must define the hold as a state flow covering
> every timer combination, bound by those outcomes, with an automated test
> for each path (CON-007, RISK-020, VER-056). F-032, F-034 and F-038 apply
> Q-079 (rules 10, 13, 14; R-30, R-31). F-033, F-035, F-036 and F-037 are
> timing corners carried to design in PQ-80 (non-blocking), with the
> FR-029 oracle conflict of F-036 fixed here.
> Rework pass for review requirements-004 (F-026 to F-031): as komy decided
> in Q-075, every hold, viewing, signing and fee outcome is now one ordered
> table in "Hold end states", and the requirements and verifications point
> to it instead of restating it. Q-074 is applied there. The cases no answer
> covered were asked as Q-076 and the readings the table needed as Q-077;
> both are answered and applied (SRC-023).
> Rework pass for review requirements-003 (F-020 to F-025): komy's answers to
> Q-065 to Q-067 are applied (SRC-019); the gaps they left were asked as
> Q-069 and Q-070 and are applied (SRC-020), and the gaps those left were
> asked as Q-071 and Q-072 and are applied (SRC-021); the small gaps left
> after that were proposed as PQ-73, since recorded and answered as Q-073
> (SRC-022).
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
| Same features and fee rules (16 kept in Q-018, 15 since Q-146 dropped item 11) | yes (Q-018, Q-005, Q-017, Q-146) | yes (Q-022, Q-146) |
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
(Q-018), then dropped camera measuring, item 11, and kept the other 15 with
sizes measured by hand (Q-146). Each kept feature maps to a requirement:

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
| 11 | Room sizes from video | dropped by komy (Q-146); every size is measured by tape and typed in instead (the "added" row, FR-013) |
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
   many homes (FR-003, Q-034); amounts and any tiers Q-030; an unpaid
   subscription has 7 days' grace (Q-093). If it lapses, a hold and signing days
   already running carry on to their end, and the home takes no new
   reservations (Q-066).
4. When an agent or caretaker lists, the landlord also has their own account
   with phone and ID, and approves each listing in the app before it goes
   live (FR-028, Q-040); that approval also counts as the landlord's
   agreement to the ownership proof the agent or caretaker uploaded (Q-049).
5. The app guides the lister through registering the home (FR-004): filming
   a tour of 3 to 8 minutes inside the app only, or up to 12 minutes for a
   home with more than 4 bedrooms, stamped with date and location (FR-005,
   NFR-002, Q-050), following the show-me checklist (FR-006); the floor area
   of every room, the bathrooms and the balcony in square metres, measured
   by tape, typed in and labelled "measured by hand" (FR-008, FR-013,
   NFR-005, Q-048, Q-050, Q-146); a street and neighbourhood clip (FR-007);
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
10. The renter requests a viewing time in the app and the lister (the
    landlord, or the agent or caretaker who listed the home, Q-059) answers
    it in the app, under rule 8 of "Hold end states" below (the 24-hour
    mark, 12 hours to answer, asking again, a second offer); at the viewing
    the renter checks in with the phone's location, and the lister taps
    "I'm here" with the phone's location, under rule 9 (FR-029, Q-057).
11. At the in-person viewing, the renter checks that the home matches its
    tour, measurements and facts, and records the result in the app; renters
    who do the check earn rewards (FR-010, Q-019).
12. The hold ends in exactly one row of the "Hold end states" table below,
    which says who gets the fee and when, who gets a strike and how many,
    and when the hold ends; when two rows could apply, the higher row wins
    (Q-075; FR-020, FR-021, FR-031). The fee goes only to the landlord,
    never to an agent or caretaker, and counts toward the first rent
    (Q-040); refunds are sent within 3 days (NFR-006). The app support team
    settles disagreements (Q-020) within the limits in rule 11 of that
    section. Strikes expire after 12 months; 3 strikes and the person is
    removed; forged documents mean removal at once (FR-031, Q-039, Q-042,
    Q-052).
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
| Home is occupied when filmed | film only when the tenant is not there, after the tenant confirmed permission in the app with a code sent to their phone; no occupied home is listed before that (FR-035, Q-014, Q-049) | live viewings of occupied homes and neighbours in street clips (Q-036); how a tenant withdraws, how long the permission record is kept (Q-055); a hold on a home whose tour is removed ends in E24 (Q-092) |
| Tenant withdraws filming permission | tour removed within 24 hours; home filmed again when empty (FR-035, Q-049); a hold running on the home ends in E24 (Q-092) | see the row above (Q-055) |
| Home does not match at the viewing | renter raises a mismatch alert; listing shows "under review" and new reservations pause; support checks within 24 hours; confirmed: the hold ends in row E10 of "Hold end states" and the listing is hidden until corrected with a new tour; rejected: row E11; false report: renter loses reward points (FR-022, FR-031, Q-042, Q-044, Q-052) | none |
| Renter or support team reports that the landlord rented the home to someone else | rules 10 and 13 of "Hold end states" and rows E8, E9, E18, E19, E20 and E22 (Q-066, Q-070, Q-072, Q-074, Q-076, Q-079) | timing corners carried to design (PQ-80) |
| Lister disputes the renter's mismatch report | the app support team decides within 24 hours (Q-020, Q-042, NFR-007) | none |
| Other disagreement over a hold outcome (for example, a party says the other's check-in or "I'm here" record is wrong) | until a disagreement is raised, the check-in records decide the end state (FR-029, Q-057); either party may raise it, and the app support team decides within 48 hours (Q-020, Q-045, NFR-009) | none |
| Neither renter nor lister checks in within 30 minutes of a confirmed viewing time | R-22, confirmed by komy (Q-062, SRC-017): E5 applies; the landlord keeps the fee | none |
| The support team does not decide a disagreement in time | the renter is refunded (Q-045, NFR-009); this also covers a mismatch alert not decided in 24 hours (E20, Q-092, SRC-032) | none |
| Registration approver away | one named backup person may approve registrations and open IDs (FR-024, NFR-003, Q-045); registrations are decided within 2 working days (NFR-008) | who the people are (Q-012); RISK-011 |
| App support team unavailable | the time limits above apply; a missed limit on a disagreement refunds the renter (Q-045) | staffing (Q-012) |
| Home cannot be covered in a tour of at most 8 minutes | a home with more than 4 bedrooms may use a tour of up to 12 minutes (NFR-002, Q-050) | none |
| An area's size is missing when the lister submits | the app does not measure with the camera (Q-146); every size is measured by tape and typed in, labelled "measured by hand" (FR-013, Q-050, Q-146); submit is refused, naming the area whose size is missing (FR-004) | whether an agent or caretaker who registers the home types it in (reading R-15, Q-055) |
| Lister's phone cannot film in the app, or upload fails on a weak signal | in-app-only filming kept (Q-018 item 1); such a lister cannot finish the listing; an upload cut by a lost signal resumes when signal returns (NFR-013, Q-095) | none |
| Camera measuring (the Gate 3 measurement spike) | no longer applies: komy dropped camera measuring, so the spike is not run, hand measurement is the normal method (Q-050, Q-146); by reading R-34 the 5% rule applies to the typed-in sizes; the measuring-test answers Q-082, Q-083 and Q-124 are replaced and Q-116's trigger will never come | R-34 (PQ-147); whether a decision record is still wanted for Q-116 (PQ-150); typed-in sizes may be wrong or inflated (RISK-017, open) |
| Renter's payment fails or is reversed | not confirmed within 10 minutes: shown as failed, no hold starts, and a confirmation that arrives later is refunded automatically (E16 (a)); reversed during a hold: the hold ends with no strike and the support team checks the reversal (E16 (b), Q-093, Q-098) | none |
| Payment provider or the app is down during a hold | every hold deadline that falls inside the outage moves later by the outage's length (E16 (c), Q-093) | none |
| A floor area is more than 5% off the real size (the 5% is a share of the tape-measured floor area, Q-060) | counts as a mismatch; shown with photos of a tape measure along the length and width; odd-shaped rooms are measured on their main rectangle, with a note (NFR-005, Q-023, Q-048) | none |
| Subscription not paid | after 7 days' grace (Q-093) the listing stops being shown; deleted 6 months after the grace ends (Q-038, Q-098); a hold or signing days already running on one of its homes carry on to their end under "Hold end states", and the home takes no new reservations (Q-066, SRC-019; rule 12) | none |
| A landlord, agent or caretaker gets 3 strikes within 12 months | removed; cannot sign up again with the same ID, enforced by a scrambled marker of the ID number kept 5 years (FR-025, Q-058); a home on hold whose landlord, or whose listing agent or caretaker, is removed is refunded in full (E15, FR-031, Q-039, Q-042, Q-044, Q-052, Q-092) | none |
| Forged documents found | removal at once, decided by the registration approver and checked by the backup person (FR-031, Q-052) | none |
| Confirmed mismatches reach 1 per 20 in-person viewings in a month in one country | if the country had at least 20 in-person viewings that month, new listings in that country pause while komy reviews; below 20, no pause and each mismatch is reviewed one by one; strikes still apply (FR-034, Q-047, Q-060) | none |
| Renter's tenancy is not renewed and the home becomes available again | open | available-again feature (Q-043) |
| Someone asks to see, correct or delete their personal data | the app support team handles it within 14 days (NFR-010, Q-049); the legal time limit is for a lawyer to confirm (CON-006, Q-015) | Q-015 |
| False or abusive past-tenant review | open | Q-026 |
| Personal-data breach | Kenya: 72-hour notice, unconfirmed (SRC-008) | Q-015, RN-05 |

## Hold end states
This section is the single place that says how a reservation hold, a
viewing, the signing days and the fee can end (komy's decision Q-075,
SRC-022). Every other node points here instead of restating these rules,
so they cannot drift apart (review findings F-026, F-029, F-030). The row
ids E1 to E23 are kept so that past answers and findings still point to the
right case; E24 is new (Q-092).

What is a requirement here and what is a design input (komy's decision
Q-078, SRC-024):

- **Requirement (binding outcome).** For each situation: who gets the fee,
  whether the renter is refunded, who gets strikes and how many, and komy's
  stated time limits (the "Owner time limits" table below). The design may
  not change any of these.
- **Design input (timing mechanics).** How the timers run together: which
  one decides when two overlap, what happens at or near the hold end, how
  extensions combine, and the exact moment each outcome is recorded. These
  are marked "design input" below. They record komy's answers and confirmed
  readings, which the design starts from and must honour; the design stage
  defines the hold as a step-by-step state flow covering every combination
  of the timers, bound by the outcomes, with an automated test for each path
  (CON-007, VER-056). Where the design finds a combination no outcome covers,
  or where honouring a design input would change an outcome, it goes back to
  komy (RISK-020, PQ-80). The timing corners found in reviews 004 and
  005 are listed in PQ-80; komy has since settled corners 3 and 5 (Q-088,
  Q-089) and accepted the design's answers to the others (Q-091), SRC-032.

No owner answer or confirmed reading is removed. No outcome komy set is
changed, except as komy decided in Q-079 (SRC-024) and, in the
amendment, in Q-090 and Q-098 (below). Q-079: renter cancel (E2) and
refusing the contract (E3) apply only before a match; a false report costs
the renter only when the renter made it (E19, rule 13); caretakers carry the
same report duty and strike as agents (rule 10, E9 (b)). The amendment
after Q-099 (SRC-034) adds komy's later outcomes and changes two earlier
ones: the landlord's money in E5 and E13 now waits 24 hours after the row
is recorded (Q-090; in v008 it was paid when the row was recorded), and an
unpaid listing's deletion clock now starts at the end of the 7-day grace
(Q-098; in v008, when it stopped being paid for). It is also wider than
Q-099 named, which was the Q-092, Q-093 and Q-097 rows only (see the note
at the top of this file). What it adds: E15 also when the listing agent or caretaker is removed
(Q-092); E16 (a), (b) and (c) (Q-093, Q-098); E24, a tour removed during a
hold (Q-092, Q-097); E20 also for a mismatch alert (Q-092, R-20); the
24-hour wait for landlord money in E5 and E13 (Q-090); a check-in made
without signal (rule 9, Q-095, Q-097); the lister asked at once on a report
(Q-088); and E1 during an open report (Q-089). The design calls E24 "TR".

Owner time limits (requirement; each as stated in komy's answers):

| Limit | Value | Counts from | Source answers |
| --- | --- | --- | --- |
| Hold | 3 days (72 hours) | payment confirmed | Q-017 |
| Lister answers a viewing request (confirm or offer a different time) | 12 hours | the renter's request (R-10) | Q-044 (e), Q-051, Q-069 |
| Renter's viewing request deadline (the "24-hour mark") | at least 24 hours before the hold ends | the hold end | Q-065, Q-074 (point 4) |
| Lister offers a second time after the renter turns down the first | 12 hours | the first refusal | Q-069, Q-071 |
| Hold extension after the renter turns down the first offered time | 24 hours, once per hold | the hold end | Q-071, R-25 |
| Check-in window at a viewing | 30 minutes of the confirmed time | the confirmed viewing time | Q-057 |
| Signing days after a match | 5 days | the match | Q-054 |
| Payment confirmed by the payment provider, or no hold starts | 10 minutes | the renter paying | Q-093 |
| Lister answers a report of renting elsewhere | 48 hours | being asked; the app asks the lister automatically the moment the report is made, so in practice from the report | Q-074 (point 2), Q-088 |
| Support team decides a report of renting elsewhere | 3 days | the report | Q-072, Q-074 (point 2) |
| Support team decides a mismatch alert | 24 hours | the alert | Q-042 |
| Support team decides any other disagreement | 48 hours | the disagreement being raised | Q-045 |
| Refund sent | 3 days | the outcome being recorded; for E7, the moment E7 becomes final, when the 24-hour wait for check-ins made without signal closes, since no refund happens before it (Q-101, rule 4) | Q-020, Q-101 |
| Landlord money from a row decided by check-in records (E5, E13) | waits 24 hours, so a disagreement can still change it | the row being recorded | Q-090 |
| A check-in or "I'm here" made without signal reaches the server | 24 hours (it must also carry the in-person code) | the close of the 30-minute check-in window (reading R-32, confirmed in Q-100); E5 and E7 are not final until it ends (Q-101), and the home stays held for the renter until then; a late record showing both were there makes the viewing count as done (Q-103) | Q-095, Q-097, Q-100, Q-101, Q-103 |
| Hold after the support team finds both were present, for a hold still running at that decision (design corner C24; a hold that has already ended is never restarted) | the hold ends 3 hours after support finds both were present (the normal hold end stands when later, rule 3) | the support team's decision | Q-113, Q-114 |
| Lister subscription grace | 7 days | the unpaid due date | Q-093 |
| Deletion of an unpaid listing's data | 6 months | the end of the 7-day grace | Q-038, Q-098 |

Every deadline in this table that is running for a hold and falls inside an
outage of the app or the payment service moves later by the outage's length
(E16 (c), Q-093). What counts as an outage, and how it is measured, is design
input. The support team's limits in this table (24 hours, 48 hours, 3 days)
count elapsed time every day, weekends and nights included; a limit missed
ends in E20 (Q-111, SRC-039).

Rules for reading the table (each marked outcome, design input, or both):

1. Outcome. The fee is held by a licensed payment provider, not the app, until a row
   ends the hold (CON-004, Q-039). It is paid only to the landlord's own
   account, never to an agent or caretaker, and counts toward the first rent
   (Q-017, Q-040). "Refund" always means a full refund, sent within 3 days of
   the row being recorded (Q-020, NFR-006). In E16 (b) the reversal itself
   gives the renter the fee back, so the renter gets it back once and the
   landlord gets nothing (Q-093).
2. Design input. Each row is of one kind. An "ends" row ends the hold. An "extends" row
   only moves the time the hold ends; it never ends a hold and never competes
   with an "ends" row. A "no hold" row, only E16 (a), says when no hold
   starts at all (payment not confirmed within 10 minutes, Q-093); it neither
   ends nor extends a hold and never competes with the other rows.
3. Outcome for the 3 days; design input for how extensions move and combine.
   The hold end time is 3 days (72 hours) after payment is confirmed, moved
   only by the "extends" rows E11, E14 (a), E16 (c), E21, E22 and E23 (Q-017,
   Q-044, Q-056, Q-071, Q-072, Q-093) and by the 24-hour no-show wait of
   rule 4: while E5 or E7 is not yet final, which is until 24 hours after
   the 30-minute check-in window closes, the home stays held for the renter,
   also past the 72-hour end (Q-101, Q-103, SRC-036; review finding F-050).
   This wait counts as an extension for every "only" list of what moves the
   hold end. Three more extensions, also counted in every such list (Q-113,
   Q-114, SRC-039): (i) the home stays held for the renter while the
   support team decides a disagreement about E5 or E7 raised before the
   no-show wait ends, within 48 hours or E20 (rule 11); (ii) for a hold
   still running when the support team finds both were present, the hold
   ends 3 hours after support finds both were present, so the renter can
   still record a verdict (design corner C24); a hold that has already
   ended is never restarted; (iii) the home stays held for the renter while
   the support team decides the disagreement the app opens for a hold whose
   facts cannot be proved after a restore (design corner C25), within 48
   hours or E20, which refunds the renter with no strike. Only these
   disputes hold the home: a dispute about any other record (rule 9, FR-029)
   does not hold it. A hold is still running in (ii) when the decision is
   made during the no-show wait or under (i). (ii) uses komy's Q-113
   wording; the PQ-113 (a) text komy approved (05-data-and-risk) adds that
   the normal hold end stands when it is later, so C24 never shortens a
   hold. A "both present" decision made after the hold ended (for example
   during the 24-hour wait for landlord money in E5 or E13, Q-090) starts no
   new hold; rule 11 and that wait settle its money outcome. An "ends" row
   can end the hold earlier. How two or
   more extensions, these included, combine in one hold is design input
   (CON-007, PQ-80).
4. Outcome: each hold has one outcome, and one hold gives each person at most
   the strikes of one row (this is how E8 and E17 (a), which have the same
   outcome, never both give a strike, Q-066); no later fact changes the fee
   or the strikes of a hold that has ended, except that fraud found behind a
   tour removed during a hold adds the E24 strike when it is found, also
   after the hold ended, while the refund stands (Q-092, Q-097). Design input: the hold ends at
   the first moment the trigger facts of an "ends" row are complete.
   Outcome (Q-101, option A, SRC-035; review finding F-043): a check-in or
   "I'm here" made without signal may reach the server up to 24 hours after
   the check-in window closes (rule 9). E5 and E7 are not final, and no
   refund, landlord payment or strike happens, until that 24-hour window
   closes; a check-in made without signal that arrives within it still
   decides which row applies. This is a second exception to "no later fact
   changes" above.
   Outcome (Q-103, SRC-036; receipt user-turn:2026-12-24/Approve all
   (no-show wait answers, keep approach); review finding F-049): during that
   24-hour wait the home stays held for the renter and no one else can
   reserve it, so a home is never held for two renters at once. If a late
   check-in or "I'm here" shows that both people were there, the viewing
   counts as done, E5 and E7 do not apply, and the hold carries on as a
   normal viewed hold under the other rows (for example E1, E10 or E13).
   Because no refund happens before the wait closes (Q-101), the 3 days for
   an E7 refund (rule 1) count from the moment E7 becomes final, when the
   wait closes. Design input (CON-007, PQ-80): when the 3-day hold end falls
   inside the wait and a late record then shows both were there, how long
   the viewed hold carries on for the renter's verdict; a double hold is not
   an allowed outcome.
5. Design input, bound by the outcomes. When the facts of two or more "ends"
   rows are complete at the same moment, or one set of facts fits two rows,
   the higher row in the table wins (Q-075). The table order is the draft
   precedence the design starts from. Orders an owner answer fixes are
   binding outcomes: E15 first (Q-044 (f)), E20 above the row in dispute
   (Q-045), "whichever happened first decides" for E18 and E9 against E6 and
   E7 (Q-074 point 1), E6 and E14 (b) above E2 (Q-044 (d), (e)). Where no
   answer ranks two rows, the order is reading R-26, a design input.
6. Outcome; design input for how "first" is timed. A landlord who rents the home to someone else before a match, and a
   missed viewing step: whichever happened first decides; renting elsewhere
   first means no strike, a missed step first means a strike, and the
   renter is refunded either way (Q-074 point 1). Rows E18 and E9 carry this
   rule, as read in R-27; R-27 (a) and (c) say how "first" is timed and are
   design inputs.
7. Outcome. "Lister" means the landlord when the landlord listed the home, or the
   agent or caretaker who listed it; that person confirms or offers viewing
   times and attends (Q-059). The landlord still approves the listing, signs
   the contract and receives the fee (Q-059). When the landlord listed the
   home, landlord and lister are one person, so a row that strikes "the
   lister and the landlord" gives that person one strike, not two (Q-064,
   Q-067).
8. Viewing requests. Outcome: the time limits and the change-of-mind and
   refund outcomes below. Design input: what the app offers and does near
   the 24-hour mark and the hold end (PQ-80). The renter must ask for a viewing at least 24 hours
   before the hold ends ("the 24-hour mark") and only for a time before the
   hold ends; a later request is not booked (Q-065). The lister answers each
   request within 12 hours of it (R-10, confirmed Q-051) by confirming the
   time or by offering a different time inside the hold; either counts as
   answering (Q-069). A time the renter accepts is the confirmed viewing
   time. When a request goes 12 hours without an answer, the renter may
   cancel (E6 (a)) or, only before the 24-hour mark, ask again; asking again
   is a new request with its own 12 hours; asking after the mark is change
   of mind (E12 (d)) (Q-044 (e), Q-074 point 4). When the renter turns down
   the first offered time, the lister has 12 hours to offer a second time
   (Q-069, Q-071); reading R-25, confirmed by komy (Q-077, SRC-023): that
   second time must fall inside the hold as extended by E21.
9. Presence at a viewing. Outcome: the 30-minute window and what the records
   decide. Design input: how late in the hold a viewing may be confirmed so
   that the check-in window and the renter's verdict fit (F-033, PQ-80).
   Presence is recorded by check-in: the renter checks in with
   the phone's location and the lister taps "I'm here" with the phone's
   location; a check-in counts only if made within 30 minutes of the
   confirmed viewing time (Q-057). A check-in or "I'm here" made without
   signal counts if it is sent later with the in-person code (Q-095) and reaches the server within 24 hours (Q-097; counted from the
   close of the check-in window, reading R-32, confirmed in Q-100). These records decide E5, E7
   and E13 by default; either party may raise a disagreement (Q-057), and the
   landlord's money in E5 and E13 waits 24 hours after the row is recorded so
   that a disagreement can still change it (Q-090). E5 and E7 are not final,
   and no money or strike moves, until the 24-hour window for check-ins made
   without signal closes, so one that arrives within it can still change the
   row (Q-101, option A, SRC-035; rule 4). During that wait the home stays
   held for the renter, and a late record that shows both people were there
   makes the viewing count as done, so the hold carries on as a normal
   viewed hold (Q-103, SRC-036; receipt user-turn:2026-12-24/Approve all
   (no-show wait answers, keep approach); rule 4).
10. Reports of renting elsewhere. Outcome: who must answer, the limits, and
    the outcome of each kind of report. Design input: by when the support
    team must ask the lister (F-035, settled by Q-088: the app asks the
    lister automatically the moment the report is made, so the 48 hours
    start at once), and which rows can end the hold while a report is open
    (R-27 (d), F-037) (PQ-80). The app learns that the landlord rented
    the home to someone else when the landlord marks it rented in the app,
    or when the renter or the support team reports it (Q-066). A report
    names the reservation and says what happened (Q-070). It pauses the home
    at once for new reservations, while the current renter's hold stays in
    place during the check (Q-072, row E22). Whoever listed the home,
    landlord, agent or caretaker, must answer the support team within 48 hours of being
    asked (Q-074 point 2; the caretaker by Q-079, SRC-024); no answer means the report counts as true; the support team
    decides within 3 days of the report (Q-074 point 2). Q-072 had recorded
    the 48 hours as "the time to raise a disagreement"; Q-074 point 2 sets
    them as the time the lister has to answer once asked. A report the
    renter made that is proven false means the renter gets no refund and the
    hold ends with the fee to the landlord, as a change of mind (Q-076, E19);
    this applies only to reports the renter made (Q-079); a report the
    support team made and then finds false follows rule 13. The support team can remove
    repeat false reporters (Q-074 point 3; "repeat" is read in R-29). While a
    report is open, only E15, E20 and the report's own outcome rows (E8, E9
    (b) to (d), E18, E19) can end the hold (reading R-27 (d), a design input),
    with three additions set by owner answers: E16 (b) and E24, which end a
    hold at any time during it (Q-092, Q-093); and E1: when both sides
    complete signing while the report is checked, the deal is complete and
    the report is closed (Q-089, outcome). Outcome (Q-109, SRC-039): a
    report made during the 24-hour no-show wait is checked after the
    no-show facts are settled. When E5 or E7 becomes final, it ends the hold
    with its own fee and strikes whatever the report says (E5: fee to the
    landlord, no strike; E7: full refund and the E7 strikes), and the report
    has no further effect on that hold; when the facts show both people were
    there, the report is checked under this rule as usual.
11. Disagreements. Outcome. The app support team settles them (Q-020): a mismatch
    alert within 24 hours (Q-042, NFR-007), a report of renting elsewhere
    within 3 days of the report (Q-072, Q-074), any other disagreement within
    48 hours (Q-045, NFR-009). Its decision says which row's facts are true.
    A disagreement not decided in time ends in E20 (Q-045), and so does a
    mismatch alert not decided within 24 hours (Q-092, R-20). These limits
    count elapsed time every day, weekends and nights included (Q-111). A
    hold whose facts cannot be proved after a restore gets a disagreement
    opened by the app itself, decided within 48 hours or ended in E20 (Q-113
    C25, rule 3).
12. Outcome. Subscription lapse: an unpaid subscription has 7 days' grace
    (Q-093); when the grace ends, its listings stop being shown and the
    6-month deletion clock for an unrented listing starts (Q-038, Q-098). A
    hold or signing days already running carry on under this table to their
    end, and the home takes no new reservations (Q-066).
13. Outcome (Q-079, SRC-024; reading R-31). A report of renting elsewhere
    that the support team made and then finds false does not cost the
    renter: E19 does not apply, no one gets a strike from the report, and
    the hold carries on under the other rows of this table, so the renter's
    fee goes as that row says. How the time the report was open affects the
    hold end is design input (PQ-80).
14. Outcome (Q-079, SRC-024; reading R-30). Renter cancel (E2) and refusing
    the contract terms shown before paying (E3) pay the landlord only before
    a match. After a match the existing rules apply: a renter who cancels or
    refuses the contract after a match is a renter who has not signed, so at
    the end of the 5 signing days the hold ends in E17 (b) (fee to the
    landlord) if the landlord has signed, or E17 (c) (refund) if not, unless
    a higher after-match row (E15, E1, E20, E8, E19) ends it first. Whether
    the app may end such a hold before the 5 days end, with the same
    outcome, is design input (PQ-80).

Columns: "Situation", "Fee goes to" (which also says whether the renter is
refunded), "Strikes" and "Owner time limits" are requirements (komy's
outcomes and limits). "Draft order" and "Hold ends" are design inputs
(rule 5, CON-007): they record owner answers and confirmed readings the
design starts from and must honour, but the exact timing and the precedence
between overlapping timers are settled and tested in the design's state
flow. "Open and design-input notes" names the open question or the timing
corner (PQ-80) for that row.

| Draft order (design input) | Row | Kind | Situation (trigger facts) | Fee goes to | Strikes | Owner time limits | Hold ends (design input) | Source answers | Open and design-input notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 (fixed by Q-044 (f)) | E15 | ends | The landlord, or the agent or caretaker who listed the home, is removed (3 strikes, forged documents, or the fraud rule after E24) while the home is on hold | renter: refund | none from this row | none | at the removal | Q-044 (f), Q-052, Q-092, Q-097 | none (the agent and caretaker case is settled by Q-092) |
| not ranked by an owner answer (design input, rule 5) | E16 (b) | ends | The renter's payment is reversed during the hold | renter: gets the fee back through the reversal itself, once (rule 1); landlord: nothing | none; the support team checks every reversed payment (Q-098) | none | when the reversal is known (design input) | Q-093, Q-098 | what the support check covers and by when is not stated in the answers (design input); it changes neither fee nor strikes |
| not ranked by an owner answer (design input, rule 5) | E24 | ends | The home's tour is removed while the home is on hold (for example after the tenant withdraws filming permission, FR-035) | renter: refund, which stands even if fraud is found later | none, unless fraud is found behind the removal: then 1 to whoever listed the home (landlord, agent or caretaker), added when the fraud is found (rule 4, reading R-33), and the fraud rule still lets the registration approver remove that person at once (E15) | none | at the removal | Q-092, Q-097, Q-052 | the design calls this row "TR"; by when fraud must be found is not stated (design input) |
| 2 | E1 | ends | The renter checked in and recorded a match, and landlord and renter have both signed the contract in the app within 5 days of the match | landlord, directly, counted toward the first rent, when the second signature is recorded | none | 5 signing days | at the second signature | Q-017, Q-039, Q-040, Q-044 (g), Q-051 (R-13), Q-054, Q-089 | both signatures completed while a report of renting elsewhere is checked: E1, and the report is closed (Q-089; settles F-037 for E1) |
| 3 (fixed by Q-045) | E20 | ends | A disagreement over a hold outcome was raised and the support team did not decide it in time: 24 hours for a mismatch alert, 48 hours for any other disagreement, 3 days from the report for a report of renting elsewhere; this includes a disagreement the app opens itself for a hold whose facts cannot be proved after a restore (C25, rule 11) | renter: refund | none (Q-045 names only the refund) | 24 hours; 48 hours; 3 days from the report; elapsed time every day, weekends included (Q-111) | when the time limit passes | Q-020, Q-045, Q-072, Q-074 (point 2), Q-092 (R-20), Q-111, Q-113 | the lister is asked at the report moment (Q-088), so the lister's 48 hours end inside the 3 days (F-035 settled) |
| 4 | E10 | ends | The support team confirms a mismatch alert the renter raised | renter: refund | landlord: 1; the agent or caretaker who listed the home: 1 | support decides within 24 hours | at the confirmation | Q-020, Q-042, Q-052 | none |
| 5 (fixed by Q-074 point 1) | E18 | ends | Before a match, the landlord rented the home to someone else (marked rented in the app, or a report that counts as true or that the lister admits) after a missed viewing step: at that time, the renter's latest viewing request had gone more than 12 hours without an answer (rule 8) | renter: refund | as in E6: when an agent or caretaker listed the home, 1 to them and 1 to the landlord; when the landlord listed it, 1 to the landlord | 12 hours to answer a request; 48 hours to answer a report; 3 days to decide | at the marking, or when the report counts as true or is admitted | Q-074 (point 1), Q-059, Q-062 (R-21), Q-064, Q-067, Q-079 (caretaker) | readings R-27 (a) to (c); R-27 (a) and (c) (how "first" is timed) are design inputs (PQ-80) |
| 6 | E8 | ends | After the renter recorded a match, the landlord refuses to rent, including renting the home to someone else during the signing days, known from the landlord marking it rented or from a report that counts as true or that the lister admits (backing out) | renter: refund | landlord: 1 | 5 signing days; 48 hours to answer a report; 3 days to decide | at the refusal or marking, or when the report counts as true or is admitted | Q-039, Q-066, Q-072, Q-074 (points 2 and 3), Q-079 (caretaker) | a report the renter made found false: E19; one the support team made found false: rule 13 |
| 7 | E17 (a) | ends | 5 days after the match, the renter has signed the contract and the landlord has not | renter: refund | landlord: 1 | 5 signing days | when the 5 days end | Q-044 (g), Q-054, Q-056 | none |
| 8 | E9 (b) | ends | Before a match, a report of renting elsewhere was made with no missed viewing step before it (see E18), and the lister (landlord, agent or caretaker) did not answer the support team within 48 hours of being asked, so the report counts as true | renter: refund | when an agent or caretaker listed the home, 1 to them and 1 to the landlord; when the landlord listed it, 1 to the landlord | 48 hours from being asked, which is the report moment (Q-088); 3 days from the report | when those 48 hours end | Q-072, Q-074 (points 1 and 2), Q-076, Q-079 (caretaker), Q-088 | none (F-035 settled by Q-088) |
| 9 | E9 (c) | ends | Before a match, a report of renting elsewhere with no missed viewing step before it: the lister disputed it and the support team found it true | renter: refund | landlord: 1 | 48 hours to answer; 3 days to decide | at the support team's decision | Q-073, Q-074 (points 1 and 3) | none |
| 10 | E9 (d) | ends | Before a match, a report of renting elsewhere with no missed viewing step before it: the lister answered within 48 hours and agrees the home was rented to someone else | renter: refund | none | 48 hours to answer; 3 days to decide | at the support team's decision | Q-066, Q-072, Q-074 (point 1), Q-076 | none |
| 11 | E9 (a) | ends | Before a match, the landlord marks the home rented to someone else in the app, with no missed viewing step before it (see E18) | renter: refund | none | none | at the marking | Q-066, Q-074 (point 1) | none |
| 12 | E7 | ends | The renter checked in within 30 minutes of the confirmed time and the lister did not tap "I'm here" within those 30 minutes (lister absent) | renter: refund, within 3 days of the row becoming final (rule 4) | when an agent or caretaker listed the home, 1 to them and 1 to the landlord (R-21); when the landlord listed it, 1 to the landlord | 30-minute check-in window; 24-hour wait for an "I'm here" made without signal | when the 24-hour wait for an "I'm here" made without signal closes, 24 hours after the 30-minute check-in window; the home stays held for the renter until then (Q-103); if a disagreement was raised before then, at the later of that and the support team's decision that this row's facts are true (rule 3); a report made during the wait does not change this row (Q-109, rule 10) | Q-039, Q-057, Q-059, Q-062 (R-21), Q-064, Q-067, Q-101, Q-103, Q-109, Q-113, Q-114 | design input: a viewing confirmed at or near the hold end (F-033, PQ-80); outcome (Q-101, option A): the row is not final, with no refund or strike, until the 24-hour window for an "I'm here" made without signal closes, and one that arrives within it can still change the row (rule 4); outcome (Q-103, SRC-036, receipt user-turn:2026-12-24/Approve all (no-show wait answers, keep approach)): no one else can reserve the home during the wait, and a late "I'm here" that shows both were there makes the viewing count as done, so the hold carries on as a normal viewed hold (rule 4) |
| 13 | E6 | ends | (a) The renter's latest viewing request had no answer (no confirmation and no different time offered inside the hold) within 12 hours, and the renter cancels; (b) the hold reaches its end with the renter's latest request still unanswered; (c) the renter turned down the first offered time and the lister offered no second time within 12 hours | renter: refund | as in E7 | 12 hours to answer; 12 hours for a second offer; 24-hour one-time extension; 3-day hold | (a) at the cancel; (b) at the hold end; (c) when those 12 hours end | Q-039, Q-044 (e), Q-051 (R-10), Q-059, Q-062 (R-21), Q-064, Q-065, Q-067, Q-069, Q-071, Q-074 (point 4), Q-077 (R-25) | design input: the second offer or its viewing falling at the end of the extension (F-033, PQ-80) |
| 14 | E4 | ends | The landlord changes the contract terms after the renter paid, and the renter does not accept the change | renter: refund | none | none | when the renter does not accept | Q-039, Q-041 | none |
| 15 | E17 (c) | ends | 5 days after the match, neither landlord nor renter has signed | renter: refund | none | 5 signing days | when the 5 days end | Q-044 (g), Q-054 | none |
| 16 | E14 (b) | ends | The only viewing time the lister offers is after the hold would end, and the renter cancels | renter: refund | none | 3-day hold | at the cancel | Q-044 (d) | none |
| 17 | E19 | ends | The support team finds false a report of renting elsewhere that the renter made | landlord, at once (change of mind); no refund | none; the support team can remove a repeat false reporter (Q-074 point 3, reading R-29) | 3 days to decide | at the support team's decision | Q-073, Q-074 (point 3), Q-076, Q-079 | a report the support team made and finds false is not E19: rule 13 (R-31) |
| 18 | E5 | ends | The lister confirmed a viewing time in the app and the renter did not check in within 30 minutes of it, also when the lister did not check in either | landlord, 24 hours after the missed viewing is recorded, so a disagreement can still change it (Q-090); no refund | none | 30-minute check-in window; 24-hour wait for landlord money | when the 24-hour wait for a check-in made without signal closes, 24 hours after the 30-minute check-in window; the home stays held for the renter until then (Q-103); if a disagreement was raised before then, at the later of that and the support team's decision that this row's facts are true (rule 3); a report made during the wait does not change this row (Q-109, rule 10) | Q-039, Q-057, Q-062 (R-22), Q-090, Q-101, Q-103, Q-109, Q-113, Q-114 | design input: a viewing confirmed at or near the hold end (F-033, PQ-80); outcome (Q-101, option A): the row is not final, with no payment, until the 24-hour window for a check-in made without signal closes, and one that arrives within it can still change the row (rule 4); outcome (Q-103, SRC-036, receipt user-turn:2026-12-24/Approve all (no-show wait answers, keep approach)): no one else can reserve the home during the wait, and a late check-in that shows both were there makes the viewing count as done, so the hold carries on as a normal viewed hold (rule 4) |
| 19 | E13 | ends | Renter and lister both checked in within 30 minutes of the confirmed time, and the renter records neither match nor mismatch before the hold ends | landlord, 24 hours after the hold ends, so a disagreement can still change it (change of mind, Q-090) | none | 30-minute check-in window; 3-day hold as extended; 24-hour wait for landlord money | at the hold end | Q-044 (c), Q-057, Q-090 | design input: the renter must have time to record a verdict after the check-in window and before the hold ends; E14 (a) ends the extension exactly at the viewing time (F-033, PQ-80) |
| 20 | E12 | ends | Change of mind through viewing timing: (a) the renter has not asked for a viewing at least 24 hours before the hold ends; (b) the renter turned down both times the lister offered inside the hold (the first, and a second offered within 12 hours of the first refusal); (c) the renter neither accepted nor turned down an offered time before the hold, as extended, ends; (d) after a request went 12 hours without an answer, the renter asks again after the 24-hour mark | landlord, at once; no refund | none | 24-hour request deadline; 12 hours to answer; 12 hours for a second offer; 24-hour one-time extension | (a) at the 24-hour mark; (b) at the second refusal; (c) at the hold end; (d) at that request (reading R-28) | Q-044 (b), Q-065, Q-069, Q-070, Q-071, Q-074 (point 4) | design input: what the app shows and does when the renter tries to ask again after the mark (F-036, PQ-80); CON-003 applies |
| 21 | E17 (b) | ends | 5 days after the match, the landlord has signed and the renter has not, including a renter who cancelled or refused the contract after the match (rule 14, R-30) | landlord, at once when the 5 days end (change of mind) | none | 5 signing days | when the 5 days end | Q-044 (g), Q-054, Q-079 | design input: whether a hold may end before the 5 days once the landlord has signed and the renter has refused (rule 14, PQ-80) |
| 22 | E3 | ends | Before a match, the renter refuses the same contract terms that were shown before paying | landlord, at once (change of mind) | none | none | at the refusal | Q-041, Q-044 (h), Q-079 | after a match: rule 14 (E17) |
| 23 | E2 | ends | Before a match, the renter changes their mind and cancels, in a case no higher row covers | landlord, at once; no refund | none | none | at the cancel | Q-005, Q-033, Q-044 (h), Q-079 | after a match: rule 14 (E17) |
| none | E16 (a) | no hold | The payment provider does not confirm the renter's payment within 10 minutes | no hold starts and the payment is shown as failed; a confirmation that arrives later is refunded automatically (rule 1) | none | 10 minutes | no hold starts; the home stays free | Q-093 | none |
| none | E16 (c) | extends | The app or the payment service is down (an outage) while a hold runs | no change | none | the outage's length | every deadline of the hold that falls inside the outage moves later by the outage's length; outcomes are as without the outage | Q-093 | design input: what counts as an outage, how it is measured, and overlapping outages (CON-007) |
| none | E11 | extends | The support team rejects a mismatch alert | no change | none | support decides within 24 hours | the hold continues for its remaining time plus the time the review took; others can reserve again only once the hold ends | Q-042, Q-044 (a) | design input: combining with other extensions (PQ-80) |
| none | E14 (a) | extends | The only viewing time the lister offers is after the hold would end, and the renter accepts it | no change | none | 30-minute check-in window | moves to that viewing time; another row then ends the hold | Q-044 (d) | design input: how long after the viewing time the hold must run so that check-in and the verdict fit (F-033, PQ-80) |
| none | E21 | extends | The renter turns down the first viewing time the lister offered | no change | none | 24 hours, once per hold; 12 hours for a second offer | moves 24 hours later, once per hold, so the second offer and the viewing fit | Q-071, Q-077 (R-25) | design input: a second offer at the end of the extension (F-033, PQ-80) |
| none | E22 | extends | A report of renting elsewhere is open | no change | none | 48 hours to answer; 3 days to decide | does not end before the report's outcome row (rule 10), at most 3 days after the report (E20), except that for a report made during the 24-hour no-show wait E5 or E7, when final, ends the hold (Q-109); the home takes no new reservations from the report on | Q-072, Q-074 (point 2), Q-109 | design input: which rows may end the hold while the report is open (R-27 (d), F-037), and the hold end after a support-team report found false (rule 13) (PQ-80) |
| none | E23 | extends | The renter records a match | no change | none | 5 signing days | the 3-day end no longer applies: the home stays held for the renter until the second signature (E1) or 5 days after the match (E17), whichever comes first, and nobody else can reserve it | Q-054, Q-056 | none |

Why each row sits where it does (rule 5; the orders fixed by an owner answer
are binding, the rest are design inputs):

- E15 first: every hold on a removed landlord's home ends with a full refund
  (Q-044 (f), Q-052).
- E16 (b) and E24 (Q-092, Q-093): no owner answer ranks them; both end a
  hold at any time during it, including while a report is open (rule 10).
  Their place against E1 and the other rows is a design input (R-26: they
  give the renter the fee back, so they sit above rows that pay the
  landlord).
- E1 next: once both have signed, the deal is done and no later fact applies
  (Q-044 (g)); this holds also while a report is checked (Q-089).
- E20 above the rows a disagreement is about: a disagreement not decided in
  time refunds the renter (Q-045).
- E18 above E9, and E9 above E7 and E6: whichever of renting elsewhere and a
  missed viewing step happened first decides (Q-074 point 1).
- E8 and E17 (a) give the same refund and strike, so their order changes
  nothing (Q-066).
- E6 above E2, and E14 (b) above E2: a cancel after a request went
  unanswered for 12 hours, or when the only time offered is after the hold,
  is refunded, not change of mind (Q-044 (d), (e)).
- E19 pays the landlord (Q-076), so it sits below the refund rows (R-26);
  its facts exclude those of E9 (c) and E20, and while a report is open
  only E15, E20 and the report's outcome rows can end the hold (R-27 (d),
  design input), with the additions of rule 10, among them E5 or E7 for a
  report made during the no-show wait (Q-109).
- E2 and E3 apply only before a match (Q-079), so they never compete with
  the after-match rows E1, E8 and E17 (rule 14).
- Every other order follows reading R-26 (design input): rows that refund the renter sit
  above rows that pay the landlord, and within each group the more specific
  facts sit higher. No two rows in that group are known to share facts; the
  order only decides facts that complete at the same moment. The design's
  state flow (CON-007) may refine this order only where every outcome above
  is kept.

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
| R-08 | Corrected by komy: an area the app camera cannot measure does not block the listing; the landlord enters the size measured by tape and it is labelled "measured by hand" | FR-013 | Q-146: camera measuring is dropped, so every area is measured by tape, typed in and labelled "measured by hand", and the camera part of R-08 no longer applies (who types it in when an agent registers the home: R-15, Q-055) |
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

komy confirmed R-25 to R-29, the readings the "Hold end states" table
needs, in Q-077, exactly as worded below (SRC-023). This closes the R-25
part left open under Q-073.

| Id | Rule as confirmed (Q-077) | Used in | Recorded words |
| --- | --- | --- | --- |
| R-25 | After the renter turns down the first offered time, the second offered time must fall inside the hold as extended by 24 hours | rule 8, E6, E21, FR-029 | Q-071 "the hold extends once by 24 hours so the second offer and the viewing fit"; Q-073 "R-25 is to be confirmed by komy at requirements approval"; Q-077 "Approve all" (SRC-023) |
| R-26 | A hold ends at the first moment an "ends" row's facts are complete; where no owner answer ranks two rows, rows that refund the renter sit above rows that pay the landlord, and the more specific facts sit higher | rules 4 and 5, table order | Q-075 "one row per situation in priority order ... the higher row wins when two apply"; Q-077 "Approve all" (SRC-023) |
| R-27 | Applying "whichever happened first decides" (Q-074 point 1): (a) a missed step is a viewing request gone more than 12 hours without an answer, the one missed step that leaves the hold running; (b) the strike for a missed step first is the E6 strike (1 to the agent or caretaker who listed and 1 to the landlord, or 1 to a landlord who listed); (c) for a report, renting elsewhere counts from the moment the report is made; (d) while a report is open, before or after a match, only E15, E20 and the report's outcome rows can end the hold | rules 6 and 10, E8, E9, E18, E19, E22 | Q-074 "whichever happened first decides, marked rented first = no strike, missed step first = strike, renter refunded either way"; Q-072 "the current renter's hold stays during the check"; Q-077 "Approve all" (SRC-023) |
| R-28 | A renter who asks again after the 24-hour mark has changed their mind, and the hold ends at that request | E12 (d) | Q-074 "after it = change of mind"; Q-070 "a change-of-mind hold ends right away"; Q-077 "Approve all" (SRC-023) |
| R-29 | A "repeat false reporter" is a renter with more than one report of renting elsewhere found false; the support team may, not must, remove them | rule 10, E19, FR-031, RISK-019 | Q-074 "the team can remove repeat false reporters"; Q-077 "Approve all" (SRC-023) |

Status of R-25 to R-29 since Q-078 (SRC-024). All stay confirmed and none is
withdrawn. Outcome rules (binding requirements): R-25 (the second offered
time falls inside the hold as extended by 24 hours), R-27 (b) (the strike for
a missed step first is the E6 strike), the change-of-mind outcome of R-28,
and R-29. Design inputs (komy's confirmed intent that the design's hold
state flow starts from and must honour, or raise with komy where a timer
combination shows it cannot be honoured, CON-007): R-26 (row order where no
answer ranks two rows), R-27 (a) and (c) (how "first" is timed), R-27 (d)
(which rows may end a hold while a report is open), and the timing part of
R-28 (the hold ends at that request). R-29 counts only reports the renter
made (Q-079).

## Readings awaiting komy's confirmation
Small readings the analyst made where the answers leave room. None is a
decision. R-15 to R-20 are asked in Q-055 (non-blocking, Gate 3). No
must-level oracle depends on one unless it says so.

| Id | Reading | Used in | Recorded words |
| --- | --- | --- | --- |
| R-15 | When an agent or caretaker registers the home, it is they who measure each area by tape and type in its size (reworded after Q-146, which dropped the camera measuring the earlier wording referred to) | FR-013 | Q-050 and Q-051 say "landlord"; Q-023 says "the landlord or its real estate agent"; Q-146 does not say who measures |
| R-16 | Strike and mismatch records are kept 2 years from the date of the strike or mismatch decision | FR-025 | Q-053 "kept 2 years" |
| R-17 | The guardrail's "viewings" are in-person viewings recorded in the app by renter check-in | FR-034, OUTCOME-001 | Q-047 "per 20 viewings" |
| R-18 | An agent's or caretaker's own strikes follow the same rule as a landlord's: 3 unexpired strikes and they are removed | FR-031 | Q-052 "also get their own strikes" |
| R-19 | A rented home's tour is still kept one year from the rented date (R-04), while its move-in photos follow Q-053 | FR-025 | Q-024, Q-053 |
| R-20 | "A dispute not decided in time = renter refunded" also covers a mismatch alert not decided within 24 hours | NFR-009, FR-022, E20 | Q-045; answered yes by Q-092 "a mismatch alert undecided after 24 hours refunds the renter" (SRC-032), so no longer awaiting confirmation |

R-30 and R-31 apply komy's answer to Q-079 (SRC-024) and are proposed for
confirmation at requirements approval in PQ-81 (non-blocking). Both follow
from the answer's own words; neither sets a new fee or strike outcome.

| Id | Reading | Used in | Recorded words |
| --- | --- | --- | --- |
| R-30 | "After a match the existing rules apply" means a renter who cancels or refuses the contract after a match is a renter who has not signed: the hold does not end in E2 or E3, and at the end of the 5 signing days it ends in E17 (b) (fee to the landlord) if the landlord has signed, or E17 (c) (refund, no strike) if neither has, unless E15, E1, E20, E8 or E19 ends it first | rule 14, E2, E3, E17 (b), BR-008, FR-021 | Q-079 "renter cancel and refuse-contract pay the landlord only before a match, after a match the existing rules apply" |
| R-31 | "A mistaken report by the support team does not punish the renter" means E19 does not apply to such a report, no one gets a strike from it, and the hold carries on under the other rows, so the renter's fee goes as the row that ends the hold says | rule 13, E19, E22, RISK-019, VER-054 | Q-079 "a false rented-elsewhere report costs the renter the fee only when the renter made it, a mistaken report by the support team does not punish the renter" |

R-32 and R-33 apply komy's answer to Q-097 (SRC-034). They were proposed in
PQ-100 and confirmed by komy in Q-100 (SRC-035), so they are no longer
awaiting confirmation. Each takes the recorded answer at its word; neither
adds a fee or strike outcome.

| Id | Reading | Used in | Recorded words |
| --- | --- | --- | --- |
| R-32 | The 24 hours in which a check-in made without signal must arrive count from the close of the 30-minute check-in window, the same 24 hours landlord money waits (Q-090). Separate from this reading, E5 and E7 are not final, and no money or strike moves, until these 24 hours end (Q-101, option A, SRC-035; rule 4); during them the home stays held for the renter, and a late record showing both were there makes the viewing count as done (Q-103, SRC-036; receipt user-turn:2026-12-24/Approve all (no-show wait answers, keep approach)) | rule 9, owner time limits, E5, E7, E13, BR-008 | Q-097 "an offline check-in counts only if it arrives within 24 hours"; the design's question PQ-97 (05-data-and-risk) worded it "within 24 hours after the check-in window closes"; confirmed by Q-100 "R-32 confirmed: the 24 hours count from the close of the 30-minute check-in window" (SRC-035) |
| R-33 | "One strike to whoever listed it" means only the person who listed the home gets the E24 fraud strike: the landlord when the landlord listed it; the agent or caretaker, and not also the landlord, when they listed it | E24, rule 4, FR-031, VER-045 | Q-097 "fraud found behind a removed tour gives one strike to whoever listed it"; the design's draft PQ-97 had proposed 1 to the landlord and 1 to the agent or caretaker, which differs; confirmed by Q-100 "R-33 confirmed: fraud behind a removed tour gives the strike only to whoever listed it, so the landlord gets none when an agent or caretaker listed" (SRC-035) |

R-34 applies komy's answer to Q-146 (SRC-041) and is proposed for
confirmation in PQ-147 (non-blocking). It carries a Q-050 rule into a case
Q-050 did not name. It sets no new fee or strike outcome, but a size more
than 5% off counts as a mismatch, which ends a hold in E10.

| Id | Reading | Used in | Recorded words |
| --- | --- | --- | --- |
| R-34 | The 5% rule applies to the sizes listers type in from a tape measurement, now that hand measurement is the normal method | BR-010, FR-013, NFR-005, RISK-017, E10 | Q-050 "If the design-stage test shows phone cameras cannot reach 5%, hand measurement becomes the normal method and the 5% rule applies to stated sizes"; that test is no longer run (Q-146); SRC-041, on whether the 5% rule still applies to hand-typed sizes: "the owner did not address it" |

## BR-001 - Every listing has a tour filmed in the app by its lister, and renters check it against the real home
Owning-gate: 2
Links: OUTCOME-001
Applies-to: Kenya and Qatar
Statement: Every listing's tour is filmed in the app by the landlord, or by the agent or caretaker acting for the landlord, while registering the home; there is no team check of the home before the first renter; renters check that the home matches its tour at the in-person viewing, any renter may ask for a live video viewing before paying, and a home that does not match is refunded.
Source: SRC-001, SRC-010 (Q-003), SRC-012 (Q-006, Q-019, Q-023), SRC-032 (Q-092, Q-093), SRC-034 (Q-097)
Rationale: The checked tour is the promise that makes the app different; no competitor found checks a landlord's video against the home (SRC-007). komy chose renters, rewarded for it, as the checkers, relying on the refund when a home does not match (Q-019).
Owner: product-owner
Priority: must
Consequence-of-omission: Renters see the same unchecked videos as on other portals and still travel to homes that do not match.
Example: Given a lister who filmed a tour in the app, when the listing is published and the first renter views the home, then the renter records match or mismatch in the app and the result is kept with the listing.
Acceptance-oracle: (1) Every published listing's tour was filmed in the app by an approved lister account. (2) Every hold ends in exactly one "ends" row of the "Hold end states" table, including E16 (b) (payment reversed) and E24 (tour removed during the hold), and that row is recorded; a payment not confirmed within 10 minutes starts no hold (E16 (a), Q-093). (3) Every listing keeps the date and result of every renter check. (4) No team check of the home is required before a listing is first published.
Assumptions: none (R-01, any renter may book a live viewing, confirmed in Q-051)
Dependencies: FR-004, FR-005, FR-010, FR-018, FR-022, FR-029
Open-questions: Q-037

## BR-002 - A home never looks better in the tour or listing than in reality
Owning-gate: 2
Links: OUTCOME-001
Verification: VER-021, VER-049
Applies-to: Kenya and Qatar
Statement: Nothing in a listing (tour, area measurements, living facts, clips) may make the home look better than it is; a confirmed mismatch ends the hold in row E10 of the "Hold end states" table, which sets the refund and the strikes, and the listing is hidden until corrected with a new tour. The guardrail counts as broken in a country when confirmed mismatches reach 1 or more per 20 in-person viewings in a month; then, if the country had at least 20 in-person viewings that month, new listings in that country pause while komy reviews, and strikes still apply; in a month with fewer than 20 in-person viewings no pause applies and each mismatch is reviewed one by one.
Source: SRC-010 (Q-011, Q-018 items 3 and 12), SRC-012 (Q-020, Q-023), SRC-013 (Q-042), SRC-014 (Q-047, Q-052), SRC-016 (Q-060)
Rationale: This is komy's guardrail for the outcome; in Kenya, misleading representations may also be unlawful (CON-003).
Owner: risk-owner
Priority: must
Consequence-of-omission: The app repeats the problem it set out to fix, renters lose trust, and the reservation fee becomes a scam risk.
Example: Given a tour that hides a broken window, when the renter reports it at the viewing and the support team confirms it within 24 hours, then the renter is refunded within 3 days, the listing is hidden until fixed and re-filmed, and the landlord gets a strike.
Acceptance-oracle: (1) Every confirmed mismatch ends its hold in row E10 of "Hold end states", with the refund that row names. (2) Every confirmed mismatch hides the listing until it is corrected with a new tour. (3) Every confirmed mismatch gives exactly the strikes row E10 names (FR-031). (4) Confirmed mismatches per 20 in-person viewings are reported monthly per country. (5) In a month where a country has at least 20 in-person viewings and reaches 1 or more confirmed mismatches per 20 of them, no new listing is published in that country until komy lifts the pause; in a month with fewer than 20 in-person viewings, no pause happens.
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
Statement: Each lister account (a landlord listing their own home, or the agent or caretaker listing for landlords) pays one monthly subscription to list homes in the app; an agent with many homes pays one subscription, not one per home or per landlord; listings stop being shown when the subscription is still unpaid at the end of 7 days' grace (Q-093).
Source: SRC-010 (Q-005), SRC-012 (Q-021), SRC-013 (Q-034, Q-038), SRC-019 (Q-066), SRC-032 (Q-093)
Rationale: komy chose a monthly subscription as the listing income and approved one subscription per lister account (Q-034).
Owner: sponsor
Priority: must
Consequence-of-omission: The service has no income from listings as komy planned, and it is unclear who pays when an agent lists.
Example: Given an agent who lists homes for three landlords and whose subscription is paid for May, when they register a fourth home in May and its landlord approves it, then it can be published with no further subscription.
Acceptance-oracle: (1) No listing is shown unless the subscription of the lister account that registered it is paid for the current month or is within the 7 days' grace after an unpaid due date (oracle 4). (2) Each subscription payment is recorded against the lister account. (3) An agent account with several homes pays one subscription. (4) An unpaid subscription has 7 days' grace from its due date: the account's listings are still shown during the grace and stop being shown when it ends unpaid (Q-093). (5) When the subscription lapses, a hold or signing days already running on one of the account's homes carry on to their end, and no new reservation of that home is accepted (Q-066).
Assumptions: Q-034 said the subscription is "possibly tiered by number of homes"; whether tiers exist and their amounts are not decided (Q-030). The landlord's own account, when used only to approve an agent's or caretaker's listings, pays no subscription (R-07, confirmed Q-051).
Dependencies: FR-003, FR-028
Open-questions: Q-030

## BR-008 - A reservation fee holds a home for 3 days
Owning-gate: 2
Links: OUTCOME-001
Applies-to: Kenya and Qatar (Kenya payment rules: RISK-004; Qatar: pending RN-05)
Statement: A renter with an account may pay a reservation fee, a share of the monthly rent, that holds the home for 3 days, during which nobody else can reserve it; the hold ends earlier or later only as the "Hold end states" table says; the money is held by a licensed payment provider, not the app, until the outcome is clear; the fee goes only to the landlord, never to an agent or caretaker; every hold ends in exactly one "ends" row of that table, which names who gets the fee, whether the renter is refunded, and who gets a strike and how many, within komy's time limits; the exact timing, and which row decides when timers overlap, is set by the design's hold state flow, bound by those outcomes (Q-078, CON-007); the app support team settles disagreements. The hold starts only when the payment provider confirms the payment within 10 minutes, and a later confirmation is refunded automatically; a payment reversed during the hold ends it with no strike, and the support team checks every reversal; every hold deadline that falls inside an outage of the app or the payment service moves later by the outage's length (Q-093, Q-098).
Source: SRC-009 (Q-001), SRC-010 (Q-005, Q-017), SRC-012 (Q-020, Q-021), SRC-013 (Q-033, Q-039, Q-040, Q-041, Q-042), SRC-014 (Q-044, Q-045), SRC-015 (Q-054), SRC-016 (Q-056, Q-057, Q-059), SRC-017 (Q-062), SRC-019 (Q-065, Q-066), SRC-020 (Q-069, Q-070), SRC-021 (Q-071, Q-072), SRC-022 (Q-073, Q-074, Q-075), SRC-023 (Q-076, Q-077), SRC-024 (Q-078, Q-079), SRC-032 (Q-088, Q-089, Q-090, Q-092, Q-093, Q-095), SRC-034 (Q-097, Q-098), SRC-035 (Q-100, Q-101), SRC-039 (Q-114)
Rationale: Lets a renter who decided from the tour secure the home while travelling to see it once, with a defined end for every hold so no money is left without an owner.
Owner: product-owner
Priority: must
Consequence-of-omission: No reservations, so the outcome (50 reservations a month) cannot be met; or fees are held with no rule for who gets them.
Example: Given a renter who reserves on Monday at 10:00 and books a viewing that the lister confirms within 12 hours for Wednesday at 17:00, when the renter checks in at 17:10 and the lister has not tapped "I'm here" by 17:30, then the renter is refunded within 3 days. Given instead a renter who confirms a match on Wednesday at 18:00, then the home stays held for them until both sign or Monday at 18:00, past the 3-day hold, and no one else can reserve it.
Acceptance-oracle: (1) A reserved home cannot be reserved by anyone else while its hold runs, including the signing days (E23), an open report of renting elsewhere (E22) and the 24-hour wait before E5 or E7 is final (Q-103, SRC-036), and the support-decision extensions of rule 3 (Q-114, SRC-039), so a home is never held for two renters at once. (2) The hold ends at the moment the design's hold state flow gives (CON-007), within komy's time limits in "Hold end states", each moved later by the length of any outage it falls inside (E16 (c)), and at no other time (NFR-001). (3) The fee is a set share of the monthly rent shown before paying. (4) Every hold that ends records exactly one "ends" row; the fee goes to the party, and the strikes are given, exactly as that row says; when two rows' facts are complete together, the row recorded is the one the state flow selects, which keeps every order an owner answer fixes (rule 5); a payment not confirmed within 10 minutes starts no hold and its later confirmation is refunded (E16 (a)), and a reversal during the hold ends it in E16 (b) with no strike and a support-team check (Q-093, Q-098). (5) The fee is never paid to an agent or caretaker account. (6) The app itself never holds the fee; a licensed payment provider does (CON-004). (7) After a match, the landlord receives nothing until both signatures are recorded (E1), the 5 days end with only the landlord's signature (E17 (b)), or a report of renting elsewhere the renter made is found false (E19, Q-076, Q-079); a renter who cancels or refuses the contract after a match does not end the hold in E2 or E3, which apply only before a match (Q-079, rule 14, R-30).
Assumptions: R-22, confirmed by komy (Q-062, SRC-017): neither party checked in means E5. The table's order and its reading of Q-074 point 1 rest on readings R-25 to R-29, confirmed by komy (Q-077, SRC-023); since Q-078 (SRC-024) R-26, R-27 (a), (c), (d) and the timing part of R-28 are design inputs. R-30 and R-31 apply Q-079 and are proposed for confirmation in PQ-81. R-32 (the offline check-in's 24 hours count from the close of the check-in window) and R-33 (the E24 fraud strike goes only to whoever listed) apply Q-097 and are confirmed by komy in Q-100 (SRC-035). E5 and E7 are not final until the 24-hour window for check-ins made without signal closes (Q-101, option A, SRC-035); the home stays held for the renter during that wait, and a late check-in showing both were there makes the viewing count as done, so the hold carries on as a normal viewed hold (Q-103, SRC-036).
Dependencies: FR-019, FR-020, FR-021, FR-022, FR-029, FR-031, FR-032, NFR-006, NFR-009, CON-004, CON-007
Open-questions: Q-030, PQ-80, PQ-81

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
Statement: Every listing shows the floor area, in square metres, of each area of the home: every room, including the hall, kitchen and living room, every bathroom and every balcony that the home has; an area the home does not have is simply not listed. Each floor area is measured by tape, typed in while the lister registers the home and labelled "measured by hand"; the app does not measure with the camera (Q-146). Each shown floor area is within 5% of the real floor area, the 5% being a share of the real floor area worked out from the tape measure (Q-060). An odd-shaped room is measured on its main rectangle, with a note saying so. A breach is shown by photos of a tape measure along the length and width. The 5% rule applies to the typed-in sizes (reading R-34).
Source: SRC-010 (Q-018), SRC-012 (Q-023), SRC-014 (Q-048, Q-050, Q-051), SRC-016 (Q-060), SRC-041 (Q-146)
Rationale: Size is hard to judge from a video; komy added it explicitly and set the unit, tolerance and how a breach is shown, and set the method to hand measurement by dropping camera measuring (Q-146).
Owner: product-owner
Priority: must
Consequence-of-omission: Renters cannot tell from the tour whether their furniture or family fits, and travel to check.
Example: Given a two-bedroom flat with a hall, a kitchen, a living room, one bathroom and a balcony, when it is listed, then the listing shows a floor area in square metres for bedroom 1, bedroom 2, the hall, the kitchen, the living room, the bathroom and the balcony; a flat with no balcony shows no balcony entry. Given a bedroom whose tape photos show 4.0 m by 3.0 m (real floor area 12.0 square metres, so the limit is 0.6 square metres either way), when the listing shows 12.6 square metres (5.0% above) or 11.4 square metres (5.0% below), then it is within the limit; when it shows 12.7 square metres (5.8% above) or 11.3 square metres (5.8% below), then it is a breach.
Acceptance-oracle: (1) No listing is published with any area the lister recorded for the home (each room including hall, kitchen and living room, each bathroom, each balcony) missing its floor area. (2) Every floor area is shown in square metres. (3) Every floor area is recorded as "measured by hand", and the label is shown to renters. (4) Every measured area appears in the tour. (5) A shown floor area more than 5% above or below the floor area worked out from tape photos along its length and width (main rectangle for odd-shaped rooms), the 5% taken of that tape floor area, counts as a mismatch; exactly 5% does not.
Assumptions: (a) Listers measure each area honestly and correctly with a tape, since every size is typed in by the lister (Q-146) and nothing checks it before a renter's viewing. (b) A renter brings a tape measure to the viewing when they check the home, since a 5% difference cannot be seen by eye. Neither is stated by komy; both are carried as RISK-017. (c) Reading R-34: the 5% rule applies to the typed-in sizes (PQ-147).
Dependencies: FR-008, FR-013, NFR-005
Open-questions: Q-055, PQ-147, PQ-148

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
Statement: The contract attached to the listing is either the landlord's own contract or the app's generic contract, which the landlord may amend; when an agent or caretaker listed the home, they attach it, while the landlord signs it (Q-059); the generic contract is drafted by Claude; the renter sees the full contract (rent, deposit, notice period, house rules) before paying the reservation fee; landlord and renter both sign the contract in the app within 5 days after the renter confirms the match; what happens to the fee when the renter refuses those same terms, when the landlord changes them after payment, when both sign, and when a signature is still missing after 5 days is set by rows E3, E4, E1 and E17 of the "Hold end states" table; the renter takes move-in photos of the home's condition and keeps them in the app.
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
Statement: Renters give name and phone number, no ID; only the registration approver, or the one named backup person when the approver is away, may open lister IDs; a renter sees a home's exact address only after paying the reservation fee; nothing about a live listing is deleted; an unrented listing is deleted 6 months after it is removed, or, when its lister's subscription is unpaid, 6 months after the 7-day grace ends (Q-093, Q-098); a lister's ID and ownership proofs are kept while the lister has live listings and deleted one year after their last listing ends; for a removed person, only a scrambled marker of their ID number, which cannot be turned back into the number, is kept for 5 years to block a new sign-up, lawyer to confirm the period (Q-058); a rented home's tour is kept one year; move-in photos are kept until the tenancy ends plus one year; renter accounts are deleted one year after last use; strike and mismatch records are kept 2 years; payment, dispute and deletion records are kept as long as Kenyan or Qatari law requires (period for a lawyer to confirm, CON-005); the app support team answers a person's request to see, correct or delete their data within 14 days (the legal limit is for a lawyer to confirm, CON-006); a tenant's permission to film is confirmed by the tenant in the app with a code sent to their phone, and a withdrawn permission removes the tour within 24 hours.
Source: SRC-012 (Q-024), SRC-013 (Q-038), SRC-014 (Q-045, Q-049, Q-051, Q-053), SRC-016 (Q-058), SRC-017 (Q-063), SRC-032 (Q-093), SRC-034 (Q-098)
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
Statement: Each lister account (landlord listing their own home, agent or caretaker) pays one monthly subscription in the app; the listings it registered are published only while that subscription is paid or within 7 days' grace after an unpaid due date (Q-093).
Source: SRC-010 (Q-005), SRC-012 (Q-021), SRC-013 (Q-034), SRC-019 (Q-066), SRC-032 (Q-093)
Rationale: Carries out BR-007.
Owner: sponsor
Priority: must
Consequence-of-omission: No listing income.
Example: Given an agent with an approved registration, when they pay the month's subscription, then each of their landlord-approved listings is published and the payment shows in the agent's history.
Acceptance-oracle: (1) Listings of a lister account whose subscription is unpaid stay shown for 7 days after the due date and are not shown from the end of those 7 days until it is paid (Q-093). (2) Each payment shows in the lister account's history with amount and date. (3) A failed subscription payment is shown to the lister and counts as unpaid: the 7 days' grace of oracle (1) runs from the due date, and the listings are not shown once it ends unpaid. (4) One paid subscription covers all homes of that lister account. (5) When the subscription lapses, a hold or signing days already running on one of its homes carry on to their end, and the home accepts no new reservation (Q-066).
Assumptions: See BR-007 (tiers; R-07 confirmed in Q-051).
Dependencies: FR-024, FR-028
Open-questions: Q-030

## FR-004 - Guided listing
Owning-gate: 2
Links: BR-001, BR-009, BR-010
Verification: VER-004, VER-031
Applies-to: Kenya and Qatar
Statement: The app guides the lister step by step through registering a home: tour, show-me checklist, floor area of each area (measured by tape and typed in, labelled "measured by hand"), street and neighbourhood clip, living facts, the contract (FR-032); for a home where a tenant lives, filming cannot start until the tenant has confirmed permission in the app (FR-035) and the lister confirms the tenant is not there; it will not publish a listing until every step is done and, when an agent or caretaker lists, the landlord has approved it (FR-028).
Source: SRC-010 (Q-018 item 15), SRC-012 (Q-014, Q-023), SRC-014 (Q-049, Q-050), SRC-041 (Q-146)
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
Source: SRC-010 (Q-003, Q-018 item 1), SRC-012 (Q-023), SRC-032 (Q-095, weak signal)
Rationale: Stops copied or old videos being reused as tours, a known scam pattern (SRC-007).
Owner: product-owner
Priority: must
Consequence-of-omission: Scammers upload other homes' videos.
Example: Given a lister with a video already on their phone, when they try to add it as the tour, then the app refuses and opens the in-app camera.
Acceptance-oracle: (1) No tour can be added from a stored file. (2) Every tour has a filming date and location. (3) The filming location can be compared with the listing's address when a mismatch is disputed.
Assumptions: Weak signal (Q-029) is answered in substance by Q-095 (SRC-032): uploads resume after a lost signal (NFR-013).
Dependencies: NFR-013
Open-questions: none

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
Statement: For each area of the home (every room, including the hall, kitchen and living room, every bathroom and every balcony the home has), the listing shows its floor area in square metres, labelled "measured by hand" and with a note for an odd-shaped room measured on its main rectangle, next to where the area appears in the tour; the renter's match check at the viewing covers the measurements.
Source: SRC-010 (Q-018), SRC-012 (Q-023), SRC-014 (Q-048, Q-050, Q-051), SRC-041 (Q-146)
Rationale: Carries out BR-010; part of the guardrail that the home never looks better than reality.
Owner: product-owner
Priority: must
Consequence-of-omission: Renters cannot judge size; a home could look bigger than it is.
Example: Given a listing with a balcony, when a renter opens it, then the balcony shows its floor area in square metres next to its part of the tour.
Acceptance-oracle: (1) Every area the lister recorded for the home (each room including hall, kitchen and living room, each bathroom, each balcony) has a floor area in square metres. (2) Every measured area links to where it appears in the tour. (3) Every floor area shows the label "measured by hand", and every odd-shaped room measured on its main rectangle shows a note saying so. (4) The renter's match check (FR-010) includes the measurements, and a mismatch alert about size can carry photos of a tape measure along the length and width.
Assumptions: none
Dependencies: FR-004, FR-010, FR-013
Open-questions: none

## FR-013 - Room sizes measured by tape and typed in, labelled "measured by hand"
Owning-gate: 2
Links: BR-010, BR-009
Verification: VER-012
Applies-to: Kenya and Qatar
Statement: The floor area of each area is measured by tape and typed in while the home is registered in the app, and every such size is labelled "measured by hand". The app does not measure floor areas with the camera (Q-146). By reading R-34, the 5% rule (NFR-005) applies to the typed-in sizes.
Source: SRC-010 (Q-018), SRC-012 (Q-023), SRC-014 (Q-050, Q-051), SRC-041 (Q-146)
Rationale: komy first chose the app camera, with hand measurement as the fallback (Q-023, Q-050); komy then dropped camera measuring as too complicated and made the fallback the normal method (Q-146).
Owner: product-owner
Priority: must
Consequence-of-omission: Renters could not tell that a size is the lister's own tape measurement, and listings could be published without sizes. Even with this requirement, a typed-in size can be wrong or inflated and is found only when a renter measures with a tape (RISK-017).
Example: Given a lister registering a home with a balcony, when they type in 4.5 square metres measured by tape for the balcony, then the listing shows "4.5 square metres, measured by hand".
Acceptance-oracle: (1) Every shown floor area is recorded as a size typed in during registration and labelled "measured by hand". (2) A typed-in size is never shown without its label. (3) No registration step measures a floor area with the camera.
Assumptions: Reading R-15: when an agent or caretaker registers the home, they measure and type in the size (Q-050 and Q-051 say "landlord"; Q-146 does not say who); komy to confirm (Q-055). Listers measure honestly and correctly (not stated by komy; RISK-017). Reading R-34 (PQ-147).
Dependencies: FR-004
Open-questions: Q-055, PQ-147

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
Statement: A renter with an account pays the reservation fee, a set share of the home's monthly rent; the hold starts only when the payment provider confirms the payment within 10 minutes; a payment not confirmed in that time starts no hold, is shown as failed, and a later confirmation is refunded automatically (E16 (a), Q-093); a confirmed payment starts a 3-day hold during which no one else can reserve the home; the hold end time moves only as the "extends" rows of the "Hold end states" table say (E11, E14 (a), E16 (c), E21, E22, E23) and through the 24-hour no-show wait before E5 or E7 is final, during which the home stays held for the renter (rule 3, rule 4, Q-103), and through the three extensions of rule 3 added by Q-114: (i) the home stays held for the renter while the support team decides a disagreement about E5 or E7 raised before the no-show wait ends, within 48 hours or E20; (ii) for a hold still running when the support team finds both were present, the hold ends 3 hours after support finds both were present (C24); a hold that has already ended is never restarted; (iii) the home stays held for the renter while the support team decides the disagreement the app opens for a hold whose facts cannot be proved after a restore (C25), within 48 hours or E20 (Q-113); a dispute about any other record does not hold the home; and the hold ends earlier only when an "ends" row of that table ends it; how extensions combine and the exact end moment are set by the design's hold state flow (CON-007); renter and lister both see when the hold ends, updated after each change.
Source: SRC-010 (Q-005, Q-017), SRC-012 (Q-021), SRC-014 (Q-044), SRC-016 (Q-056), SRC-020 (Q-070), SRC-021 (Q-071, Q-072), SRC-022 (Q-074, Q-075), SRC-024 (Q-078), SRC-032 (Q-093), SRC-035 (Q-101), SRC-036 (Q-103), SRC-039 (Q-113, Q-114)
Rationale: Carries out BR-008.
Owner: product-owner
Priority: must
Consequence-of-omission: No reservations; the outcome fails.
Example: Given a renter who pays at 10:00 on 2027-05-03 and whose payment the provider confirms at 10:01, when another renter tries to reserve the same home on 2027-05-05, then they are told it is held until 10:01 on 2027-05-06; given that the first renter confirms a match at 09:00 on 2027-05-06, then the home stays held for them until both sign or 09:00 on 2027-05-11.
Acceptance-oracle: (1) The fee shown equals the set share of the listed monthly rent. (2) The hold starts only on a payment the provider confirms within 10 minutes of the renter paying; a payment not confirmed in 10 minutes starts no hold and is shown as failed (E16 (a)). (3) A held home cannot be reserved by another renter. (4) Both parties see the hold end time, updated after any change. (5) The hold ends at the moment the design's hold state flow gives (CON-007), within komy's time limits and rule 3 of "Hold end states", and at no other time (NFR-001); during the signing days (E23), an open report (E22), the 24-hour no-show wait and the support-decision extensions of rule 3 (Q-114) no other renter can reserve the home.
Assumptions: none
Dependencies: FR-019
Open-questions: Q-030

## FR-021 - Fee held until the outcome is clear, then paid or refunded per hold end state
Owning-gate: 2
Links: BR-008
Verification: VER-020, VER-055
Applies-to: Kenya and Qatar (holding money: RISK-004, CON-004; Qatar pending RN-05)
Statement: The reservation fee is held by a licensed payment provider, not the app, until an "ends" row of the "Hold end states" table ends the hold; the app records which row ended the hold and instructs the payment provider to pay the landlord's own account or refund the renter exactly as that row's "Fee goes to" column says, at the moment it names; it is never paid to an agent or caretaker. For a row decided by check-in records that pays the landlord (E5, E13), the landlord's money waits 24 hours after the row is recorded, so a disagreement can still change it (Q-090). When the payment is reversed during the hold (E16 (b)), the reversal gives the renter the fee back and nothing is paid to the landlord; a payment confirmed after the 10 minutes starts no hold and is refunded automatically (E16 (a), Q-093). When a landlord payout falls due while a change of the landlord's payout number is still waiting, it goes at the moment the row names to the landlord's previous verified number; only if that payment fails is it sent to the new number when the change's wait ends (Q-113, design corner C26).
Source: SRC-010 (Q-005, Q-017, Q-018 item 3), SRC-012 (Q-020), SRC-013 (Q-033, Q-039, Q-040, Q-041, Q-042), SRC-014 (Q-044, Q-045), SRC-015 (Q-054), SRC-017 (Q-062), SRC-021 (Q-072), SRC-022 (Q-074, Q-075), SRC-023 (Q-076), SRC-024 (Q-079), SRC-032 (Q-089, Q-090, Q-092, Q-093), SRC-039 (Q-113)
Rationale: Protects renters from paying for a home that is not as shown, answers the "never pay before viewing" distrust (RISK-001), and gives every hold an end with a named recipient.
Owner: product-owner
Priority: must
Consequence-of-omission: Renters' fees reach landlords before the home is seen, the pattern scams use, or money is held with no rule for who gets it.
Example: Given a held fee and a viewing time the landlord confirmed in the app, when the renter does not check in at that time, then the hold ends in E5 and the fee is paid to the landlord 24 hours after E5 is recorded, if no disagreement changes it; given instead that the renter checks in and the landlord is absent, then the hold ends in E7 and the renter is refunded within 3 days; given a renter who records a match at 11:00 on day 2, when the landlord signs at 15:00 and the renter signs at 18:00 the same day, then the fee is paid to the landlord at 18:00 and not before.
Acceptance-oracle: (1) For every "ends" row of "Hold end states", the fee goes to the party in that row's "Fee goes to" column at the moment it names, and to no one else. (2) Every payment to the landlord reaches the landlord's own account, marked as part of the first rent; one due while a payout number change waits goes on time to the previous verified number, and to the new number only if that payment fails, at the end of the wait (C26). (3) Every refund is sent within 3 days of the row being recorded (NFR-006). (4) No fee is ever paid to an agent or caretaker account. (5) Both parties get a record of the row that ended the hold and where the fee went. (6) After a match, the landlord receives nothing until E1, E17 (b) or E19 (a report the renter made, found false) ends the hold; a renter's cancel or refusal of the contract after a match pays the landlord nothing by itself, because E2 and E3 apply only before a match (Q-079, R-30). (7) In E5 and E13 nothing reaches the landlord before 24 hours after the row is recorded (Q-090); in E16 (b) nothing is paid to the landlord and the renter gets the fee back once, through the reversal; a payment confirmed after 10 minutes starts no hold and is refunded in full (E16 (a), Q-093).
Assumptions: Q-044 (g) settles the earlier conflict between Q-017 (fee paid to the landlord on a match) and Q-039 (full refund when the landlord refuses after a match): the fee is paid only when both sides sign, so a landlord refusal after a match (E8) refunds money still held. Q-054 sets the 5-day signing limit and its outcomes (E17).
Dependencies: FR-020, FR-023, FR-029, FR-031, FR-032, NFR-006, NFR-009, CON-004
Open-questions: none (PQ-100 answered in Q-100, SRC-035)

## FR-022 - Mismatch alert and refund
Owning-gate: 2
Links: BR-002, BR-008
Verification: VER-021
Applies-to: Kenya and Qatar
Statement: A renter can raise a mismatch alert when the home does not match its tour or listing, with photos of a tape measure along the length and width when the alert is about size; the listing is not hidden at once: it shows "under review" and new reservations pause while the app support team checks the alert within 24 hours; a confirmed mismatch hides the listing until corrected with a new tour and ends the hold in row E10 of the "Hold end states" table (refund and strikes as that row says); a rejected alert returns the listing to normal and extends the renter's hold as row E11 says; a report the support team finds false costs the renter reward points.
Source: SRC-010 (Q-005, Q-011, Q-018 item 12), SRC-012 (Q-020), SRC-013 (Q-042), SRC-014 (Q-044, Q-048, Q-052), SRC-032 (Q-092)
Rationale: Carries out the guardrail (BR-002) and the refund rule (BR-008), without letting one renter take down a listing by raising a false alert (review finding F-011).
Owner: risk-owner
Priority: must
Consequence-of-omission: Mismatches go unrecorded and renters lose money.
Example: Given a renter who finds the kitchen clearly smaller than shown, when they raise a mismatch alert with a photo at 15:00, then the listing shows "under review" and takes no new reservations; when the support team confirms it by 15:00 the next day, then the listing is hidden, the renter is refunded within 3 days and the landlord gets a strike.
Acceptance-oracle: (1) A renter can raise an alert during the hold, and can attach tape-measure photos. (2) On an alert, the listing stays visible marked "under review" and refuses new reservations. (3) Each alert is decided by a support team account within 24 hours, and the decision is recorded. (4) A confirmed mismatch hides the listing until corrected with a new tour and ends the hold in E10, with that row's refund and strikes (FR-021, FR-031). (5) A rejected alert removes the "under review" mark and extends the renter's hold as E11 says, and reservations reopen to others only once the renter's hold ends. (6) A report marked false removes reward points from the renter. (7) Confirmed mismatches are counted for the guardrail (FR-034).
Assumptions: A "false report" is one the support team marks as false, not every rejected alert (R-05, confirmed Q-051). An alert not decided within 24 hours refunds the renter, as Q-045 says for disputes (row E20): reading R-20, answered yes by komy in Q-092 (SRC-032).
Dependencies: FR-010, FR-021, FR-031, FR-034, NFR-006, NFR-007
Open-questions: Q-037

## FR-023 - Contract and move-in photos
Owning-gate: 2
Links: BR-013, BR-004
Verification: VER-022
Applies-to: Kenya and Qatar (contract law: pending Q-015, RN-05; estate-agent exposure RISK-005; template RISK-016)
Statement: The lister attaches to the listing the landlord's own rental contract or the app's generic contract, which the landlord may amend (shown to renters before paying, FR-032); when an agent or caretaker listed the home, they attach it, and the landlord signs it (Q-059); after the renter confirms the match, landlord and renter each sign that contract in the app within 5 days; the second signature ends the hold in E1, and a signature still missing after 5 days ends it in E17, with the fee and strikes those rows of "Hold end states" give; the renter can take dated move-in photos of the home's condition, kept in the app until the tenancy ends plus one year.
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
Statement: Each kind of data is kept and deleted as follows. Live listings and their tours: never deleted while live (Q-038). Unrented listings and their tours, clips and measurements: deleted 6 months after the listing is removed, or 6 months after the 7-day grace of an unpaid subscription ends (Q-038, Q-093, Q-098). Lister IDs, licences, ownership proofs and landlord letters: kept while the lister has any live listing, deleted one year after their last listing ends (Q-038). A rented home's tour: kept one year from the date the home is marked rented (Q-024, R-04 confirmed Q-051); reading R-24: the same for its listing. For a removed person: instead of the ID copy, only a scrambled marker of their ID number, enough to refuse a new sign-up with that number but not readable back as the number, kept 5 years, the period for a lawyer to confirm (Q-058); the marker is not an ID document, nobody opens it, and only the automatic sign-up check uses it; reading R-23: the 5 years count from the removal date. Move-in photos: kept until the tenancy ends plus one year (Q-053). Renter accounts, including renters who never reserve: deleted one year after last use (Q-053). Strike and mismatch records: kept 2 years (Q-053). Payment, refund, dispute and deletion records: kept as long as Kenyan or Qatari law requires; the period is for a lawyer to confirm and is not yet known (CON-005, Q-015). Kinds not named above, as proposed in 05-data-and-risk PQ-112 and approved by komy (Q-112): (a) check-in records are kept as dispute records (CON-005), but their precise location is replaced by the distance from the home and its accuracy 90 days after the hold's outcome is final, when no disagreement or complaint is open; (b) tape-measure photos and mismatch alert files: 2 years, like the mismatch records, the decision itself kept as a support decision (CON-005); (c) past-tenant reviews: kept and deleted with the listing, the reviewer's account link removed when their account is deleted (final rule with Q-026); (d) ask-the-home questions and answers: with the listing; reward points: with the renter account; (e) lister and landlord accounts (name, phone, payout number): deleted one year after their last listing ends, the same as their IDs, while payment records stay under CON-005; (f) the staff action log and the ID viewer log: kept as CON-005 records until the legal period is known; (g) signed contracts: kept until the tenancy ends plus one year, never before a tenancy end date is known (Q-055); (h) for a lister who withdraws hosting consent, the one year above for their ID and proofs is for the Kenyan lawyer to confirm before any real data is collected (Q-015); if the lawyer says they must go sooner, this requirement needs an amendment (deletion within 14 days of the withdrawal).
Source: SRC-012 (Q-024), SRC-013 (Q-038), SRC-014 (Q-051, Q-053), SRC-016 (Q-058), SRC-017 (Q-063), SRC-032 (Q-093), SRC-034 (Q-098), SRC-039 (Q-112)
Rationale: komy's data-owner choices; limits what could leak (RISK-007) while keeping what the badge, the strike rule and legal duties need.
Owner: data-owner
Priority: must
Consequence-of-omission: Personal data and home videos pile up with no end, or records still in use are deleted.
Example: Given an agent whose last listing ends on 2027-06-01 and who has no other live listing, when 2028-06-01 passes, then the agent's ID copy and licence are deleted; given an agent who still has another live listing on that date, then nothing of theirs is deleted; given a caretaker removed on 2027-06-01, then from then on only a scrambled marker of their ID number is kept for the ban, a sign-up with that number on 2031-01-10 is refused, and the marker is deleted on 2032-06-01.
Acceptance-oracle: (1) No data of a live listing is deleted, and a lister's ID and proofs are never deleted while they have a live listing. (2) An unrented listing's data is deleted 6 months after it is removed, or, for an unpaid subscription, 6 months after the 7-day grace ends, and not before (Q-098); a rented home's listing and tour one year after the rented date. (3) A lister's ID and proofs, and the lister's or landlord's account (name, phone, payout number), are deleted one year after their last listing ends (Q-112 (e)); each other kind in Q-112 (a) to (d), (f) and (g) is kept and deleted as stated above, and no real data is collected before the lawyer has answered (h). (4) Move-in photos are deleted one year after the tenancy end date, and never before a tenancy end date is known; a renter account is deleted one year after its last use. (5) A strike or mismatch record is deleted 2 years after it was recorded. (6) For each removed person, the only record kept for the ban is a scrambled marker of the ID number that cannot be turned back into the number; it refuses a sign-up with that number, no person can open it, and it is deleted 5 years after the removal. (7) No payment, refund, dispute or deletion record is deleted until the legal period is known (CON-005), and each deletion is logged without the deleted content.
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
Statement: During a hold, the renter requests a viewing time in the app and the lister (the landlord, or the agent or caretaker who listed the home, Q-059) answers it in the app by confirming it or offering a different time, under rule 8 of "Hold end states" (the 24-hour mark, the 12 hours to answer, asking again, a second offer); at the viewing, the renter checks in with the phone's location and the lister taps "I'm here" with the phone's location, under rule 9 (30 minutes either side of the confirmed time); a check-in or "I'm here" made without signal counts if it is sent later with the in-person code (Q-095) and reaches the app within 24 hours of the close of the check-in window (Q-097, reading R-32, confirmed in Q-100); E5 and E7 are not final, and no money or strike moves, until that 24-hour window closes, so such a record that arrives within it can still change the row (Q-101, option A; rule 4 of "Hold end states"); during that window the home stays held for the renter and no one else can reserve it, and a late record that shows both people were there makes the viewing count as done, so the hold carries on as a normal viewed hold (Q-103, SRC-036; receipt user-turn:2026-12-24/Approve all (no-show wait answers, keep approach)); the app records every request, answer, acceptance, refusal and check-in with its time, and check-ins with their location, so that which of the rows E5, E6, E7, E12, E13, E14 and E21 applies, and when, follows from these records without relying on either party's word; either party may dispute a record, and the support team decides within 48 hours (NFR-009). A dispute holds the home only as rule 3 says (Q-113, Q-114): (i) the home stays held for the renter while the support team decides a disagreement about E5 or E7 raised before the no-show wait ends, within 48 hours or E20; (ii) for a hold still running when the support team finds both were present, the hold ends 3 hours after support finds both were present (C24); a hold that has already ended is never restarted. A dispute about any other record does not hold the home.
Source: SRC-013 (Q-039), SRC-014 (Q-044, Q-051), SRC-016 (Q-057, Q-059), SRC-017 (Q-062), SRC-019 (Q-065), SRC-020 (Q-069, Q-070), SRC-021 (Q-071), SRC-022 (Q-074), SRC-023 (Q-077), SRC-024 (Q-078), SRC-032 (Q-095), SRC-034 (Q-097), SRC-035 (Q-100, Q-101), SRC-036 (Q-103), SRC-039 (Q-113, Q-114)
Rationale: komy chose these records as the proof that separates "could not view" (refund) from "changed my mind" or "did not come" (no refund) (review finding F-001).
Owner: product-owner
Priority: must
Consequence-of-omission: Refund disputes turn on one person's word against another's.
Example: Given a renter who requests a viewing at 09:00 for 17:00 the same day, when the lister confirms at 10:30, the renter checks in at 17:02 and the lister taps "I'm here" at 16:55, then both are recorded as present; given instead that the renter checks in at 17:02 and the lister taps "I'm here" only at 17:31, then the lister counts as absent and the hold ends in E7 with a refund. Given a hold ending at 10:00 on day 3 and a request made at 20:00 on day 1 that is still unanswered at 08:00 on day 2, then the renter may cancel with a full refund (E6 (a)) or ask again until 10:00 on day 2; a renter who asks again at 11:00 on day 2 has changed their mind (E12 (d)); a renter who does nothing reaches 10:00 on day 3 with the request unanswered, and the hold ends in E6 (b) with a refund.
Acceptance-oracle: (1) A viewing time can only be requested, answered, accepted or refused in the app, by the renter and by the account that listed the home. (2) Each request, answer (confirmation or offered time), acceptance and refusal is recorded with its time, and the 12-hour limit and the 24-hour mark are visible to both parties. (3) The renter's check-in and the lister's "I'm here" each record time and phone location, and one made more than 30 minutes before or after the confirmed viewing time does not count; one made without signal counts only if it carries the in-person code and reaches the app within 24 hours of the close of the check-in window, and otherwise does not count (Q-095, Q-097, R-32); before that 24-hour window closes, no refund, landlord payment or strike from E5 or E7 happens, and one that arrives within it decides the row (Q-101); until it closes the home accepts no new reservation, and a late record showing both were present leaves the hold running as a viewed hold, not E5 or E7 (Q-103). (4) The app books no viewing from a request made after the 24-hour mark, and none for a time after the hold ends (Q-065). (5) Once a request goes 12 hours without an answer, the renter is offered "cancel with full refund" and, before the 24-hour mark, "ask again", which starts a new 12 hours; a renter who asks again after the mark gets no booking (oracle 4) and the hold ends in E12 (d), fee to the landlord (Q-074 point 4, R-28); before the renter can do so, the app tells them that asking again after the mark counts as a change of mind with no refund, and that doing nothing keeps the refund of E6 (b) (CON-003); the exact screens and steps are design input (PQ-80). (6) When the only offered time is after the hold would end, the renter is offered "accept and extend the hold" (E14 (a)) and "cancel with full refund" (E14 (b)). (7) For every test hold, the row among E5, E6, E7, E12, E13, E14 and E21 that "Hold end states" gives for the recorded facts is the one applied, at the moment the design's hold state flow names (CON-007).
Assumptions: The 12 hours count from the renter's request (R-10, confirmed Q-051). R-22, confirmed by komy (Q-062, SRC-017): when neither checks in, E5 applies. How close the phone must be to the home to count as checked in is a Gate 3 detail; RISK-018 covers location failures and faking. Reading R-25, confirmed by komy (Q-077, SRC-023): the second offered time must fall inside the extended hold. Reading R-28, confirmed by komy (Q-077, SRC-023): asking again after the 24-hour mark ends the hold at that request; its timing part is a design input since Q-078 (SRC-024). How late in the hold a viewing may be confirmed so that check-in and the verdict fit before the hold ends is a design input (F-033, PQ-80).
Dependencies: FR-020, NFR-009, CON-007
Open-questions: none (Q-101 and PQ-100 answered, SRC-035; Q-103 answered, SRC-036)

## FR-031 - Strikes and removal of landlords, agents and caretakers
Owning-gate: 2
Links: BR-006, BR-002
Verification: VER-045, VER-054, VER-055
Applies-to: Kenya and Qatar
Statement: Landlords, and the agents and caretakers who list for them, get strikes exactly as the "Strikes" column of the "Hold end states" table says for the row that ended the hold, and no others; each hold ends in one row, so one hold never gives one person the strikes of two rows; when an agent or caretaker fails a duty they carry for the landlord (confirming viewing times, attending, answering questions, attaching the contract), both get a strike (Q-059), which the table applies in E6, E7, E9 (b) (Q-076; caretakers carry the same report duty and strike as agents, Q-079) and E18 (reading R-21 as confirmed in Q-062 and changed by Q-064 and Q-067); strikes expire after 12 months; at 3 strikes the person is removed: their approval is withdrawn, the badge removed and their listings stop being shown, and a hold on a home whose landlord, or whose listing agent or caretaker, is removed ends in E15 (Q-092). A tour removed during a hold (E24) gives no strike unless fraud is found behind it; then whoever listed the home gets one strike, added when the fraud is found, also after the hold ended, and the fraud rule still lets the registration approver remove them at once (Q-097, reading R-33, confirmed in Q-100). Forged documents mean removal at once, without strikes, decided by the registration approver and checked by the backup person. A removed person cannot sign up again with the same ID: a sign-up whose ID number matches the scrambled marker kept for 5 years after removal (FR-025, Q-058) is refused. The support team can remove a renter who repeatedly makes reports of renting elsewhere that are found false (Q-074 point 3, reading R-29); only reports the renter made count (Q-079).
Source: SRC-013 (Q-039, Q-042), SRC-014 (Q-044, Q-051, Q-052), SRC-015 (Q-054), SRC-016 (Q-058, Q-059), SRC-017 (Q-062, Q-063), SRC-018 (Q-064), SRC-019 (Q-066, Q-067), SRC-021 (Q-072), SRC-022 (Q-073, Q-074, Q-075), SRC-023 (Q-076, Q-077), SRC-024 (Q-079), SRC-032 (Q-088, Q-092), SRC-034 (Q-097), SRC-035 (Q-100)
Rationale: Gives RISK-002 (fake listings) a step that stops a bad landlord or go-between, not only one listing, and a fast stop for forgery (review finding F-009).
Owner: product-owner
Priority: must
Consequence-of-omission: A landlord or go-between proven to mislead renters, or caught forging documents, could keep listing or sign up again.
Example: Given a landlord with 2 strikes from the last 12 months, when the support team confirms a mismatch on another of their homes, then the landlord has 3 strikes and is removed, their listings stop being shown, and a renter holding one of their homes is refunded in full; given a landlord whose only strike is 13 months old, then it no longer counts.
Acceptance-oracle: (1) For every "ends" row of "Hold end states", on a home the landlord listed and on one an agent or caretaker listed, exactly the strikes in that row's "Strikes" column are added, each with its date and the row as reason, and no others. (2) A report of renting elsewhere left unanswered for 48 hours (E9 (b)) adds 1 strike to the agent or caretaker who listed and 1 to the landlord, or 1 to a landlord who listed, with a caretaker treated as an agent (Q-079); one the lister admits before a match (E9 (d)) adds none (Q-076); a report the support team made and finds false adds none (rule 13, R-31). (3) A strike older than 12 months no longer counts, and at 3 counting strikes the person is removed: approval withdrawn, badge removed, listings no longer shown. (4) Every hold on a home whose landlord, or whose listing agent or caretaker, is removed ends in E15 with no strike from that row; a tour removed during a hold (E24) adds no strike, and fraud found behind it adds 1 strike to whoever listed the home, also after the hold ended (Q-092, Q-097, R-33). (5) A forgery removal is recorded with the approver's decision and the backup person's check. (6) Sign-up with the ID number of a person removed in the last 5 years is refused. (7) The support team can remove a renter with more than one report of renting elsewhere, made by that renter, found false, and cannot do so on one such report (R-29, Q-079).
Assumptions: Reading R-18: an agent's or caretaker's own strikes follow the same 3-strike rule; komy to confirm (Q-055). R-21 (which agent failures give strikes) is confirmed by komy in Q-062 and changed in Q-064 (SRC-018) so a landlord who lists their own home also gets a strike in E6 and E7, and R-23 (5 years count from removal) in Q-063 (SRC-017). E15 also applies when the agent or caretaker who listed a home on hold is removed (Q-092, SRC-032). The E24 fraud strike rests on reading R-33, confirmed by komy in Q-100 (SRC-035). The E18 strike and "repeat false reporter" rest on readings R-27 (b) and R-29, confirmed by komy (Q-077, SRC-023). How a removed renter is kept from signing up again is a Gate 3 detail.
Dependencies: FR-022, FR-021, FR-002, FR-024, FR-025, FR-029
Open-questions: Q-055

## FR-032 - Full contract terms shown before paying
Owning-gate: 2
Links: BR-013, BR-008
Verification: VER-046
Applies-to: Kenya and Qatar (contract law: pending Q-015, RN-05)
Statement: Before paying the reservation fee, the renter can read the full contract attached to the listing, including rent, deposit, notice period and house rules; the version shown when the renter paid is kept with the reservation, so a later change by the landlord can be detected; refusing that same version after paying, or not accepting a landlord change after payment, ends the hold in row E3 or E4 of "Hold end states", whose fee those rows set.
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
Statement: For a home where a tenant lives, the tenant confirms permission to film in the app with a code sent to the tenant's phone; no occupied home is filmed or listed until that confirmation is recorded; filming takes place only when the tenant is not there. If the tenant withdraws permission, the tour is removed within 24 hours, and the home is filmed again when it is empty. A tour removed while the home is on hold ends the hold in row E24 of the "Hold end states" table: the renter is refunded, with no strike unless fraud is found behind the removal (Q-092, Q-097).
Source: SRC-012 (Q-014), SRC-014 (Q-049), SRC-032 (Q-092), SRC-034 (Q-097)
Rationale: Makes the tenant's permission something that can be shown later rather than the lister's word (review finding F-010); Kenyan decisions have required express consent for filming (SRC-008, low to medium).
Owner: data-owner
Priority: must
Consequence-of-omission: Tenants are filmed on the lister's word alone, and there is no proof of consent if a tenant or the regulator complains.
Example: Given a lister registering an occupied flat, when the tenant enters the code sent to their phone, then the permission is recorded with its date and filming can start; given a tenant who withdraws permission on 2027-06-01 at 09:00, then the tour is gone from the listing by 2027-06-02 at 09:00.
Acceptance-oracle: (1) Filming of a home marked occupied cannot start until the tenant's code confirmation is recorded with its date. (2) No occupied home is listed without that record. (3) After a withdrawal, the tour is no longer shown within 24 hours. (4) A home whose tour was removed is not shown with a tour again until it is re-filmed.
Assumptions: How the tenant withdraws, and how long the permission record and the tenant's phone number are kept, are open (Q-055). What happens to a renter's hold on a home whose tour is removed is settled by Q-092 (row E24, SRC-032). Live viewings of occupied homes and neighbours in street clips are open (Q-036).
Dependencies: FR-004, FR-005
Open-questions: Q-036, Q-055

## NFR-001 - The hold ends exactly when the design's hold state flow says, within komy's time limits
Owning-gate: 2
Links: FR-020
Verification: VER-019, VER-056
Applies-to: Kenya and Qatar
Quality: correctness (timing)
Source: SRC-010 (Q-017), SRC-014 (Q-044), SRC-016 (Q-056), SRC-020 (Q-070), SRC-021 (Q-071, Q-072), SRC-022 (Q-074, Q-075), SRC-024 (Q-078), SRC-032 (Q-093), SRC-035 (Q-101), SRC-036 (Q-103), SRC-039 (Q-113, Q-114)
Owner: product-owner
Priority: must
Scenario: A renter (source) pays a reservation fee (stimulus) in the live service (environment) on a listing (artifact); the home is held and released automatically at the moment the design's hold state flow gives (CON-007), within the owner time limits of "Hold end states" (response).
Measure: 100% of holds end within 5 minutes of the moment the hold state flow gives for the "ends" row that ended the hold; with no "extends" row, no 24-hour no-show wait running at 72 hours and no earlier "ends" row, that moment is 72 hours after payment is confirmed; the end moves only through the "extends" rows E11, E14 (a), E16 (c), E21, E22 and E23 and the 24-hour no-show wait before E5 or E7 is final, during which the home stays held for the renter, also past 72 hours (rule 3, rule 4, Q-103), and the three extensions of rule 3 added by Q-114 ((i) the home stays held for the renter while the support team decides a disagreement about E5 or E7 raised before the no-show wait ends, within 48 hours or E20; (ii) for a hold still running when the support team finds both were present, the hold ends 3 hours after support finds both were present (C24); a hold that has already ended is never restarted; (iii) the home stays held for the renter while the support team decides the disagreement the app opens for a hold whose facts cannot be proved after a restore (C25), within 48 hours or E20; these 48 hours count every day, weekends included, Q-111; a dispute about any other record does not hold the home), where E16 (c) moves every deadline that falls inside an outage of the app or the payment service later by exactly the outage's length (Q-093); 0 holds end at a moment the state flow does not give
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
Verification: VER-007
Applies-to: Kenya and Qatar
Quality: accuracy
Source: SRC-010 (Q-011, Q-018), SRC-012 (Q-023), SRC-014 (Q-048, Q-050), SRC-016 (Q-060), SRC-041 (Q-146)
Owner: risk-owner
Priority: must
Scenario: A tester, or a renter at a viewing (source), measures the length and width of an area of a listed home with a tape and photographs the tape (stimulus) during a test, a sample re-measurement or a mismatch report (environment) for its listing (artifact); the floor area shown on the listing, measured by hand (Q-146), is close to the floor area worked out from the tape (response).
Measure: every shown floor area, in square metres, is within 5% above or below the floor area worked out from tape length times tape width (main rectangle for odd-shaped rooms), the 5% taken of that tape floor area (Q-060); for a tape area of 12.0 square metres, 11.4 to 12.6 passes and 11.3 or 12.7 fails; 0 confirmed listings outside 5%
Verification-method: sample re-measurement after launch and review of mismatch reports with tape photos; how many listings the sample re-measures, how often and who does it is open (PQ-148); with the Gate 3 camera spike no longer run (Q-146), nothing checks sizes before launch
Assumptions: (a) Listers measure honestly and correctly. (b) A renter brings a tape measure to the viewing, since a 5% difference cannot be seen by eye. Neither is stated by komy; both are carried as RISK-017. (c) Reading R-34: the 5% rule applies to the typed-in sizes (PQ-147).

## NFR-006 - Refunds paid within 3 days
Owning-gate: 2
Links: FR-021, FR-022
Verification: VER-020, VER-021
Applies-to: Kenya and Qatar
Quality: timeliness
Source: SRC-012 (Q-020), SRC-014 (Q-044, Q-045)
Owner: product-owner
Priority: must
Scenario: A renter (source) becomes due a refund because an "ends" row of the "Hold end states" table whose "Fee goes to" column says refund ended the hold (stimulus) in the live service (environment) for a reservation (artifact); the fee is returned (response).
Measure: 100% of refunds sent within 3 days (72 hours) of the row being recorded (for a row ended by a support team decision, of that decision; for E20, of the decision time limit passing); the support team's own decision time is 24 hours for mismatch alerts (NFR-007), 3 days from the report for reports of renting elsewhere (Q-074) and 48 hours for other disagreements (NFR-009)
Verification-method: automated test with a controlled clock and a payment stand-in; monthly report after launch

## NFR-007 - Mismatch alerts are decided within 24 hours
Owning-gate: 2
Links: FR-022
Verification: VER-021
Applies-to: Kenya and Qatar
Quality: timeliness
Source: SRC-013 (Q-042), SRC-039 (Q-111)
Owner: product-owner
Priority: must
Scenario: A renter (source) raises a mismatch alert (stimulus) in the live service (environment) on a listing (artifact); the listing shows "under review", new reservations pause, and the app support team records a decision (response).
Measure: 100% of mismatch alerts decided within 24 hours of being raised, counted as elapsed time every day, weekends and nights included (Q-111); a listing stays "under review" for at most 24 hours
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
Source: SRC-012 (Q-020), SRC-014 (Q-045), SRC-039 (Q-111, Q-113)
Owner: product-owner
Priority: must
Scenario: A landlord or renter (source) raises a disagreement about a hold outcome other than a mismatch alert or a report of renting elsewhere (handled under rule 10 of "Hold end states": the lister answers within 48 hours of being asked and the support team decides within 3 days of the report, Q-074, SRC-022), for example who was at the viewing, or the app opens one itself for a hold whose facts cannot be proved after a restore (C25, Q-113) (stimulus), in the live service (environment) for a reservation (artifact); the app support team records a decision, and if it does not decide in time the renter is refunded (response).
Measure: 100% of such disagreements decided within 48 hours of being raised, counted as elapsed time every day, weekends and nights included (Q-111); 100% of disagreements not decided within 48 hours end in row E20 of "Hold end states" (refund to the renter, sent within 3 days, NFR-006)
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

## NFR-011 - The app is available 99.5% of each month
Owning-gate: 2
Links: OUTCOME-001, BR-008
Verification: VER-057
Applies-to: Kenya and Qatar (Qatar: pending RN-05)
Quality: availability
Source: SRC-032 (Q-095 "99.5% monthly availability")
Owner: product-owner
Priority: must
Scenario: Renters and listers (source) use the app to browse, reserve, book viewings, check in and sign (stimulus) in the live service at any time of day (environment) on the app and its server (artifact); the service is up and answers (response).
Measure: the app is available at least 99.5% of each calendar month (at most 3 hours 36 minutes of downtime in a 30-day month, 3 hours 43 minutes in a 31-day month); how availability is measured and what counts as down is design input; deadlines inside any outage move later (E16 (c))
Verification-method: monthly availability report from an external check of the live service after launch; before launch, a test that a recorded outage is counted in the month's figure

## NFR-012 - 9 of 10 tours start within 5 seconds on about 5 megabits per second 4G
Owning-gate: 2
Links: BR-009
Verification: VER-060
Applies-to: Kenya and Qatar (Qatar: pending RN-05)
Quality: performance
Source: SRC-032 (Q-095 "tour starts within 5 seconds on typical 4G"), SRC-035 (Q-102 "9 of 10 tour plays start within 5 seconds on a mid-range Android phone with a 4G connection of about 5 megabits per second")
Owner: product-owner
Priority: must
Scenario: A renter (source) opens a listing's tour (stimulus) on a phone with a typical 4G connection in the live service (environment) in the app (artifact); the tour starts playing (response).
Measure: at least 9 of every 10 tour plays start playing within 5 seconds of the renter opening the tour, on a mid-range Android phone with a 4G connection of about 5 megabits per second ("typical 4G", Q-102)
Verification-method: timed test on test phones over 4G in Kenya before the Kenya launch and in Qatar before the Qatar launch; time-to-start measured on real plays after each launch

## NFR-013 - Tour and clip uploads resume after a lost signal
Owning-gate: 2
Links: FR-005
Verification: VER-058
Applies-to: Kenya and Qatar (Qatar: pending RN-05)
Quality: reliability (weak signal)
Source: SRC-032 (Q-095 "uploads resume after lost signal")
Owner: product-owner
Priority: must
Scenario: A lister (source) uploads a tour or street clip filmed in the app (stimulus) when the phone loses signal part-way (environment) in the app (artifact); the upload carries on from where it stopped when signal returns, without filming again (response).
Measure: 100% of uploads interrupted by a lost signal resume from where they stopped once signal returns, with no refilming and no duplicate tour
Verification-method: automated and manual test on test phones cutting the network part-way through an upload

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
Statement: The renter's reservation fee is held by a licensed payment provider, not by the app, until the hold's outcome is clear, and is then paid to the landlord or refunded to the renter on the app's instruction. Which provider is a Gate 3 choice; komy named M-Pesa only as an example. Only a provider that extends the holding time on the app's instruction may be chosen, so that a hold still running at the provider's longest holding time keeps its money and its row (Q-110). Whether this arrangement is lawful, and whether the app needs its own authorisation, is for a lawyer to confirm.
Source: SRC-013 (Q-039 "Money held by a licensed payment provider such as M-Pesa, not the app, until the outcome is clear, lawyer to confirm"); SRC-008 point 4; SRC-039 (Q-110 "choose only a payment provider that extends the holding time on instruction")
Owner: sponsor
Rationale: komy's decision; using an already authorised provider may avoid the app needing payment authorisation in Kenya (SRC-008, low; RISK-004). Failed and reversed payments and outages are settled by Q-093 (E16, SRC-032).
Open-questions: Q-015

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

## CON-007 - The design defines the hold as a tested state flow, bound by komy's outcomes
Owning-gate: 2
Links: BR-008, FR-020, FR-021, FR-029, FR-031
Verification: VER-056
Applies-to: Kenya and Qatar
Statement: The design stage must define the reservation hold as a step-by-step state flow (each state the hold can be in, each event and timer that moves it, and the outcome each path reaches) that covers every combination of komy's time limits in "Hold end states": the 3-day hold, the lister's 12 hours to answer a request, the 24-hour request deadline, the lister's 12 hours for a second offer, the one-time 24-hour extension, the 30-minute check-in window, the 5 signing days, the lister's 48 hours to answer a report, the support team's 3 days to decide a report, 24 hours for a mismatch alert and 48 hours for other disagreements, the 10 minutes for the payment provider to confirm a payment (E16 (a)), the 24-hour wait for landlord money in E5 and E13, and the 24 hours in which a check-in made without signal may arrive, during which the home stays held for the renter and E5 and E7 are not final, and after which a late record showing both were there leads on as a normal viewed hold (Q-101, Q-103), the home held while the support team decides a disagreement about E5 or E7 raised before that wait ends or one the app opens for a hold whose facts cannot be proved after a restore (C25), and, for a hold still running, the hold ending 3 hours after support finds both were present (C24), never restarting an ended hold (Q-113, Q-114), together with the other "extends" rows (E11, E14 (a), E16 (c), E22, E23). The support team's limits count elapsed time every day, weekends included (Q-111). Every path must end in exactly one outcome that the table gives (who gets the fee, whether the renter is refunded, who gets strikes); the flow may settle timing and precedence but may not create, drop or change an outcome or a time limit, and must keep every order an owner answer fixes (rule 5). The design inputs marked in "Hold end states" are its starting point; each timing corner in PQ-80 must have a stated answer in the flow. Each path through the flow has an automated test with a controlled clock. A path whose outcome the table does not settle, or that would need an outcome or limit changed, goes back to komy before design approval.
Source: SRC-024 (Q-078 "the detailed step-by-step hold timing moves to the design stage to be drawn as a flow and checked with automatic tests, bound by those decisions"); SRC-032 (Q-090, Q-093), SRC-034 (Q-097) for the limits the amendment added; SRC-035 (Q-101) and SRC-036 (Q-103) for the 24-hour no-show wait; SRC-039 (Q-111, Q-113, Q-114) for the support-decision extensions and every-day support limits; reviews requirements-004 and requirements-005 (timing corners)
Owner: architect
Rationale: komy's decision Q-078, after five review passes (requirements-001 to requirements-005) kept finding new clashes between timers in a prose table; a state flow can be checked for every combination, which prose cannot.
Open-questions: PQ-80

## CON-008 - Android phones first at launch, iPhone later
Owning-gate: 2
Links: OUTCOME-001, FR-005
Verification: VER-059
Applies-to: Kenya and Qatar
Statement: At launch the phone app is offered for Android phones; an iPhone version follows later, when komy decides. Everything the requirements ask of the phone app at launch is met on Android.
Source: SRC-032 (Q-096 "Android first at launch, iPhone later"; answers Q-085)
Owner: sponsor
Rationale: komy's decision Q-096.
Open-questions: none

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

## RISK-017 - Room sizes may be wrong or inflated (camera measuring dropped, sizes typed in by the lister)
Owning-gate: 2
Links: BR-010, FR-013, NFR-005
Verification: VER-007, VER-039
Applies-to: Kenya and Qatar
Statement: komy first wanted the app camera to measure every room, bathroom and balcony within 5% (Q-023). komy then dropped camera measuring (Q-146), so that part of this risk is gone, and with it the measuring test (SPIKE-001) and the answers that set it up (Q-082 pass line, Q-083 who runs it, Q-124 how the pass line counts; Q-116's trigger, SPIKE-001 reporting, will never come, PQ-150). What remains: every floor area on every listing is now a number the lister types in. It can be wrong, from a careless measurement, or inflated on purpose. Nothing checks it before launch or before a renter's viewing, and a gap of 5% cannot be seen by eye, so it is found only when a renter measures with a tape at the viewing, or in an after-launch sample whose size, frequency and owner are open (PQ-148). The 5% rule on these sizes is itself reading R-34 (PQ-147). Under komy's guardrail (Q-011) size is the part of "never looks better than reality" this change weakens most.
Likelihood: medium
Impact: high
Treatment: proposed reduce, with the controls the requirements already have: the "measured by hand" label (FR-013), the 5% rule (NFR-005, reading R-34), the renter's match check (FR-010), the mismatch alert with tape photos (FR-022) and the strike rule (FR-031), plus the after-launch sample re-measurement (VER-007, PQ-148). These rest on two assumptions komy has not stated: listers measure honestly and correctly, and renters bring a tape measure to check. Whether to add any control (for example asking renters to bring a tape) is komy's choice; acceptance of the remaining risk is the risk-owner's decision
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

## RISK-019 - False reports of renting elsewhere used to get a refund after a change of mind
Owning-gate: 2
Links: BR-008, FR-031
Verification: VER-054
Applies-to: Kenya and Qatar
Statement: A renter who no longer wants the home could report that the landlord rented it to someone else (review finding F-028 (b)). If the lister does not answer the support team within 48 hours of being asked, the report counts as true (Q-074 point 2), so the renter is refunded and the landlord, and an agent or caretaker who listed, get a strike (E9 (b), Q-076) even when the report was false. A report also pauses the home for new reservations at once (Q-072), so a false report blocks other renters for up to 3 days. This reopens, through a report, the change-of-mind escape that the 24-hour mark (Q-065) and the two-refusal rule (Q-069) closed for viewing requests. What a report must contain, beyond naming the reservation and saying what happened (Q-070), is not set.
Likelihood: medium
Impact: medium
Treatment: proposed reduce: the lister has 48 hours to answer once asked and the support team decides on the evidence within 3 days of the report (Q-074 point 2); a report the renter made that is found false gives the renter no refund and ends the hold with the fee to the landlord (Q-074 point 3, Q-076, E19), while a report the support team made and finds false costs the renter nothing (Q-079, rule 13, R-31); the app asks the lister automatically the moment a report is made, so the 48 hours start at once and a silent lister cannot escape E9 (b) through a late request (Q-088, SRC-032); a report made during the 24-hour no-show wait is checked after the no-show facts are settled, so a renter who did not come cannot turn the landlord's E5 fee into a refund by reporting (Q-109, SRC-039, rule 10); the support team can remove repeat false reporters (Q-074 point 3, reading R-29); each report and its outcome is recorded against the renter's account so repeats can be seen (FR-031 oracle (7)); a lister who answers in time is not struck through silence; acceptance is the risk-owner's decision
Acceptance-owner: risk-owner
Residual: yes

## RISK-020 - Overlapping timers leave a hold with no outcome, or with an outcome komy did not set
Owning-gate: 2
Links: BR-008, FR-021, FR-031
Verification: VER-056
Applies-to: Kenya and Qatar
Statement: The hold runs up to fourteen owner time limits and six kinds of extension, plus the 24-hour no-show wait that keeps the home held (Q-103) and the support-decision extensions added after it (rule 3: the hold while support decides after the wait, C24 and C25; Q-113, Q-114), at once (see CON-007). Five review passes (requirements-001 to requirements-005) each found new combinations the prose table did not settle, for example a viewing confirmed at or near the hold end (F-033), a late support request turning a strike into a plain refund (F-035), a late "ask again" (F-036) and a signature during an open report (F-037). Any combination left out of the design can end a hold with no rule for the fee, or with a fee or strike outcome nobody decided, which touches renters' money and listers' removal.
Likelihood: high
Impact: high
Treatment: proposed reduce: the design defines the hold as a state flow covering every combination of the timers, bound by komy's outcomes, with an automated test per path (CON-007, VER-056); the open corners from reviews 004 and 005 are listed in PQ-80 and each needs a stated answer in the flow; a path the outcomes do not settle goes to komy before design approval; acceptance is the risk-owner's decision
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
Method: automated test with a payment stand-in returning success and failure, and a month with no payment, in which listings stay shown on days 1 to 7 after the due date and stop at the end of day 7, and a payment inside those 7 days keeps them shown (Q-093); an agent account with several landlord-approved homes paying one subscription; a subscription that lapses while one home is on hold and another is in its signing days: both run to their end and neither home accepts a new reservation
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
Method: automated test that every recorded area (each room including hall, kitchen and living room, each bathroom, each balcony) has a floor area in square metres, that hand-measured areas carry the "measured by hand" label and odd-shaped rooms their note; after launch, sample re-measurement of listed homes (how many listings, how often and by whom is open, PQ-148) by tape length times width (main rectangle for odd shapes) against the 5% limit on floor area, and review of size mismatch reports with tape photos; boundary cases against a tape area of 4.0 m by 3.0 m (12.0 square metres): shown 12.6 and 11.4 pass, shown 12.7 and 11.3 count as a mismatch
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

## VER-012 - Every size is typed in from a tape measurement and labelled "measured by hand"
Owning-gate: 2
Method: automated check that every stored floor area is a size typed in during registration and marked "measured by hand"; test that the label always shows next to the floor area on the listing; manual check on a test phone that no registration step measures a floor area with the camera (Q-146)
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
Method: automated test with a controlled clock, checking: (1) the fee equals the set share of rent; (2) a payment confirmed within 10 minutes starts the hold, one not confirmed in 10 minutes is shown as failed and starts none, and a second renter cannot reserve while a hold runs, including the signing days (E23), an open report (E22) and the 24-hour no-show wait before E5 or E7 is final (rule 4, Q-103); (3) with no "extends" row, no 24-hour no-show wait running and no "ends" row before then, the hold ends 72 hours after payment is confirmed, and a 24-hour no-show wait running at 72 hours keeps the home held for the renter until the wait closes (rule 3, Q-103); (4) each "extends" row of "Hold end states" (E11, E14 (a), E16 (c), E21, E22, E23) moves the end as the design's hold state flow gives (CON-007), E21 only once per hold, and an outage over a deadline moves that deadline later by exactly the outage's length; and each support-decision extension of rule 3 holds the home as it says: (i) the home stays held for the renter while the support team decides a disagreement about E5 or E7 raised before the no-show wait ends, within 48 hours or E20; (ii) for a hold still running when the support team finds both were present, the hold ends 3 hours after support finds both were present (C24); a hold that has already ended is never restarted; (iii) the home stays held for the renter while the support team decides the disagreement the app opens for a hold whose facts cannot be proved after a restore (C25), within 48 hours or E20 (Q-113, Q-114); a dispute about any other record (for example E12 (a)) does not hold the home; (5) no other fact than these rows, the 24-hour no-show wait and these support-decision extensions moves the end; (6) a hold ended early by an "ends" row frees the home at the moment the row names (for example E12 (a) at the 24-hour mark); (7) both parties see the end time update after each change
Environment: test copy with made-up data and a payment stand-in
Evidence-owner: tester (building team)

## VER-020 - Fee release and refund cases
Owning-gate: 2
Method: automated test with a controlled clock and a payment stand-in, run once for each decided "ends" row of "Hold end states", checking: (1) the fee goes to the party in the row's "Fee goes to" column at the moment it names; (2) a landlord payment reaches only the landlord's own account, never an agent or caretaker, and one due while a payout number change waits goes at the row's moment to the previous verified number, or, only if that payment fails, to the new number at the end of the wait (C26, Q-113); (3) in E1 nothing is paid before the second signature, and in E5 and E13 nothing before 24 hours after the row is recorded (Q-090); (4) each refund is sent within 3 days of the row being recorded; (5) E17 (a), (b) and (c) are each run at the end of the 5 days after a match, including a renter who cancelled or refused the contract after the match, which pays nothing until E17 (b) or (c) (Q-079, R-30); (6) both parties' records name the row and where the fee went; (7) E19 pays the landlord at the support team's decision, also after a match, only for a report the renter made (Q-079); E16 (b) pays the landlord nothing and sends no refund on top of the reversal, E16 (a) refunds a confirmation that arrives after 10 minutes, and E24 refunds the renter (Q-092, Q-093)
Environment: test copy with made-up data and a payment stand-in
Evidence-owner: tester (building team)

## VER-021 - Mismatch alert, support decision and refund
Owning-gate: 2
Method: automated test raising an alert with tape photos (listing shows "under review", new reservations refused), then confirming it (listing hidden, refund timed against 3 days, strike for the landlord and for the agent or caretaker who listed), rejecting it (listing back to normal, renter's hold extended by the review time) and marking it false (reward points removed), with the 24-hour decision limit on a controlled clock, also across a weekend in elapsed hours (Q-111); monthly count of confirmed mismatches and decision times after launch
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

## VER-039 - No camera measuring in the design (was the phone-camera measurement spike)
Owning-gate: 2
Method: the Gate 3 phone-camera measurement spike (SPIKE-001) is no longer run (Q-146), so its pass line and test arrangements (Q-082, Q-083, Q-124) no longer apply; this checks only the camera part of RISK-017, and the remaining risk of typed-in sizes is checked by VER-007; review of the Gate 3 design confirming it has no camera measuring and takes every floor area as a typed tape measurement labelled "measured by hand"
Environment: Gate 3 design review, before design approval
Evidence-owner: architect

## VER-040 - Registration approval recorded by the approver or the named backup only
Owning-gate: 2
Method: automated test approving and refusing registrations as the approver and as the backup, and attempting it as other roles; check decision, date, decider and reason are stored and shown to the lister; check the landlord's own ID is checked for an agent's or caretaker's listing
Environment: test copy with made-up data
Evidence-owner: tester (building team)

## VER-041 - Data deleted on schedule
Owning-gate: 2
Method: automated test with a controlled clock: a live listing is never deleted; an unrented listing removed is deleted 6 months after removal, and one unpaid is deleted 6 months after its 7-day grace ends and not on the day 6 months after the unpaid due date (Q-098); a lister's ID and proofs survive while any listing is live and are deleted one year after the last ends; a rented home's listing and tour are deleted one year after the rented date; move-in photos are deleted one year after the tenancy end date and never while none is known; a renter account is deleted one year after last use; strike and mismatch records are deleted after 2 years; for a removed person only a scrambled ID-number marker is kept, it refuses a sign-up with that number, cannot be read back as the number, and is deleted 5 years after removal; payment, dispute and deletion records are not deleted; deletion logs hold no deleted content; the kinds of Q-112 follow FR-025: a lister's or landlord's account is deleted one year after their last listing ends, a check-in's precise location is replaced by distance and accuracy 90 days after the outcome is final with no case open, tape-measure photos and mismatch files go after 2 years, reviews and questions go with the listing, reward points with the renter account, staff and ID viewer logs are not deleted, and a signed contract goes one year after the tenancy end date and never while none is known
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
Method: automated test with a controlled clock and simulated phone location, by the landlord and by an agent or caretaker who listed, checking: (1) requests are answered (confirmed or a different time offered) within and after 12 hours, and each is recorded with its time; (2) check-in and "I'm here" at and away from the home, and at 29 and 31 minutes from the viewing time, count or not as rule 9 says, and one made without signal counts when it carries the in-person code and arrives 23 hours 59 minutes after the check-in window closes, and does not count without the code or when it arrives after 24 hours (Q-095, Q-097, R-32); with E5 and E7 recorded, no refund, landlord payment or strike happens before that 24-hour window closes, and a renter's check-in or lister's "I'm here" made without signal that arrives within it changes the row the records give (Q-101, option A); during that window a second renter cannot reserve the home, and a late record showing both were present (for example a lister's "I'm here" made without signal arriving 23 hours after E7 was recorded) leaves the hold running as a viewed hold that ends in a later row such as E1, E10 or E13, never in E5 or E7 (Q-103, SRC-036); (3) a request 25 hours before the hold end is booked, one 23 hours before is not, and one for a time after the hold end is not; (4) after 12 hours without an answer: a cancel gives E6 (a), asking again before the 24-hour mark starts a new 12 hours, asking again after it books nothing, is preceded by the change-of-mind notice, and gives E12 (d), and doing nothing gives E6 (b) at the hold end (Q-074 point 4, FR-029 oracles (4) and (5)); (5) offered times: accepted becomes the confirmed time, the first refusal gives E21, a second refusal gives E12 (b), no second offer within 12 hours gives E6 (c), and an offer left unanswered gives E12 (c); (6) for every run, the row among E5, E6, E7, E12, E13, E14 and E21, and its moment, follow from the records alone as "Hold end states" gives them; (7) manual check-in test on a real phone
Environment: test copy with made-up data on test phones
Evidence-owner: tester (building team)

## VER-045 - Strikes counted, expired and acted on
Owning-gate: 2
Method: automated test with a controlled clock, checking: (1) for each decided "ends" row of "Hold end states", run once on a home the landlord listed and once on a home an agent or caretaker listed, exactly the strikes in the row's "Strikes" column are added, each with its date and the row as reason; (2) E9 (b) gives 1 strike to the agent or caretaker who listed and 1 to the landlord, or 1 to a landlord who listed, and E9 (d), a report the lister admits before a match, gives no strike and refunds the renter (Q-076); (3) one hold never gives one person the strikes of two rows (for example, E8 during the signing days and no further strike at the 5-day mark); (4) a strike older than 12 months stops counting; (5) the third counting strike removes the person, and any hold on a home whose landlord, or whose listing agent or caretaker, is removed ends in E15 with no strike from that row (Q-092); a tour removed during a hold (E24) gives no strike, and fraud found behind it, also after the hold ended, gives 1 strike to whoever listed the home and none to anyone else (Q-097, R-33); (6) a forgery removal records the approver's decision and the backup's check; (7) sign-up with a removed person's ID number is refused through the scrambled marker within 5 years of removal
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
Method: inspection of the Gate 3 payment design and of test payments that every reservation fee is collected, held and paid out or refunded by the licensed payment provider on the app's instruction; inspection of the chosen provider's written terms that it extends the holding time on the app's instruction (Q-110)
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
Method: automated test with a controlled clock and a payment stand-in: a disagreement decided at 47 hours follows the decision; one still open at 48 hours refunds the renter within 3 days; the 48 hours run in elapsed time across a weekend (Q-111); a hold whose facts cannot be proved after a restore gets a disagreement opened by the app, decided or ended in E20 at 48 hours with no strike (C25, Q-113); monthly report of decision times after launch
Environment: test copy with made-up data; live report after launch
Evidence-owner: tester (building team); monthly report by product-owner

## VER-053 - Data requests answered within 14 days
Owning-gate: 2
Method: drill with made-up requests to see, correct and delete data, timed from receipt to answer against a written procedure; monthly report of answer times after launch
Environment: tabletop drill before launch; live report after launch
Evidence-owner: data-owner

## VER-054 - Reports of renting elsewhere
Owning-gate: 2
Method: automated test with a controlled clock and a payment stand-in, on a home the landlord listed, one an agent listed and one a caretaker listed, checking: (1) a report pauses new reservations at once and keeps the renter's hold open past its normal end until its outcome row (E22); a report made during the 24-hour no-show wait does not change E5 or E7, which end the hold with their own fee and strikes when final, and is checked as usual only when the facts show both were there (Q-109); (2) the app asks the lister automatically the moment the report is made (Q-088), and no answer from the lister (landlord, agent or caretaker) within 48 hours of being asked ends the hold in E9 (b) at that moment, with a refund, one landlord strike and, when an agent or caretaker listed, one strike to them (Q-079); (3) a disputed report found true ends in E9 (c), with a refund and one landlord strike; (4) a report not decided 3 days after it was made ends in E20, with a refund and no strike; (5) a report the renter made that is found false ends the hold in E19 with the fee to the landlord at once and no refund; a report the support team made that is found false does not end the hold, gives no strike, and the hold then ends in the row its other facts give (Q-079, rule 13, R-31); a report the lister admits before a match ends in E9 (d) with a refund and no strike (Q-076); (6) a report made while a request had gone more than 12 hours unanswered ends in E18 with the E6 strikes, and a missed step after the report does not end the hold (R-27); (7) the support team can remove a renter after a second report of their own found false and not after a first (R-29, Q-079)
Environment: test copy with made-up data and a payment stand-in
Evidence-owner: tester (building team)

## VER-055 - One row per hold, and the agreed precedence decides
Owning-gate: 2
Method: automated test with a controlled clock, building holds where the facts of two rows meet, checking: (1) every finished hold records exactly one "ends" row, and no later fact changes its row, fee or strikes, except the E24 fraud strike (rule 4); (2) a cancel after a request went 12 hours unanswered gives E6 (a), not E2, and a cancel when only a time after the hold was offered gives E14 (b), not E2; (3) before a match, a landlord marking the home rented with no request unanswered for over 12 hours gives E9 (a) with no strike, and with such a request gives E18 with the E6 strikes (Q-074 point 1); (4) E8 recorded during the signing days gives one landlord strike and no E17 (a) at the 5-day mark; (5) removing the landlord, or the agent or caretaker who listed, during a hold gives E15 whatever else is pending, and a payment reversal (E16 (b)) or a tour removal (E24) ends the hold also while a report is open (Q-092, Q-093); (6) a disagreement not decided in time, including a mismatch alert not decided in 24 hours, gives E20 over the disputed row, and both signatures completed while a report is checked give E1 and close the report (Q-089, Q-092); (7) where two rows' facts complete at the same moment, the row the design's hold state flow selects is recorded, it keeps every order an owner answer fixes, and its fee and strikes are those of a row in the table (R-26, CON-007)
Environment: test copy with made-up data and a payment stand-in
Evidence-owner: tester (building team)

## VER-056 - Hold state flow covers every timer combination and is tested path by path
Owning-gate: 2
Method: (1) design review at Gate 3: the hold state flow lists every state, event and timer named in CON-007, and every path ends in one outcome that "Hold end states" gives; (2) the review traces each design input in that section (rules 2 to 6, 8 to 10, 13, 14, R-26, R-27 (a), (c), (d), timing of R-28) to where the flow honours it, or to komy's decision where it could not; (3) each timing corner in PQ-80 has a stated answer in the flow; (4) no path creates, drops or changes a fee, refund or strike outcome or an owner time limit; (5) an automated test with a controlled clock exists for each path, including timers that end at the same minute and one minute apart, and deadlines that fall inside an outage (E16 (c)), and paths through the 24-hour wait before E5 or E7 is final, in which no second renter can reserve the home, so no path holds one home for two renters, and a late record showing both were present continues as a viewed hold (Q-101, Q-103), and paths through the support-decision extensions of rule 3 (a disagreement raised during that wait, C24 and C25, Q-113, Q-114); (6) the test suite passes before delivery; (7) a path the outcomes do not settle is recorded as a question to komy and kept out of the build until answered
Environment: design review at Gate 3; test copy with made-up data, a controlled clock and a payment stand-in at Gate 4
Evidence-owner: architect (design review); tester (building team) (tests)

## VER-057 - Monthly availability of at least 99.5%
Owning-gate: 2
Method: (1) before launch, a test that a simulated outage is recorded and counted in the month's availability figure; (2) after launch, a monthly report from an external check of the live service showing the month's availability against 99.5% and every outage window
Environment: test copy before launch; live service after launch
Evidence-owner: tester (building team) before launch; product-owner (monthly report)

## VER-058 - Upload resumes after lost signal
Owning-gate: 2
Method: upload test on test phones that cuts the network part-way through a tour upload and a street clip upload and restores it, checking: (1) each upload resumes from where it stopped once signal returns; (2) no refilming is needed; (3) no duplicate tour or clip is created
Environment: test copy with made-up data on test phones
Evidence-owner: tester (building team)

## VER-060 - 9 of 10 tours start within 5 seconds on about 5 megabits per second 4G
Owning-gate: 2
Method: (1) timed test on test phones over 4G in Kenya before the Kenya launch, and in Qatar before the Qatar launch (Qatar: pending RN-05): time from opening a tour to its first frame, on mid-range Android test phones with a 4G connection of about 5 megabits per second, passing when at least 9 of every 10 plays start within 5 seconds and failing otherwise (Q-102, SRC-035); (2) after each launch, time to start measured on real plays in that country and reported to komy
Environment: test copy with made-up data on test phones; live service after launch
Evidence-owner: tester (building team)

## VER-059 - Launch build runs on Android
Owning-gate: 2
Method: inspection of the launch release: an Android app is published and every launch test (the VER checks in this file that touch the phone app) is run on Android phones; no iPhone build is required for launch
Environment: release candidate on test Android phones
Evidence-owner: tester (building team)

## Proposed questions
For the lead to record and ask. Ranked by decision impact. Resolution owner:
the lead. Answer owner for every question: komy (capacity named per
question). Answered since the last pass and applied in this rework: Q-056
to Q-061 (komy, 2026-12-22, cited as SRC-016), so the earlier proposal on
the signing days (now Q-056) is removed. Still open in the register: Q-008, Q-010, Q-012, Q-013, Q-015,
Q-026, Q-027 (Gate 2, non-blocking), Q-030, Q-035, Q-036, Q-037 (Gate 3,
non-blocking), Q-086, Q-094 (Gate 5, non-blocking). Q-100, Q-101 and
Q-102 (komy, 2026-12-24, cited as SRC-035) are answered and applied. Open in the register but settled in
substance by later answers, for the lead to close or narrow: Q-029 (weak
signal) by Q-095; Q-043 by Q-093 except whether to show when a rented home
becomes available again, which stays open; Q-055 by Q-092 for R-20 and a
hold on a home whose tour is removed, while R-15 to R-19, the tenancy end
date and how a tenant withdraws permission stay open; Q-080 (PQ-80) by
Q-088, Q-089 and Q-091 (see PQ-80 status below); Q-085 by Q-096 (SRC-032). Q-062 and Q-063 (komy, 2026-12-22, cited as SRC-017) are answered and
applied, so PQ-62 and PQ-63 are removed. Q-064 to Q-068 (komy, 2026-12-22,
cited as SRC-018 and SRC-019) are answered and applied. Q-069 and Q-070
(komy, 2026-12-22, cited as SRC-020) are answered and applied, so PQ-69 and
PQ-70 are removed. Q-071 and Q-072 (komy, 2026-12-22, cited as SRC-021)
are answered and applied, so PQ-71 and PQ-72 are removed. Q-073, Q-074
and Q-075 (komy, 2026-12-22, cited as SRC-022) are answered and applied in
this rework of review requirements-004, so PQ-73 is removed. Q-076 and
Q-077 (komy, 2026-12-23, cited as SRC-023) are answered and applied: the
outcomes of reports of renting elsewhere in E9 (b), E9 (d) and E19 are set,
and readings R-25 to R-29 are confirmed, so PQ-76 and PQ-77 are removed.
Q-078 and Q-079 (komy, 2026-12-23, cited as SRC-024) are answered and
applied in this rework of review requirements-005. No money or strike
outcome is left undecided, so no blocking question is proposed. Two
non-blocking questions are proposed, ranked by decision impact:

PQ-80 (non-blocking; Gates 3 and 4)
- Question: The design will draw the hold as a step-by-step flow and test
  every path (CON-007). For each timing corner below, the design will
  propose an answer that keeps your money and strike decisions; do you
  accept each proposed answer at design approval? Corners from review
  requirements-005: (1) a viewing confirmed at or near the hold end, so the
  30-minute check-in window or the renter's verdict would fall after it, and
  E14 (a), whose extension ends exactly at the viewing time (F-033); (2) the
  second offered time falling at the end of the 24-hour extension (F-033);
  (3) the latest time the support team must ask the lister after a report,
  so the lister's 48 hours fit inside the 3 days and a silent lister still
  gets the E9 (b) strike (F-035); (4) what the app shows and does when the
  renter tries to ask again after the 24-hour mark (F-036); (5) whether
  signing (E1) can end a hold while a report is open, and what happens to a
  signed deal if the report is then found true or false (F-037, R-27 (d)).
  Corners from review requirements-004, settled in outcome but not in timing:
  (6) how two or more extensions combine in one hold (E11, E14 (a), E21, E22;
  since Q-103 also the 24-hour no-show wait, and since Q-114 the
  support-decision extensions, C24 and C25, rule 3)
  (F-026); (7) how "whichever happened first" is timed between a report and
  a missed viewing step (F-027, R-27 (a), (c)); (8) "ask again" when less
  than 24 hours of the hold remain (F-030). Raised in this rework: (9) the
  hold end after a report the support team made is found false, when the
  hold ran past its normal end during the check (rule 13, E22); (10)
  whether a hold may end before the 5 signing days end once the landlord has
  signed and the renter has refused (rule 14, R-30).
- Why it matters: Each corner decides when a fee is paid or refunded, and in
  (3) and (5) whether a strike is given or which row's money outcome
  applies; if the design cannot answer one within your decisions, it comes
  back to you as a blocking question.
- Example answers: "Accept all the design's answers"; "For (1), no viewing
  may be confirmed later than 2 hours before the hold ends"; "For (3), the
  support team must ask within 24 hours of the report".
- Answer owner: komy (architect for the flow; product-owner where a fee or
  strike moment changes).
- Due: before design approval (Gate 3); any corner still open, before
  delivery approval (Gate 4).
- Status (recorded as Q-080; review requirements-007, F-045): corner 3 is
  settled by Q-088 (the app asks the lister automatically the moment a
  report is made); corner 5 by Q-089 (signing completed by both sides while
  a report is checked completes the deal, E1, and closes the report); for
  corners 1, 2, 4 and 6 to 10, komy accepted the design's answers as
  written in `04-system-design.md` (Q-091, with the 3-hour viewing buffer),
  all SRC-032. No corner is left without an owner answer; the register row
  Q-080 still reads open, for the lead to close.

PQ-81 (non-blocking; Gate 2)
- Question: Confirm readings R-30 and R-31 as worded in "Readings awaiting
  komy's confirmation". R-30: a renter who cancels or refuses the contract
  after a match is treated as not signing, so after the 5 signing days the
  landlord gets the fee if the landlord signed, and the renter is refunded
  if neither signed. R-31: a report the support team made and finds false
  ends nothing and gives no strike; the hold carries on as if no report had
  been made.
- Why it matters: R-30 decides who gets the fee when a deal falls apart at
  signing; under it a renter who refuses before the landlord signs, where
  the landlord then never signs, is refunded. R-31 decides whether the
  renter's hold carries on after a mistaken support-team report.
- Example answers: "Confirm both"; "R-30: once the renter refuses after a
  match, the landlord gets the fee at once".
- Answer owner: komy (product-owner).
- Due: at requirements approval.

Amendment after Q-099: Q-088 to Q-090, Q-092, Q-093, Q-095, Q-097 and
Q-098 (SRC-032, SRC-034) are applied in "Hold end states". One money and
strike outcome is left undecided: what a check-in made without signal does
when it arrives after E5 or E7 was recorded (review finding F-043). The
lead has recorded it as Q-101 (blocking, before requirements approval).
Status: komy answered option A (SRC-035), applied in rule 4, rule 9, E5,
E7, FR-029, R-32 and VER-044. Proposed alongside it:

PQ-100 (non-blocking; Gate 2)
- Question: Confirm readings R-32 and R-33 as worded in "Readings awaiting
  komy's confirmation". R-32: a check-in made without signal must reach the
  app within 24 hours of the end of the 30-minute check-in window. R-33:
  when fraud is found behind a tour removed during a hold, only the person
  who listed the home gets the one strike, so when an agent or caretaker
  listed it, the landlord gets none.
- Why it matters: R-32 decides whether a late check-in can still change
  who gets the fee (E5, E7 or a normal viewing). R-33 decides whether a
  landlord gets a strike for fraud by their agent or caretaker; the
  design's earlier draft proposed a strike for both.
- Example answers: "Confirm both"; "R-33: the landlord gets one too, as for
  a confirmed mismatch".
- Answer owner: komy (product-owner).
- Due: at requirements approval.
- Status (recorded as Q-100): answered, R-32 and R-33 confirmed (SRC-035).

Rework of review requirements-007 (F-047): one more non-blocking question
is proposed, ranked below Q-101 because it decides a test pass line, not
money or strikes:

PQ-102 (non-blocking; Gate 2)
- Question: You approved "a tour starts within 5 seconds on typical 4G"
  (Q-095). What share of tour plays must start within 5 seconds for this to
  pass, and what connection counts as "typical 4G" in Kenya and in Qatar?
- Why it matters: Without a share, the test in VER-060 cannot say pass or
  fail (NFR-012); it can only report the figure to you.
- Example answers: "9 out of 10 plays"; "every play in the test"; "typical
  4G means the phone shows 4G with two bars or more"; "let the designer
  propose and I will approve it at design approval".
- Answer owner: komy (product-owner).
- Due: before design approval.
- Status (recorded as Q-102): answered, 9 of 10 plays within 5 seconds on a
  mid-range Android phone with about 5 megabits per second 4G (SRC-035),
  applied in NFR-012 and VER-060.

Amendment after Q-114 (SRC-039): komy's answers Q-109 to Q-114 are applied
where they set an outcome or a limit (rules 3, 10 and 11, owner time
limits, E5, E7, E20, E22, FR-020, FR-021, FR-025, NFR-001, NFR-007,
NFR-009, CON-004, CON-007 and their checks). Q-111 also answers the weekend
part of Q-094, for the lead to narrow; the rest of Q-094 stays open. Q-112
(h), the lawyer's confirmation for a lister who withdraws hosting consent,
is due before any real data is collected (Q-015). No money or strike
outcome is left undecided, so no new question is proposed.

Owner change Q-146 (SRC-041), with the rework of review requirements-013
(F-055 to F-057): camera measuring is dropped and every size is measured by
hand (BR-010, FR-004, FR-008, FR-013, NFR-005, RISK-017 open with the risk
of typed-in sizes, VER-007, VER-012, VER-039). No money or strike outcome
changes if komy confirms R-34 (PQ-147). Who measures and types in the sizes
when an agent or caretaker registers the home stays reading R-15, in Q-055.
Whether the risk-owner accepts RISK-017 as restated is a risk acceptance,
not a question. Four non-blocking questions are proposed, ranked by
decision impact:

PQ-147 (non-blocking; Gate 2)
- Question: Now that every room size is typed in from a tape measure, does
  the 5% rule still apply to those sizes, so that a size more than 5% off
  the renter's tape measurement counts as a mismatch (reading R-34)?
- Why it matters: A mismatch ends the hold in E10, with a refund and
  strikes. Q-050 said the 5% rule applies to stated sizes only for the case
  where the camera test failed; that test is no longer run.
- Example answers: "Yes, R-34 as written"; "Yes, but allow 10% for typed-in
  sizes"; "No, sizes are a guide only and never count as a mismatch".
- Answer owner: komy (product-owner; risk-owner for the guardrail).
- Due: at requirements approval.

PQ-148 (non-blocking; Gate 2, may be settled by Gate 4)
- Question: After launch, how many listings should be re-measured with a
  tape to check the typed-in sizes, how often, and who does it?
- Why it matters: With the camera test gone, this sample is the only check
  of sizes apart from renters' own tape measurements at viewings (NFR-005,
  VER-007, RISK-017). Without numbers the check cannot say pass or fail.
- Example answers: "5 listings a month in each country, by my person in
  Kenya"; "every new agent's first listing"; "none, rely on renters'
  mismatch reports"; "let the designer propose and I approve it".
- Answer owner: komy (risk-owner; product-owner for who does it).
- Due: before design approval.

PQ-150 (non-blocking; Gate 3)
- Question: In Q-116 you chose to decide hand measurement as the normal
  method "in a new decision record when SPIKE-001 reports". SPIKE-001 is
  now never run. Is your Q-146 answer that decision, or do you still want a
  decision record at Gate 3?
- Why it matters: A designer could otherwise wait for a decision record
  before hand measurement may be used, reopening what Q-146 decided.
- Example answers: "Q-146 is the decision, no record needed"; "Record it in
  a decision record at Gate 3".
- Answer owner: komy (architect; product-owner).
- Due: before design approval.

PQ-149 (non-blocking; Gate 2)
- Question: You said "stick with the other 15 features". Does that mean
  feature 11, room sizes from video, is dropped, while the size of each
  room that you added, measured by hand, stays?
- Why it matters: It decides the feature coverage table and the brief.
- Example answers: "Yes"; "No, I meant a different feature".
- Answer owner: komy (product-owner).
- Due: at requirements approval.

