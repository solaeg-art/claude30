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
Profile: unset
Profile-triggers: unset
Profile-rationale: unset
Profile-receipt: none
Framing-receipt: none

## Data handling policy
Allowed-providers: anthropic
Prohibited-content: secrets,credentials,personal-data,payment-data,confidential-marked
Redaction-rule: replace prohibited values with [REDACTED:<category>] before they reach model context or any artifact
Compliance-frameworks: none
Policy-receipt: none
Policy-config-digest: none

## Repository
Execution-repository: unset
Base-sha: unset
Agent-toolkit-version: v1.0.2
Agent-toolkit-commit: 2db06e7f2ed25721f86de3aa95561f166d9c67c8

## Capacities
| Capacity | Human | Basis | Wording | Receipt |
| --- | --- | --- | --- | --- |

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
| Q-001 | blocking | 1 | Whose business is this for: the requester's own business, a client's, or a personal/practice project? | sponsor | lead | before framing | open | — | none |
| Q-002 | blocking | 1 | What is being delivered (e.g. groceries, furniture, flowers, laundry)? | sponsor | lead | before framing | open | — | none |
| Q-003 | blocking | 1 | Where does the order come from: slot picked during checkout on an existing online shop, later via a link (email/SMS), or a new standalone page? | sponsor | lead | before framing | open | — | none |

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
