# Review - design pass 006

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: design
Pass: 006
Reviewer-role: architecture-reviewer
Fresh-context: yes
Candidate: baselines/design/v006
Candidate-hash: sha256:38e621b1cc30e25e9eec57a07c62cee48d51f37abd6c66b0a84f2382f1713242
Inputs: .discovery/I-002/baselines/design/v006/ (MANIFEST.md; 04-system-design.md in full; adr/ADR-015.md in full; 05-data-and-risk.md lines 1-60, 120-175 and 400-547, which hold the header, "In plain words", "Backup, restore and recovery", RISK-207 to RISK-213 and VER-201 to VER-211; searches across all v006 artifacts for 479, 420, the design-005 finding ids, "console", "building team releases", "building team retries", "Deletion job stops" and "about 3 hours"); .discovery/_toolkit/roles/architecture-reviewer.md; .discovery/_toolkit/templates/initiative/REVIEW.md; CLAUDE.md; .discovery/pex.config; .discovery/I-002/reviews/design-005.md in full (it carries the closure history of passes 001 to 004). Not read: the approved requirements bundle v012 (not needed: v006 changes no requirement trace row apart from the CON-001 wording), the other ADRs, DECs and evidence files in full, the live MANIFEST, the T-020 task record and screenshots, and the platform repository. So the E-6 measurement and the E-7 owner answer were not checked against their sources.
Verdict: PASS
Residual-risks: none

## Summary for the lead

Hash note: the candidate hash above is as given by the lead. I have no shell, so I did not recompute it, and the per-file hashes in v006/MANIFEST.md were read, not re-verified.

What v006 changes: only the narrow-phone fit block's bound, from `max-width:420px` to `max-width:479.98px`, after T-020 pass 2 measured the front page overflowing at every window from 421 to 479 pixels (E-6), on komy's "Fix it first" (E-7). The change is carried consistently:
- ADR-015 Context, Decision (2), proof steps (i), (ii) and (iv), and Consequences.
- 04 "How the answers land" (Q-107 row), CON-001 trace row, "Order of edits to shared files", the width lists, the E-6 and E-7 register rows, "Questions for komy" and "Notes for the lead".
- 05 RISK-207 and VER-211 (1), (2) and (4).

The new block stays inside the decided limits:
- added lines only, one block, the same three properties and floors, nothing hidden;
- I-001's own 420-pixel rule is named as a separate rule and checked byte-identical;
- the `.98` form follows I-001's `859.98px` precedent;
- the switch-on width list now includes 421, 428, 430, 440, 460, 472, 479 and 480, so the whole reported overflow range and the first fitting width are checked;
- any failure is still a stop-and-return.

I found no design defect in the change itself.

What v006 does not do: it does not address design-005's three low findings. F-029, F-030 and F-031 are unchanged in the text, and the candidate does not mention them. The header and "Readiness" still describe pass 005. Under the allowed closures I cannot mark them fixed, so they are withdrawn and re-raised as F-032 to F-034 with the same low severity, as passes 002 and 003 did. Two new low findings are below.

None of the open findings blocks approval, as pass 005 also judged. The lead can have them fixed in a later design pass or have the slicer carry them into the packet. Items for the lead, not design defects:
- E-7 widens a recorded owner answer (Q-107 (a), "up to 420 pixels") on the strength of an answer that carries no structured receipt (F-035). Whether "Fix it first" covers the widening is for the lead to confirm with komy. I could not see it.
- The risk acceptances to re-confirm (RISK-014, RISK-210 and RISK-213 against "same day") and the wider retention reading of Q-083 are still open lead items, as in pass 005.
- This review accepts no risk and approves nothing.

## Findings

### F-032 - [low] The tablet "web console" that every repair step depends on is still not a stated host requirement, and no check rehearses it (re-raises F-029)
- Where: 04 "Operational ownership" ("komy runs it from his tablet in the host's web console"); 04 header ("the design states what any host must provide"); 04 "Spikes placed" SPIKE-006; 05 "Backup, restore and recovery" (recreate "from his tablet"); RISK-213 Treatment and Verification (VER-206 only)
- Problem: Unchanged from F-029. Every "same day" recovery relies on komy using a host browser console from an Android tablet. That console needs schema-owner access to both database servers and a way to change the production setting. No host requirement names this, and SPIKE-006 does not check it. VER-206 is run by the tester on a test copy, so it does not show that komy can do even one step this way.
- Why it matters: If the chosen host has no such console, every same-day recovery fails. The planner fails closed, so it stays safe, but it could stay closed indefinitely.
- Requested change: As in F-029. Add the console to the stated host requirements checked at LP-1 or SPIKE-006. Then either add a rehearsal in which komy performs the switch-off and the planner database recreate on the hosted test copy, guided by a session, or say in RISK-213 that this treatment is not rehearsed.

