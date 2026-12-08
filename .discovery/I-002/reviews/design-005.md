# Review - design pass 005

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: design
Pass: 005
Reviewer-role: architecture-reviewer
Fresh-context: yes
Candidate: baselines/design/v005
Candidate-hash: sha256:8949ef18147eec355d804201c22fa20ddc55a09ef6f57d0194231e40a27a2c63
Inputs: .discovery/I-002/baselines/design/v005/ (MANIFEST.md; 04-system-design.md in full; 05-data-and-risk.md in full; adr/ADR-015.md in full; evidence/SRC-055.md; searches across all v005 artifacts for stale PQ-82 and PQ-83 text, assumed times, "building team" as a production actor, and CSP or inline-style rules); .discovery/I-002/baselines/requirements/v012/artifacts/02-requirements.md (searched for retention); .discovery/_toolkit/roles/architecture-reviewer.md; .discovery/_toolkit/templates/initiative/REVIEW.md; CLAUDE.md; .discovery/pex.config; .discovery/I-002/reviews/design-001.md to design-004.md (design-004 read in full; the earlier passes through design-004's closure table). Not read: the other ADRs, DECs and evidence files in full, the live MANIFEST (Questions, Invalidations, receipts), the T-020 task record and screenshots, and the platform repository. These are outside this charter's inputs. So the receipts for Q-082, Q-083 and Q-107, the register entries E-1 to E-5, and the claim that the shared templates hold no `!important` rule at 7d076b3 were not checked against their sources.
Verdict: PASS
Residual-risks: none

## Summary for the lead

Hash note: the candidate hash above is as given by the lead. I have no shell, so I did not recompute it. The per-file hashes in v005/MANIFEST.md were read, not re-verified.

v005 fixes both findings from pass 004:
- **F-027 (medium): fixed.** Q-082 and Q-083 are now treated as answered everywhere, with their exact recorded wording and receipt.
  - "Operational ownership" makes komy the performer of every production step, the same day, guided by a building-team session. It says the old 1-hour, 4-hour and 2-working-day targets no longer hold.
  - RISK-014, RISK-210 and RISK-213, 05 "Backup, restore and recovery" and "Failure modes" all match.
  - 05 "Retention" states the 3-year period, with deletion by the daily planner job.
  - The open-questions list is empty, and both headers are up to date.
  - A search of all v005 artifacts found no leftover "PQ-82", "PQ-83", "pending" or "whoever ... names" text.
- **F-028 (low): fixed.**
  - The marker now has an inline `display:none` as well as `hidden`.
  - VER-211 (4) checks two things with the switch on: the marker has computed `display:none` and no box, and removing it changes no element's box where no fit block applies.
  - A browser rule that dropped inline styles (for example a strict content security policy) would make VER-211 (4) fail. Building would then stop, so that case is guarded.

No finding blocks approval. Three new low findings are below. None of them changes a decided option. The lead can have them fixed in a later design pass, or have the slicer carry them into the packet.
- **F-029:** "komy runs it from his tablet in the host's web console" depends on something the host must provide, but the design never lists it as a host requirement. No check has komy rehearse a step that way.
- **F-030:** A few lines still name the building team as the one who acts in production. One example: flow 17 says "the building team retries" a refused re-sizing step.
- **F-031:** The hourly tidy-up releases set-asides "whose reference no live plan holds". The design does not say what the tidy-up does when the planner database cannot be reached. Also, 05 says lost plans' set-asides are released "within about 3 hours", which does not fit with recreating the database "same day".

Items for the lead, not design defects:
- **Retention beyond the recorded answer.** The Q-083 (a) answer names cost entries, harm-pause records, findings and rate changes. The design also applies the 3-year period to counters, month rows and money-settings records, saying the question covered them. It says so openly in 05 "Retention" and in "Notes for the lead", so it is not hidden. I could not see the question text. Whether the data-owner confirms the wider reading is for the lead to settle.
- **Risk acceptances.** RISK-014, RISK-210 and RISK-213 now carry "same day" wording. komy's acceptances of 2026-12-01 were given against the earlier wording. The design itself raises this. The other `Residual: yes` risks still need the risk-owner's decision through `pex.sh`.
- This review accepts no risk and approves nothing.

## Findings

### F-029 - [low] The tablet "web console" that every repair step depends on is not a stated host requirement, and no check rehearses it
- Where: 04-system-design.md "Operational ownership" ("komy runs it from his tablet in the host's web console while a building-team AI session ... guides him"); header ("the design states what any host must provide"); "Spikes placed" SPIKE-006; 05 "Backup, restore and recovery" (recreate "from his tablet"); RISK-213 Treatment and Verification (VER-206 only)
- Problem:
  - The answer to F-027 rests on one way of working: komy, on an Android tablet, opens a browser console on the host. From there he runs schema-owner commands on the platform and planner database servers, sets the production switch, and inspects `archive_mode` and snapshot settings.
  - The production host is not chosen (LP-1). SPIKE-006 checks snapshots and the front door, but it does not check that the host gives this kind of console, usable from a tablet, for both servers.
  - VER-206 runs the restore runbook on a test copy, and the tester runs it, not komy. Nothing shows that komy can carry out even one step this way, guided by a session that has no production access and only sees what komy relays.
  - The platform's own restore runbook already expects the maintainer to run shell commands (SRC-055), so the assumption is not new. But the design now names this way of working as RISK-213's treatment.
- Why it matters: "Same day" is the only recovery time this design now gives for a lost planner database, a platform restore and a corrected table during a harm pause. If the chosen host offers no console that works from a tablet, every one of those times fails. The planner fails closed, so the cap and the 31-day deletion are safe, but the planner could stay closed indefinitely.
- Requested change:
  - Add to the stated host requirements, checked when the host is chosen: a browser console that works from komy's tablet, with schema-owner access to both database servers and a way to change the production environment setting.
  - Either add a check in which komy performs at least the switch-off and recreate-planner-database steps from the tablet on the hosted test copy, guided by a session, or say in RISK-213 that this treatment is not rehearsed.

### F-030 - [low] A few lines still name the building team as the one who acts in production
- Where: 04 flow 17 ("the building team retries after waiting plans are confirmed or deleted"); 04 "Operational ownership" first paragraph ("The building team owns ... releases"); 04 "System context" ("the building team, which releases corrected rule tables"); 05 "Failure modes" "Deletion job stops" (Recovery "Fix and rerun", no performer); RISK-210 title and ADR-003 Consequences ("until the building team releases"); 05 "In plain words" ("until the building team releases a corrected table")
- Problem:
  - The new "Operational ownership" table says komy performs every production step, including putting a release live and running the re-sizing step. It also says the building-team session "holds no production access".
  - Flow 17 still has the building team retrying a refused re-sizing step, which is a production step.
  - Elsewhere, "releases" is used without separating two different things: the building team preparing a release, and komy putting it live.
  - The "Deletion job stops" row gives no performer for the fix, although NFR-003's 31-day promise depends on it.
- Why it matters: This is small and the table is clear. But the slicer and the runbook author take wording from the flows. A runbook step written for "the building team" in production would have no one able to perform it.
- Requested change:
  - In flow 17 and the "Deletion job stops" row, name komy, guided by a building-team session, as the performer.
  - Where "release" means putting something live in production, say that the building team prepares the release and komy puts it live.

### F-031 - [low] What the money tidy-up does while the planner database cannot be reached is not stated, and the "about 3 hours" release does not fit "same day" recreation
- Where: 04 "Money rules" Tidy-up ("open set-asides older than 2 hours whose reference no live plan holds (a lost planner database ...)"); 04 flow 7; 05 "Backup, restore and recovery" ("Planner database lost: the hourly tidy-up releases the set-asides of the lost plans within about 3 hours"); RISK-014 row; 05 VER-206 (5) ("drop the test planner database: its set-asides are released within the next run")
- Problem:
  - The tidy-up decides that a set-aside is orphaned by finding no live plan that holds its reference. That needs the planner database to answer.
  - The design does not say what the tidy-up does when the planner database is down, or lost and not yet recreated. Treating "cannot read" as "no live plan" would release the set-asides of plans that are still alive during a temporary outage, which breaks FR-008's promise that a waiting farmer can always get his final design. Releasing nothing until an empty database answers is the safe reading.
  - Under the safe reading, the release happens about 3 hours after komy recreates the database, not after the loss. With "same day" recreation, "within about 3 hours" no longer holds.
  - VER-206 (5) does not separate a database that cannot be reached from one that answers empty.
- Why it matters: This is failure semantics for a money flow. The cap stays exact either way. The risk is the builder choosing the unsafe reading, which would silently take a waiting farmer's set-aside away during an outage.
- Requested change:
  - State that the tidy-up releases set-asides as orphaned only when the planner database answers, and releases nothing when it cannot be reached.
  - Restate the timing as "within about 3 hours after the empty planner database is recreated".
  - Extend VER-206 (5) with an unreachable planner database lasting more than 2 hours: no set-aside is released.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed in pass 002. Flow 16, Settle, Release and the failure rows are unchanged in v005. |
| F-002 | 001 | fixed | Closed in pass 002. The one locked step keeps steps (0) to (4). |
| F-003 | 001 | fixed | Closed in pass 002. The three-step resume is unchanged. |
| F-004 | 001 | fixed | Closed in pass 002. The 200 "not available" page and the catch-all route are unchanged. |
| F-005 | 001 | fixed | Closed in pass 002. Flow 17 is unchanged. Who retries a refused step is raised in F-030. |
| F-006 | 001 | fixed | Closed in pass 002. "Rollback" steps 1 to 6 are unchanged, and the performer is now komy (F-027). |
| F-007 | 001 | fixed | Closed in pass 002. Flow 2b is unchanged. |
| F-008 | 001 | fixed | Closed in pass 002. ADR-013, SPIKE-006 and VER-203 are unchanged. |
| F-009 | 001 | fixed | Closed in pass 002. TB-1, TB-4 and VER-209 are unchanged. |
| F-010 | 001 | fixed | Closed in pass 002. The counting rule in flow 12 is unchanged. |
| F-011 | 001 | fixed | Closed in pass 002. The 3-year period and deletion by the daily job are now stated in 05 "Retention" (F-027). |
| F-012 | 001 | fixed | Closed in pass 002. Unchanged. |
| F-013 | 001 | fixed | Closed in pass 002. ADR-015 still edits no I-001 line apart from the Q-104 insertion. |
| F-014 | 001 | fixed | Closed in pass 002. "Operational ownership" now names komy as performer with same-day response (F-027). The tablet-console dependency is raised as F-029. |
| F-015 | 002 | withdrawn | Re-raised in pass 003 as F-023, which is fixed. |
| F-016 | 002 | withdrawn | Re-raised in pass 003 as F-024, which is fixed. |
| F-017 | 002 | withdrawn | Re-raised in pass 003 as F-025, which is fixed. |
| F-018 | 002 | withdrawn | Re-raised in pass 003 as F-026, which is fixed. |
| F-019 | 003 | fixed | Closed in pass 004. Register E-1 to E-5, the CON-001 trace row and ADR-015's allowance text are unchanged. |
| F-020 | 003 | fixed | Closed in pass 004. The selectors still use the marker with `~` only, and VER-211 (2) and (5) are unchanged. |
| F-021 | 003 | fixed | Closed in pass 004. The Q-104 insertion and the width lists are unchanged and still match. |
| F-022 | 003 | fixed | Closed in pass 004. The headers and "Readiness" are now also consistent with the rest of the candidate. |
| F-023 | 003 | fixed | Closed in pass 004. The catch-all route, the logger-level redaction and VER-201 are unchanged. |
| F-024 | 003 | fixed | Closed in pass 004. Flow 9 step 2 and VER-208 (6) are unchanged. |
| F-025 | 003 | fixed | Closed in pass 004. Locked step (0) and VER-210 (5) are unchanged. |
| F-026 | 003 | fixed | Closed in pass 004. The show-then-release order, the tidy-up repair and VER-206 (8) are unchanged. |
| F-027 | 004 | fixed | Q-082 and Q-083 land as answered, with receipt, in "How the answers land", "In plain words", "Operational ownership" (komy performs every step, same day, guided by a session; the old targets are withdrawn), the worker row, "Capacity", 05 "Retention" (3 years, deleted by the daily job), "Backup, restore and recovery", "Failure modes", RISK-014, RISK-210 and RISK-213. "Questions for komy" is empty, Q-107 is marked answered, and both headers are updated. A search found no stale PQ text. The design flags its wider retention reading and the need to re-confirm the acceptances for the lead. |
| F-028 | 004 | fixed | ADR-015 gives the marker an inline `display:none` as well as `hidden`, resting on E-5 (no `!important` in the shared templates). VER-211 (4) checks computed `display:none`, no box, and no change to any box when the marker is removed where no fit block applies. Any override, for example a content security policy dropping inline styles, fails that check and stops building. |
