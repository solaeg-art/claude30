# Review - design pass 019

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: design
Pass: 019
Reviewer-role: architecture-reviewer
Fresh-context: yes
Candidate: baselines/design/v019
Candidate-hash: sha256:00f2dd073e1ca4fd4e4ddc2b925495e84d097547b2633639bdbafe50e4ba12a5
Inputs: .discovery/I-002/baselines/design/v019/ (MANIFEST.md in full; adr/ADR-003, ADR-011, ADR-024 in full; 04-system-design.md lines 1-30, 368-371, 1298-1301 and 1560-1710, plus a search for "pass 019", "Q-191", "Q-192", "part_not_to_scale", "design-018", "F-073"; 05-data-and-risk.md lines 1-20 and 340-369; a search of adr/ADR-012 for its "(5)" house-details fingerprint); for comparison, .discovery/I-002/baselines/design/v018/MANIFEST.md and v018 adr/ADR-003, ADR-011, ADR-024 in full; the approved requirements bundle .discovery/I-002/baselines/requirements/v029/ (02-requirements.md FR-022 lines 2385-2396 and VER-034 lines 3030-3034); .discovery/_toolkit/roles/architecture-reviewer.md; .discovery/_toolkit/templates/initiative/REVIEW.md; CLAUDE.md; .discovery/I-002/reviews/design-018.md in full. I did not read .discovery/pex.config this pass. I copied the Candidate-hash from the lead's dispatch. I had no shell, so I could not recompute it or diff files byte by byte. The v019 MANIFEST.md names its parent as requirements v029 sha256:8eea7fa1..., the same bundle v018 cited. It names its previous version as v018 sha256:0ab1bc6c..., which matches design-018's Candidate-hash.
Verdict: CHANGES_REQUESTED
Residual-risks: none accepted by this review. Pass 019 rewords the design treatment row of RISK-001 and marks it for komy's re-acceptance. F-074 may change that row's wording again.

## Summary for the lead

**What v019 is.** v019 reworks pass 018 after design-018 (F-073 and its observations). It builds in komy's answer Q-192, "Draw it, mark it not to scale".

**Only the stated parts changed.** I compared the v018 and v019 manifests. 5 of the 64 hashes differ and nothing was added or removed.
- Changed: `04-system-design.md`, `05-data-and-risk.md`, `adr/ADR-003.md`, `adr/ADR-011.md`, `adr/ADR-024.md`.
- Unchanged: every other ADR, decision record and evidence record, and `03-options.md`.

I read the three changed ADRs next to their v018 versions:
- ADR-003: only "Q-191" is added to the heading of point (9).
- ADR-024: point (1a) cites Q-191, points to ADR-011 (3a), and adds two sentences, one on materials and one on pictures. These answer design-018's observations.
- ADR-011: the Context cites Q-191 and Q-192. Point (3) now points to a new point (3a). Point (7) gains the no-source exception and a made-up fixture.

In 04 and 05 I read the header, the FR-022 trace row, the wording-list row, the SPIKE-010 row, "Review design-018 findings", "Changes in pass 019" and the RISK-001 row with its note. Without a shell I could not diff the rest of 04 and 05. The lead's structural check should confirm them.

**F-073 is fixed in substance.**
- **komy made the choice.** The design put it to him as product-owner, and his Q-192 answer is cited with its user-turn.
- **The builder no longer chooses.** ADR-011 (3a) gives one fixed rule: a dashed outline with no fill, every dependent edge dashed, no dimension line and no number. The label is a new wording entry, which goes through the normal translator, lawyer and komy approval (04 wording-list row). The placeholder extent is fixed by formula and is never stored or printed.
- **The test and VER-034 now agree.** ADR-011 (7) carries the exception and says how VER-034 is met: no size of the part is shown. This is consistent with BR-002 and with FR-022's "every size on it matches the plan". A made-up fixture covers the case in both languages, shown and printed.
- **RISK-001 is handled honestly.** The pass-018 claim is corrected in place. The 05 row names the remaining exposure: a fundi may read a size off a dashed part. The row is marked for re-acceptance.

**design-018's observations are answered.**
- Materials quantities use the same stored house-parts values as the drawing (ADR-024 (1a)).
- Part sizes stay out of the picture request and the house-details fingerprint. ADR-012 (5) itself says "sizes", and ADR-024 (1a) now pins that word to house length and width.
- The SPIKE-010 note covers the full set of seven labels and one dashed part.

