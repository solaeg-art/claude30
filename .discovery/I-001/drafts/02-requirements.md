# Requirements

> Author: business analyst. Every graph node is a level-two heading with its
> machine fields on the lines directly below it (no blank line in between).
> `Links` and `Verification` take comma-separated exact ids. Prose mentions do
> not create edges.
>
> Priorities below are the analyst's proposal, set from Komy's own success
> measure (SRC-008). The product-owner (Komy) confirms or changes each one at
> requirements approval. Slot rule values (slot length, slots per day,
> deliveries per slot, booking horizon) are not invented here; every place that
> needs them cites Q-011. Proposed questions Q-012 to Q-017 are listed at the
> end for the lead to record; their final ids are the lead's to assign.

## Current process
There is no current process. Nothing exists for this initiative: no shop, no
booking page, no delivery operation, and no execution repository (SRC-004).
It is a practice project (SRC-002), so no one books delivery slots today by
phone, paper, or any other means, and no real customer or delivery worker is
involved (SRC-006). Today Komy cannot pick a delivery slot or see a list of
booked slots (OUTCOME-001 baseline).

## Target process
Komy plays both parts using made-up data only (SRC-006, SRC-007).

1. Customer part: Komy opens a standalone page (SRC-006, Q-003) for a made-up
   grocery order that has already been placed; ordering itself is not built
   (non-goal, SRC-007). How the booking names its order is open (Q-012).
2. The page shows the delivery time slots that can be booked. Which slots
   exist (slot length, slots per day, how far ahead) follows the slot rules in
   Q-011.
3. Komy picks one slot and confirms. The page confirms the chosen date and
   time.
4. Business part: without signing in (SRC-007, Q-007), Komy views the list of
   booked slots and sees the slot just picked in it (SRC-008, OUTCOME-001).
5. A slot that has reached its deliveries-per-slot limit (Q-011) can no longer
   be picked.

Not part of the target process (confirmed non-goals, SRC-007): payment, route
planning or driver assignment, shop or ordering changes, and messages to
customers.

Open points that change the target process: whether bookings must still be
there after the page is closed and reopened (Q-013), whether a booking can be
changed or cancelled (Q-014), how a full slot is shown and whether one order
may hold more than one slot (Q-015), and how close to a slot's start it can
still be booked (Q-016).

## Exceptions and manual fallbacks
| Exception | What should happen | Manual fallback today |
| --- | --- | --- |
| Komy tries to confirm without picking a slot | nothing is booked; the page says a slot must be picked first (FR-005) | none: no process exists (SRC-004) |
| The chosen slot is already full | it cannot be picked (FR-004); how it is shown is open (Q-015) | none: no process exists |
| Every slot in the booking horizon is full or none exists | the page says no slots are available; nothing is booked (FR-004) | none: no process exists |
| Komy picks the wrong slot | open: change or cancel is not yet decided (Q-014) | none: no process exists |
| The same order is booked twice | open (Q-015) | none: no process exists |
| The slot has already started or is too close to start | open: the cut-off time is not yet decided (Q-016) | none: no process exists |
| Komy types real personal details by mistake | must not happen; only made-up data is allowed (CON-001, RISK-002) | not applicable |
| The page is unavailable | no real deliveries depend on it (practice project, SRC-002); Komy simply retries later | not applicable: no real customers or deliveries |

## BR-001 - A customer with an order can choose a delivery slot
Owning-gate: 2
Links: OUTCOME-001
Statement: A customer who has placed a grocery order can choose one delivery time slot for it from the slots that are open for booking.
Source: SRC-001, SRC-008
Rationale: This is the first half of Komy's success measure: "I can pick a slot".
Owner: product-owner
Priority: must
Consequence-of-omission: OUTCOME-001 cannot be met; there is nothing to book.
Example: Given a made-up order and open slots, when Komy picks one slot and confirms, then that slot is booked for that order.
Acceptance-oracle: Komy can pick a slot for a made-up order and receives a confirmation naming that slot's date and time.
Assumptions: none
Dependencies: none
Open-questions: Q-011, Q-012, Q-015

## BR-002 - The business can see which slots are booked
Owning-gate: 2
Links: OUTCOME-001
Statement: The business can see a list of the delivery slots that have been booked.
Source: SRC-001, SRC-007, SRC-008
Rationale: This is the second half of Komy's success measure: "see it in my list".
Owner: product-owner
Priority: must
Consequence-of-omission: OUTCOME-001 cannot be met; a booked slot cannot be seen.
Example: Given Komy has booked a slot, when Komy opens the list of booked slots, then that slot appears in it.
Acceptance-oracle: After booking, the booked slot appears in the list with the same date and time as the confirmation.
Assumptions: none
Dependencies: BR-001
Open-questions: Q-012, Q-013

