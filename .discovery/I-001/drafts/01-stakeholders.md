# Stakeholders, authority, glossary, sources

> Author: business analyst. Agents may *identify* stakeholders; they never
> speak for them. A capacity with no confirmed human stays visibly unassigned
> and is recorded in MANIFEST.md only through `pex.sh capacity` with a direct
> human receipt.

## Stakeholder map
| Stakeholder | Interest | Affected how | Consulted how | Represented by |
| --- | --- | --- | --- | --- |
| Requester and project owner | a working practice result (exact aim unknown, Q-005) | owns every decision | direct conversation with the lead | Komy |
| Customer who has placed an order | not yet stated | chooses a delivery time slot (SRC-001) | not yet; whether real customers exist is unknown (Q-006) | unassigned; Komy may stand in for test customers (to be confirmed, Q-006) |
| The business (person viewing booked slots) | not yet stated | sees which slots are booked (SRC-001) | not yet; who this is is unknown (Q-007) | unassigned; possibly Komy (Q-007) |
| Person making the deliveries | not yet stated | may plan their day from booked slots; unknown whether this role exists (Q-006) | not yet | unassigned |
| Person answering customer questions | not yet stated | may handle slot changes or complaints; unknown whether this role exists (Q-006) | not yet | unassigned |
| Data subjects (customers whose details sit with a booking) | not yet stated | their details may be stored; unknown whether any real details are involved (Q-004) | not yet | data-owner: Komy |

## Decision rights
| Capacity | Decision scope | Human | Authority confirmed |
| --- | --- | --- | --- |
| sponsor | whether this is worth doing, priority, go/no-go, profile | Komy | user-turn:2026-11-19/all roles are me, rules ok |
| product-owner | what is in scope, requirement and slice approval, handoff authorization | Komy | user-turn:2026-11-19/all roles are me, rules ok |
| architect | system boundaries and significant technology choices | Komy | user-turn:2026-11-19/all roles are me, rules ok |
| data-owner | what data may be used for, retention, access | Komy | user-turn:2026-11-19/all roles are me, rules ok |
| risk-owner | whether a remaining risk is acceptable | Komy | user-turn:2026-11-19/all roles are me, rules ok |
| delivery-rep | whether slices are feasible to execute | Komy | user-turn:2026-11-19/all roles are me, rules ok |

## Glossary
| Term | Meaning | Source |
| --- | --- | --- |
| Customer | a person who has placed an order; what they order is unknown (Q-002) | SRC-001 |
| Order | something a customer has already placed before choosing a slot; where it is placed is unknown (Q-003) | SRC-001 |
| Delivery time slot | a window of time in which a delivery can happen; its length, number per day and how many deliveries fit in one are unknown (Q-011) | SRC-001 |
| Booked slot | a delivery time slot a customer has chosen | SRC-001 |
| The business | the side that delivers orders and looks at which slots are booked; who exactly is unknown (Q-007) | SRC-001 |
| Practice project | a project done to practise, not run as a live business | SRC-002 |

## Source register
| Source | Title | Type | Date | Confidence | Notes |
| --- | --- | --- | --- | --- | --- |
| SRC-001 | Requester's confirmation of the restated idea (user-turn:2026-11-19/A i apporove) | interview | 2026-11-19 | high | the wording is the lead's restatement, confirmed by Komy; it describes a solution, not yet a problem |
| SRC-002 | Answer to Q-001: "Pracice project" (Komy; user-turn:2026-11-19/Pracice project) | interview | 2026-11-19 | high | read as "practice project"; spelling as given |
| SRC-003 | Capacity and data-policy receipt (Komy; user-turn:2026-11-19/all roles are me, rules ok) | interview | 2026-11-19 | high | solo requester holds all six capacities |
| SRC-004 | I-001 MANIFEST.md and .discovery/pex.config (repository none, compliance frameworks none, sensitive workflows fail-closed) | document | 2026-11-19 | high | project settings, not stakeholder statements |
| SRC-005 | Project guidance CLAUDE.md (owner is non-technical, works from a tablet) | document | 2026-11-19 | high | describes how to work with the owner, not the initiative's needs |
