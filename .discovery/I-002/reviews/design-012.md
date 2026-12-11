# Review - design pass 012

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: design
Pass: 012
Reviewer-role: architecture-reviewer
Fresh-context: yes
Candidate: baselines/design/v012
Candidate-hash: sha256:dc5a3d34873edaadee7c9de5fa1bbe4c415ad6436e5f2d3f2bb1bcee566bf54b
Inputs: .discovery/I-002/baselines/design/v012/ (MANIFEST.md; 04-system-design.md in full; 05-data-and-risk.md lines 1-80 and 225-741; adr/ADR-007, ADR-012, ADR-019, ADR-020, ADR-021 and ADR-023 in full; decisions/DEC-040 in full; a search of the bundle for RISK-225, "about a month", "until the next month" and "30 days after its last visit"); the approved requirements bundle v025 (.discovery/I-002/baselines/requirements/v025/: MANIFEST.md; 02-requirements.md FR-008, FR-014, FR-023, FR-024, FR-025 in full, readings (56) to (63), and a search for Q-169 to Q-173 and "7 days"); .discovery/_toolkit/roles/architecture-reviewer.md; CLAUDE.md; .discovery/I-002/reviews/design-011.md in full. I followed design-011's layout and did not re-read the REVIEW.md template. The Candidate-hash is copied from the lead's dispatch. I had no shell to recompute it. The v012 MANIFEST.md names its parent as requirements v025 sha256:a7949f3b..., which matches the design header. Not read: 03-options.md, the other ADRs, the other decision records and the evidence records, the rest of 05, requirements 00 and 01 and the rest of 02 (including the full text of BR-006, BR-011, NFR-005, NFR-007, RISK-006, RISK-020, VER-008, VER-024, VER-037), design reviews 001 to 010, and the repository. Every "designer read at 1756d3c" statement, and the record of Q-164 to Q-173 in MANIFEST.md, is taken as written. The closure rows for F-001 to F-062 carry the closures exactly as design-011.md records them; where design-011 grouped findings across two passes, the Pass column keeps that grouping.
Verdict: CHANGES_REQUESTED
Residual-risks: none accepted by this review. RISK-006 and RISK-020 have new v025 wording, RISK-216 and RISK-222 have new design wording, RISK-226 is new, and RISK-016, RISK-017 and RISK-203 still carry their pass-011 wording without acceptance. RISK-225 is retired. The candidate accepts none of them.

## Summary for the lead

What v012 is: the rework of v011 after design-011, now against the approved requirements v025. v025 is the small reopen that adds the 7-day release of unconfirmed plans' Claude and picture set-asides, the pause-press and held-result rules, and the dip wording. Changes since v011:
- DEC-040 is decided: Option C, KES 10,000 a month, superseding DEC-020.
- RISK-225 is retired.
- RISK-226 is added.

All six design-011 findings are resolved. I checked each one in the ADRs and the VER items, not only in the resolution table.

What v012 does well:
- **The 7-day release sits on the ledger entry, not on the plan state.** ADR-007 (2) and ADR-019 (3) do it this way, with a lazy release at step (0) of every locked step plus the hourly sweep. This closes F-063 and F-065 by construction:
  - no visit, press or remake can move the release time;
  - every unconfirmed state is covered;
  - no room check ever counts an overdue set-aside.
  The one month-row lock also orders a Confirm press against the release time, so no press is both kept and late-checked (failure table; VER-220 (7)).
- **Kept, held and late paths are one transaction each, in the platform database.** The plan row only keeps a restore copy, and a lost copy is repaired on the safe side. The resume transaction both ends the pause and sets "pause end + 7 days", so Q-173's 7 days cannot start early.
- **It matches v025.** It follows readings 59 (b), (c), (e) and 56 (d), and FR-025's "judged once" rule. It flags the two readings komy has not yet confirmed (59 (b), (d)) and the reading-62 consequence, and it makes no human decision itself. It also notes that DEC-017's fixed list does not name the release, and leaves that to the requirements.
- **DEC-040 is followed.** The budget, the free-room warning (KES 1,000), the backstop (about KES 12,500), "Capacity" and RISK-217's note all follow DEC-040. The design adds no budget choice of its own.
- **RISK-226 is a real, newly visible exposure, named honestly.** Kept presses made during a harm pause that are never drawn on are named with their bound, a treatment, and a note that changing the release rule is a requirements matter.

