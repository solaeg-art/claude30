# Review - design pass 021

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: design
Pass: 021
Reviewer-role: architecture-reviewer
Fresh-context: yes
Candidate: baselines/design/v022
Candidate-hash: sha256:cbc38e4939bf788e7c7fb2151c5c15ed648da122966ac1e773957ad4088e6647
Inputs: .discovery/I-002/baselines/design/v022/ (MANIFEST.md in full; adr/ADR-011, ADR-020, ADR-022, ADR-023 in full; decisions/DEC-043 and DEC-044 in full; 04-system-design.md lines 1-30, 170-259, 285, 403-409, 732-745, 1330-1439, 1680-1859, plus searches of all v022 artifacts for "pass 021", "pass 022", "Q-193", "Ruling A", "Ruling B", "DEC-044", "house sizes" and "RISK-227"; 05-data-and-risk.md lines 1-14, 278-287, 360-395, 645-660, 755-765; 03-options.md lines 124, 143, 161); for comparison, the v021 and v020 MANIFEST.md files; requirements v029 `02-requirements.md` FR-022, FR-023, FR-024 (lines 2385-2431) and FR-025's statement; .discovery/_toolkit/roles/architecture-reviewer.md; .discovery/_toolkit/templates/initiative/REVIEW.md; CLAUDE.md; .discovery/pex.config; .discovery/I-002/reviews/design-020.md in full. I copied the Candidate-hash from the lead's dispatch. I had no shell, so I could not recompute it or diff files byte by byte. The v022 MANIFEST.md names its previous version as v021 sha256:ee1b7c41...; v021 names v020 sha256:5110a511..., which matches design-020's Candidate-hash.
Verdict: PASS
Residual-risks: none accepted by this review. RISK-001 and RISK-018 (pass-021 row wording) and RISK-227 (pass-022 wording) still need komy's acceptance as risk-owner.

## Summary for the lead

**What v022 is.** v022 builds komy's decision DEC-044 Option A (pass 021) and komy's two answers of 2026-12-14: Q-193 Ruling B, "No sizes, no post rows", and "Looks right" on the SPIKE-013 re-sample (pass 022).

**Version v021 was never reviewed, so this pass covers v020 to v022.** design-020 reviewed v020. v021 was frozen one minute before v022 and has no review. I compared the manifests, the list of every file with its fingerprint.
- **v020 to v022:**
  - Changed: `03-options.md`, `04-system-design.md`, `05-data-and-risk.md`, ADR-011, ADR-020, ADR-022 and ADR-023.
  - Added: DEC-043 and DEC-044.
  - Unchanged: every other ADR (ADR-003, ADR-012 and ADR-024 included), every other decision and every evidence record.
- **v021 to v022:** only `04`, ADR-011 and the added DEC-043 differ. `05` is byte-identical between v021 and v022, although its header calls its pass-022 lines new. So v021 already held the pass-022 text of `05`. This is a bookkeeping point, not a defect.

**DEC-044 is built faithfully, and no human decision was made quietly.**
- **Decision record.** DEC-044 Record 2 is komy's own choice as product-owner, with a receipt. DEC-043 is kept as history, and its Record 3 marks it superseded by DEC-044.
- **The exact drawing (ADR-011 (8)).** It keeps every fixed rule from DEC-043 and DEC-044:
  - timber only at the corners, door, eave and ridge;
  - textures carry no size, with the texture line;
  - no-source parts stay dashed;
  - it prints in grey;
  - the tank and feed bags are size-less symbols, with the symbol line;
  - no birds are drawn;
  - nothing is copied.
- **Bigger and bolder.** Added as (8h) and tested by (7) (xiv).
- **The SPIKE-013 fill fault.** The fault that hid every face colour is closed by a design rule, (8a), and a test, (7) (viii), that checks the colour actually in effect. That fixes the cause, not just the sample.
- **No new geometry.** Check (7) (iv) requires every size and drawn length to be identical with and without the look. VER-034 still holds by construction.
- **Pictures.** ADR-022 (2) adds feeders, drinkers and birds as fixed names per bird type, so the identical-request rule from design-010 F-058 still holds. ADR-020 (5) puts the big first picture and its bold band above the drawing, using the same stored file. Pictures 2 and 3 load only when the farmer scrolls to them. ADR-023 (1) and flow 4 match.
- **DEC-044's question about reading post spacing off a picture.** The decision required this to go to the risk-owner. It went as Q-193, and komy answered it as risk-owner.

