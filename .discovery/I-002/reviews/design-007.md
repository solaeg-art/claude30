# Review - design pass 007

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: design
Pass: 007
Reviewer-role: architecture-reviewer
Fresh-context: yes
Candidate: baselines/design/v007
Candidate-hash: not given by the lead and not recomputed (no shell). v007/MANIFEST.md records Parent-requirements v014 sha256:0560ac34ce213424c23301fe14e88e0fa2f816980c39e395aa4d886d71038cc2 and Previous v006 sha256:38e621b1cc30e25e9eec57a07c62cee48d51f37abd6c66b0a84f2382f1713242. The v006 hash matches the candidate hash of pass 006.
Inputs: .discovery/I-002/baselines/design/v007/ (MANIFEST.md; 04-system-design.md in full; adr/ADR-016.md, adr/ADR-003.md and decisions/DEC-018.md in full; 05-data-and-risk.md lines 1-145, 330-349 and 472-604, which hold the header, "In plain words", data concepts, classification, retention, "Lineage and quality", the failure-mode rows, RISK-210 to RISK-215 and VER-201 to VER-212; searches of v007 for the design-005 and design-006 finding ids, RISK-002, RISK-210, "copy" and DEC-018); .discovery/I-002/baselines/design/v006/MANIFEST.md (to see which files changed); the approved requirements bundle v014 (02-requirements.md FR-001 to FR-009, VER-001 to VER-010 and the "FR-009 rework" notes, lines 2279-2328); .discovery/_toolkit/roles/architecture-reviewer.md; CLAUDE.md; .discovery/I-002/reviews/design-006.md in full. Not read: the platform clone at 8c5f960. The lead offered it, but the charter limits my inputs to the candidate, the requirements bundle, the guidance and earlier reviews. So every "designer read at 8c5f960" statement (where the engine enforces the smallest house, what `placement` and `sketch_sizes` are keyed by) was taken as written, and F-037 asks for it to be made explicit. The other ADRs, DECs and evidence files are unchanged from v006 (same per-file hashes in both MANIFESTs, read but not re-verified) and were not re-read.
Verdict: CHANGES_REQUESTED
Residual-risks: none accepted by this review. RISK-215 is new, marked Residual: yes, and no acceptance is recorded in the candidate.

## Summary for the lead

What changed from v006 (by the MANIFEST hashes): 04, 05, ADR-003, the new ADR-016 and the new DEC-018. Every other file is byte-identical.

What v007 does well:
- DEC-018 Option B is carried faithfully. The engine, its loader, its tables and the three-band order list stay untouched, and VER-212 (0) checks this with `git diff`.
- The copy is signed off on the LP-P1 list, records the engine table fingerprints it was checked against, and is checked against the loaded tables in the build and at production startup. These are DEC-018's acknowledged consequences.
- The lead's recommendation (Option A) and komy's decision are both recorded honestly. No human decision was quietly made in the design.

**Do the drift checks really prevent wrong shown limits?** For the cases they cover, yes, and they are strong. Check (i) pins the engine table versions. Check (ii) recomputes each copy number. Check (iii) probes the real, untouched engine at every shown limit, in metres and feet, on the signed tables, at every production start. So a forgotten copy, a hand mis-copy, a wrong rounding direction or a wrong lowest band cannot reach a farmer through a release.

They are not complete:
- Probes use one set of "otherwise valid answers" and test only the corner of the smallest land.
- The copy is keyed by ground answer alone. Nothing states, and nothing checks, that the engine's range and land outcomes depend on no other answer.
- A table could gain such a dependency, with a new copy version re-signed under the same definition. Checks (i) to (iii) would then all pass while live answers disagree.

This is F-037 (medium).

**"Validator refuses, engine would plan, the plan goes ahead."** This is consistent with FR-009 and FR-001. The engine's signed tables are the checked rules (DEC-006, ADR-003), so answers the engine accepts do fit, and no FR-009 message is owed. It is safe, because every plan number still comes only from signed tables. The designer flags it as a reading for komy ("Readings for the lead" (2)), which is right. One exception: the budget-choice line is a form-list refusal, not a rule limit, and FR-009 says such a submit "is refused". The override should not apply to it (F-039, low; today only the drift probe guards it).