**One medium problem, so CHANGES_REQUESTED.**
- **F-069: no defined outcome when a step 1 confirmed during a harm pause later gets the "figure since corrected" notice.** This is the most natural Q-171 sequence: harm report, then a farmer presses Confirm, then komy's finding names a version his step 1 used. Flow 3 lists two different things for the first counted visit after the resume, and gives no order:
  - "make the kept step 2";
  - "start the due remake".
  Neither flow 3 nor ADR-012 says whether the kept confirm survives the remade step 1. One reading shows a step 2 built on a figure found wrong. Another leaves kept money with no release time, which revisits can then keep alive. That reopens the F-063 pattern for this group of plans. The requirements' own example avoids the case on purpose (reading 60).

**One low item:**
- F-070: the threshold for "a script plus pictures already made can pause new plans" is worked out from 420 open set-asides, not the 480 the design itself names. With 480 it is about 24 plans' pictures in a month, about the target, not "about 95". RISK-020 states the 95 figure as its residual.

**Observations (for the slicer, the builder or the lead; not defects):**
- RISK-226's Statement and the abuse row say kept set-asides go "30 days after that press". But "Open my plan" presses during the pause are counted visits and do not make step 2, so the plan lives until 30 days after the last visit before the resume. The bound the RISK actually states, "up to about a month after the pause", is correct. Only the "after that press" clause and DEC-040's "about a month after the press" are loose. Please align the wording when F-069 is reworked.
- Flow 4 says a Confirm on a noticed step 1 "is remade first (flow 14)", but flow 14 says only "Open my plan" starts a remake. FR-014 says "only an opening that counts as a visit", and Confirm does count as a visit. Pick one wording. The builder can settle it if the lead agrees which reading is meant.
- ADR-007 (4) says "when a step 1 settle finds a harm pause open ... its entries' release time is replaced" by "held until resume". In the same paragraph it says a remade step 1 does not move the date. A remade step 1 that is running when a second harm report arrives meets both sentences. Reading 61 calls the near case rare and leaves it as is. A one-line statement of which rule wins would spare the builder a guess.
- A confirmed plan keeps the rest of its picture set-aside while a picture is missing, as FR-025 requires. When a retry can never succeed (for example "did not fit" after a rate rise), revisits keep that small rest until deletion. This is bounded by confirmed plans, which cost real Claude money, so it is not a defect. It could go on komy's page under "confirmed keeping a rest", which it already does.
- DEC-040 Record 2's reason ("abandoned or misused plans can never block new plans") is stronger than what Option C delivers. DEC-040's own text, RISK-020 and RISK-226 each name ways a pot can still pause new plans. komy should hear the corrected RISK-020 figure (F-070) before he accepts RISK-020 again.

**Items for the lead, not design defects:**
- Before design approval, komy as risk-owner must accept:
  - RISK-006 and RISK-020 in their v025 wording, with RISK-020's residual corrected per F-070;
  - RISK-216 and RISK-222 in their new design wording;
  - the new RISK-226, with its wording aligned after F-069;
  - RISK-016, RISK-017 and RISK-203 in their pass-011 wording.
- If F-069 cannot be settled inside v025, it is a product question about Q-171: does a confirm kept during the pause carry over a remade step 1, or must the farmer confirm again after seeing the corrected figures? That question goes to komy through the lead, not to the designer.
- This review accepts no risk and approves nothing.

## Findings

### F-069 - [medium] A Confirm kept during a harm pause whose step 1 is later noticed has no defined outcome: step 2 may be built on a figure found wrong, or the kept money may never be released
- Where:
  - 04 flow 3: "shows the plan (with any notice, flow 13) ... or starts a due remake (flow 14), or, after a resume, makes the step 2 of a plan whose Confirm was kept during the pause".
  - 04 flow 4: "a noticed step 1 is remade first (flow 14) and the press keeps nothing".
  - 04 flows 13, 14 and the state diagram: `step1 --> confirming: first counted visit after the resume, Confirm kept`.
  - ADR-007 (3): kept entries go only when step 2 is shown or the plan is deleted.
  - ADR-012 (3): "after the resume the farmer's next counted visit makes his step 2 and pictures from the kept amounts".
  - VER-220 (4).
  - v025 FR-014: the notice applies "from komy's record ... during the pause too", and "a noticed step 1 result cannot be confirmed until it is remade". FR-014's Example and reading 60 deliberately make farmer A a broiler plan "that used no value found wrong".
