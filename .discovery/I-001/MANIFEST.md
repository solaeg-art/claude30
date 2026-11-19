# I-001 - Delivery slot booking page

> The single status and handoff surface for this initiative.
> **Only `scripts/pex/pex.sh` writes this file.** Roles request transitions and
> supply evidence; the lead runs the script; the script checks preconditions
> before it writes. The Claude adapter's guard hook denies direct edits.
> `scripts/pex/pex.sh status I-001` prints a summary.

## Status
Initiative: I-001
Title: Delivery slot booking page
Created: 2026-11-19T23:29:03Z
Status: discovery
Current-owner: business-analyst
Blocked-from-status: none
Blocked-from-owner: none
Blocked-on: none
Latest-handoff: Requester confirmed restated idea (user-turn:2026-11-19/A i apporove): a web page where a customer who has placed an order chooses a delivery time slot, and the business can see which slots are booked. → next: business-analyst

## Profile
Profile: routine
Profile-triggers: none
Profile-rationale: Practice project, made-up data only, single user (Komy), no sign-in, no payment, no shop integration, no compliance frameworks
Profile-receipt: Komy | user-turn:2026-11-19/routine, I can pick a slot and see it in my list
Framing-receipt: Komy | Confirmed | user-turn:2026-11-19/Confirmed

## Data handling policy
Allowed-providers: anthropic
Prohibited-content: secrets,credentials,personal-data,payment-data,confidential-marked
Redaction-rule: replace prohibited values with [REDACTED:<category>] before they reach model context or any artifact
Compliance-frameworks: none
Policy-receipt: Komy | user-turn:2026-11-19/all roles are me, rules ok
Policy-config-digest: sha256:70a1e411db96cd0912988eca4ddba1a4a3ce7e0ae677c6eb0efdeec98b0e5c76

## Repository
Execution-repository: none
Base-sha: none
Agent-toolkit-version: v1.0.2
Agent-toolkit-commit: 2db06e7f2ed25721f86de3aa95561f166d9c67c8

## Capacities
| Capacity | Human | Basis | Wording | Receipt |
| --- | --- | --- | --- | --- |
| sponsor | Komy | Solo practice project, requester stated they hold all roles after per-role explanation | all roles are me, rules ok | user-turn:2026-11-19/all roles are me, rules ok |
| product-owner | Komy | Solo practice project, requester stated they hold all roles after per-role explanation | all roles are me, rules ok | user-turn:2026-11-19/all roles are me, rules ok |
| architect | Komy | Solo practice project, requester stated they hold all roles after per-role explanation | all roles are me, rules ok | user-turn:2026-11-19/all roles are me, rules ok |
| data-owner | Komy | Solo practice project, requester stated they hold all roles after per-role explanation | all roles are me, rules ok | user-turn:2026-11-19/all roles are me, rules ok |
| risk-owner | Komy | Solo practice project, requester stated they hold all roles after per-role explanation | all roles are me, rules ok | user-turn:2026-11-19/all roles are me, rules ok |
| delivery-rep | Komy | Solo practice project, requester stated they hold all roles after per-role explanation | all roles are me, rules ok | user-turn:2026-11-19/all roles are me, rules ok |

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

## Approvals
| Key | Hash | Human | Capacities | Date | Wording | Receipt | Consequences |
| --- | --- | --- | --- | --- | --- | --- | --- |

## Questions
| ID | Class | Gate | Question | Answer-owner | Resolution-owner | Due | State | Answer | Receipt |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Q-001 | blocking | 1 | Whose business is this for: the requester's own business, a client's, or a personal/practice project? | sponsor | lead | before framing | answered | Pracice project | Komy; user-turn:2026-11-19/Pracice project |
| Q-002 | blocking | 1 | What is being delivered (e.g. groceries, furniture, flowers, laundry)? | sponsor | lead | before framing | answered | groceries | Komy; user-turn:2026-11-19/groceries, standalone page, made-up data, only me (confirmed: yes correct) |
| Q-003 | blocking | 1 | Where does the order come from: slot picked during checkout on an existing online shop, later via a link (email/SMS), or a new standalone page? | sponsor | lead | before framing | answered | standalone page | Komy; user-turn:2026-11-19/groceries, standalone page, made-up data, only me (confirmed: yes correct) |
| Q-004 | blocking | 1 | Will real customer details (names, addresses, phone numbers) be stored, or only made-up test data? | data-owner | lead | before profile | answered | made-up data | Komy; user-turn:2026-11-19/groceries, standalone page, made-up data, only me (confirmed: yes correct) |
| Q-005 | blocking | 1 | What counts as success for this practice project: measure, target and date? | sponsor | lead | before framing | answered | I can pick a slot and see it in my list | Komy; user-turn:2026-11-19/routine, I can pick a slot and see it in my list |
| Q-006 | blocking | 1 | Will real people other than Komy use the page, and do delivery or support roles exist? | sponsor | lead | before profile | answered | only me | Komy; user-turn:2026-11-19/groceries, standalone page, made-up data, only me (confirmed: yes correct) |
| Q-007 | blocking | 1 | Who sees the booked slots, and must that view require sign-in? | product-owner | lead | before profile | answered | just me no sign-in | Komy; user-turn:2026-11-19/yes correct, just me no sign-in, agree, no deadline |
| Q-008 | blocking | 1 | Confirm or reject candidate non-goals: no payment, no route planning, no shop changes, no customer messages. | sponsor | lead | before framing | answered | agree | Komy; user-turn:2026-11-19/yes correct, just me no sign-in, agree, no deadline |
| Q-009 | non-blocking | 1 | Guardrail: what must not get worse? | sponsor | lead | before framing | open | — | none |
| Q-010 | non-blocking | 1 | Is there any urgency or deadline? | sponsor | lead | before framing | answered | no deadline | Komy; user-turn:2026-11-19/yes correct, just me no sign-in, agree, no deadline |
| Q-011 | non-blocking | 2 | Slot rules: slot length, slots per day, deliveries per slot, how far ahead customers can book. | product-owner | lead | before requirements freeze | open | — | none |
| Q-012 | blocking | 2 | How does a booking show which (made-up) order it is for? e.g. order number typed in, name, or nothing | product-owner | lead | before requirements freeze | open | — | none |
| Q-013 | blocking | 2 | Should bookings still be listed after closing and reopening the page? | product-owner | lead | before requirements freeze | open | — | none |
| Q-014 | non-blocking | 2 | Can a booking be changed or cancelled? | product-owner | lead | before requirements freeze | open | — | none |
| Q-015 | non-blocking | 2 | Hide full slots or show them as full, and may one order book more than one slot? | product-owner | lead | before requirements freeze | open | — | none |
| Q-016 | non-blocking | 2 | How close to a slot's start can it still be booked? | product-owner | lead | before requirements freeze | open | — | none |
| Q-017 | non-blocking | 2 | Which device will the page be used on (e.g. Android tablet browser)? | product-owner | lead | before requirements freeze | open | — | none |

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
| 2026-11-19T23:29:04Z | intake | discovery | business-analyst | Requester confirmed restated idea (user-turn:2026-11-19/A i apporove): a web page where a customer who has placed an order chooses a delivery time slot, and the business can see which slots are booked. |