## BR-003 - Slots follow the business's slot rules
Owning-gate: 2
Links: OUTCOME-001
Statement: The slots open for booking follow the business's slot rules: slot length, number of slots per day, and how far ahead a slot can be booked, as set by the product-owner in Q-011.
Source: SRC-001, Q-011
Rationale: Without stated rules, the slots offered would be guesses rather than the business's choice.
Owner: product-owner
Priority: must
Consequence-of-omission: The page would offer slots of arbitrary length and number, which the builders would have to invent.
Example: Given the slot rules from Q-011, when Komy opens the page, then every slot shown matches those rules and no slot lies beyond the booking horizon.
Acceptance-oracle: Each slot shown has the length set in Q-011, each day shows the number of slots set in Q-011, and no slot is later than the horizon set in Q-011.
Assumptions: none
Dependencies: none
Open-questions: Q-011, Q-016

## BR-004 - A slot never takes more deliveries than its limit
Owning-gate: 2
Links: OUTCOME-001
Statement: The number of bookings in one slot never exceeds the deliveries-per-slot limit set in Q-011.
Source: SRC-001, Q-011
Rationale: "Which slots are booked" only has meaning if a slot can become full; the limit itself is Komy's to set.
Owner: product-owner
Priority: must
Consequence-of-omission: A slot could be booked without limit, so "booked" would never mean "no longer available".
Example: Given a slot with the limit from Q-011 already reached, when Komy tries to book that slot, then the booking is not made.
Acceptance-oracle: For any slot, the count of bookings in the booked list is never above the Q-011 limit.
Assumptions: none
Dependencies: BR-003
Open-questions: Q-011, Q-015

## FR-001 - Show the slots open for booking
Owning-gate: 2
Links: BR-001, BR-003
Verification: VER-001
Statement: The page shows each slot open for booking with its date, start time and end time, generated from the slot rules in Q-011.
Source: SRC-001, Q-011
Rationale: Komy needs to see the choices before picking one.
Owner: product-owner
Priority: must
Consequence-of-omission: Komy cannot pick a slot.
Example: Given the slot rules from Q-011, when Komy opens the page, then the slots listed match the Q-011 slot length, slots per day and booking horizon, each showing date, start and end.
Acceptance-oracle: Comparing the slots shown with the Q-011 rules finds no missing slot, no extra slot, and no slot without a date, start and end time.
Assumptions: none
Dependencies: none
Open-questions: Q-011, Q-016

## FR-002 - Pick and confirm a slot for an order
Owning-gate: 2
Links: BR-001
Verification: VER-002
Statement: Komy picks one open slot for a made-up order, identified in the way decided in Q-012, confirms it, and the page shows a confirmation naming the slot's date, start and end time.
Source: SRC-001, SRC-006, SRC-008
Rationale: This is the "pick a slot" step of the success measure.
Owner: product-owner
Priority: must
Consequence-of-omission: OUTCOME-001 cannot be met.
Example: Given an open slot on a date within the Q-011 horizon, when Komy picks it and confirms, then the confirmation shows that date, start and end time, and the booking exists.
Acceptance-oracle: After confirming, the confirmation names exactly the slot Komy picked, and that booking appears in the booked list (FR-003).
Assumptions: none
Dependencies: FR-001
Open-questions: Q-012, Q-015

## FR-003 - Show the list of booked slots
Owning-gate: 2
Links: BR-002
Verification: VER-003
Statement: Without signing in, Komy can open a list of booked slots; each entry shows the slot's date, start and end time and the order it belongs to (as decided in Q-012), and a slot booked through FR-002 appears in the list as soon as it is confirmed.
Source: SRC-001, SRC-007, SRC-008
Rationale: This is the "see it in my list" step of the success measure.
Owner: product-owner
Priority: must
Consequence-of-omission: OUTCOME-001 cannot be met.
Example: Given Komy has just confirmed a slot, when Komy opens the booked list, then an entry with that slot's date, start and end time is there, with no sign-in asked for.
Acceptance-oracle: Immediately after a confirmed booking, the booked list contains an entry whose date, start and end time equal the confirmation, and opening the list asks for no sign-in.
Assumptions: none
Dependencies: FR-002
Open-questions: Q-012, Q-013