**One new finding (F-074, low).** The fixed placeholder formula for a no-source **eave** ignores the stored heights around it. It can draw an eave above the stored ridge, or a wall lower than the stored door. The test pins the formula, so the builder would have to build that wrong geometry. Details below.

**Observations (for the slicer, the builder or the lead; not defects):**
- **Where Q-192 is recorded.** Q-192 is recorded in the design's prose only, as Q-191 was. The lead should file both with their user-turn receipts.
- **Materials with a no-source part.** When a material quantity needs a part recorded as "no source" (for example mesh area from a no-source eave), ADR-003 (3) already requires the no-figure line on that figure. The slicer should add a made-up fixture for this so the materials list and the drawing are tested together.
- **Stale header line.** Line 11 of the 04 header ("Only ADR-003 (9), ADR-024 (1a), (8), ADR-011 ... change") describes pass 018. Read next to the pass-019 header, it is easy to misread. This is wording only.
- **Earlier observations still apply.** Those carried from design-017 and design-018 still stand: the "not sent (run stopped)" count for VER-205; where Q-188 is recorded; the day-365/12 x 5 decimal in VER-214 (7); the closed copy's live-client mechanism and komy's key hand-over; the brittle negative `<svg` check; the SLICE-010 test reference; and the readiness-030 change being recorded in the header only.
- **Delivery and readiness.** Delivery v002 and any readiness packet were built on earlier design versions. TASK-025, the made-up house-parts table, the new wording entry and the no-source fixture need slicing again once a design version is approved.

