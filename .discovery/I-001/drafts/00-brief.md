# Initiative brief

> Author: business analyst. Gate 1 framing; frozen into the requirements bundle.
> Question ids Q-004 to Q-011 are proposed by the analyst and not yet recorded;
> if the lead records them under different ids, the references below must be
> updated to match.

## Requester and context
Komy asked for this initiative and holds every capacity (sponsor, product-owner,
architect, data-owner, risk-owner, delivery-rep) on a solo basis (SRC-003).
Komy describes it as a practice project (SRC-002, answer to Q-001), not a live
business. Komy is non-technical and works from the Claude app on a tablet
(SRC-005). What Komy already knows about delivery booking, or about any
existing shop, is unknown (Q-003).

## Problem
In the requester's confirmed words, restated by the lead: "a web page where a
customer who has placed an order chooses a delivery time slot, and the business
can see which slots are booked" (SRC-001).

Restated plainly: after ordering, a customer needs a way to pick when the
delivery arrives, and the business needs one place to see which delivery times
are already taken.

The request opens with a solution (a web page). The underlying problem it would
solve, for whom, and how often, has not been stated. Because this is a practice
project there may be no real customer pain today; what "solved" means for Komy
is unknown (Q-005). The web page is recorded as a candidate option for Gate 3,
not as a decided design.

## Current state and evidence
- There is no existing system, shop, or process on record for this initiative;
  the execution repository is recorded as none (SRC-004). Confidence: high.
- What is being delivered is unknown (Q-002, open). Confidence: not applicable.
- Where the order comes from (existing shop checkout, a later link, or a new
  standalone page) is unknown (Q-003, open). Confidence: not applicable.
- How a delivery time is agreed today, if at all, is unknown. For a practice
  project there may be no "today"; this is covered by Q-005. Confidence: low.
- No numbers (orders per day, slots per day, booking problems) have been given.

## Brownfield baseline
Not applicable: greenfield. The manifest records Execution-repository: none and
Base-sha: none (SRC-004), so there is no existing code to inspect.

## Affected users and stakeholders
Roles named from the confirmed idea (SRC-001); none of them has said what they
want, and nothing below speaks for them. Full map in `01-stakeholders.md`.

- Customer who has placed an order: chooses a delivery slot. Whether real
  people will ever use the page, or only Komy testing it, is unknown (Q-006).
- The business (whoever looks at booked slots): sees which slots are taken.
  Who exactly this is, and whether that view must be private, is unknown
  (Q-007).
- People whose work may change: whoever makes the deliveries, and whoever
  handles customer questions. Whether these exist in a practice project is
  unknown (Q-006).
- Data subjects: customers whose details might be stored with a booking.
  Whether any real personal details are involved is unknown (Q-004).
- Decision authority: all six capacities are held by Komy (SRC-003). No
  capacity is unassigned.

## Urgency
unknown (Q-010). No date or cost of waiting has been stated.

## Non-goals
None confirmed yet. The following are candidate non-goals the analyst proposes
for Komy to confirm or reject (Q-008); they are not decided:

- taking payment on the page;
- planning delivery routes or assigning drivers;
- building or changing the online shop or ordering process itself;
- sending messages (email, text) to customers.

## Profile recommendation
Recommended: routine, conditional on the answers to Q-004, Q-006 and Q-007.
The sponsor decides and records the profile; this is a recommendation only.

Objective triggers checked against the confirmed idea:

| Trigger | Status | Basis |
| --- | --- | --- |
| identity | unknown | a private "business view" may need sign-in (Q-007) |
| payment | not indicated | payment is not part of the confirmed idea (SRC-001); candidate non-goal (Q-008) |
| regulated-data | not indicated | compliance frameworks recorded as none (SRC-004) |
| employee-data | not indicated | nothing in the idea concerns staff records |
| customer-data | unknown | bookings are tied to customers' orders; whether real customer details are stored is unknown (Q-004) |
| contractual | not indicated | practice project, no client (SRC-002) |
| compliance | not indicated | compliance frameworks none (SRC-004) |
| safety | not indicated | choosing a time slot has no physical safety effect |
| irreversible-migration | not indicated | greenfield, no existing data (SRC-004) |
| high-scale | unknown | depends on whether the page is published for real users (Q-006) |
| security-privacy | unknown | depends on Q-004 and Q-007 |

Rationale: a solo, greenfield practice project with no payment, no client and
no compliance framework fits routine, provided it uses only made-up test data,
is not opened to real customers, and needs no sign-in. If Q-004 shows real
customer details would be stored, the customer-data trigger sets a sensitive
floor that no recommendation can lower; note that this project's settings block
sensitive initiatives from handoff (`sensitive_workflows=fail-closed`, SRC-004),
so narrowing scope to remove the trigger would be Komy's decision as sponsor.
If sign-in or public release is wanted without real personal data, standard is
the closer fit.

## GOAL-001 - Customers choose a delivery slot and the business sees bookings
Owning-gate: 1
Statement: A customer who has placed an order can choose a delivery time slot, and the business can see which slots are booked.
Source: SRC-001

## OUTCOME-001 - Practice-project success measure
Owning-gate: 1
Links: GOAL-001
Metric: unknown (Q-005); candidate measures for Komy to choose from or replace include "a test customer books a slot and it appears as booked in the business view" or "Komy completes the discovery and building flow end to end"
Baseline: unknown (Q-005); greenfield, no current booking process on record (SRC-004)
Target: unknown (Q-005, Q-010)
Guardrail: unknown (Q-009)