**Does "the engine still decides" match "every refusal names at least one answer"?** Only partly:
- When the engine refuses and the validator named nothing matching, the farmer sees the general answers line ("Some sizes, the budget or the number of layers ..."). That line names no particular answer and gives no range.
- The general land line names the land but gives no smallest land.
- Both break FR-009's "one line for each answer ... giving the range". The general answers line arguably also breaks "names at least one answer".
- The design admits only "FR-009's range line is missing", and the FR-009 trace row claims full coverage.
- Separately, the runtime disagreement count misses the case where both refuse on different answers.

This is F-038 (medium). It should be stated plainly so that komy's acceptance of RISK-215 covers it. The design could also name the answer without touching the engine (see the requested change).

**The removed band kept in `fields.BUDGET_BANDS` but taken off the form.** This is consistent:
- FR-001 and VER-001 constrain the form's offered choices, not the engine's internal order list.
- The engine still refuses the old value by position, and the validator names it with the budget-choice line. So an old form gets exactly FR-009's PQ-114 message with no disagreement.
- Drift check (iii) requires the removed band to be refused. A later lowering of the lowest band would therefore fail the build, not reopen the band silently, which is the right outcome while FR-001 removes it.
- `budget_birds` keeps an unreachable `under_200k` row that the fundi still signs. That is harmless and stated in ADR-016's Consequences.

**Wording, logging and redaction.** These still hold:
- The composing step takes only the validator's entries and approved wording entries.
- Refusal pages are the existing 200 fixed page, so Django writes no 4xx line.
- Nothing new is logged, and the redaction filter is unchanged.
- The disagreement alert carries counts only.
- The off-list budget value is never echoed.
- VER-212 (5) tests all of this with distinctive values and a markup-bearing choice.

One wording gap: the alert is said to go to "komy and the building team", but the alert contract reaches komy only. This is folded into F-043.

**RISK-215.** It is new, Residual: yes, with the risk-owner as acceptance owner. Its statement should also carry F-038's FR-009 shortfall and F-037's coverage limit before komy is asked to accept it. RISK-210 is not updated for the extra copy re-check during a harm pause (F-040).

**Traceability.** Q-111 to Q-114 and DEC-018 land with their receipts, and the FR-001 and FR-009 rows name ADR-016, VER-001, VER-009 and VER-212. The flow-2 ordering text is stale (F-041).

**Reversibility.** It is stated: one release back, or later to Option A at the cost of changing the engine.

**Operability.** The disagreement count and alert exist. Startup drift refusal is fail-closed, but it closes the whole planner, plan reading included (F-040).

**Earlier findings.** As in v006, v007 does not mention design-005 or design-006. F-032 to F-036 are unchanged in the text, so they are withdrawn and re-raised as F-042 to F-046 with the same severity. F-043 gains the new locations.

**Items for the lead, not design defects:**
- komy's confirmation of reading (2) (the plan goes ahead when only the validator refuses).
- RISK-215 acceptance by komy as risk-owner, after F-037 and F-038 are reflected in its text.
- The risk acceptances to re-confirm from pass 006 (RISK-014, RISK-210, RISK-213).
- Observation only: ADR-016 (7)(i) tells a range refusal from a land refusal by `inputs_out_of_range`. That works only if the smallest-house comparison sits inside `inputs_out_of_range`, which (8)(iii) assumes. If it sits in `rule_plan`, VER-009 fixtures (3), (6), (13) and (17) would fail at the first build, so the first build task would catch it rather than farmers.
- This review accepts no risk and approves nothing.

## Findings