## FR-004 - A full slot cannot be picked
Owning-gate: 2
Links: BR-004
Verification: VER-004
Statement: When a slot has reached the deliveries-per-slot limit set in Q-011, the page does not let Komy book it; if no slot in the booking horizon can be booked, the page says that no slots are available.
Source: SRC-001, Q-011
Rationale: Keeps BR-004 true and tells Komy why a slot cannot be chosen.
Owner: product-owner
Priority: must
Consequence-of-omission: Slots could be overbooked, breaking BR-004.
Example: Given a slot that already holds the Q-011 limit of bookings, when Komy tries to book it, then no booking is made and the booked list still holds the limit for that slot.
Acceptance-oracle: Attempting to book a full slot never adds an entry to the booked list; with every slot full, the page shows a no-slots-available message.
Assumptions: none
Dependencies: FR-001, FR-002
Open-questions: Q-011, Q-015

## FR-005 - Confirming without a slot books nothing
Owning-gate: 2
Links: BR-001
Verification: VER-005
Statement: If Komy tries to confirm without having picked a slot, nothing is booked and the page says a slot must be picked first.
Source: SRC-001
Rationale: Exception path for the booking step; prevents empty bookings in the list.
Owner: product-owner
Priority: should
Consequence-of-omission: Empty or partial bookings could appear in the booked list.
Example: Given no slot is picked, when Komy presses confirm, then a message asks Komy to pick a slot and the booked list is unchanged.
Acceptance-oracle: The booked list has the same entries before and after confirming with no slot picked, and a message is shown.
Assumptions: none
Dependencies: FR-002
Open-questions: none

## NFR-001 - Usable on Komy's tablet
Owning-gate: 2
Links: FR-002, FR-003
Verification: VER-006
Quality: usability
Source: SRC-005
Owner: product-owner
Priority: should
Scenario: Komy (source) books a slot and then opens the booked list (stimulus) on the Android tablet Komy works from, in its web browser (environment), on the booking page and booked list (artifact); every step can be completed by touch (response).
Measure: 100% of the steps in VER-002 and VER-003 completed on the tablet by touch, with 0 sideways scrolling and 0 zooming needed
Verification-method: manual check by Komy on the tablet
Open-questions: Q-017

## CON-001 - Made-up data only
Owning-gate: 2
Links: BR-001, BR-002
Verification: VER-007
Statement: Only made-up data is used: no real names, addresses, phone numbers, or payment details are asked for, entered, or kept.
Source: SRC-006, Q-004, I-001 data handling policy (SRC-003)
Owner: data-owner
Rationale: Komy chose made-up data; the data policy prohibits personal data and payment data in any artifact.

## CON-002 - No sign-in
Owning-gate: 2
Links: FR-003
Verification: VER-007
Statement: Neither the booking page nor the booked list asks for a sign-in.
Source: SRC-007, Q-007
Owner: product-owner
Rationale: Komy is the only user and asked for no sign-in.

## CON-003 - Standalone, with confirmed non-goals left out
Owning-gate: 2
Links: BR-001, BR-002
Verification: VER-007
Statement: The page stands on its own: it is not part of a shop's checkout, does not take payment, does not plan routes or assign drivers, does not change any shop or ordering process, and sends no email or text messages.
Source: SRC-006, SRC-007, Q-003, Q-008
Owner: sponsor
Rationale: Confirmed by Komy as the scope and non-goals at Gate 1.

## RISK-001 - Slot rules still unknown
Owning-gate: 2
Links: BR-003, BR-004
Verification: VER-008
Statement: If the slot rules in Q-011 are not answered before requirements freeze, FR-001 and FR-004 cannot be checked and the builders would have to guess slot length, slots per day, deliveries per slot and booking horizon.
Likelihood: medium
Impact: high
Treatment: reduce: obtain Komy's answer to Q-011 and write the values into BR-003, BR-004, FR-001 and FR-004 before requesting freeze
Acceptance-owner: risk-owner
Residual: no

## RISK-002 - Real personal details entered by mistake
Owning-gate: 2
Links: BR-001, FR-002
Verification: VER-007
Statement: While testing, real personal details (for example a real address) could be typed into the page and kept, against CON-001 and the data policy.
Likelihood: low
Impact: medium
Treatment: reduce: the page asks only for what Q-012 decides, which must be made-up values; the inspection in VER-007 confirms no field asks for real personal or payment details
Acceptance-owner: risk-owner
Residual: yes

