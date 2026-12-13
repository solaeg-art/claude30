# Review - design pass 020

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: design
Pass: 020
Reviewer-role: architecture-reviewer
Fresh-context: yes
Candidate: baselines/design/v020
Candidate-hash: sha256:5110a5113a91032a0477c9e2078e376bd4cb6e2a4561075369d09871a1e71331
Inputs: .discovery/I-002/baselines/design/v020/ (MANIFEST.md in full; adr/ADR-003 and ADR-011 in full; adr/ADR-024 Decision line in full; 04-system-design.md lines 1-30 and 1600-1659, plus a search of all v020 artifacts for "pass 020", "F-074" and "design-019"; 05-data-and-risk.md lines 1-12); for comparison, .discovery/I-002/baselines/design/v019/MANIFEST.md; .discovery/_toolkit/roles/architecture-reviewer.md; .discovery/_toolkit/templates/initiative/REVIEW.md; CLAUDE.md; .discovery/pex.config; .discovery/I-002/reviews/design-019.md in full. I did not reopen the requirements bundle this pass: the parent is unchanged (requirements v029 sha256:8eea7fa1...) and the only change is drawing geometry inside FR-022 and VER-034, which design-019 already checked against that bundle. I copied the Candidate-hash from the lead's dispatch. I had no shell, so I could not recompute it or diff files byte by byte. The v020 MANIFEST.md names its previous version as v019 sha256:00f2dd07..., which matches design-019's Candidate-hash.
Verdict: PASS
Residual-risks: none accepted by this review. The design says the RISK-001 row is unchanged from pass 019 and still needs komy's re-acceptance in that wording.

## Summary for the lead

**What v020 is.** v020 reworks pass 019 after design-019 (F-074 and its observations).

**Only the stated parts changed.** I compared the v019 and v020 manifests. 4 of the 64 hashes differ and nothing was added or removed.
- Changed: `04-system-design.md`, `05-data-and-risk.md`, `adr/ADR-003.md`, `adr/ADR-011.md`.
- Unchanged: every other ADR (ADR-024 included), every decision and evidence record, and `03-options.md`.
- 05's header says only its header line changed. Without a shell I could not confirm that; the lead's structural check should.

**F-074 is fixed.**
- **Fixed order of heights.** ADR-011 (3a) now fixes the order dwarf wall < door top < eave < ridge (D < H < E < R).
- **Clamped into a gap.** Each no-source height starts at its default and is moved into [L + m, U - m], where L and U are the nearest drawn values below and above it and m = 0.05 W. The heights are worked in the order E, R, H, D, so a no-source eave is bounded only by stored values.
- **No unplanned choice for the builder.** A table version whose stored heights are out of order, or that leaves no room for a placeholder, fails the build and is refused at startup. ADR-011 (3a) and ADR-003 (9) both say so. The table holds a finite set of types and widths, so this check covers every case. A version that fails the build never reaches komy (ADR-003 (4)), and no plan reaches the drawing in a state with no defined result.
- **My checks.**
  - The fixture numbers are right:
    - At 3 m (m 0.15, door 2.0, ridge 3.0) the gap is [2.15, 2.85], so 1.5 becomes 2.15.
    - At 9 m (m 0.45, door 2.0, ridge 4.0) the gap is [2.45, 3.55], so 4.5 becomes 3.55.
    - At 3 m with a 2.2 m ridge the gap is [2.15, 2.05], which is empty, so the build refuses it.
  - All-no-source case: 0.5 W, 0.75 W, 0.4 W, 0.15 W, in order with room to spare.
  - A no-source ridge always sits 0.25 W above the drawn eave.
  - The width placeholders cannot conflict with a stored height.
- **The test still pins one answer.** ADR-011 (7) still requires the drawn extent to equal the (3a) rule. The new fixtures (ii) and (iii) cover the eave case F-074 asked for, at the narrowest and widest width, in both languages, plus the no-room refusal.
- **No new human decision.** The placeholder is still dashed, carries no number and is labelled not to scale, so what the farmer sees stays inside komy's Q-192 answer.

**design-019's observations are answered.**
- The 04 header now reads as history.
- ADR-003 (9) requires the no-figure line on a materials figure that needs a no-source part, with a slicer note for a joint fixture.
- ADR-011's Context cites Q-191 and Q-192 with their user-turn receipts.

**No new findings.**

**Observations (for the slicer, the builder or the lead; not defects):**
- **"No higher" against "below".** ADR-011 (3a) says "door top no higher than the eave", then writes the order strictly (D < H < E < R). The strict form governs the build check. A stored door exactly as high as the eave would be refused. This is wording only, but the builder should follow the strict form and the slicer should test the case where they are equal.
- **The new order check also applies to fully sourced tables.** The build now refuses any house-parts version whose stored heights are out of order, even when no part is "no source". For example, a published door taller than its eave is refused. That would be the case for a door in the gable end, the triangular end wall under the roof peak. This is consistent with (3), which puts the door in the side wall under the eave. But whoever gathers the real house-parts sources should know about it before asking komy to approve a table. Two points for the slicer:
  - Add a made-up fixture for the "stored heights out of order" refusal. Today only the empty-gap refusal has one, fixture (iii).
  - The check applies to the end each row's `use` column names (ADR-024 (1a)).
