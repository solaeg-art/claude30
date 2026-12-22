# I-003 - Rental home app with checked video tours (Kenya first, Qatar later)

> The single status and handoff surface for this initiative.
> **Only `scripts/pex/pex.sh` writes this file.** Roles request transitions and
> supply evidence; the lead runs the script; the script checks preconditions
> before it writes. The Claude adapter's guard hook denies direct edits.
> `scripts/pex/pex.sh status I-003` prints a summary.

## Status
Initiative: I-003
Title: Rental home app with checked video tours (Kenya first, Qatar later)
Created: 2026-12-18T08:27:53Z
Status: requirements-rework
Current-owner: business-analyst
Blocked-from-status: none
Blocked-from-owner: none
Blocked-on: none
Latest-handoff: requirements-002 CHANGES_REQUESTED: F-001..F-012 closed fixed, new F-013 (high), F-014 F-015 F-016 F-017 (medium), F-018 F-019 (low) → next: business-analyst

## Profile
Profile: sensitive
Profile-triggers: identity,payment,customer-data,security-privacy,regulated-data,compliance
Profile-rationale: Landlord ID checks, renter reservation fee paid in app, renter and landlord accounts, video filmed inside homes, Kenya Data Protection Act treats property details as sensitive, possible payment and estate-agent rules (SRC-008)
Profile-receipt: komy | user-turn:2026-12-19/Yes to both
Framing-receipt: komy | Yes to both | user-turn:2026-12-19/Yes to both

## Data handling policy
Allowed-providers: anthropic
Prohibited-content: secrets,credentials,personal-data,payment-data,confidential-marked
Redaction-rule: replace prohibited values with [REDACTED:<category>] before they reach model context or any artifact
Compliance-frameworks: none
Policy-receipt: komy | user-turn:2026-12-18/Yes. Both.
Policy-config-digest: sha256:70a1e411db96cd0912988eca4ddba1a4a3ce7e0ae677c6eb0efdeec98b0e5c76

## Repository
Execution-repository: none
Base-sha: none
Agent-toolkit-version: v1.0.2
Agent-toolkit-commit: 2db06e7f2ed25721f86de3aa95561f166d9c67c8

## Capacities
| Capacity | Human | Basis | Wording | Receipt |
| --- | --- | --- | --- | --- |
| sponsor | komy | Solo owner of this personal project, confirmed holding all six capacities after each was explained | Yes. Both. | user-turn:2026-12-18/Yes. Both. |
| product-owner | komy | Solo owner of this personal project, confirmed holding all six capacities after each was explained | Yes. Both. | user-turn:2026-12-18/Yes. Both. |
| architect | komy | Solo owner of this personal project, confirmed holding all six capacities after each was explained | Yes. Both. | user-turn:2026-12-18/Yes. Both. |
| data-owner | komy | Solo owner of this personal project, confirmed holding all six capacities after each was explained | Yes. Both. | user-turn:2026-12-18/Yes. Both. |
| risk-owner | komy | Solo owner of this personal project, confirmed holding all six capacities after each was explained | Yes. Both. | user-turn:2026-12-18/Yes. Both. |
| delivery-rep | komy | Solo owner of this personal project, confirmed holding all six capacities after each was explained | Yes. Both. | user-turn:2026-12-18/Yes. Both. |

## Specialist consultations
| Area | Required-by | Human specialist | Receipt |
| --- | --- | --- | --- |

## Baselines
Current-requirements: none
Current-design: none
Current-delivery: none
Current-handoff: none

| Key | Type | Version | Hash | State |
| --- | --- | --- | --- | --- |
| requirements/v001 | requirements | v001 | sha256:b2fd5d1c34581f7f473e20c8551ec15cb3559b351b5409e47bb8e7416395a875 | withdrawn |
| requirements/v002 | requirements | v002 | sha256:54c704137b07ca45bc063a7f812df2e8cd36f0e0c9574022e7ddc6c265bff8ab | withdrawn |
| requirements/v003 | requirements | v003 | sha256:a793947403232209292e5f9eaa928f9bafe0922700c44eade9b7a826aabbd03b | candidate |

## Approvals
| Key | Hash | Human | Capacities | Date | Wording | Receipt | Consequences |
| --- | --- | --- | --- | --- | --- | --- | --- |

