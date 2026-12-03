# I-001 - Small-clinic nutrition software: is a simpler Menu Logistics-style product worth building?

> The single status and handoff surface for this initiative.
> **Only `scripts/pex/pex.sh` writes this file.** Roles request transitions and
> supply evidence; the lead runs the script; the script checks preconditions
> before it writes. The Claude adapter's guard hook denies direct edits.
> `scripts/pex/pex.sh status I-001` prints a summary.

## Status
Initiative: I-001
Title: Small-clinic nutrition software: is a simpler Menu Logistics-style product worth building?
Created: 2026-12-03T10:25:22Z
Status: cancelled
Current-owner: lead
Blocked-from-status: none
Blocked-from-owner: none
Blocked-on: none
Latest-handoff: Sponsor verdict no-go for now, option A. Reasons: small market, established competitors at USD 19-69 a month, health-data compliance cost in Qatar and Kenya far above the USD 1,000 limit, local angle unproven without clinic conversations. Evidence SRC-001 to SRC-004 kept — requester: "a" [user-turn:2026-12-03 a] → next: lead

## Profile
Profile: sensitive
Profile-triggers: regulated-data,customer-data,compliance,security-privacy
Profile-rationale: Product would store patient health and nutrition records under Qatar and Kenya health-data rules
Profile-receipt: requester | user-turn:2026-12-03 5: sensitive then yes
Framing-receipt: requester | confirm | user-turn:2026-12-03 confirm

## Data handling policy
Allowed-providers: anthropic
Prohibited-content: secrets,credentials,personal-data,payment-data,confidential-marked
Redaction-rule: replace prohibited values with [REDACTED:<category>] before they reach model context or any artifact
Compliance-frameworks: none
Policy-receipt: requester | user-turn:2026-12-03 agree
Policy-config-digest: sha256:70a1e411db96cd0912988eca4ddba1a4a3ce7e0ae677c6eb0efdeec98b0e5c76

## Repository
Execution-repository: unset
Base-sha: unset
Agent-toolkit-version: v1.0.2
Agent-toolkit-commit: 2db06e7f2ed25721f86de3aa95561f166d9c67c8

## Capacities
| Capacity | Human | Basis | Wording | Receipt |
| --- | --- | --- | --- | --- |
| sponsor | requester | Solo personal project, requester holds all six capacities after each was explained | I hold all six | user-turn:2026-12-03 I hold all six |
| product-owner | requester | Solo personal project, requester holds all six capacities after each was explained | I hold all six | user-turn:2026-12-03 I hold all six |
| architect | requester | Solo personal project, requester holds all six capacities after each was explained | I hold all six | user-turn:2026-12-03 I hold all six |
| data-owner | requester | Solo personal project, requester holds all six capacities after each was explained | I hold all six | user-turn:2026-12-03 I hold all six |
| risk-owner | requester | Solo personal project, requester holds all six capacities after each was explained | I hold all six | user-turn:2026-12-03 I hold all six |
| delivery-rep | requester | Solo personal project, requester holds all six capacities after each was explained | I hold all six | user-turn:2026-12-03 I hold all six |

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
| Q-001 | blocking | 1 | What kind of small clinics is the product for? | sponsor | lead | before framing | answered | yes - small private nutrition clinics where a dietitian sees patients, kitchen side excluded | requester; user-turn:2026-12-03 yes, c, none |
| Q-002 | blocking | 1 | Which market comes first: Qatar, Kenya, or both at once, and are both meant as launch markets? | sponsor | lead | before framing | answered | c - both Qatar and Kenya from day one | requester; user-turn:2026-12-03 yes, c, none |
| Q-003 | non-blocking | 1 | Does the requester have any connection to healthcare or nutrition, such as working in the field or knowing clinic owners? | sponsor | lead | before requirements | answered | none | requester; user-turn:2026-12-03 yes, c, none |
| Q-004 | blocking | 1 | What would make this worth it to you, how sure do the facts need to be, and what is the most money and time you will spend before deciding? | sponsor | lead | before framing | answered | mainly learning, max USD 1,000 spent before deciding (confirmed with yes) | requester; user-turn:2026-12-03 1: mainly learning, max 1,000 then yes |
| Q-005 | blocking | 1 | Existing tools already cost about USD 19 to 69 a month. Is cheaper and simpler still the idea, or is the real angle local language, local foods, or local payments such as M-Pesa? | sponsor | lead | before framing | answered | local - angle is local language, local foods and local payments, not price (confirmed with yes) | requester; user-turn:2026-12-03 2: local then yes |
| Q-006 | blocking | 1 | By when is the verdict needed, and does anything make now the right time or waiting costly? | sponsor | lead | before framing | answered | no deadline (confirmed with yes) | requester; user-turn:2026-12-03 3: no deadline then yes |
| Q-007 | blocking | 2 | Can the sponsor arrange short conversations with a few clinic owners or dietitians in Qatar and in Kenya before the verdict? | sponsor | lead | before requirements approval | answered | no - cannot arrange clinic conversations, accepts lower confidence from desk research (confirmed with yes) | requester; user-turn:2026-12-03 4: no then yes |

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
| 2026-12-03T10:25:28Z | intake | discovery | business-analyst | Requester confirmed the restated idea on 2026-12-03: clinics pay, goal is a worth-it verdict |
| 2026-12-03T18:24:18Z | discovery | cancelled | lead | Sponsor verdict no-go for now, option A. Reasons: small market, established competitors at USD 19-69 a month, health-data compliance cost in Qatar and Kenya far above the USD 1,000 limit, local angle unproven without clinic conversations. Evidence SRC-001 to SRC-004 kept — requester: "a" [user-turn:2026-12-03 a] |