## VER-001 - Slots shown match the slot rules
Owning-gate: 2
Method: automated test with the slot rule values from Q-011, comparing the generated slots with the expected list
Environment: building team's test run before the Now slice is accepted
Evidence-owner: building team tester

## VER-002 - Pick and confirm a slot
Owning-gate: 2
Method: manual check: Komy picks an open slot for a made-up order, confirms, and compares the confirmation with the slot picked
Environment: the finished page, opened by Komy
Evidence-owner: product-owner

## VER-003 - Booked slot appears in the list
Owning-gate: 2
Method: manual check: right after VER-002, Komy opens the booked list without signing in and finds the same date, start and end time
Environment: the finished page, opened by Komy
Evidence-owner: product-owner

## VER-004 - Full slot cannot be booked
Owning-gate: 2
Method: automated test: fill a slot to the Q-011 limit, attempt one more booking, and check the booked list is unchanged; then fill every slot and check the no-slots-available message
Environment: building team's test run before the Now slice is accepted
Evidence-owner: building team tester

## VER-005 - Confirm without a slot
Owning-gate: 2
Method: automated test: press confirm with no slot picked; check the message is shown and the booked list is unchanged
Environment: building team's test run before the Now slice is accepted
Evidence-owner: building team tester

## VER-006 - Tablet check
Owning-gate: 2
Method: manual check: Komy repeats VER-002 and VER-003 on the tablet, by touch, noting any sideways scrolling or zooming needed
Environment: Komy's Android tablet, web browser
Evidence-owner: product-owner

## VER-007 - Scope and data inspection
Owning-gate: 2
Method: inspection: a reviewer goes through every screen and field and confirms there is no sign-in, no request for real names, addresses, phone numbers or payment details, no payment, route, driver, shop or messaging feature
Environment: the finished page, before handoff acceptance
Evidence-owner: building team reviewer

## VER-008 - Slot rules recorded before freeze
Owning-gate: 2
Method: inspection: Q-011 shows as answered in MANIFEST.md and its values appear in BR-003, BR-004, FR-001 and FR-004
Environment: this requirements draft, before the freeze request
Evidence-owner: business analyst

## Proposed questions
Ranked by decision impact. Final ids are assigned by the lead when recorded.

| Proposed id | Class | Gate | Question | Why it matters | Example answers | Answer owner | Due |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Q-011 (already open) | non-blocking as recorded; analyst asks the lead to treat it as needed before freeze | 2 | Slot rules: slot length, slots per day, deliveries per slot, how far ahead customers can book | BR-003, BR-004, FR-001, FR-004 and RISK-001 depend on these values | 1 hour slots, 8 a day, 3 deliveries each, book up to 7 days ahead | product-owner (Komy) | before requirements freeze |
| Q-012 | blocking | 2 | When you book a slot, how should the booking show which order it is for? | Decides what the booking page asks for and what each line in your list shows (FR-002, FR-003) | a made-up order number such as ORD-1001; a made-up customer name; nothing, just the slot | product-owner (Komy) | before requirements freeze |
| Q-013 | blocking | 2 | If you close the page and open it again tomorrow, should your booked slots still be in the list? | Decides whether bookings must be kept over time; this strongly shapes the design (BR-002, FR-003) | yes, always; only until I close the page | product-owner (Komy) | before requirements freeze |
| Q-014 | non-blocking | 2 | Can a booking be changed or cancelled after it is made? | Adds or rules out change and cancel steps and their exceptions | no; cancel only; change to another slot | product-owner (Komy) | before requirements freeze |
| Q-015 | non-blocking | 2 | When a slot is full, should it be hidden or shown as "full"? And may one order book more than one slot? | Decides how FR-004 looks and whether double booking of an order is blocked | show it greyed out as full; hide it. One slot per order; any number | product-owner (Komy) | before requirements freeze |
| Q-016 | non-blocking | 2 | How close to a slot's start can it still be booked? | Sets the earliest bookable slot, the other end of the booking horizon (BR-003, FR-001) | until it starts; until 2 hours before; until the day before | product-owner (Komy) | before requirements freeze |
| Q-017 | non-blocking | 2 | Which device will you use the page on? | Confirms the tablet check in NFR-001 is the right one | this Android tablet; my phone; a computer | product-owner (Komy) | before requirements freeze |
| Q-009 (already open) | non-blocking | 1 | Guardrail: what must not get worse? | OUTCOME-001 guardrail is still unknown | nothing; my tablet must stay usable | sponsor (Komy) | before requirements freeze |