### F-033 - [low] Some lines still name the building team as the one who acts in production (re-raises F-030)
- Where: 04 flow 17 ("the building team retries after waiting plans are confirmed or deleted"); 04 "In plain words" ("needs a release by the building team"); 04 "System context" ("the building team, which releases corrected rule tables") and its diagram edge "Building team -> release"; 04 flow 15 ("the building team releases the approved Q-064 a sentence"); 05 "In plain words" and the RISK-210 title ("until the building team releases"); ADR-003 Consequences; 05 "Failure modes" "Deletion job stops" (Recovery "Fix and rerun", no performer)
- Problem: Unchanged from F-030. In "Operational ownership", komy puts every release live and runs the re-sizing step, and the building-team session holds no production access. These lines still give production actions to the building team, or give no performer.
- Why it matters: The slicer and the runbook author copy wording from the flows. A production step written for "the building team" would have no one able to perform it.
- Requested change: As in F-030. In flow 17 and the "Deletion job stops" row, name komy, guided by a building-team session, as the performer. Where "release" means putting something live in production, say that the building team prepares it and komy puts it live.

### F-034 - [low] What the money tidy-up does while the planner database cannot be reached is still not stated, and "about 3 hours" still conflicts with same-day recreation (re-raises F-031)
- Where: 04 "Money rules" Tidy-up; 04 flow 7; 04 failure table, row "Process dies after the money step and its plan is gone"; 05 "Backup, restore and recovery" ("Planner database lost: ... within about 3 hours"); 05 VER-206 (5)
- Problem: Unchanged from F-031. The tidy-up treats a set-aside as orphaned when "no live plan holds" its reference. The design does not say that an unreachable planner database must release nothing. Under that safe reading, the release can come only about 3 hours after komy recreates the empty database, not 3 hours after the loss. VER-206 (5) does not separate "unreachable" from "answers empty".
- Why it matters: A builder who takes the unsafe reading would silently release a waiting farmer's set-aside during a temporary outage, which breaks FR-008's guarantee of the final design.
- Requested change: As in F-031. State "release only when the planner database answers; release nothing when it cannot be reached". Restate the timing as relative to the recreation. Add to VER-206 (5) a case where the database is unreachable for more than 2 hours and no set-aside is released.

### F-035 - [low] The widened bound rests on records that are weaker than the rest of the register: E-6 is not yet recorded, and E-7 has no structured receipt
- Where: 04 "Sources for the shared-style rework" E-6 ("as reported by the coordinator ...; the lead to record it in `.agent-pipeline/tasks/T-020.md`") and E-7 ("Owner answer 'Fix it first', user-turn 2026-12-07"); 04 "How the answers land" Q-107 row; ADR-015 Context ("komy directed that the block's bound move from 420 to 479 pixels"); 05 RISK-207
- Problem:
  - E-1 to E-5 cite locations that already exist, and E-3 and E-4 carry receipts in the `user-turn:<date>/<label>` form.
  - E-6 is a measurement that, by the design's own words, is not yet written into the task record.
  - E-7 is the only basis for changing Q-107 (a)'s recorded "up to 420 pixels" to 479. It gives no receipt label, and it does not show that "Fix it first" chose this widening, as opposed to only authorising a fix.
  - The widening is small and stays within E-3's allowance and Q-107 (a)'s "slightly smaller, nothing hidden". So this is a traceability gap, not a hidden decision. But CON-001's "later packet explicitly allows" clause requires the packet to cite this allowance, and the packet will copy these citations.
- Why it matters: If the packet cites an allowance whose record cannot be found, the reviewer or tester at Gate 6 cannot verify it, and the CON-001 exception becomes harder to defend.
- Requested change: Before approval, have E-6 recorded where the design says, and give E-7 its receipt in the same form as E-3 and E-4, together with the exact question it answered. Alternatively, the lead confirms with komy that the widening to 479 pixels is what he chose, and records that confirmation.