### F-037 - [medium] The drift checks prove the copy only for the answers and shapes they probe; the engine's dependence on other answers is neither stated nor checked
- Where: ADR-016 Decision (2) (copy keyed by ground answer only) and (8)(ii)-(iii) ("with otherwise valid answers"; land probed only at the corner and 0.001 m less on either side); 05 "Lineage and quality" (drift checks); 05 VER-212 (1) (grid over length, width, unit, ground, budget and layers only) and (2); RISK-215 Treatment.
- Problem:
  - The copy holds one smallest land per ground answer and one range per size. Check (ii) recomputes those numbers with ADR-016's own definition, a second implementation of the engine's land arithmetic. Check (iii) probes the real engine with a single set of other answers.
  - Nothing in the design states that the engine's range and land outcomes at 8c5f960 depend only on length, width, unit, ground, budget band and layers. In particular, it does not state that `placement` and `sketch_sizes` are keyed by ground alone, and not by water source, power, flock start, warmth or "not sure" mappings.
  - Nothing checks that this stays true. If a checked table version adds such a key (for example a larger water point when the water source is "none", or a brooding area for day-old chicks), the copy is re-versioned under the same definition and re-signed. Check (i) then passes on the new fingerprints, (ii) passes on the definition, and (iii) passes on the one probed combination. Farmers with other answers would then be told a smallest land the engine does not use.
  - The corner probe also cannot show that every land at least L by S plans. A non-monotone layout rule would pass (iii).
  - DEC-018 itself warns that "a test comparing the two copies ... can only compare what someone thought to compare".
- Why it matters: This is exactly the failure Option B was accepted with, and it is the lead's first question. As written, "build and startup refuse to run if the list and the tables ever disagree" (04 "In plain words") promises more than the checks prove, and komy would accept RISK-215 on that promise.
- Requested change:
  - State in ADR-016 (2), as a designer-read fact at 8c5f960, which inputs and which key columns of the ranges table, `house`, `sketch_sizes` and `placement` determine the range and land outcomes.
  - Make the drift checks fail when that stops being true. Either have (8)(i) or (ii) compare each of those tables' key columns with the set the definition uses, or run (8)(iii)'s probes for every value of every fixed-choice answer those tables are keyed by.
  - Extend VER-212 (1) and (2) to vary the other fixed-choice answers and to toggle a made-up table that adds a non-ground key.
  - Either add a probe that a land larger than the shown smallest on both sides plans (for example the shown land plus 1 m on each side, per ground), or state the monotonicity assumption in RISK-215.
  - Soften "ever disagree" in "In plain words" to what the checks prove.

### F-038 - [medium] The disagreement paths do not meet FR-009, the FR-009 trace row does not say so, and one kind of disagreement is neither corrected nor counted
- Where: ADR-016 Decision (7)(i)-(ii) and Consequences ("FR-009's range line is missing, but the heading line is never shown alone"); 04 flow 2a (iii); 04 "Requirement trace" FR-009 row; 04 failure table, row "The validator's copy and the engine disagree"; 05 "Lineage and quality" ("the disagreement count reconciles the two on real submits"); RISK-215 Statement; 05 failure-mode row "The validator and the engine disagree on a live submit".
- Problem:
  - (a) FR-009 requires one line per answer that does not fit, each naming the answer and giving its range, and requires that "every refusal of the farmer's answers names at least one answer". In the disagreement paths the farmer may see only the general answers line ("Some sizes, the budget or the number of layers are outside what the rules allow ..."). That line names no particular answer and gives no range. The general land line names the land but gives no smallest land. RISK-215 records only the missing range line, and the FR-009 trace row presents FR-009 as fully answered.
  - (b) The engine says only "range refusal" or "land refusal" (`inputs_out_of_range` is true or false). If both refuse but on different range answers (the copy stricter on layers and looser on width, say), the validator's layers line is shown. Because some range entry was listed, no general line is added and no disagreement is counted. The farmer is told to change the wrong answer and the alert does not fire. So the count does not "reconcile the two on real submits"; it sees only some disagreements.