**Q-193 Ruling B is applied consistently.**
- ADR-022 (6) (B1) to (B5) apply it in full: no house length, width or height in the request; no numbers and no rows of evenly spaced posts asked for; the band line `picture.band_not_your_size`.
- VER-216 (5) checks that no recorded request holds a house size.
- RISK-227 is a named residual risk, with the risk-owner as its owner and a SPIKE-012 measurement reported to that owner.
- I found no leftover Ruling A text in any ADR. The trace row for BR-003 ("never a beam or post size or post spacing"), the integrations table, the privacy lines in `05` and the plain-words summary all match.
- Two requirement points are surfaced honestly rather than decided quietly:
  - FR-024's Example says the request "holds the sizes", which the design no longer meets literally. It is raised as a non-blocking question for the data-owner.
  - Under (B4), FR-023's remake rule still uses the house sizes (see the observations).

**Requirement coverage of the changed parts.**
- **FR-022 (our drawing):** every size is still a stored output, there is no structural figure, it copies nothing (8i), and it stays printable and in the farmer's language.
- **FR-023:** at most 3 pictures, the illustration-only line under every picture, test copies still use only the stand-in picture, and the stop and failure lines are unchanged.
- **FR-024:** the request sends fewer fields than allowed. The farmer's browser still never contacts the picture company.
- **NFR-001 (page weight):** the drawing is about 15 KB per house view, and each picture is at most 300 KB, measured separately.
- **BR-015:** the drawing still says it is the one to build from, and every picture says it is for illustration only, now with the band as well.
- **CON-005:** nothing is copied from komy's example.

**No new findings.**

**Observations (for the slicer, the builder or the lead; not defects):**
- **Unit for the texture tile check.** Check (7) (xi) says "the same tile size" for the smallest and the largest house without naming the unit.
  - (8b) says the tile never depends on the house's size or the drawing's scale, and the house view now stretches to the full page width (8h). So the intent is a fixed size as shown on screen, at 360 pixels.
  - A builder could instead pass the test by defining the pattern once in the drawing's own coordinates. If the house view is drawn at a fixed metres-to-units scale, the number of corrugations or block courses would then grow with the house, and a size could be counted off it.
  - The slicer should state that (xi) is measured as shown, at a 360-pixel width and in print.
- **SPIKE-013's measured conditions are still open.** ADR-011 (6), "Spikes placed" and "Readiness" all say these must be shown as evidence before design approval:
  - each drawing at most 300 KB on the full fixture set;
  - no label overlap at 360 pixels;
  - the grey printout;
  - checks (7) (viii) to (xiv).

  The lead should not put the design to komy for approval until that evidence exists. If it fails, the design says to return to Gate 3.
- **FR-023's remake rule and FR-024's Example.**
  - (B4) keeps the house sizes in the house-details fingerprint. A size change therefore still removes the pictures and makes new ones, from a request that may now be byte-identical, which spends picture money for the same picture. This follows FR-023's wording and Example, so it is not a defect.
  - The data-owner's FR-024 Example correction should be handled in the same future requirements reopen, together with whether FR-023 should list "house sizes" among the details "sent to the picture company".
- **"Number of houses" in the request.** ADR-022 (2) sends the number of houses of each type. FR-024 does not list this field. The design treats it as following from the bird type and number (and lying inside "house sizes"). The tester running VER-036 should know this reading, and the data-owner question above can confirm it.
- **The privacy notice may say more than is sent.** The approved notice and the lawyer's texts may still say house sizes go to OpenAI. Over-stating is harmless, but the lead may want the translator and lawyer path to know at its next pass.
- **`05` wording about acceptance.** Line 371-372 says RISK-227 "is accepted in that wording". `04`'s readiness section correctly lists RISK-227's acceptance as still to come. Read `05` as "is to be accepted"; only `pex.sh risk accept` records an acceptance.
- **A tank on every plan.** The tank symbol is drawn beside every house view, whatever the water answer (8f), while picture 1 never shows a storage tank (ADR-022 (2)). komy chose the symbols in DEC-043 and DEC-044, so this is komy's choice. The symbol line says "not to scale" but not "optional", which the wording reading may want to consider.
- **Earlier observations still apply.** These stand from design-017 to design-020:
  - the "not sent (run stopped)" count for VER-205;
  - where Q-188 is recorded;
  - the day-365/12 x 5 decimal in VER-214 (7);
  - the closed copy's live-client mechanism and komy's key hand-over;
  - the brittle negative `<svg` check;
  - the SLICE-010 test reference;
  - the readiness-030 change being recorded in the header only;
  - "no higher" against the strict order D < H < E < R;
  - the order check refusing fully sourced tables, plus a fixture for "stored heights out of order";
  - no lower limit for a no-source dwarf wall.
- **Delivery.** DEC-044 moves SLICE-011 and SLICE-012 straight after SLICE-010's drawing work. The restyle in ADR-011 (8) and the new checks (iv) to (xiv) belong to SLICE-010. SPIKE-012 is extended. The delivery map and any readiness packet need slicing again once a design version is approved.