### F-036 - [low] The header, "Notes for the lead" and "Readiness" do not account for design review pass 005
- Where: 04 header ("reworks after design reviews 003 ... and 004"); 05 header (same); 04 "Notes for the lead" (finding table covers F-001 to F-028 only); 04 "Readiness for design review" ("Ready to freeze for design review pass 005")
- Problem: v006 was frozen after pass 005 returned F-029 to F-031. The candidate neither answers them nor says that they are deferred to the packet. "Readiness" still names pass 005 as the next pass.
- Why it matters: The design itself does not show what happened to the earlier findings, so the owner at approval and the slicer cannot tell which findings the packet must carry. This is the same kind of gap as F-022.
- Requested change: Update both headers and "Readiness" to pass 006. Under "Notes for the lead", answer F-029 to F-031 (now F-032 to F-034) by number, either as fixed or as explicitly handed to the slicer for the packet.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed in pass 002. Flow 16, Settle, Release and the failure rows are unchanged in v006. |
| F-002 | 001 | fixed | Closed in pass 002. The one locked step keeps steps (0) to (4). |
| F-003 | 001 | fixed | Closed in pass 002. The three-step resume is unchanged. |
| F-004 | 001 | fixed | Closed in pass 002. The 200 "not available" page and the catch-all route are unchanged. |
| F-005 | 001 | fixed | Closed in pass 002. Flow 17 is unchanged. Who retries a refused step is raised in F-033. |
| F-006 | 001 | fixed | Closed in pass 002. "Rollback" steps 1 to 6 are unchanged. |
| F-007 | 001 | fixed | Closed in pass 002. Flow 2b is unchanged. |
| F-008 | 001 | fixed | Closed in pass 002. ADR-013, SPIKE-006 and VER-203 are unchanged. |
| F-009 | 001 | fixed | Closed in pass 002. TB-1, TB-4 and VER-209 are unchanged. |
| F-010 | 001 | fixed | Closed in pass 002. The counting rule in flow 12 is unchanged. |
| F-011 | 001 | fixed | Closed in pass 002. 05 "Retention" is unchanged. |
| F-012 | 001 | fixed | Closed in pass 002. Unchanged. |
| F-013 | 001 | fixed | Closed in pass 002. ADR-015 still edits no I-001 line apart from the Q-104 insertion, and I-001's 420-pixel rule is now checked byte-identical. |
| F-014 | 001 | fixed | Closed in pass 002. "Operational ownership" is unchanged. The tablet-console dependency is raised as F-032. |
| F-015 | 002 | withdrawn | Re-raised in pass 003 as F-023, which is fixed. |
| F-016 | 002 | withdrawn | Re-raised in pass 003 as F-024, which is fixed. |
| F-017 | 002 | withdrawn | Re-raised in pass 003 as F-025, which is fixed. |
| F-018 | 002 | withdrawn | Re-raised in pass 003 as F-026, which is fixed. |
| F-019 | 003 | fixed | Closed in pass 004. The register now runs to E-7. The CON-001 trace row and RISK-207 state the widened bound. Provenance of E-6 and E-7 is raised as F-035. |
| F-020 | 003 | fixed | Closed in pass 004. The selectors still use the marker with `~` only, and VER-211 (2) and (5) are unchanged. |
| F-021 | 003 | fixed | Closed in pass 004. The width lists in 04, ADR-015 and VER-211 still match, now including 421 to 480. |
| F-022 | 003 | fixed | Closed in pass 004. Stale header and readiness text recur in v006 and are raised as F-036. |
| F-023 | 003 | fixed | Closed in pass 004. Unchanged. |
| F-024 | 003 | fixed | Closed in pass 004. Unchanged. |
| F-025 | 003 | fixed | Closed in pass 004. Unchanged. |
| F-026 | 003 | fixed | Closed in pass 004. Unchanged. |
| F-027 | 004 | fixed | Closed in pass 005. The Q-082 and Q-083 text is unchanged. |
| F-028 | 004 | fixed | Closed in pass 005. The marker's inline `display:none` and VER-211 (4) are unchanged. |
| F-029 | 005 | withdrawn | Not addressed in v006. Re-raised as F-032. |
| F-030 | 005 | withdrawn | Not addressed in v006. Re-raised as F-033. |
| F-031 | 005 | withdrawn | Not addressed in v006. Re-raised as F-034. |