## Questions
| ID | Class | Gate | Question | Answer-owner | Resolution-owner | Due | State | Answer | Receipt |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Q-001 | blocking | 1 | PQ-01 Scope: besides finding a home to rent, is anything else (buying, rent collection, services) part of this project? | komy | lead | before frame | answered | renting only and reserve the place  with little amount to finalize the process later after seeing the place | komy; user-turn:2026-12-18/1, renting only and reserve the place with little amount |
| Q-002 | blocking | 1 | PQ-02 Who exactly are the first renters, and where in Kenya? | komy | lead | before frame | answered | Anyone, anywhere in Kenya | komy; user-turn:2026-12-18/2, Anyone, anywhere in Kenya |
| Q-003 | blocking | 1 | PQ-03 What must be true for a tour to be recent and checked: checked by whom, for what, and how old may a tour be? | komy | lead | before frame | answered | Landlord films it, We check the home really matches the video. Clarified: 5 min means tour length (video about 5 minutes long). Maximum tour age not yet answered, tracked as a separate question. | komy; user-turn:2026-12-19/5 min mean tour length |
| Q-004 | blocking | 1 | PQ-04 Is Qatar planned now as part of this initiative, or later as a separate project once Kenya works? | komy | lead | before frame | answered | plan both and build both 2 differnet repo. | komy; user-turn:2026-12-18/4, plan both and build both 2 differnet repo. |
| Q-005 | blocking | 1 | PQ-05 Will any money pass through the app (deposits, rent, viewing or listing fees, subscriptions)? | komy | lead | before profile | answered | listing and reserve the place for period of time to finalze the contract with the landlord. Landlords pay to list: yes. Reservation fee refunded: yes, but if the renter change mind no refund. | komy; user-turn:2026-12-19/if the renter change mind no refund |
| Q-006 | blocking | 2 | PQ-06 Who puts a home on the app, and who films its tour? | komy | lead | before requirements freeze | answered | Landlords, agents and caretakers acting for the landlord | komy; user-turn:2026-12-21/1. Landlords, agents and caretakers acting for the landlord |
| Q-007 | blocking | 1 | PQ-07 Will renters and listers have accounts, and what information about them would the app keep? | komy | lead | before profile | answered | Renters browse without an account but need one to reserve, landlords sign up with phone and ID | komy; user-turn:2026-12-19/1. Renters browse without an account but need one to reserve |
| Q-008 | non-blocking | 1 | PQ-08 Was the owner's own two-week house hunt in Kenya, roughly when, and did others have the same experience? | komy | lead | before requirements freeze | open | — | none |
| Q-009 | blocking | 1 | PQ-09 What would be measurably different if this works, compared with today, and by when (metric, baseline, target)? | komy | lead | before frame | answered | 50 reservations a month by end of year. Clarified: End of 2027 | komy; user-turn:2026-12-19/End of 2027, 3 days |
| Q-010 | non-blocking | 1 | PQ-10 Is there a date that matters, for example the move to Kenya, and what would waiting cost? | komy | lead | before frame | open | — | none |
| Q-011 | blocking | 1 | PQ-11 Guardrail: while making house-hunting easier, what must never get worse? | komy | lead | before frame | answered | A home never looks better in the tour than in reality | komy; user-turn:2026-12-19/3, A home never looks better in the tour than in reality |
| Q-012 | non-blocking | 2 | PQ-12 Who runs and supports the service, and is there a monthly budget for running it and making tours? | komy | lead | before requirements freeze | open | — | none |
| Q-013 | non-blocking | 2 | PQ-13 Which part of the problem should AI help with? | komy | lead | before requirements freeze | open | — | none |
| Q-014 | blocking | 2 | PQ-14 When a home is filmed while someone lives there, what about their agreement and their belongings or faces in the video? | komy | lead | before requirements freeze | answered | Only film empty homes without renter after permission (confirmed reading: film only when the current tenant is not present, and only after the tenant gives permission) | komy; user-turn:2026-12-21/2 and 3 right, a and c |
| Q-015 | non-blocking | 1 | PQ-15 Should a human legal or privacy specialist in Kenya check the rules before launch, and at which point? | komy | lead | before frame | open | — | none |
| Q-016 | blocking | 2 | Q-003 follow-up: how old may a landlord's tour video be before it must be filmed again (for example 30 days, 90 days, until rented)? | komy | lead | before requirements freeze | answered | until home is rented | komy; user-turn:2026-12-19/4, until home is rented |
| Q-017 | blocking | 2 | Q-005 follow-up: when the renter changes their mind, who keeps the reservation fee (landlord, the app, or split), how long is the hold, and does the fee count toward the first rent if the renter goes ahead? | komy | lead | before requirements freeze | answered | counts toward the first rent and paid to landlord. Hold period: 3 days | komy; user-turn:2026-12-19/End of 2027, 3 days |
| Q-018 | blocking | 2 | Q-018 Which candidate features (lead's idea list of 2026-12-19) to keep: 1 in-app-only filming with date and location stamp, 2 verified landlord badge, 3 fee held until renter confirms match, 4 show-me checklist, 5 live video viewing in app, 6 street and neighbourhood clip, 7 commute check, 8 living facts (water, power, security, signal), 9 past-tenant reviews, 10 ask-the-home questions, 11 room sizes from video, 12 mismatch alert, 13 shortlist and share, 14 fewer wasted viewings for landlords, 15 guided listing, 16 digital contract and move-in photos | komy | lead | before requirements freeze | answered | all the 16 points and also add measurement for each area rooms, hall, kitchen and living room etc. | komy; user-turn:2026-12-19/all the 16 points and also add measurement for each area |
| Q-019 | blocking | 2 | PQ-19 Who does the we-check match check and how (visit, live call), what makes a check fail, and what does the verified landlord badge require (ID only, or proof they may rent the home)? | komy | lead | before requirements freeze | answered | renters and they can take benefits to encourage them like gamification thing at the viewing, visit, ID and registered license. Confirmed: renters do the match check at the in-person viewing, rewarded with gamification. Chosen a and c: no team check before the first renter, rely on refund if no match, plus the first renter may request a live video call before paying. Landlord badge needs ID plus a registered licence (which licence: open, Q-031). This refines the Q-003 we-check answer. | komy; user-turn:2026-12-21/2 and 3 right, a and c |
| Q-020 | blocking | 2 | PQ-20 Reservation fee refund and release cases (no match, landlord rents elsewhere or no-show, renter cannot view in 3 days), who settles disputes, refund speed, does the landlord keep the fee on change of mind, does a rented home need a new tour to relist? | komy | lead | before requirements freeze | answered | yes, the app support team, 3days, yes (read as: refunded in all three cases a no match, b landlord rents elsewhere or no-show, c renter cannot view within 3 days, app support team settles disputes, refund within 3 days, new tour needed to relist) | komy; user-turn:2026-12-21/4.yes, the app support team, 3days, yes |
| Q-021 | blocking | 2 | PQ-21 How much are the reservation fee and the listing fee, in Kenya and in Qatar? | komy | lead | before requirements freeze | answered | for both share of the monthly fee, monthly subscription fee for each landlord (read as: reservation fee is a share of the monthly rent in both countries, listing is a monthly subscription per landlord, exact amounts tracked in Q-030) | komy; user-turn:2026-12-21/5. for both share of the monthly fee, monthly subscription fee |
| Q-022 | blocking | 2 | PQ-22 Does Qatar get the same 16 features and fee rules, who are the Qatar renters, and does the 50 reservations a month target count Kenya only or both? | komy | lead | before requirements freeze | answered | yes, anyone, both countries (read as: Qatar gets the same 16 features and fee rules, renters are anyone in Qatar, the 50 reservations a month target counts Kenya and Qatar together) | komy; user-turn:2026-12-21/2. yes, anyone, both countries |
| Q-023 | blocking | 2 | PQ-23 Who measures each area and how, which unit, which areas are required, acceptable size difference, and shortest and longest acceptable tour length? | komy | lead | before requirements freeze | answered | the app camera while the landlord or its real estate agent registering the house in the app using. all rooms plus bathrooms and balcony. within 5% , 3 to 8 min (unit of measure not stated) | komy; user-turn:2026-12-21/3. the app camera while the landlord or its real estate agent |
| Q-024 | blocking | 2 | PQ-24 What renters give at sign-up (ID too?), how long IDs, tours, photos and accounts are kept, who may open landlord IDs, and when a renter sees the exact address? | komy | lead | before requirements freeze | answered | name and phone no id, leep one year mentioned if rented. Clarified: a. 6month (unrented or lapsed listings deleted after 6 months), b. person from my team who approves new registration (only that person may open landlord IDs), c. ii (renter sees exact address only after paying the reservation fee) | komy; user-turn:2026-12-21/a. 6month, b. person from my team who approves new registration c. ii |
| Q-025 | blocking | 2 | PQ-25 Digital contract: standard template or landlord's own, who writes the template, who takes and keeps move-in photos? | komy | lead | before requirements freeze | answered | landlord upload their contract or use app provided generic contract can be amended by landloard, writer is Claude , renters takes photos and keep them in the app. | komy; user-turn:2026-12-21/landlord upload their contract or use app provided generic contract |
| Q-026 | non-blocking | 2 | PQ-26 Who may write past-tenant reviews, can landlords reply, who removes false or abusive reviews? | komy | lead | before requirements freeze | open | — | none |
| Q-027 | non-blocking | 2 | PQ-27 In practice: what every tour must show, who answers ask-the-home questions, is live viewing recorded, what fewer wasted viewings means for landlords? | komy | lead | before requirements freeze | open | — | none |
| Q-028 | non-blocking | 2 | PQ-28 Which languages for each build (for example English and Swahili in Kenya, English and Arabic in Qatar)? | komy | lead | before requirements freeze | answered | English and Swahili in Kenya, English and Arabic in Qatar | komy; user-turn:2026-12-21/English and Swahili in Kenya, English and Arabic in Qatar |
| Q-029 | non-blocking | 2 | PQ-29 Must tours work on a weak mobile signal, and any numbers for tour start speed and allowed downtime? | komy | lead | before requirements freeze | open | — | none |
| Q-030 | non-blocking | 3 | Q-021 follow-up: what percentage of monthly rent is the reservation fee, and how much is the landlord monthly subscription, in Kenya and in Qatar? | komy | lead | before design approval | open | — | none |
| Q-031 | blocking | 2 | Q-031 Which registered licence must a lister show for the verified badge (estate agent licence for agents, business permit, title deed or other proof for private landlords who hold no licence)? | komy | lead | before requirements freeze | answered | Agents show their estate-agent licence, private landlords show a proof of owning the building | komy; user-turn:2026-12-21/1. Agents show their estate-agent licence |
| Q-032 | blocking | 2 | PQ-32 What must a caretaker show to list, and can someone with only an approved ID list without the verified badge, or must every lister show a licence or ownership proof? | komy | lead | before requirements freeze | answered | 32. A, then Yes, badge required (confirmed: a caretaker shows a signed letter from the landlord plus the landlord's proof of owning the building, and every lister must show a licence or ownership proof to list at all, no ID-only listings) | komy; user-turn:2026-12-21/Yes, badge required |
| Q-033 | non-blocking | 3 | PQ-33 On change of mind, who keeps the fee (landlord, app, split)? What happens to a hold when payment fails or is reversed, or the app or payment service is down? | komy | lead | before design approval | answered | Approve all (lead recommendation approved: on change of mind the landlord keeps the fee. Failed or reversed payments and outages not covered, tracked in Q-043) | komy; user-turn:2026-12-22/Approve all |
| Q-034 | non-blocking | 3 | PQ-34 When an agent or caretaker lists for several landlords, who pays the subscription and how many? Unpaid subscription: listings stop at once or after a grace period? | komy | lead | before design approval | answered | Approve all (lead recommendation approved: one subscription per lister account, an agent with many homes pays one subscription, possibly tiered by number of homes, amounts in Q-030. Grace period for unpaid subscription not covered, tracked in Q-043) | komy; user-turn:2026-12-22/Approve all |
| Q-035 | non-blocking | 3 | PQ-35 Do landlord and renter sign the contract inside the app, and can the landlord see the renter's move-in photos? | komy | lead | before design approval | open | — | none |
| Q-036 | non-blocking | 3 | PQ-36 How is tenant permission to film recorded, does the same rule apply to live video viewings, and what about neighbours or passers-by in the street clip? | komy | lead | before design approval | open | — | none |
| Q-037 | non-blocking | 3 | PQ-37 What reward does a renter get for the match check, who pays for it, and can it be lost for a false report? | komy | lead | before design approval | open | — | none |
| Q-038 | non-blocking | 3 | PQ-38 From when do the one-year and six-month keeping periods count and what do they cover, and is showing when a rented home becomes available again (if not renewed) a wanted feature? | komy | lead | before design approval | answered | Approve all (lead recommendation approved: unrented listings deleted 6 months after they are removed or stop being paid for, never while live. IDs and ownership proofs kept while the lister has live listings, deleted one year after their last listing ends. Payment and dispute records kept as long as Kenyan or Qatari law requires, lawyer to confirm the period. Available-again feature not covered, tracked in Q-043) | komy; user-turn:2026-12-22/Approve all |
| Q-039 | blocking | 2 | F-001: what happens to the reservation fee when the hold runs out with no action, when the renter confirms but the landlord then will not rent, or when the contract is never agreed, and how does a renter show could-not-view (refunded) versus changed-mind (not refunded)? | komy | lead | before requirements freeze | answered | Approve all (lead recommendation approved: hold expires after a viewing time was confirmed in the app and the renter did not come = no refund, landlord never confirmed a time = refund. Landlord refuses after match = full refund plus a strike, 3 strikes = removed. Renter refuses the same contract terms seen before paying = no refund, landlord changes terms after payment = refund. Proof: viewings booked in app, landlord confirms time within 12 hours, renter checks in at the viewing with phone location, renter checked in and landlord absent = refund. Money held by a licensed payment provider such as M-Pesa, not the app, until the outcome is clear, lawyer to confirm) | komy; user-turn:2026-12-22/Approve all |
| Q-040 | blocking | 2 | F-003: when an agent or caretaker lists, who receives the reservation fee (landlord or lister), and must the landlord have an account or agree in the app before someone else uploads their ownership proof? | komy | lead | before requirements freeze | answered | Approve all (lead recommendation approved: reservation fee always goes directly to the landlord, never to the agent or caretaker. The landlord must have their own account with phone and ID and approve each listing in the app before it goes live) | komy; user-turn:2026-12-22/Approve all |
| Q-041 | blocking | 2 | F-005: may the renter see the contract terms before paying the reservation fee, and what happens if they refuse the terms after paying? | komy | lead | before requirements freeze | answered | Approve all (lead recommendation approved: yes, the renter sees the full contract before paying, including rent, deposit, notice period and house rules. Refusing those same terms after paying counts as change of mind, no refund. Landlord changes after payment = refund) | komy; user-turn:2026-12-22/Approve all |
| Q-042 | blocking | 2 | F-011: when a renter raises a mismatch alert, is the listing hidden at once, or only after the support team checks it? | komy | lead | before requirements freeze | answered | Approve all (lead recommendation approved: not hidden at once. Listing shows under review and new reservations pause while support checks within 24 hours. Confirmed mismatch = listing hidden and landlord gets a strike. False report = renter loses reward points) | komy; user-turn:2026-12-22/Approve all |
| Q-043 | non-blocking | 3 | Q-043 Leftovers: what happens to a hold when payment fails or is reversed or a service is down, the grace period before listings stop when a subscription is unpaid, and whether to show when a rented home becomes available again if not renewed | komy | lead | before design approval | open | — | none |
| Q-044 | blocking | 2 | PQ-44 Hold end states: fee outcome for rejected alert, no viewing asked, checked in but no verdict, only time offered after hold, landlord not confirming in 12 hours, landlord removed during a hold, when the fee is paid out (at match or when landlord commits), and timing on change of mind | komy | lead | before requirements freeze | answered | Approve all (lead recommendation approved: a rejected alert continues the hold for its remaining time plus the review time. No viewing asked in 3 days = change of mind, landlord keeps fee. Visited but no verdict by hold end = change of mind. Landlord offers only a time after the hold = renter may accept and the hold extends to that time, or cancel with full refund. Landlord does not confirm within 12 hours = renter may ask again or cancel with full refund. Landlord removed during a hold = full refund. Fee paid out to the landlord only when both sides sign the contract. On change of mind the fee goes to the landlord at once) | komy; user-turn:2026-12-22/Approve all (second batch) |
| Q-045 | blocking | 2 | PQ-45 Time limits: approving registrations, support decisions other than mismatch alerts, backup for the registration approver, and what happens when a time limit is missed | komy | lead | before requirements freeze | answered | Approve all (lead recommendation approved: registrations approved or refused within 2 working days. Other disputes decided within 48 hours. One named backup may approve registrations and open IDs when the approver is away. A dispute not decided in time = renter refunded) | komy; user-turn:2026-12-22/Approve all (second batch) |
| Q-046 | blocking | 2 | PQ-46 What a listing shows renters about checks (not-yet-checked label, latest check date, matches, past mismatches), and is the reworded goal right? | komy | lead | before requirements freeze | answered | Approve all (lead recommendation approved: before any check the listing shows Not yet checked by a renter. After checks it shows the last check date and how many renters confirmed a match. After a confirmed mismatch it shows Re-filmed after a mismatch on the date until the next renter match. The reworded goal, a recent tour checked by renters at their viewings, is right) | komy; user-turn:2026-12-22/Approve all (third batch) |
| Q-047 | blocking | 2 | PQ-47 Guardrail threshold: how many confirmed mismatches are acceptable over what period and what happens then, and should in-person viewings per rental also be measured? | komy | lead | before requirements freeze | answered | Approve all (lead recommendation approved: guardrail threshold fewer than 1 confirmed mismatch per 20 viewings each month per country. If exceeded, new listings in that country are paused while komy reviews, landlord strikes still apply. Also track in-person viewings per rental, aim under 2, tracked only, blocks nothing) | komy; user-turn:2026-12-22/Approve all (third batch) |
| Q-048 | blocking | 2 | PQ-48 The 5% rule: length and width or floor area, unit, how a breach is shown, odd-shaped rooms, and missing areas simply not listed? | komy | lead | before requirements freeze | answered | Approve all (lead recommendation approved: 5% applies to each room's floor area in square metres. A breach is shown by photos of a tape measure along the length and width. Odd-shaped rooms: the main rectangle is measured, with a note. Areas the home does not have are simply not listed) | komy; user-turn:2026-12-22/Approve all (second batch) |
| Q-049 | blocking | 2 | PQ-49 Privacy: who handles data requests and in how many days, provable tenant permission and listing occupied homes before it, tenant withdrawing permission, does landlord in-app approval count as agreement to uploaded ownership proof, does the approver check the landlord's own ID? | komy | lead | before requirements freeze | answered | Approve all (lead recommendation approved: support team handles data requests within 14 days, lawyer to confirm the legal limit. Tenant confirms filming permission in the app with a code sent to their phone, no occupied home listed until then. Permission withdrawn = tour removed within 24 hours and re-filmed when empty. Landlord in-app approval of the listing counts as agreement to their uploaded ownership proof. The approver also checks the landlord's own ID) | komy; user-turn:2026-12-22/Approve all (second batch) |
| Q-050 | non-blocking | 3 | PQ-50 Fallbacks when a home cannot be shown in 8 minutes, a phone cannot measure, or the camera test cannot reach 5% | komy | lead | before design approval | answered | Approve all (lead recommendation approved: homes with more than 4 bedrooms may use tours up to 12 minutes. Phone cannot measure = landlord measures by hand, labelled measured by hand. If the design-stage test shows phone cameras cannot reach 5%, hand measurement becomes the normal method and the 5% rule applies to stated sizes) | komy; user-turn:2026-12-22/Approve all (third batch) |
| Q-051 | blocking | 2 | PQ-51 Confirm or correct the analyst's readings R-01 to R-14 in drafts/02-requirements.md | komy | lead | before requirements approval | answered | Approve all (lead recommendation approved: R-01 to R-14 confirmed as written except R-08, corrected: an area the app camera cannot measure does not block the listing, the landlord enters the size measured by tape and it is labelled measured by hand) | komy; user-turn:2026-12-22/Approve all (second batch) |
| Q-052 | non-blocking | 3 | PQ-52 Do strikes expire, do agents or caretakers get strikes, immediate removal for fraud and who decides, can a removed person re-register? | komy | lead | before design approval | answered | Approve all (lead recommendation approved: strikes expire after 12 months. Agents and caretakers also get their own strikes on homes they listed. Forged documents = immediate removal decided by the approver and checked by the backup person. A removed person cannot sign up again with the same ID) | komy; user-turn:2026-12-22/Approve all (third batch) |
| Q-053 | non-blocking | 3 | PQ-53 Keeping periods for renter accounts, strike and mismatch records, deletion logs, and move-in photos for tenancies longer than a year | komy | lead | before design approval | answered | Approve all (lead recommendation approved: renter accounts deleted 1 year after last use. Strike and mismatch records kept 2 years. Deletion records kept as long as the law requires, lawyer to confirm. Move-in photos kept until the tenancy ends plus 1 year) | komy; user-turn:2026-12-22/Approve all (third batch) |
| Q-054 | blocking | 2 | PQ-54 After a match, how long do both sides have to sign the contract, and who gets the fee if one side stays silent (end state E17)? | komy | lead | before requirements freeze | answered | Approve (lead recommendation approved: both sides have 5 days after the renter confirms the match to sign in the app. Landlord does not sign = renter fully refunded and landlord gets a strike. Renter does not sign = change of mind, landlord gets the fee. Neither signs = renter refunded, no strike) | komy; user-turn:2026-12-22/Approve (signing deadline) |
| Q-055 | non-blocking | 3 | PQ-55 Confirm readings R-15 to R-20, and how the app learns a tenancy end date, how a tenant withdraws filming permission and how long that record is kept, and what happens to a hold if the tour is removed | komy | lead | before design approval | open | — | none |
| Q-056 | non-blocking | 3 | PQ-56 If the 5 signing days run past the 3-day hold, is the home still held for that renter until the signing deadline? | komy | lead | before design approval | open | — | none |
| Q-057 | blocking | 2 | F-013: how does the app record whether the landlord (or lister) attended a viewing, so landlord-absent (refund) and landlord-present-no-verdict (landlord keeps fee) can be told apart? | komy | lead | before requirements freeze | open | — | none |
| Q-058 | blocking | 2 | F-015: how long is the record that stops a removed person signing up again kept, and in what form (full ID copy or a minimal marker)? | komy | lead | before requirements freeze | open | — | none |
| Q-059 | blocking | 2 | F-017: when an agent or caretaker lists, who confirms viewing times, attends, answers questions and attaches the contract, and who gets the strike when that fails? | komy | lead | before requirements freeze | open | — | none |
| Q-060 | blocking | 2 | F-016 and F-018: is the 5% measured against the real (tape) size, and what minimum number of viewings in a month before the guardrail can pause a country? | komy | lead | before requirements freeze | open | — | none |
| Q-061 | blocking | 2 | Third review pass for requirements: is the problem the framing rather than the wording, or should the team rework and review a third time? | komy | lead | before requirements freeze | open | — | none |

## Assumptions
| ID | Assumption | Validation-owner | State |
| --- | --- | --- | --- |

## Decisions
| ID | Owning-gate | Owner | State | Proposal-hash | Superseded-by |
| --- | --- | --- | --- | --- | --- |

## Risks
| ID | Acceptance-owner | State | Human | Wording | Receipt | Risk-digest |
| --- | --- | --- | --- | --- | --- | --- |

## Coverage
Coverage: not computed

## Invalidations
| When | From-gate | Impact | Invalidated | Reason | Human | Receipt |
| --- | --- | --- | --- | --- | --- | --- |

## Execution handoff receipts
| When | Key | Hash | Event | Detail |
| --- | --- | --- | --- | --- |

## Transition log
| When | From | To | Owner | Evidence |
| --- | --- | --- | --- | --- |
| 2026-12-18T08:27:55Z | intake | discovery | business-analyst | Requester confirmed restated idea (rental app where every listing has a recent checked video/3D tour so renters decide without travelling to many viewings), Kenya first then Qatar, own project: 'I'm thinking Kenya because I'm planning, to move there eventually. And this is for me. The project is mine. It's not for someone else. Yeah.' (user-turn:2026-12-18) |
| 2026-12-21T20:10:40Z | discovery | requirements-review | independent-challenger | SRC-007 structure fixed by researcher, requirements v002 frozen sha256:54c704137b07ca45bc063a7f812df2e8cd36f0e0c9574022e7ddc6c265bff8ab |
| 2026-12-21T20:13:57Z | requirements-review | requirements-rework | business-analyst | requirements-001 CHANGES_REQUESTED: F-001 F-002 F-003 (high), F-004 F-005 F-006 F-007 F-008 F-009 F-010 (medium), F-011 F-012 (low) |
| 2026-12-22T07:14:30Z | requirements-rework | requirements-review | independent-challenger | Rework of requirements-001 F-001..F-012 done with owner answers Q-033..Q-054, requirements v003 frozen sha256:a793947403232209292e5f9eaa928f9bafe0922700c44eade9b7a826aabbd03b |
| 2026-12-22T07:16:53Z | requirements-review | requirements-rework | business-analyst | requirements-002 CHANGES_REQUESTED: F-001..F-012 closed fixed, new F-013 (high), F-014 F-015 F-016 F-017 (medium), F-018 F-019 (low) |
