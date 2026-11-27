# I-001 - Farm planner, blog and academy add-on for Kenyan poultry farmers

> The single status and handoff surface for this initiative.
> **Only `scripts/pex/pex.sh` writes this file.** Roles request transitions and
> supply evidence; the lead runs the script; the script checks preconditions
> before it writes. The Claude adapter's guard hook denies direct edits.
> `scripts/pex/pex.sh status I-001` prints a summary.

## Status
Initiative: I-001
Title: Farm planner, blog and academy add-on for Kenyan poultry farmers
Created: 2026-11-27T17:52:59Z
Status: discovery
Current-owner: business-analyst
Blocked-from-status: none
Blocked-from-owner: none
Blocked-on: none
Latest-handoff: Requester confirmed restated idea (user-turn:2026-11-27/yes, web pages, any farmer in Kenya): free public web page where any farmer in Kenya enters what they have and what they want and gets a farm plan and building layout, plus a blog and a web-page academy, as an add-on leaving the SMS group-buying platform unchanged. → next: business-analyst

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
Policy-receipt: komy | user-turn:2026-11-27/1. Correct 2.the default as they are 3. Fuller and add warning message
Policy-config-digest: sha256:70a1e411db96cd0912988eca4ddba1a4a3ce7e0ae677c6eb0efdeec98b0e5c76

## Repository
Execution-repository: https://github.com/solaeg-art/kenya-poultry
Base-sha: caa931d839459d1e98657627053669b0752766c0
Agent-toolkit-version: v1.0.2
Agent-toolkit-commit: 2db06e7f2ed25721f86de3aa95561f166d9c67c8

## Capacities
| Capacity | Human | Basis | Wording | Receipt |
| --- | --- | --- | --- | --- |
| sponsor | komy | Solo owner of the platform; holds all six capacities after each was explained (asked 'Do you hold all six?', answered '1 yes', confirmed '1. Correct') | 1 yes; 1. Correct | user-turn:2026-11-27/1. Correct 2.the default as they are 3. Fuller and add warning message |
| product-owner | komy | Solo owner of the platform; holds all six capacities after each was explained (asked 'Do you hold all six?', answered '1 yes', confirmed '1. Correct') | 1 yes; 1. Correct | user-turn:2026-11-27/1. Correct 2.the default as they are 3. Fuller and add warning message |
| architect | komy | Solo owner of the platform; holds all six capacities after each was explained (asked 'Do you hold all six?', answered '1 yes', confirmed '1. Correct') | 1 yes; 1. Correct | user-turn:2026-11-27/1. Correct 2.the default as they are 3. Fuller and add warning message |
| data-owner | komy | Solo owner of the platform; holds all six capacities after each was explained (asked 'Do you hold all six?', answered '1 yes', confirmed '1. Correct') | 1 yes; 1. Correct | user-turn:2026-11-27/1. Correct 2.the default as they are 3. Fuller and add warning message |
| risk-owner | komy | Solo owner of the platform; holds all six capacities after each was explained (asked 'Do you hold all six?', answered '1 yes', confirmed '1. Correct') | 1 yes; 1. Correct | user-turn:2026-11-27/1. Correct 2.the default as they are 3. Fuller and add warning message |
| delivery-rep | komy | Solo owner of the platform; holds all six capacities after each was explained (asked 'Do you hold all six?', answered '1 yes', confirmed '1. Correct') | 1 yes; 1. Correct | user-turn:2026-11-27/1. Correct 2.the default as they are 3. Fuller and add warning message |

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
| Q-001 | blocking | 2 | What does the planner produce: a preliminary plan only, or something certified for construction? And after the farmer confirms the preliminary plan, what is the final design? | product-owner | lead | Gate 2 requirements | answered | preliminary then once confirmed by the farmer a final design / 3. Fuller and add warning message we are not responsible for any failures in the implementation | komy; user-turn:2026-11-27/3. Fuller and add warning message we are not responsible for any failures in the implementation |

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
| 2026-11-27T17:53:04Z | intake | discovery | business-analyst | Requester confirmed restated idea (user-turn:2026-11-27/yes, web pages, any farmer in Kenya): free public web page where any farmer in Kenya enters what they have and what they want and gets a farm plan and building layout, plus a blog and a web-page academy, as an add-on leaving the SMS group-buying platform unchanged. |