- Problem:
  - Under Q-171 the sequence the requirements expect runs like FR-014's own example:
    1. A harm report is recorded.
    2. Waiting farmers press Confirm, and their set-asides are kept.
    3. Days later, komy records the finding naming a table version as wrong.
    4. A corrected version is approved and komy resumes.
  - Every kept plan whose shown step 1 used the wrong version is now both "Confirm kept, step 2 due" and "noticed, remake due" at its first counted visit after the resume. The design gives no order between them.
  - If step 2 is made first, from the plan's stored engine and count outputs, a figure komy recorded as wrong reaches the farmer in his step 2 after the resume. This is the FR-014 harm guardrail (OUTCOME-001) that the pause exists to protect. If step 2 recomputes under the corrected versions, the design does not say so, and does not say whether it carries the "made under corrected figures" notice.
  - If the step 1 remake comes first, the design does not say whether the kept confirm survives it:
    - If the confirm carries over, the visit after the remake makes step 2. That should be stated, together with its notice.
    - If the farmer must confirm again (FR-014's "cannot be confirmed until remade" read strictly), his entries are still marked kept, with no release time. They go only at step 2 or deletion, and each "Open my plan" moves deletion. A script that pressed Confirm on its plans during the pause, or a farmer who never re-presses, can then hold up to about 480 plans' Claude and picture money for as long as it keeps visiting. That is F-063's open-ended pattern again, for this group of plans, and RISK-226's bound would be wrong.
- Why it matters: This is the first thing most kept plans will meet after a harm pause that found a value wrong. The two plausible builds differ on a safety rule (FR-014) and on a money bound komy is asked to accept (RISK-226). The builder cannot choose between them without a product decision or a design rule.
- Requested change:
  - State the order at the first counted visit after the resume for a plan that is both kept and noticed: the noticed step 1 is remade first (FR-014).
  - State what follows the remake, either (a) or (b):
    - (a) The kept confirm carries over, and step 2 is made under the corrected versions from the kept amounts, at the same visit or the next one, with the "made under corrected figures" notice. Explain why this fits Q-171 and FR-014.
    - (b) The farmer must confirm again. Then say what happens to the kept entries. For example, they go back to an unconfirmed release time (remake time plus 7 days, or the plan's own day 7 if later). If this changes a v025 rule, it goes to komy through the lead as a question; the designer does not decide it.
  - Align RISK-226, the abuse row, the failure-mode row and DEC-040's citation with the chosen rule.
  - Add a VER-220 (4) case: a press kept during a pause, then a finding naming a version the plan used, then the resume. Assert that no step 2 is shown with the wrong version, and that the kept money is either drawn on or released within a stated bound, whatever the visits.

### F-070 - [low] The "script plus pictures already made" pause threshold uses 420 open set-asides, while the design itself says up to 480 can be open; RISK-020's residual "more than about 95 plans' pictures" should be about 24
- Where:
  - 04 "Capacity", Picture pot, case (b): "more than about 95 plans' pictures already made that month (KES 1,600 of room left over 420 set-asides)".
  - ADR-019 (7).
  - 05 abuse cases, first row ("only if more than about 95 plans' pictures were already made").
  - 05 failure-mode row "Picture pot full of unconfirmed set-asides".
  - 05 RISK-020 row ("once more than about 95 plans' pictures were made that month").
  - Against: 04 "Capacity" and ADR-019 Context ("at most about 480 ... KES 9,600"), and DEC-040 Option C ("about KES 400 left for a target month's pictures").
- Problem:
  - The design correctly says a 7-day window can hold up to about 480 starts when they are bunched across 8 calendar days. A script can do that by timing its batches either side of the EAT day change.
  - At 480 set-asides, KES 9,600 is held and KES 400 is free. That is about 24 plans' pictures at KES 16.8, about the target month of 20, not about 95.
  - So in a month only a little above the target, a script that times its starts can make the pot pause new plans, text included, for short spells.
  - The worked figure komy is asked to accept in RISK-020 overstates the protection about fourfold. It also disagrees with DEC-040's own "about KES 400 left".
- Why it matters: RISK-020 needs komy's acceptance again for its v025 wording. The figure he reads should be the worst case the design itself names. Each such pause is still bounded at about 7 days and recovers by itself, so the impact is low.
- Requested change: In the five places above, state the threshold as a range, "about 24 (starts bunched at the window's ends) to about 95 (steady starts) plans' pictures already made that month". Note that at the target volume a script timing its starts can briefly pause new plans. Keep the existing response, the pause-days warning and komy's options.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed in pass 002, as design-011 records; not reopened by v012. |
| F-002 | 001 | fixed | Closed in pass 002, as design-011 records; not reopened by v012. |
| F-003 | 001 | fixed | Closed in pass 002, as design-011 records; not reopened by v012. |
| F-004 | 001 | fixed | Closed in pass 002, as design-011 records; not reopened by v012. |
| F-005 | 001 | fixed | Closed in pass 002, as design-011 records; not reopened by v012. |
| F-006 | 001 | fixed | Closed in pass 002, as design-011 records; not reopened by v012. |
| F-007 | 001 | fixed | Closed in pass 002, as design-011 records; not reopened by v012. |
| F-008 | 001 | fixed | Closed in pass 002, as design-011 records; not reopened by v012. |
| F-009 | 001 | fixed | Closed in pass 002, as design-011 records; not reopened by v012. |
| F-010 | 001 | fixed | Closed in pass 002, as design-011 records; not reopened by v012. |
| F-011 | 001 | fixed | Closed in pass 002, as design-011 records; not reopened by v012. |
| F-012 | 001 | fixed | Closed in pass 002, as design-011 records; not reopened by v012. |
| F-013 | 001 | fixed | Closed in pass 002, as design-011 records; not reopened by v012. |
| F-014 | 001 | fixed | Closed in pass 002, as design-011 records; not reopened by v012. |
| F-015 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-016 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-017 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-018 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-019 | 003, 004 | fixed | Closed in passes 004 and 005, as design-011 records; not reopened by v012. |
| F-020 | 003, 004 | fixed | Closed in passes 004 and 005, as design-011 records; not reopened by v012. |
| F-021 | 003, 004 | fixed | Closed in passes 004 and 005, as design-011 records; not reopened by v012. |
| F-022 | 003, 004 | fixed | Closed in passes 004 and 005, as design-011 records; not reopened by v012. |
| F-023 | 003, 004 | fixed | Closed in passes 004 and 005, as design-011 records; not reopened by v012. |
| F-024 | 003, 004 | fixed | Closed in passes 004 and 005, as design-011 records; not reopened by v012. |
| F-025 | 003, 004 | fixed | Closed in passes 004 and 005, as design-011 records; not reopened by v012. |
| F-026 | 003, 004 | fixed | Closed in passes 004 and 005, as design-011 records; not reopened by v012. |
| F-027 | 003, 004 | fixed | Closed in passes 004 and 005, as design-011 records; not reopened by v012. |
| F-028 | 003, 004 | fixed | Closed in passes 004 and 005, as design-011 records; not reopened by v012. |
| F-029 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-030 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-031 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-032 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-033 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-034 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-035 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-036 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-037 | 007 | fixed | Closed in pass 008, as design-011 records; not reopened by v012 (subjects retired by DEC-031 stay retired). |
| F-038 | 007 | fixed | Closed in pass 008, as design-011 records; not reopened by v012 (subjects retired by DEC-031 stay retired). |
| F-039 | 007 | fixed | Closed in pass 008, as design-011 records; not reopened by v012 (subjects retired by DEC-031 stay retired). |
| F-040 | 007 | fixed | Closed in pass 008, as design-011 records; not reopened by v012 (subjects retired by DEC-031 stay retired). |
| F-041 | 007 | fixed | Closed in pass 008, as design-011 records; not reopened by v012 (subjects retired by DEC-031 stay retired). |
| F-042 | 007 | fixed | Closed in pass 008, as design-011 records; not reopened by v012 (subjects retired by DEC-031 stay retired). |
| F-043 | 007 | fixed | Closed in pass 008, as design-011 records; not reopened by v012 (subjects retired by DEC-031 stay retired). |
| F-044 | 007 | fixed | Closed in pass 008, as design-011 records; not reopened by v012 (subjects retired by DEC-031 stay retired). |
| F-045 | 007 | fixed | Closed in pass 008, as design-011 records; not reopened by v012 (subjects retired by DEC-031 stay retired). |
| F-046 | 007 | fixed | Closed in pass 008, as design-011 records; not reopened by v012 (subjects retired by DEC-031 stay retired). |
| F-047 | 008 | fixed | Closed in pass 009, as design-011 records; not reopened by v012. |
| F-048 | 008 | fixed | Closed in pass 009, as design-011 records; not reopened by v012. |
| F-049 | 008 | fixed | Closed in pass 009, as design-011 records; not reopened by v012. |
| F-050 | 009 | withdrawn | As closed in design-010 and design-011; not reopened by v012. |
| F-051 | 009 | withdrawn | As closed in design-010 and design-011; not reopened by v012. |
| F-052 | 009 | withdrawn | As closed in design-010 and design-011; not reopened by v012. |
| F-053 | 010 | fixed | As closed in design-011: launch time held in three places, the gate uses the earliest (ADR-014, ADR-021 (2)); not reopened by v012. |
| F-054 | 010 | fixed | As closed in design-011: *stand-in* only off production, *no key* acts like *stopped* (ADR-021 (4)); not reopened by v012. |
| F-055 | 010 | fixed | As closed in design-011: money needed counts the day-0 purchase (ADR-017 (14), VER-214 (6)); not reopened by v012. |
| F-056 | 010 | fixed | As closed in design-011. Its dormant Q-169 setting is now retired because v025 approves the 7-day release (ADR-019); that is consistent with the closure and reopens nothing. |
| F-057 | 010 | fixed | As closed in design-011: platform commit first under the plan-row lock, lost "wanted" write repaired (ADR-020 (2)); not reopened by v012. |
| F-058 | 010 | fixed | As closed in design-011: fixed part names per type and design (ADR-022 (2), VER-216 (5)); not reopened by v012. |
| F-059 | 010 | fixed | As closed in design-011: first real sending time recorded once and shown (ADR-021 (8)); not reopened by v012. |
| F-060 | 010 | fixed | As closed in design-011: Confirm waits up to 110 seconds after the press (ADR-020 (5)); not reopened by v012. |
| F-061 | 010 | fixed | As closed in design-011: loop generations and 5-minute leases (ADR-020 (1)); not reopened by v012. |
| F-062 | 010 | fixed | As closed in design-011. Its marked-entry guard is now retired because v025 approves the rules it waited for, and the build's pinned fixture lines do its job (ADR-023 (6)); that is consistent with the closure and reopens nothing. |
| F-063 | 011 | fixed | v025 (Q-169, Q-170, Q-172) counts the 7 days from the first step 1 start. The design puts the release time on each ledger entry, releases due entries at step (0) of every locked step and by the hourly sweep, and makes no visit or remake touch it (ADR-007 (2), ADR-019 (3); "Money rules", "Effect"). RISK-225 is retired with its cause. RISK-020 and RISK-006 state the remaining 7-day, recurring pause. komy's page shows open set-asides by kind, the next release time, and pause days with a warning at 3 of 7, and the runbook names his response ("Operational ownership"). VER-220 (1), (2), (5). A narrower revisit hole that F-069 could open, and the RISK-020 threshold (F-070), are raised separately. |
| F-064 | 011 | fixed | A step 2 admission while the gate refuses writes the pictures failed "stopped", not wanted (ADR-020 (2)). A picture admission refused by the gate, the harm pause or the set-aside fails at once with its reason, takes no hold and records nothing (ADR-020 (3), ADR-019 (5)). Retries: "stopped" ones only once the gate allows, "paused" ones only after the resume. Flows 4, 11, 12 and the failure table agree. VER-217 (3) has both the stop case and the pause-during-wait case. |
| F-065 | 011 | fixed | The late picture check uses the same gate condition as a new step 1, *allowed* in production and *stand-in* off it (ADR-019 (4), "Money rules"). Every unconfirmed state, remakes included, is covered because the release time sits on the entry (ADR-007 (2); note under the state diagram). VER-220 (1) and (3) run on a test copy, with the seam for *stopped*. |
| F-066 | 011 | fixed | ADR-021 (9): a single gate provider that only the test runner can replace in its own process; no environment variable, setting, database value or URL selects it; production startup checks that the real provider is in place (ADR-014, TB-9, VER-204). Startup refusals are tested with the real provider. The VER items that use the seam are named. |
| F-067 | 011 | fixed | ADR-020 (1): the loop thread never makes or waits on a call. Up to 3 call threads do, under leases, and the heartbeat is written at every wake. A call returned within 5 minutes is stored and settled across a loop replacement, with "attempt still current" as the only guard against storing twice. VER-216 (2) covers a 140-second call with no replacement, and a hang during a 60-second call. |
| F-068 | 011 | fixed | Whole seconds UTC is written, shown, copied and compared. Any other form is refused by name at startup, with the database value on komy's page. Recovery is a same-day corrected release, never a hand edit ("Rollback", "Operational ownership", failure table, RISK-222). VER-217 (6) covers the precision-only cases. |
