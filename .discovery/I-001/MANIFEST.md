# I-001 - Virtual staging for Kenyan real-estate agents

> The single status and handoff surface for this initiative.
> **Only `scripts/pex/pex.sh` writes this file.** Roles request transitions and
> supply evidence; the lead runs the script; the script checks preconditions
> before it writes. The Claude adapter's guard hook denies direct edits.
> `scripts/pex/pex.sh status I-001` prints a summary.

## Status
Initiative: I-001
Title: Virtual staging for Kenyan real-estate agents
Created: 2026-12-05T05:50:30Z
Status: discovery
Current-owner: business-analyst
Blocked-from-status: none
Blocked-from-owner: none
Blocked-on: none
Latest-handoff: Requester confirmed restated idea: user-turn:2026-12-05/Yes, just me all roles, keep defaults, report first → next: business-analyst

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
Policy-receipt: Owner | user-turn:2026-12-05/keep defaults
Policy-config-digest: sha256:70a1e411db96cd0912988eca4ddba1a4a3ce7e0ae677c6eb0efdeec98b0e5c76

## Repository
Execution-repository: unset
Base-sha: unset
Agent-toolkit-version: v1.0.2
Agent-toolkit-commit: 2db06e7f2ed25721f86de3aa95561f166d9c67c8

## Capacities
| Capacity | Human | Basis | Wording | Receipt |
| --- | --- | --- | --- | --- |
| sponsor | Owner | Solo personal project, requester stated they hold all roles after each role was explained | Yes, just me all roles | user-turn:2026-12-05/just me all roles |
| product-owner | Owner | Solo personal project, requester stated they hold all roles after each role was explained | Yes, just me all roles | user-turn:2026-12-05/just me all roles |
| architect | Owner | Solo personal project, requester stated they hold all roles after each role was explained | Yes, just me all roles | user-turn:2026-12-05/just me all roles |
| data-owner | Owner | Solo personal project, requester stated they hold all roles after each role was explained | Yes, just me all roles | user-turn:2026-12-05/just me all roles |
| risk-owner | Owner | Solo personal project, requester stated they hold all roles after each role was explained | Yes, just me all roles | user-turn:2026-12-05/just me all roles |
| delivery-rep | Owner | Solo personal project, requester stated they hold all roles after each role was explained | Yes, just me all roles | user-turn:2026-12-05/just me all roles |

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
| Q-001 | blocking | 1 | Do you already have contacts with Kenyan real-estate agents or property managers, or any sign they want this? | sponsor | lead | before framing (Gate 1) | answered | No contacts yet | Owner; user-turn:2026-12-05/No contacts yet, I'll run the 90-day test first |

## Assumptions
| ID | Assumption | Validation-owner | State |
| --- | --- | --- | --- |
| A-001 | Kenyan agents, property managers or developers will pay at least KES 1,500 for virtually staged photos instead of using free AI tools or nothing. To be tested by the owner's 90-day hand-selling test. | sponsor | open |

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
| 2026-12-05T05:50:33Z | intake | discovery | business-analyst | Requester confirmed restated idea: user-turn:2026-12-05/Yes, just me all roles, keep defaults, report first |
