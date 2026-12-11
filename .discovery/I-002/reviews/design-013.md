# Review - design pass 013

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: design
Pass: 013
Reviewer-role: architecture-reviewer
Fresh-context: yes
Candidate: baselines/design/v013
Candidate-hash: sha256:4bcf0b54d6d6ba56df4141169aa77fbd0003c324599de81ad0c5fe104501a486
Inputs: .discovery/I-002/baselines/design/v013/ (MANIFEST.md; 04-system-design.md lines 1-1019 and 1220-1456; 05-data-and-risk.md lines 30-59, 225-359, 595-609 and 720-743; adr/ADR-007, ADR-012 and ADR-019 in full; decisions/DEC-041 in full; searches of the bundle for Q-174, "this pause", "kept during", "finding step", "withdrawn", "24 plans" and "95 plans"); the approved requirements bundle v026 (.discovery/I-002/baselines/requirements/v026/: MANIFEST.md; 02-requirements.md lines 1420-1589 (FR-008/FR-025 summary bullets, Approval preconditions) and 3560-3750 (readings 56 to 64); a search for Q-174); .discovery/_toolkit/roles/architecture-reviewer.md; CLAUDE.md; .discovery/I-002/reviews/design-012.md in full. I followed design-012's layout and did not re-read the REVIEW.md template. The Candidate-hash is copied from the lead's dispatch; I had no shell to recompute it. The v013 MANIFEST.md names its parent as requirements v026 sha256:18ebe37a..., which matches the design header and the v026 bundle, and its previous version as v012 sha256:dc5a3d34..., which matches design-012's Candidate-hash. Not read: 03-options.md, 04 lines 1020-1219 (Rollout to Delegated to implementation), the rest of 05, the other ADRs, the other decision records and the evidence records, requirements 00 and 01 and the rest of 02, design reviews 001 to 011, and the repository. The closure rows for F-001 to F-068 carry the closures exactly as design-012.md records them.
Verdict: CHANGES_REQUESTED
Residual-risks: none accepted by this review. RISK-006 and RISK-020 have v026 wording (RISK-020's design row now carries the F-070 range), RISK-216 and RISK-222 have pass-012 design wording, RISK-226 is reworded for Q-174, and RISK-016, RISK-017 and RISK-203 still carry their pass-011 wording without acceptance. The candidate accepts none of them.

## Summary for the lead

What v013 is: the rework of v012 after design-012, now against approved requirements v026, which adds komy's Q-174 (his answer to F-069) to v025. Changes since v012:
- Q-174 is built: a finding step marks the kept entries of noticed kept plans "held until resume" and withdraws their confirmation; the remake comes first after the resume; the farmer must confirm again; the money goes at pause end + 7 days unless he does.
- The RISK-020 threshold is now a range (about 24 to about 95 plans' pictures).
- DEC-041 replaces DEC-040 as the governing picture-budget record (same Option C, KES 10,000), and komy decided it (Record 2, 2026-12-11T17:31:34Z).

Both design-012 findings are resolved for the cases they described. I checked each one in the ADRs, the flows, 05 and VER-220, not only in the resolution table.

What v013 does well:
- **Q-174 is built on the ledger, not on the plan.** The finding step writes the mark in the platform database first (ADR-012 (3b)). The resume cannot end the pause until the step has finished. The same pause-end transaction that serves Q-173 dates the marked entries. A lost plan-row write is repaired by the remade step 1 clearing any confirm choice left. So no step 2 is made from a step 1 that used a wrong version, and the money has a fixed end for this group whatever the visits.
- **The visit order is now stated.** Flow 3 puts the due remake first, then a kept plan's step 2. Flows 4 and 14 and ADR-012 (3c) agree that any counted visit, "Open my plan" or "Confirm", starts a due remake. This settles the design-012 observation.
- **VER-220 (4) has the case F-069 asked for:** farmer P (kept, then noticed) against farmer Q (kept, not noticed), including a finding step stopped between the databases, daily opens, and a variant where P reconfirms.
- **F-070 is corrected everywhere it was raised:** "Capacity" (b), ADR-019 (7) and Consequences, the first abuse row, the failure row and the RISK-020 row. It also matches DEC-041's Option C Cons.
- **It matches v026 and decides nothing itself.** It follows reading 64 (a) to (d). It leaves reading 62's uncovered farmer to the requirements. Any change to when kept money is released is sent to the lead in RISK-226's treatment.

**One low problem, so CHANGES_REQUESTED.** It is small, and the fix is a scope rule, not a product question.
- **F-071: the finding step only covers Confirms "kept during this pause".** A Confirm kept during an earlier harm pause, whose plan was not visited between the two pauses, is also kept and not yet drawn on. When the second pause's finding names its version, its step 1 is noticed and remade, and the remake clears its confirm choice. Its entries are never marked, so they stay kept with no release time. Each "Open my plan" then keeps them alive. FR-008 in v026 says such money is "released if he has not confirmed, however often he visits". ADR-007 (3a) states the rule for "a kept plan" with no scope limit. ADR-012 (3b), flow 9 and VER-220 (4) limit it to "this pause". The two ADRs disagree, so the builder would have to guess.

**Observations (for the slicer, the builder or the lead; not defects):**
- **DEC-041 wording lag (known).** DEC-041 is decided: Record 2, Option C, by komy as sponsor, 2026-12-11T17:31:34Z. But these places still call it "proposed" or "for komy's decision":
  - the 04 header;
  - "How the decisions and observations land";
  - "Questions for komy";
  - the "Gate 3 check and DEC-041" note;
  - "Readiness for design review";
  - ADR-019 Context.

  This does not mislead the build: the amounts, the per-plan limit, the warning and the backstop are identical in the proposal and the decision. Align the wording at the next rework.
- **Two plain-words passages for komy are still stale.** komy reads both before accepting RISK-020 and RISK-226:
  - 04 "In plain words" still says abandoned plans "can never be what stops new plans; only the daily limit of 60 does". F-070's range says a script timing its starts can briefly pause new plans at about the target volume.
  - 05's opening summary (line 47) still says RISK-226's money stays "up to about a month after the press". RISK-226 itself now correctly says "after the pause ends". design-012 asked for this alignment.

  Please align both before komy accepts the risks.
- **A Confirm let through outside any pause whose step 2 attempt then failed or stopped also leaves kept entries** ("set-asides stay kept"; VER-220 (1)). If a later finding names its step 1 version, the remake clears its confirm choice. Q-174's wording ("a Confirm kept during a harm pause") does not cover this plan. Without a mark it keeps its money until deletion while revisited. v026 permits that for a confirmed plan, and it is the same as what happens without a finding. When F-071 is fixed, state which rule this plan follows. If it should be released like Q-174's plans, that is a requirements question for komy through the lead.
- **ADR-019 (6) adds a release that is not in FR-025's list.** A confirmed plan's picture rest is released at a counted visit's retry check when every missing picture "did not fit". If komy later lowers the rate, a retry that could then succeed is lost. It saves money, and FR-023 allows retries only "while the plan's picture set-aside lasts", so I do not count it as a decision made inside the design. The lead may want komy to hear it with RISK-217.
- **Unconfirmed readings.** "Questions for komy" lists 59 (b) and 59 (d) as readings still for komy to confirm. v026 also leaves reading 64 (a) to (f) (the date as resume + 7 days; withdrawal at the moment of the record; reconfirmation paid without a room check) "for komy to confirm or change". The list should name them too. The design builds them as written.

**Items for the lead, not design defects:**
- Before design approval, komy as risk-owner must accept:
  - RISK-006 and RISK-020 in their v026 wording, with RISK-020's design row as corrected for F-070;
  - RISK-216 and RISK-222 in their pass-012 design wording;
  - RISK-226 in its reworded pass-013 wording (re-check it after F-071 if its Statement changes);
  - RISK-016, RISK-017 and RISK-203 in their pass-011 wording.
- This review accepts no risk and approves nothing.

## Findings

### F-071 - [low] The finding step's scope ("Confirm kept during this pause") leaves out plans kept in an earlier harm pause and not drawn on, so after their remake their kept money has no end while they are revisited
- Where:
  - ADR-012 (3b): "for every plan whose Confirm was kept during this pause and whose shown step 1 used a named version".
  - 04 flow 9: "for each plan whose Confirm was kept during this pause".
  - 04 flow 14 and ADR-012 (3b): "A remade step 1 always clears any confirm choice left on the plan".
  - 04 flow 3: a kept plan's step 2 is made at a visit only "for a plan whose Confirm was kept during the pause". After its confirm choice is cleared, the plan no longer qualifies.
  - VER-220 (4) tests only a press and a finding in the same pause.
  - Against: ADR-007 (3a) ("When komy's finding names a table version that a kept plan's step 1 used", no limit to the current pause) and the claim that "the kept money has a fixed end whatever the visits". Also v026's FR-008 summary ("A Confirm kept during a harm pause is withdrawn when komy's recorded finding names a table version its step 1 used ... then are released if he has not confirmed, however often he visits") and reading 64 (b).
- Problem:
  - Sequence:
    1. During harm pause 1, a farmer (or a script) presses Confirm, and his entries are kept.
    2. komy resumes without naming that plan's versions.
    3. The farmer does not visit after the resume, so no step 2 is made and the entries stay kept.
    4. Within 30 days of his press, harm pause 2 starts, and its finding names a version his step 1 used.
  - The plan is noticed (flow 13), but the finding step skips it because its Confirm was not kept during this pause. Its entries are never marked "held until resume" and never get "pause end + 7 days".
  - At the first counted visit after resume 2, the noticed step 1 is remade first, and the remake clears the confirm choice. The plan is now an unconfirmed step 1 holding kept entries with no release time.
  - Only a new Confirm or deletion frees them, and each "Open my plan" moves deletion. That is the open-ended revisit pattern (F-063, F-069) for this group. It can reach up to about 480 plans' KES 20 plus the Claude set-aside, if a script pressed Confirm on everything during pause 1.
  - Because ADR-007 (3a) states the broad rule and ADR-012 (3b) and flow 9 the narrow one, a builder following the flow passes VER-220 and ships the hole.
- Why it matters: The design's own guarantee and v026 FR-008 ("however often he visits") are broken for a group the requirements text covers. The preconditions are rare: two harm pauses within about a month, with no visit between them. They are not triggered at will, because only komy records harm reports. So the impact is low.
- Requested change:
  - Make the finding step's scope "every plan whose Confirm is kept and whose step 2 has not been made". Or say "kept during any harm pause and not yet drawn on", if the failed-confirm case in the observations is to be left out. Use the same wording in ADR-007 (3a), ADR-012 (3b), flow 9, the state diagram's withdrawn transition, the failure-table rows and RISK-226.
  - Add a VER-220 (4) case:
    1. A press is kept in made-up pause 1.
    2. Resume with no named version, and no visit.
    3. Pause 2 starts, and its finding names that plan's version.
    4. Resume.
    5. Assert that the remake comes first, that no step 2 is made from the old step 1, and that the entries are released within 1 hour after pause-2 end + 7 days, even with daily opens.
  - If the designer finds the broad scope changes a v026 rule, raise it to the lead as a question rather than choosing.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed in pass 002, as design-012 records; not reopened by v013. |
| F-002 | 001 | fixed | Closed in pass 002, as design-012 records; not reopened by v013. |
| F-003 | 001 | fixed | Closed in pass 002, as design-012 records; not reopened by v013. |
| F-004 | 001 | fixed | Closed in pass 002, as design-012 records; not reopened by v013. |
| F-005 | 001 | fixed | Closed in pass 002, as design-012 records; not reopened by v013. |
| F-006 | 001 | fixed | Closed in pass 002, as design-012 records; not reopened by v013. |
| F-007 | 001 | fixed | Closed in pass 002, as design-012 records; not reopened by v013. |
| F-008 | 001 | fixed | Closed in pass 002, as design-012 records; not reopened by v013. |
| F-009 | 001 | fixed | Closed in pass 002, as design-012 records; not reopened by v013. |
| F-010 | 001 | fixed | Closed in pass 002, as design-012 records; not reopened by v013. |
| F-011 | 001 | fixed | Closed in pass 002, as design-012 records; not reopened by v013. |
| F-012 | 001 | fixed | Closed in pass 002, as design-012 records; not reopened by v013. |
| F-013 | 001 | fixed | Closed in pass 002, as design-012 records; not reopened by v013. |
| F-014 | 001 | fixed | Closed in pass 002, as design-012 records; not reopened by v013. |
| F-015 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-016 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-017 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-018 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-019 | 003, 004 | fixed | Closed in passes 004 and 005, as design-012 records; not reopened by v013. |
| F-020 | 003, 004 | fixed | Closed in passes 004 and 005, as design-012 records; not reopened by v013. |
| F-021 | 003, 004 | fixed | Closed in passes 004 and 005, as design-012 records; not reopened by v013. |
| F-022 | 003, 004 | fixed | Closed in passes 004 and 005, as design-012 records; not reopened by v013. |
| F-023 | 003, 004 | fixed | Closed in passes 004 and 005, as design-012 records; not reopened by v013. |
| F-024 | 003, 004 | fixed | Closed in passes 004 and 005, as design-012 records; not reopened by v013. |
| F-025 | 003, 004 | fixed | Closed in passes 004 and 005, as design-012 records; not reopened by v013. |
| F-026 | 003, 004 | fixed | Closed in passes 004 and 005, as design-012 records; not reopened by v013. |
| F-027 | 003, 004 | fixed | Closed in passes 004 and 005, as design-012 records; not reopened by v013. |
| F-028 | 003, 004 | fixed | Closed in passes 004 and 005, as design-012 records; not reopened by v013. |
| F-029 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-030 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-031 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-032 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-033 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-034 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-035 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-036 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-037 | 007 | fixed | Closed in pass 008, as design-012 records; not reopened by v013 (subjects retired by DEC-031 stay retired). |
| F-038 | 007 | fixed | Closed in pass 008, as design-012 records; not reopened by v013 (subjects retired by DEC-031 stay retired). |
| F-039 | 007 | fixed | Closed in pass 008, as design-012 records; not reopened by v013 (subjects retired by DEC-031 stay retired). |
| F-040 | 007 | fixed | Closed in pass 008, as design-012 records; not reopened by v013 (subjects retired by DEC-031 stay retired). |
| F-041 | 007 | fixed | Closed in pass 008, as design-012 records; not reopened by v013 (subjects retired by DEC-031 stay retired). |
| F-042 | 007 | fixed | Closed in pass 008, as design-012 records; not reopened by v013 (subjects retired by DEC-031 stay retired). |
| F-043 | 007 | fixed | Closed in pass 008, as design-012 records; not reopened by v013 (subjects retired by DEC-031 stay retired). |
| F-044 | 007 | fixed | Closed in pass 008, as design-012 records; not reopened by v013 (subjects retired by DEC-031 stay retired). |
| F-045 | 007 | fixed | Closed in pass 008, as design-012 records; not reopened by v013 (subjects retired by DEC-031 stay retired). |
| F-046 | 007 | fixed | Closed in pass 008, as design-012 records; not reopened by v013 (subjects retired by DEC-031 stay retired). |
| F-047 | 008 | fixed | Closed in pass 009, as design-012 records; not reopened by v013. |
| F-048 | 008 | fixed | Closed in pass 009, as design-012 records; not reopened by v013. |
| F-049 | 008 | fixed | Closed in pass 009, as design-012 records; not reopened by v013. |
| F-050 | 009 | withdrawn | As closed in design-010, design-011 and design-012; not reopened by v013. |
| F-051 | 009 | withdrawn | As closed in design-010, design-011 and design-012; not reopened by v013. |
| F-052 | 009 | withdrawn | As closed in design-010, design-011 and design-012; not reopened by v013. |
| F-053 | 010 | fixed | As closed in design-011 and design-012: launch time held in three places, the gate uses the earliest (ADR-014, ADR-021 (2)); not reopened by v013. |
| F-054 | 010 | fixed | As closed in design-011 and design-012: *stand-in* only off production, *no key* acts like *stopped* (ADR-021 (4)); not reopened by v013. |
| F-055 | 010 | fixed | As closed in design-011 and design-012: money needed counts the day-0 purchase (ADR-017 (14), VER-214 (6)); not reopened by v013. |
| F-056 | 010 | fixed | As closed in design-011 and design-012; the dormant Q-169 setting stays retired under v026 (ADR-019); not reopened by v013. |
| F-057 | 010 | fixed | As closed in design-011 and design-012: platform commit first under the plan-row lock, lost "wanted" write repaired (ADR-020 (2)); v013's finding step follows the same order (platform first). Not reopened. |
| F-058 | 010 | fixed | As closed in design-011 and design-012: fixed part names per type and design (ADR-022 (2), VER-216 (5)); not reopened by v013. |
| F-059 | 010 | fixed | As closed in design-011 and design-012: first real sending time recorded once and shown (ADR-021 (8)); not reopened by v013. |
| F-060 | 010 | fixed | As closed in design-011 and design-012: Confirm waits up to 110 seconds after the press (ADR-020 (5)); not reopened by v013. |
| F-061 | 010 | fixed | As closed in design-011 and design-012: loop generations and 5-minute leases (ADR-020 (1)); not reopened by v013. |
| F-062 | 010 | fixed | As closed in design-011 and design-012; the guard stays retired, its job done by the build's pinned fixture lines (ADR-023 (6)); not reopened by v013. |
| F-063 | 011 | fixed | As closed in design-012: release time on each ledger entry, released at every locked step and hourly, no visit moves it (ADR-007 (2), ADR-019 (3)). The revisit pattern this pass reaches through an earlier pause's kept plans is raised separately as F-071; the unconfirmed-plan case F-063 described stays closed. |
| F-064 | 011 | fixed | As closed in design-012: refused picture admissions fail at once with their reason (ADR-020 (2), (3), ADR-019 (5)); not reopened by v013. |
| F-065 | 011 | fixed | As closed in design-012: the late picture check uses the new-step-1 gate condition; the release sits on the entry, so every unconfirmed state is covered (ADR-007 (2), ADR-019 (3), (4)); not reopened by v013. |
| F-066 | 011 | fixed | As closed in design-012: a single gate provider replaceable only inside the test runner (ADR-021 (9), TB-9, VER-204); not reopened by v013. |
| F-067 | 011 | fixed | As closed in design-012: the loop thread never makes or waits on a call (ADR-020 (1), VER-216 (2)); not reopened by v013. |
| F-068 | 011 | fixed | As closed in design-012: whole seconds UTC, refusal by name, same-day corrected release (ADR-014, RISK-222, VER-217 (6)); not reopened by v013. |
| F-069 | 012 | fixed | Built as komy's Q-174 (v026). The finding step marks the noticed kept plan's entries "held until resume" in the platform database first, then withdraws its confirm choice. The resume cannot end the pause before the step finishes. The remake comes first at the first counted visit after the resume. No step 2 is made from the old step 1. The farmer must confirm again, and the money is released at pause end + 7 days unless he does, whatever the visits. Where: ADR-007 (3a), ADR-012 (3b), (3c), ADR-019 (3); flows 3, 4, 9, 13, 14; state diagram; failure table; RISK-226; VER-220 (4) (P and Q, with a stopped finding step and daily opens). The RISK-226 Statement, the abuse row and DEC-041 are aligned. The same gap for a Confirm kept in an earlier pause is raised as F-071. |
| F-070 | 012 | fixed | The threshold is a range, about 24 (480 bunched set-asides, KES 400 free) to about 95 (420 steady, KES 1,600 free) plans' pictures already made. It says a timing script can briefly pause new plans at about the target volume, each pause bounded at about 7 days. It appears in 04 "Capacity" (b), ADR-019 (7) and Consequences, the first abuse row, the failure row, the RISK-020 row and DEC-041 Option C. The 04 "In plain words" line is still stale (observation). |
