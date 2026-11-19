# Stakeholders, authority, glossary, sources

> Author: business analyst. Agents may *identify* stakeholders; they never
> speak for them. A capacity with no confirmed human stays visibly unassigned
> and is recorded in MANIFEST.md only through `pex.sh capacity` with a direct
> human receipt.

## Stakeholder map
| Stakeholder | Interest | Affected how | Consulted how | Represented by |
| --- | --- | --- | --- | --- |
| Requester and project owner | can pick a slot and see it in the list (SRC-008) | owns every decision | direct conversation with the lead | Komy |
| Customer who has placed an order | played by Komy in this practice project | chooses a delivery time slot for a made-up grocery order (SRC-001, SRC-006) | direct conversation with the lead | Komy (only user, SRC-006) |
| The business (person viewing booked slots) | played by Komy | sees which slots are booked, without sign-in (SRC-001, SRC-007) | direct conversation with the lead | Komy (SRC-007) |
| Delivery and support roles | none | Not applicable: Komy is the only user (SRC-006) | not applicable | not applicable |
| Data subjects | none real | Not applicable: made-up data only (SRC-006) | not applicable | data-owner: Komy |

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
| Customer | a person who has placed a grocery order; in this project, Komy using made-up data | SRC-001, SRC-006 |
| Order | a made-up grocery order placed before a slot is chosen; ordering itself is not built here | SRC-001, SRC-006, SRC-007 |
| Delivery time slot | a window of time in which a delivery can happen; its length, number per day, deliveries per slot and how far ahead it can be booked are open (Q-011) | SRC-001 |
| Booked slot | a delivery time slot a customer has chosen | SRC-001 |
| The business | the side that delivers groceries and looks at which slots are booked; in this project, Komy | SRC-001, SRC-007 |
| My list | the list of booked slots Komy wants to see after picking one | SRC-008 |
| Standalone page | a new page of its own, not part of an existing shop's checkout and not reached by a link sent later | SRC-006 |
| Practice project | a project done to practise, not run as a live business | SRC-002 |

## Source register
| Source | Title | Type | Date | Confidence | Notes |
| --- | --- | --- | --- | --- | --- |
| SRC-001 | Requester's confirmation of the restated idea (user-turn:2026-11-19/A i apporove) | interview | 2026-11-19 | high | the wording is the lead's restatement, confirmed by Komy; it describes a solution, not yet a problem |
| SRC-002 | Answer to Q-001: "Pracice project" (Komy; user-turn:2026-11-19/Pracice project) | interview | 2026-11-19 | high | read as "practice project"; spelling as given |
| SRC-003 | Capacity and data-policy receipt (Komy; user-turn:2026-11-19/all roles are me, rules ok) | interview | 2026-11-19 | high | solo requester holds all six capacities |
| SRC-004 | I-001 MANIFEST.md and .discovery/pex.config (repository none, compliance frameworks none) | document | 2026-11-19 | high | project settings, not stakeholder statements |
| SRC-005 | Project guidance CLAUDE.md (owner is non-technical, works from a tablet) | document | 2026-11-19 | high | describes how to work with the owner, not the initiative's needs |
| SRC-006 | Answers to Q-002, Q-003, Q-004, Q-006 (Komy; user-turn:2026-11-19/groceries, standalone page, made-up data, only me; confirmed: yes correct) | interview | 2026-11-19 | high | groceries; standalone page; made-up data; only Komy uses it |
| SRC-007 | Answers to Q-007, Q-008, Q-010 (Komy; user-turn:2026-11-19/yes correct, just me no sign-in, agree, no deadline) | interview | 2026-11-19 | high | only Komy views bookings, no sign-in; non-goals agreed; no deadline |
| SRC-008 | Profile and Q-005 answer (Komy; user-turn:2026-11-19/routine, I can pick a slot and see it in my list) | interview | 2026-11-19 | high | profile routine, triggers none; success measure in Komy's words |
