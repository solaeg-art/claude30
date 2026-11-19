# Initiative brief

> Author: business analyst. Gate 1 framing; frozen into the requirements bundle.

## Requester and context
Komy asked for this initiative and holds every capacity (sponsor, product-owner,
architect, data-owner, risk-owner, delivery-rep) on a solo basis (SRC-003).
It is a practice project, not a live business (SRC-002). Komy is
non-technical and works from the Claude app on a tablet (SRC-005). Komy will be
the only person using the page (SRC-006, Q-006).

## Problem
In the requester's confirmed words, restated by the lead: "a web page where a
customer who has placed an order chooses a delivery time slot, and the business
can see which slots are booked" (SRC-001).

Restated plainly: for a made-up grocery delivery (SRC-006, Q-002), someone who
has placed an order picks when the delivery should arrive, and the business
side sees which delivery times are already taken. In this practice project Komy
plays both parts (SRC-006, SRC-007).

The request opens with a solution (a web page). Because this is a practice
project there is no real customer pain; success is defined by Komy as "I can
pick a slot and see it in my list" (SRC-008, Q-005). The web page itself is
recorded as a candidate option for Gate 3, not a decided design.

## Current state and evidence
- No system, shop, or process exists for this initiative; the execution
  repository is recorded as none (SRC-004). Confidence: high.
- What is delivered: groceries (SRC-006, Q-002). Confidence: high.
- Where the order comes from: a new standalone page, not checkout on an
  existing shop and not a link sent later (SRC-006, Q-003). Confidence: high.
- Data: made-up data only; no real customer details (SRC-006, Q-004).
  Confidence: high.
- Today, picking a delivery slot and seeing it as booked is not possible
  because nothing exists yet (SRC-004). Confidence: high.
- No numbers (orders, slots per day) have been given; slot rules are open for
  Gate 2 (Q-011).

## Brownfield baseline
Not applicable: greenfield. The manifest records Execution-repository: none and
Base-sha: none (SRC-004), so there is no existing code to inspect.

## Affected users and stakeholders
Full map in `01-stakeholders.md`.

- Customer who has placed an order: in this project, played by Komy with
  made-up orders; no real customers (SRC-006, Q-006).
- The business (who sees booked slots): Komy only, with no sign-in (SRC-007,
  Q-007).
- Delivery and support roles: none; Komy is the only user (SRC-006, Q-006).
- Data subjects: none real; only made-up data is used (SRC-006, Q-004).
- Decision authority: all six capacities are held by Komy (SRC-003). No
  capacity is unassigned.

## Urgency
No deadline (SRC-007, Q-010). Waiting has no stated cost.

## Non-goals
Confirmed by Komy (SRC-007, Q-008):

- taking payment on the page;
- planning delivery routes or assigning drivers;
- building or changing an online shop or ordering process;
- sending messages (email, text) to customers.

Also out of scope as a direct result of other answers: real customer details
(Q-004), use by anyone other than Komy (Q-006), and sign-in (Q-007).

## Profile
Recorded by the sponsor: routine, triggers none (SRC-008). Recorded rationale:
practice project, made-up data only, single user (Komy), no sign-in, no
payment, no shop integration, no compliance frameworks. If any of these change
(for example real customer details, other users, or sign-in), the profile must
be reconsidered by the sponsor.

## GOAL-001 - Customers choose a delivery slot and the business sees bookings
Owning-gate: 1
Statement: A customer who has placed a grocery order can choose a delivery time slot, and the business can see which slots are booked; in this practice project both parts are played by Komy using made-up data.
Source: SRC-001, SRC-006, SRC-007

## OUTCOME-001 - Komy can pick a slot and see it in the list
Owning-gate: 1
Links: GOAL-001
Metric: whether Komy can pick a delivery slot and then see that slot in the list of booked slots (SRC-008, Q-005)
Baseline: not possible today; no page exists (SRC-004)
Target: Komy picks a slot and sees it in the booked list; no date, as there is no deadline (SRC-007, Q-010)
Guardrail: unknown (Q-009)