- **No ground floor for a no-source dwarf wall.** A no-source dwarf wall has no lower limit, because nothing is drawn below it. It could only reach zero if a stored door were under 0.05 W tall, which no real table will hold. No action is needed beyond the builder knowing it.
- **Earlier observations still apply.** These stand from design-017 to design-019:
  - the "not sent (run stopped)" count for VER-205;
  - where Q-188 is recorded;
  - the day-365/12 x 5 decimal in VER-214 (7);
  - the closed copy's live-client mechanism and komy's key hand-over;
  - the brittle negative `<svg` check;
  - the SLICE-010 test reference;
  - the readiness-030 change being recorded in the header only.
- **Delivery and readiness.** Delivery v002 and any readiness packet were built on earlier design versions. They need slicing again once a design version is approved. That covers TASK-025, the made-up house-parts table, the new `drawing.part_not_to_scale` wording entry and the no-source fixtures (i) to (iii).

**Items for the lead, not design defects:**
- Before design approval, komy as risk-owner must accept:
  - RISK-001 in its pass-019 treatment wording, which pass 020 leaves unchanged;
  - RISK-208 in its pass-016 wording;
  - RISK-223 in its pass-015 wording;
  - RISK-006, RISK-020, RISK-216, RISK-222, RISK-226, RISK-016, RISK-017 and RISK-203, as design-015 gives them.
- The new wording entry `drawing.part_not_to_scale` still needs the translator, the lawyer and komy's reading through the normal wording-list path.
- This review accepts no risk and approves nothing. A PASS here means only that I found no defect. komy still decides at the gate.

## Findings