**Items for the lead, not design defects:**
- Before design approval, the following must happen:
  - The SPIKE-013 measured evidence above is shown.
  - komy approves the three new lines with the wording list: `drawing.textures_material_only`, `drawing.symbol_not_to_scale` and `picture.band_not_your_size`, plus the feeder, drinker and bird names. The Swahili is by the translator, checked by the lawyer.
  - komy, as risk-owner, accepts:
    - RISK-001 and RISK-018 in their pass-021 wording;
    - RISK-227 in its pass-022 wording;
    - RISK-208 in its pass-016 wording;
    - RISK-223 in its pass-015 wording;
    - RISK-006, RISK-020, RISK-216, RISK-222, RISK-226, RISK-016, RISK-017 and RISK-203, as design-015 gives them.
- This review accepts no risk and approves nothing. A PASS here means only that I found no defect. komy still decides at the gate.

## Findings

No new findings in this pass.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed in pass 002, as design-020 records; not reopened by v022. |
| F-002 | 001 | fixed | Closed in pass 002, as design-020 records; not reopened by v022. |
| F-003 | 001 | fixed | Closed in pass 002, as design-020 records; not reopened by v022. |
| F-004 | 001 | fixed | Closed in pass 002, as design-020 records; not reopened by v022. |
| F-005 | 001 | fixed | Closed in pass 002, as design-020 records; not reopened by v022. |
| F-006 | 001 | fixed | Closed in pass 002, as design-020 records; not reopened by v022. |
| F-007 | 001 | fixed | Closed in pass 002, as design-020 records; not reopened by v022. |
| F-008 | 001 | fixed | Closed in pass 002, as design-020 records; not reopened by v022. |
| F-009 | 001 | fixed | Closed in pass 002, as design-020 records; not reopened by v022. |
| F-010 | 001 | fixed | Closed in pass 002, as design-020 records; not reopened by v022. |
| F-011 | 001 | fixed | Closed in pass 002, as design-020 records; not reopened by v022. |
| F-012 | 001 | fixed | Closed in pass 002, as design-020 records; not reopened by v022. |
| F-013 | 001 | fixed | Closed in pass 002, as design-020 records; not reopened by v022. |
| F-014 | 001 | fixed | Closed in pass 002, as design-020 records; not reopened by v022. |
| F-015 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-016 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-017 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-018 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-019 | 003, 004 | fixed | Closed in passes 004 and 005, as design-020 records; not reopened by v022. |
| F-020 | 003, 004 | fixed | Closed in passes 004 and 005, as design-020 records; not reopened by v022. |
| F-021 | 003, 004 | fixed | Closed in passes 004 and 005, as design-020 records; not reopened by v022. |
| F-022 | 003, 004 | fixed | Closed in passes 004 and 005, as design-020 records; not reopened by v022. |
| F-023 | 003, 004 | fixed | Closed in passes 004 and 005, as design-020 records; not reopened by v022. |
| F-024 | 003, 004 | fixed | Closed in passes 004 and 005, as design-020 records; not reopened by v022. |
| F-025 | 003, 004 | fixed | Closed in passes 004 and 005, as design-020 records; not reopened by v022. |
| F-026 | 003, 004 | fixed | Closed in passes 004 and 005, as design-020 records; not reopened by v022. |
| F-027 | 003, 004 | fixed | Closed in passes 004 and 005, as design-020 records; not reopened by v022. |
| F-028 | 003, 004 | fixed | Closed in passes 004 and 005, as design-020 records; not reopened by v022. |
| F-029 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-030 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-031 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-032 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-033 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-034 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-035 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-036 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-037 | 007 | fixed | Closed in pass 008, as design-020 records; not reopened by v022 (subjects retired by DEC-031 stay retired). |
| F-038 | 007 | fixed | Closed in pass 008, as design-020 records; not reopened by v022 (subjects retired by DEC-031 stay retired). |
| F-039 | 007 | fixed | Closed in pass 008, as design-020 records; not reopened by v022 (subjects retired by DEC-031 stay retired). |
| F-040 | 007 | fixed | Closed in pass 008, as design-020 records; not reopened by v022 (subjects retired by DEC-031 stay retired). |
| F-041 | 007 | fixed | Closed in pass 008, as design-020 records; not reopened by v022 (subjects retired by DEC-031 stay retired). |
| F-042 | 007 | fixed | Closed in pass 008, as design-020 records; not reopened by v022 (subjects retired by DEC-031 stay retired). |
| F-043 | 007 | fixed | Closed in pass 008, as design-020 records; not reopened by v022 (subjects retired by DEC-031 stay retired). |
| F-044 | 007 | fixed | Closed in pass 008, as design-020 records; not reopened by v022 (subjects retired by DEC-031 stay retired). |
| F-045 | 007 | fixed | Closed in pass 008, as design-020 records; not reopened by v022 (subjects retired by DEC-031 stay retired). |
| F-046 | 007 | fixed | Closed in pass 008, as design-020 records; not reopened by v022 (subjects retired by DEC-031 stay retired). |
| F-047 | 008 | fixed | Closed in pass 009, as design-020 records; not reopened by v022. |
| F-048 | 008 | fixed | Closed in pass 009, as design-020 records; not reopened by v022. |
| F-049 | 008 | fixed | Closed in pass 009, as design-020 records; not reopened by v022. |
| F-050 | 009 | withdrawn | As closed in design-010 to design-020; not reopened by v022. |
| F-051 | 009 | withdrawn | As closed in design-010 to design-020; not reopened by v022. |
| F-052 | 009 | withdrawn | As closed in design-010 to design-020; not reopened by v022. |
| F-053 | 010 | fixed | As closed in design-011 to design-020 (ADR-014, ADR-021 (2)); both ADRs byte-identical in v022 by manifest hash. Not reopened. |
| F-054 | 010 | fixed | As closed in design-011 to design-020 (ADR-021 (4)); ADR-021 byte-identical in v022. Not reopened. |
| F-055 | 010 | fixed | As closed in design-011 to design-020 (ADR-017 (14), VER-214 (6)); ADR-017 byte-identical in v022. Not reopened. |
| F-056 | 010 | fixed | As closed in design-011 to design-020 (ADR-019, byte-identical in v022). Not reopened. |
| F-057 | 010 | fixed | ADR-020 (2) changed in v022 only in (5)'s display; the admission order and VER-216 (6) are unchanged. Not reopened. |
| F-058 | 010 | fixed | ADR-022 (2) changed in pass 021 and 022: the feeders, drinkers and birds are fixed per bird type whatever the other answers, and the request drops house sizes, so two plans with the same bird types, numbers, county and language still send byte-identical requests; VER-216 (5) keeps the check. Not reopened. |
| F-059 | 010 | fixed | As closed in design-011 to design-020 (ADR-021 (8)). Not reopened. |
| F-060 | 010 | fixed | ADR-020 (5)'s bounded Confirm wait is unchanged by the big-picture layout. Not reopened. |
| F-061 | 010 | fixed | ADR-020 (1) unchanged in v022. Not reopened. |
| F-062 | 010 | fixed | ADR-023 (6) unchanged in v022 (only (1)'s layout order changed). Not reopened. |
| F-063 | 011 | fixed | As closed in design-012 to design-020 (ADR-007 (2), ADR-019 (3), both byte-identical in v022). Not reopened. |
| F-064 | 011 | fixed | As closed in design-012 to design-020 (ADR-020 (2), (3) unchanged in v022, ADR-019 (5)). Not reopened. |
| F-065 | 011 | fixed | As closed in design-012 to design-020 (ADR-007 (2), ADR-019 (3), (4)). Not reopened. |
| F-066 | 011 | fixed | As closed in design-012 to design-020 (ADR-021 (9), TB-9, VER-204). Not reopened. |
| F-067 | 011 | fixed | ADR-020 (1) and VER-216 (2) unchanged in v022. Not reopened. |
| F-068 | 011 | fixed | As closed in design-012 to design-020 (ADR-014, RISK-222, VER-217 (6)). Not reopened. |
| F-069 | 012 | fixed | As closed in design-013 to design-020 (ADR-007 (3a), ADR-012 (3b), (3c), both byte-identical in v022). Not reopened. |
| F-070 | 012 | fixed | As closed in design-013 to design-020 (04 "Capacity" (b), ADR-019 (7)). Not reopened. |
| F-071 | 013 | fixed | As closed in design-014 to design-020 (ADR-007 (3a), ADR-012 (3b), byte-identical in v022). Not reopened. |
| F-072 | 016 | fixed | As closed in design-017 to design-020 (ADR-004, "Deployment" Keys, VER-205); ADR-004 byte-identical in v022. Not reopened. |
| F-073 | 018 | fixed | ADR-011 (3a) is unchanged in v022, and (8d) and (7) (xiii) add that a no-source part and its dependent edges get no fill, texture, shading or timber style, so the restyle cannot make it look measured. Not reopened. |
| F-074 | 019 | fixed | ADR-011 (3a)'s height order, the [L + m, U - m] bounds, the build refusal and fixtures (ii) and (iii) are unchanged in v022; check (7) (iv) keeps the look from changing any drawn extent. Not reopened. |
