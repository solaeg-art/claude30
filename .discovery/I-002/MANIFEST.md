# I-002 - Farm planner for Kenyan poultry farmers (split from I-001)

> The single status and handoff surface for this initiative.
> **Only `scripts/pex/pex.sh` writes this file.** Roles request transitions and
> supply evidence; the lead runs the script; the script checks preconditions
> before it writes. The Claude adapter's guard hook denies direct edits.
> `scripts/pex/pex.sh status I-002` prints a summary.

## Status
Initiative: I-002
Title: Farm planner for Kenyan poultry farmers (split from I-001)
Created: 2026-11-27T18:55:14Z
Status: intake
Current-owner: lead
Blocked-from-status: none
Blocked-from-owner: none
Blocked-on: none
Latest-handoff: lead → initiative directory created → next: business-analyst (Gate 1 framing)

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
| Q-001 | blocking | 2 | What does the planner produce: a preliminary plan only, or something certified for construction? And after the farmer confirms the preliminary plan, what is the final design? | product-owner | lead | Gate 2 | open | — | none |
| Q-002 | blocking | 2 | Who supplies and checks the plan rules (house dimensions, bird densities, ventilation, water needs), and does that need a qualified specialist? | product-owner | lead | Gate 2 | open | — | none |
| Q-003 | blocking | 2 | Are farmers' inputs and plans kept? If so, for how long, and how does a farmer come back to confirm the preliminary plan and get the final design? | data-owner | lead | Gate 2 | open | — | none |
| Q-004 | blocking | 2 | What exact warning wording appears on plans, does a legal reviewer check it, and which Kenyan building, environment or livestock rules apply? | risk-owner | lead | Gate 2 | open | — | none |
| Q-005 | blocking | 2 | What does the fuller final design add (for example bill of materials, costs and their price source, printable drawings), and which inputs and goals are collected from the farmer? | product-owner | lead | Gate 2 | open | — | none |
| Q-006 | blocking | 2 | Which birds does the planner cover: layers only, or broilers and kienyeji (improved indigenous) too? | product-owner | lead | Gate 2 | open | — | none |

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