No new findings in this pass.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed in pass 002, as design-019 records; not reopened by v020. |
| F-002 | 001 | fixed | Closed in pass 002, as design-019 records; not reopened by v020. |
| F-003 | 001 | fixed | Closed in pass 002, as design-019 records; not reopened by v020. |
| F-004 | 001 | fixed | Closed in pass 002, as design-019 records; not reopened by v020. |
| F-005 | 001 | fixed | Closed in pass 002, as design-019 records; not reopened by v020. |
| F-006 | 001 | fixed | Closed in pass 002, as design-019 records; not reopened by v020. |
| F-007 | 001 | fixed | Closed in pass 002, as design-019 records; not reopened by v020. |
| F-008 | 001 | fixed | Closed in pass 002, as design-019 records; not reopened by v020. |
| F-009 | 001 | fixed | Closed in pass 002, as design-019 records; not reopened by v020. |
| F-010 | 001 | fixed | Closed in pass 002, as design-019 records; not reopened by v020. |
| F-011 | 001 | fixed | Closed in pass 002, as design-019 records; not reopened by v020. |
| F-012 | 001 | fixed | Closed in pass 002, as design-019 records; not reopened by v020. |
| F-013 | 001 | fixed | Closed in pass 002, as design-019 records; not reopened by v020. |
| F-014 | 001 | fixed | Closed in pass 002, as design-019 records; not reopened by v020. |
| F-015 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-016 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-017 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-018 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-019 | 003, 004 | fixed | Closed in passes 004 and 005, as design-019 records; not reopened by v020. |
| F-020 | 003, 004 | fixed | Closed in passes 004 and 005, as design-019 records; not reopened by v020. |
| F-021 | 003, 004 | fixed | Closed in passes 004 and 005, as design-019 records; not reopened by v020. |
| F-022 | 003, 004 | fixed | Closed in passes 004 and 005, as design-019 records; not reopened by v020. |
| F-023 | 003, 004 | fixed | Closed in passes 004 and 005, as design-019 records; not reopened by v020. |
| F-024 | 003, 004 | fixed | Closed in passes 004 and 005, as design-019 records; not reopened by v020. |
| F-025 | 003, 004 | fixed | Closed in passes 004 and 005, as design-019 records; not reopened by v020. |
| F-026 | 003, 004 | fixed | Closed in passes 004 and 005, as design-019 records; not reopened by v020. |
| F-027 | 003, 004 | fixed | Closed in passes 004 and 005, as design-019 records; not reopened by v020. |
| F-028 | 003, 004 | fixed | Closed in passes 004 and 005, as design-019 records; not reopened by v020. |
| F-029 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-030 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-031 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-032 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-033 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-034 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-035 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-036 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-037 | 007 | fixed | Closed in pass 008, as design-019 records; not reopened by v020 (subjects retired by DEC-031 stay retired). |
| F-038 | 007 | fixed | Closed in pass 008, as design-019 records; not reopened by v020 (subjects retired by DEC-031 stay retired). |
| F-039 | 007 | fixed | Closed in pass 008, as design-019 records; not reopened by v020 (subjects retired by DEC-031 stay retired). |
| F-040 | 007 | fixed | Closed in pass 008, as design-019 records; not reopened by v020 (subjects retired by DEC-031 stay retired). |
| F-041 | 007 | fixed | Closed in pass 008, as design-019 records; not reopened by v020 (subjects retired by DEC-031 stay retired). |
| F-042 | 007 | fixed | Closed in pass 008, as design-019 records; not reopened by v020 (subjects retired by DEC-031 stay retired). |
| F-043 | 007 | fixed | Closed in pass 008, as design-019 records; not reopened by v020 (subjects retired by DEC-031 stay retired). |
| F-044 | 007 | fixed | Closed in pass 008, as design-019 records; not reopened by v020 (subjects retired by DEC-031 stay retired). |
| F-045 | 007 | fixed | Closed in pass 008, as design-019 records; not reopened by v020 (subjects retired by DEC-031 stay retired). |
| F-046 | 007 | fixed | Closed in pass 008, as design-019 records; not reopened by v020 (subjects retired by DEC-031 stay retired). |
| F-047 | 008 | fixed | Closed in pass 009, as design-019 records; not reopened by v020. |
| F-048 | 008 | fixed | Closed in pass 009, as design-019 records; not reopened by v020. |
| F-049 | 008 | fixed | Closed in pass 009, as design-019 records; not reopened by v020. |
| F-050 | 009 | withdrawn | As closed in design-010 to design-019; not reopened by v020. |
| F-051 | 009 | withdrawn | As closed in design-010 to design-019; not reopened by v020. |
| F-052 | 009 | withdrawn | As closed in design-010 to design-019; not reopened by v020. |
| F-053 | 010 | fixed | As closed in design-011 to design-019 (ADR-014, ADR-021 (2)); both ADRs byte-identical in v020 by manifest hash. Not reopened. |
| F-054 | 010 | fixed | As closed in design-011 to design-019 (ADR-021 (4)); ADR-021 byte-identical in v020. Not reopened. |
| F-055 | 010 | fixed | As closed in design-011 to design-019 (ADR-017 (14), VER-214 (6)); ADR-017 byte-identical in v020. Not reopened. |
| F-056 | 010 | fixed | As closed in design-011 to design-019 (ADR-019, byte-identical in v020). Not reopened. |
| F-057 | 010 | fixed | As closed in design-011 to design-019 (ADR-020 (2), byte-identical in v020). Not reopened. |
| F-058 | 010 | fixed | As closed in design-011 to design-019 (ADR-022 (2), byte-identical in v020). Not reopened. |
| F-059 | 010 | fixed | As closed in design-011 to design-019 (ADR-021 (8)). Not reopened. |
| F-060 | 010 | fixed | As closed in design-011 to design-019 (ADR-020 (5)). Not reopened. |
| F-061 | 010 | fixed | As closed in design-011 to design-019 (ADR-020 (1)). Not reopened. |
| F-062 | 010 | fixed | As closed in design-011 to design-019; ADR-023 (6) is byte-identical in v020. Not reopened. |
| F-063 | 011 | fixed | As closed in design-012 to design-019 (ADR-007 (2), ADR-019 (3), both byte-identical in v020). Not reopened. |
| F-064 | 011 | fixed | As closed in design-012 to design-019 (ADR-020 (2), (3), ADR-019 (5)). Not reopened. |
| F-065 | 011 | fixed | As closed in design-012 to design-019 (ADR-007 (2), ADR-019 (3), (4)). Not reopened. |
| F-066 | 011 | fixed | As closed in design-012 to design-019 (ADR-021 (9), TB-9, VER-204). Not reopened. |
| F-067 | 011 | fixed | As closed in design-012 to design-019 (ADR-020 (1), VER-216 (2)). Not reopened. |
| F-068 | 011 | fixed | As closed in design-012 to design-019 (ADR-014, RISK-222, VER-217 (6)). Not reopened. |
| F-069 | 012 | fixed | As closed in design-013 to design-019 (ADR-007 (3a), ADR-012 (3b), (3c), both byte-identical in v020). Not reopened. |
| F-070 | 012 | fixed | As closed in design-013 to design-019 (04 "Capacity" (b), ADR-019 (7)). Not reopened. |
| F-071 | 013 | fixed | As closed in design-014 to design-019 (ADR-007 (3a), ADR-012 (3b), byte-identical in v020). Not reopened. |
| F-072 | 016 | fixed | As closed in design-017 to design-019 (ADR-004, "Deployment" Keys, VER-205); ADR-004 byte-identical in v020. Not reopened. |
| F-073 | 018 | fixed | As closed in design-019 (ADR-011 (3a), (7), komy's Q-192). Pass 020 keeps the dashed, no-number, not-to-scale rule and only bounds the placeholder. Not reopened. |
| F-074 | 019 | fixed | ADR-011 (3a) fixes the height order D < H < E < R. Each no-source height is its default moved into [L + m, U - m] between its nearest drawn neighbours (m = 0.05 W), worked in the order E, R, H, D, so a no-source eave is bounded by the stored door, dwarf-wall and ridge heights. Stored heights out of order, or an empty gap, fail the build and are refused at startup (ADR-003 (9)), so the builder never chooses. ADR-011 (7) adds fixtures with a no-source eave at 3 m (1.5 raised to 2.15) and 9 m (4.5 lowered to 3.55), and a no-room variant that is refused. I checked these numbers against the rule. |