- Why it matters: komy is asked to accept RISK-215. As written, he would not see that a drift case can show a refusal naming no specific answer, or a wrong answer without any alert. Both are departures from an approved requirement and are his to accept, not the design's to absorb silently.
- Requested change:
  - In the FR-009 trace row, ADR-016 Consequences and RISK-215, state both shortfalls as FR-009 exceptions that arise only on drift the checks did not catch.
  - Correct the "reconciles" sentence.
  - Optionally, and within Option B since the engine stays untouched: when the engine refuses a range, find which answers it refuses by calling the unchanged `inputs_out_of_range` once per answer, with that answer kept and the others replaced by values known to fit. Then name those answers (with the general wording where the copy's range is not trusted) and count any mismatch with the validator's list. This would also close (b).
  - If this is not adopted, say so and leave (b) as a stated residual part of RISK-215.

### F-039 - [low] The "engine would plan, so the plan goes ahead" override also covers the budget-choice line, which FR-009 says is always refused
- Where: ADR-016 Decision (4)(e) and (7)(iii); 04 flow 2a (ii)-(iii); FR-009 ("A submit that sends a budget band not on the form's list ... is refused as a choice not on the list").
- Problem: An off-list budget value is handled by the validator, not by step (i)'s "form could not be read" check, so it falls under the (7)(iii) override. Today the engine refuses `under_200k` by position, and drift check (iii) fails the build if it ever would not. So the requirement holds only through that probe, not by construction. The engine still holds an `under_200k` row in `budget_birds`.
- Why it matters: A form-list refusal is not a rule limit. The override's reason ("the engine's tables are the signed rules") does not apply to it, and the requirement's "is refused" should not rest on one probe.
- Requested change: Exempt the budget-choice entry from (7)(iii): an off-list budget value is always refused with the budget-choice line, like step (i)'s off-list choices. Add that case to VER-212 (3) (a stricter copy must not cause a plan for an off-list band).

### F-040 - [low] The extra copy re-check is not carried into RISK-210 and the harm-pause release path, and a startup drift refusal closes plan reading too
- Where: 05 RISK-210 Treatment ("a small, routine change (one file, its sign-off and approval)"); 04 "Deployment", "Releasing a corrected table during a harm pause" ("new version file, the checker's sign-off and komy's approval"); 04 "Operational ownership" row "Release a corrected rule table during a harm pause"; ADR-016 (3) and (8)(i); 04 "Deployment", "Production public switch" (the switch can be on only when startup checks pass).
- Problem:
  - Under ADR-016 (3), any new version of the ranges table, `sketch_sizes`, `placement` or `house` needs a new copy version, checked by the vet or livestock officer and approved by komy. Check (8)(i) compares fingerprints, so this applies even when no copy number changes.
  - A table correction during a harm pause is therefore two files and two sign-offs, not one, and RISK-210's statement and treatment do not say so.
  - If the copy is missing or wrong, the startup check keeps the whole planner closed. With the switch off, farmers cannot even open their plans; only the jobs keep running.
- Why it matters: RISK-210 is a residual risk komy accepted earlier on the "one file" wording, and the harm-pause outage it describes can now be longer. komy should see that a mistake in the message list alone closes plan reading as well.
- Requested change:
  - Update RISK-210, the "Releasing a corrected table" paragraph and the operational-ownership row to name the copy's re-check.
  - Say in ADR-016 (8) or ADR-014 what a drift refusal closes, and tell komy in plain words.
  - Optionally, consider letting (8)(i) accept an unchanged copy when a table change alters none of its numbers, with (ii) and (iii) still run. That is a design choice, not a requirement.

### F-041 - [low] Flow 2 and its sequence diagram still place the rule engine after the token claim, while ADR-016 runs it before
- Where: 04 flow 2a (iii) ("the unchanged engine computes the plan's numbers ... still before the token is claimed") against flow 2d ("Rule engine computes every plan number", after steps b and c); 04 sequence diagram ("fast turn-aways (pause, daily limits, concurrency), rule engine" after the claim); ADR-016 Decision (7).
- Problem: The text now has the engine running at 2a, before the claim, and again at 2d. It does not say whether 2d reuses 2a's result or recomputes. It also does not say how a `RuleTableGap` is handled at 2a (neutral message, uncounted) compared with 2d (after a plan row exists, which must then be deleted).
- Why it matters: The builder and the slicer copy the flow order, and the ordering decides whether a refused or gap submit ever creates a plan row.
- Requested change: Make 2a the single place the engine runs, with 2d using its result, or say explicitly that 2d recomputes from the same tables. Move "rule engine" before the claim in the sequence diagram.

### F-042 - [low] The tablet "web console" that every repair step depends on is still not a stated host requirement, and no check rehearses it (re-raises F-032)
- Where: As F-032. 04 "Operational ownership"; 04 header ("the design states what any host must provide"); "Spikes placed" SPIKE-006; 05 "Backup, restore and recovery"; RISK-213.
- Problem: Unchanged in v007.
- Why it matters: As F-029 and F-032.
- Requested change: As F-032.

### F-043 - [low] Lines still name the building team as the one who acts in production or receives alerts, now also in the FR-009 rework (re-raises F-033)
- Where:
  - The F-033 locations, unchanged: flow 17 ("the building team retries"); "In plain words" ("needs a release by the building team"); "System context" and its "Building team -> release" edge; flow 15; RISK-210 title; ADR-003 Consequences; 05 "Deletion job stops".
  - New in v007: ADR-016 (7) ("komy and the building team get alert 'refusal disagreement'"); 04 "Observability" row "FR-009 'validator and engine disagree' count" ("building team fixes; komy receives"); 04 failure table ("the building team corrects the copy or the tables through a re-checked release"); 05 failure-mode row "komy and building team, alert".
- Problem: The alert contract (`alerts.send`, existing channels to komy's email and SMS) reaches komy only. The building team is AI sessions with no production access and no alert channel. A release goes live only when komy puts it live.
- Why it matters: As F-030. Also, an alert addressed to a recipient that does not exist suggests the building team will react, when only komy can start a building session.
- Requested change: As F-033. Also: the alert goes to komy, who opens a building-team session to prepare the corrected copy or table, and komy puts the re-checked release live.

### F-044 - [low] What the money tidy-up does while the planner database cannot be reached is still not stated, and "about 3 hours" still conflicts with same-day recreation (re-raises F-034)
- Where: As F-034. 04 "Money rules" Tidy-up; flow 7; failure-table row "Process dies after the money step and its plan is gone"; 05 "Backup, restore and recovery"; VER-206 (5).
- Problem: Unchanged in v007.
- Why it matters: As F-031 and F-034.
- Requested change: As F-034.

### F-045 - [low] E-6 is still not recorded, and E-7 still has no structured receipt (re-raises F-035)
- Where: As F-035. 04 "Sources for the shared-style rework" E-6 ("the lead to record it in `.agent-pipeline/tasks/T-020.md`") and E-7; "How the answers land" Q-107 row; "Questions for komy" Q-107.
- Problem: Unchanged in v007. By contrast, the new v014 and DEC-018 rows carry `user-turn:` receipts in the structured form, which shows E-7's gap more clearly.
- Why it matters: As F-035.
- Requested change: As F-035.

### F-046 - [low] The header, "Notes for the lead" and "Readiness" still do not account for design reviews 005 and 006 (re-raises F-036)
- Where: 04 header ("reworks after design reviews 003 ... and 004"); 05 header (same); 04 "Notes for the lead" (finding table covers F-001 to F-028 only); 04 "Readiness for design review" ("Earlier: ... design-003's F-019 to F-026 and design-004's F-027 and F-028 are answered").
- Problem: "Readiness" now names pass 007, but nothing in v007 answers F-029 to F-036 or hands them to the slicer. A search of v007 for "design-005", "design-006" and F-029 to F-036 finds nothing.
- Why it matters: As F-036. This is the third pass in which the same low findings have not been answered.
- Requested change: Answer F-042 to F-046 (and this pass's F-037 to F-041) by number under "Notes for the lead", either as fixed or as explicitly handed to the slicer for the packet. Update both headers to name reviews 005, 006 and 007.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed in pass 002. Flow 16, Settle, Release and the failure rows are unchanged in v007. |
| F-002 | 001 | fixed | Closed in pass 002. The one locked step keeps steps (0) to (4). |
| F-003 | 001 | fixed | Closed in pass 002. The three-step resume is unchanged. |
| F-004 | 001 | fixed | Closed in pass 002. The 200 "not available" page and the catch-all route are unchanged. FR-009 refusal pages are also 200 (ADR-016 (6)). |
| F-005 | 001 | fixed | Closed in pass 002. Flow 17 is unchanged. Who retries is raised in F-043. |
| F-006 | 001 | fixed | Closed in pass 002. "Rollback" steps 1 to 6 are unchanged. |
| F-007 | 001 | fixed | Closed in pass 002. Flow 2b is unchanged, and FR-009 refusals happen before the claim. |
| F-008 | 001 | fixed | Closed in pass 002. ADR-013, SPIKE-006 and VER-203 are unchanged. |
| F-009 | 001 | fixed | Closed in pass 002. TB-1's CSRF statement and TB-4 and VER-209 are unchanged. |
| F-010 | 001 | fixed | Closed in pass 002. The counting rule in flow 12 is unchanged. |
| F-011 | 001 | fixed | Closed in pass 002. 05 "Retention" is unchanged. |
| F-012 | 001 | fixed | Closed in pass 002. Unchanged. |
| F-013 | 001 | fixed | Closed in pass 002. ADR-015 is byte-identical to v006 (MANIFEST hashes). |
| F-014 | 001 | fixed | Closed in pass 002. "Operational ownership" is unchanged. The tablet-console dependency is raised as F-042. |
| F-015 | 002 | withdrawn | Superseded by F-023 (pass 003), which is fixed. |
| F-016 | 002 | withdrawn | Superseded by F-024 (pass 003), which is fixed. |
| F-017 | 002 | withdrawn | Superseded by F-025 (pass 003), which is fixed. |
| F-018 | 002 | withdrawn | Superseded by F-026 (pass 003), which is fixed. |
| F-019 | 003 | fixed | Closed in pass 004. The register and CON-001 row are unchanged. The provenance of E-6 and E-7 is raised as F-045. |
| F-020 | 003 | fixed | Closed in pass 004. ADR-015 and VER-211 are unchanged. |
| F-021 | 003 | fixed | Closed in pass 004. The width lists are unchanged and still match. |
| F-022 | 003 | fixed | Closed in pass 004. Stale header and notes text recurs and is raised as F-046. |
| F-023 | 003 | fixed | Closed in pass 004. Unchanged. |
| F-024 | 003 | fixed | Closed in pass 004. Unchanged. |
| F-025 | 003 | fixed | Closed in pass 004. Unchanged. |
| F-026 | 003 | fixed | Closed in pass 004. Unchanged. |
| F-027 | 004 | fixed | Closed in pass 005. The Q-082 and Q-083 text is unchanged. |
| F-028 | 004 | fixed | Closed in pass 005. ADR-015 and VER-211 (4) are unchanged. |
| F-029 | 005 | withdrawn | Superseded by F-032 (pass 006), now withdrawn in turn. |
| F-030 | 005 | withdrawn | Superseded by F-033 (pass 006), now withdrawn in turn. |
| F-031 | 005 | withdrawn | Superseded by F-034 (pass 006), now withdrawn in turn. |
| F-032 | 006 | withdrawn | Superseded by F-042. Not addressed in v007. |
| F-033 | 006 | withdrawn | Superseded by F-043, which adds the v007 locations. Not addressed in v007. |
| F-034 | 006 | withdrawn | Superseded by F-044. Not addressed in v007. |
| F-035 | 006 | withdrawn | Superseded by F-045. Not addressed in v007. |
| F-036 | 006 | withdrawn | Superseded by F-046. "Readiness" names pass 007, but passes 005 and 006 are still not answered. |