**Items for the lead, not design defects:**
- Before design approval, komy as risk-owner must accept:
  - RISK-001 in its pass-019 treatment wording (or the wording after F-074's rework, if that changes it);
  - RISK-208 in its pass-016 wording;
  - RISK-223 in its pass-015 wording;
  - RISK-006, RISK-020, RISK-216, RISK-222, RISK-226, RISK-016, RISK-017 and RISK-203, as design-015 gives them.
- This review accepts no risk and approves nothing.

## Findings

### F-074 - [low] The fixed placeholder for a no-source eave ignores the stored ridge, door and dwarf-wall heights, so the pinned drawing can be impossible
- Where: `artifacts/adr/ADR-011.md` Decision (3a) (placeholder rule) and (7) ("its drawn extent equals the fixed placeholder rule of (3a)"); `04-system-design.md` "Changes in pass 019" (F-073 row).
- Problem:
  - **The rule ignores the parts around the eave.** (3a) fixes a no-source eave at 0.5 W, where W is the stored house width. This holds whatever the stored ridge, door and dwarf-wall heights are. The other placeholders are bounded by the drawn eave: ridge at least eave + 0.25 W, door and dwarf wall at most a share of the eave. The eave itself has no bound from the stored values next to it.
  - **It can give geometry that cannot be built.** With the eave recorded "no source" and the other parts sourced:
    - On a wide house, 0.5 W can be above the stored ridge, so the roof points down or lies flat. For example, W = 9 m gives a 4.5 m eave, which is above a 4.0 m ridge.
    - On a narrow house, 0.5 W can be below the stored door height or near the dwarf wall, so the solid, labelled door goes through the dashed roof line.
  - **Both cases are plausible in real tables.** The eave is a value for which a published source may be missing while the ridge and door are sourced.
  - **The test locks it in.** (7) requires the drawn extent to equal the (3a) formula. The builder must then either draw the wrong geometry or break the test. That is the "builder chooses" situation F-073 set out to remove. The only fixture makes the ridge no source, which is the safe case, so the eave case is never exercised.
- Why it matters:
  - The house view is labelled "the drawing to build from".
  - A drawing where a labelled, sourced part (door or ridge) clearly contradicts the dashed one looks broken to a farmer or fundi. It undermines trust in the sourced sizes beside it (RISK-001, BR-001).
  - The builder would face an unplanned choice at implementation.
- Requested change:
  - Make the placeholder rule respect the stored values of the parts that bound it. A no-source eave must lie above the stored door height and dwarf-wall height and below the stored ridge, with a defined result when those stored values leave no room or are themselves no source. Do the same for any other placeholder that a stored neighbour can contradict.
  - Keep the rule fixed and testable.
  - Add a made-up fixture with the eave recorded "no source" and the ridge and door sourced, at the narrowest and widest width of a type.
  - This is a drawing-geometry detail inside komy's Q-192 answer and needs no new decision from him, unless the fix changes what the farmer sees beyond a dashed, not-to-scale part.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed in pass 002, as design-018 records; not reopened by v019. |
| F-002 | 001 | fixed | Closed in pass 002, as design-018 records; not reopened by v019. |
| F-003 | 001 | fixed | Closed in pass 002, as design-018 records; not reopened by v019. |
| F-004 | 001 | fixed | Closed in pass 002, as design-018 records; not reopened by v019. |
| F-005 | 001 | fixed | Closed in pass 002, as design-018 records; not reopened by v019. |
| F-006 | 001 | fixed | Closed in pass 002, as design-018 records; not reopened by v019. |
| F-007 | 001 | fixed | Closed in pass 002, as design-018 records; not reopened by v019. |
| F-008 | 001 | fixed | Closed in pass 002, as design-018 records; not reopened by v019. |
| F-009 | 001 | fixed | Closed in pass 002, as design-018 records; not reopened by v019. |
| F-010 | 001 | fixed | Closed in pass 002, as design-018 records; not reopened by v019. |
| F-011 | 001 | fixed | Closed in pass 002, as design-018 records; not reopened by v019. |
| F-012 | 001 | fixed | Closed in pass 002, as design-018 records; not reopened by v019. |
| F-013 | 001 | fixed | Closed in pass 002, as design-018 records; not reopened by v019. |
| F-014 | 001 | fixed | Closed in pass 002, as design-018 records; not reopened by v019. |
| F-015 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-016 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-017 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-018 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-019 | 003, 004 | fixed | Closed in passes 004 and 005, as design-018 records; not reopened by v019. |
| F-020 | 003, 004 | fixed | Closed in passes 004 and 005, as design-018 records; not reopened by v019. |
| F-021 | 003, 004 | fixed | Closed in passes 004 and 005, as design-018 records; not reopened by v019. |
| F-022 | 003, 004 | fixed | Closed in passes 004 and 005, as design-018 records; not reopened by v019. |
| F-023 | 003, 004 | fixed | Closed in passes 004 and 005, as design-018 records; not reopened by v019. |
| F-024 | 003, 004 | fixed | Closed in passes 004 and 005, as design-018 records; not reopened by v019. |
| F-025 | 003, 004 | fixed | Closed in passes 004 and 005, as design-018 records; not reopened by v019. |
| F-026 | 003, 004 | fixed | Closed in passes 004 and 005, as design-018 records; not reopened by v019. |
| F-027 | 003, 004 | fixed | Closed in passes 004 and 005, as design-018 records; not reopened by v019. |
| F-028 | 003, 004 | fixed | Closed in passes 004 and 005, as design-018 records; not reopened by v019. |
| F-029 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-030 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-031 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-032 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-033 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-034 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-035 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-036 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-037 | 007 | fixed | Closed in pass 008, as design-018 records; not reopened by v019 (subjects retired by DEC-031 stay retired). |
| F-038 | 007 | fixed | Closed in pass 008, as design-018 records; not reopened by v019 (subjects retired by DEC-031 stay retired). |
| F-039 | 007 | fixed | Closed in pass 008, as design-018 records; not reopened by v019 (subjects retired by DEC-031 stay retired). |
| F-040 | 007 | fixed | Closed in pass 008, as design-018 records; not reopened by v019 (subjects retired by DEC-031 stay retired). |
| F-041 | 007 | fixed | Closed in pass 008, as design-018 records; not reopened by v019 (subjects retired by DEC-031 stay retired). |
| F-042 | 007 | fixed | Closed in pass 008, as design-018 records; not reopened by v019 (subjects retired by DEC-031 stay retired). |
| F-043 | 007 | fixed | Closed in pass 008, as design-018 records; not reopened by v019 (subjects retired by DEC-031 stay retired). |
| F-044 | 007 | fixed | Closed in pass 008, as design-018 records; not reopened by v019 (subjects retired by DEC-031 stay retired). |
| F-045 | 007 | fixed | Closed in pass 008, as design-018 records; not reopened by v019 (subjects retired by DEC-031 stay retired). |
| F-046 | 007 | fixed | Closed in pass 008, as design-018 records; not reopened by v019 (subjects retired by DEC-031 stay retired). |
| F-047 | 008 | fixed | Closed in pass 009, as design-018 records; not reopened by v019. |
| F-048 | 008 | fixed | Closed in pass 009, as design-018 records; not reopened by v019. |
| F-049 | 008 | fixed | Closed in pass 009, as design-018 records; not reopened by v019. |
| F-050 | 009 | withdrawn | As closed in design-010 to design-018; not reopened by v019. |
| F-051 | 009 | withdrawn | As closed in design-010 to design-018; not reopened by v019. |
| F-052 | 009 | withdrawn | As closed in design-010 to design-018; not reopened by v019. |
| F-053 | 010 | fixed | As closed in design-011 to design-018 (ADR-014, ADR-021 (2)); both ADRs byte-identical in v019 by manifest hash. Not reopened. |
| F-054 | 010 | fixed | As closed in design-011 to design-018 (ADR-021 (4)); ADR-021 byte-identical in v019. Not reopened. |
| F-055 | 010 | fixed | As closed in design-011 to design-018 (ADR-017 (14), VER-214 (6)); ADR-017 byte-identical in v019. Not reopened. |
| F-056 | 010 | fixed | As closed in design-011 to design-018 (ADR-019, byte-identical in v019). Not reopened. |
| F-057 | 010 | fixed | As closed in design-011 to design-018 (ADR-020 (2), byte-identical in v019). Not reopened. |
| F-058 | 010 | fixed | As closed in design-011 to design-018 (ADR-022 (2), byte-identical in v019). Not reopened. |
| F-059 | 010 | fixed | As closed in design-011 to design-018 (ADR-021 (8)). Not reopened. |
| F-060 | 010 | fixed | As closed in design-011 to design-018 (ADR-020 (5)). Not reopened. |
| F-061 | 010 | fixed | As closed in design-011 to design-018 (ADR-020 (1)). Not reopened. |
| F-062 | 010 | fixed | As closed in design-011 to design-018; ADR-023 (6) is byte-identical in v019. Not reopened. |
| F-063 | 011 | fixed | As closed in design-012 to design-018 (ADR-007 (2), ADR-019 (3), both byte-identical in v019). Not reopened. |
| F-064 | 011 | fixed | As closed in design-012 to design-018 (ADR-020 (2), (3), ADR-019 (5)). Not reopened. |
| F-065 | 011 | fixed | As closed in design-012 to design-018 (ADR-007 (2), ADR-019 (3), (4)). Not reopened. |
| F-066 | 011 | fixed | As closed in design-012 to design-018 (ADR-021 (9), TB-9, VER-204). Not reopened. |
| F-067 | 011 | fixed | As closed in design-012 to design-018 (ADR-020 (1), VER-216 (2)). Not reopened. |
| F-068 | 011 | fixed | As closed in design-012 to design-018 (ADR-014, RISK-222, VER-217 (6)). Not reopened. |
| F-069 | 012 | fixed | As closed in design-013 to design-018 (ADR-007 (3a), ADR-012 (3b), (3c), both byte-identical in v019). Not reopened. |
| F-070 | 012 | fixed | As closed in design-013 to design-018 (04 "Capacity" (b), ADR-019 (7)). Not reopened. |
| F-071 | 013 | fixed | As closed in design-014 to design-018 (ADR-007 (3a), ADR-012 (3b), byte-identical in v019). Not reopened. |
| F-072 | 016 | fixed | As closed in design-017 and design-018 (ADR-004, "Deployment" Keys, VER-205); ADR-004 byte-identical in v019. Not reopened. |
| F-073 | 018 | fixed | ADR-011 (3a) gives one fixed rule, chosen by komy as Q-192: dashed, no number or dimension line, a not-to-scale label through the wording list, and a fixed placeholder that is never stored. ADR-011 (7) carries the exception and how VER-034 is met. There is a made-up fixture. The RISK-001 claim is corrected and its row reworded and marked for re-acceptance. A remaining gap in the placeholder formula is raised separately as F-074. |
