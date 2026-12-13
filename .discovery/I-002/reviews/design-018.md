# Review - design pass 018

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: design
Pass: 018
Reviewer-role: architecture-reviewer
Fresh-context: yes
Candidate: baselines/design/v018
Candidate-hash: sha256:0ab1bc6c92312f22be6c35d2338beb35979e93161adf52a9ad3a7e23e26f8a99
Inputs: .discovery/I-002/baselines/design/v018/ (MANIFEST.md in full; adr/ADR-003, ADR-011, ADR-024 and decisions/DEC-024 in full; 04-system-design.md lines 1-30 and 1570-1681, plus searches for "pass 018", "design-017", "house-parts", "part sizes", "no source", "neutral", "scale bar", "isometric"; 05-data-and-risk.md lines 1-140); for comparison, .discovery/I-002/baselines/design/v017/MANIFEST.md and v017 adr/ADR-003, ADR-011, ADR-024 in full; the approved requirements bundle .discovery/I-002/baselines/requirements/v029/ (02-requirements.md FR-022 lines 2385-2396, VER-034 lines 3030-3034, RISK-001, RISK-008, and the "Overall sizes on our drawing" row at line 1644); .discovery/_toolkit/roles/architecture-reviewer.md; .discovery/_toolkit/templates/initiative/REVIEW.md; CLAUDE.md; .discovery/I-002/reviews/design-017.md in full. I did not read .discovery/pex.config this pass. I copied the Candidate-hash from the lead's dispatch. I had no shell, so I could not recompute it or diff files byte by byte. The v018 MANIFEST.md names its parent as requirements v029 sha256:8eea7fa1..., the same bundle v017 cited. It names its previous version as v017 sha256:411f73df..., which matches design-017's Candidate-hash.
Verdict: CHANGES_REQUESTED
Residual-risks: none accepted by this review. Pass 018 changes no RISK node's wording. F-073 asks the author to recheck one claim behind that: that RISK-001's treatment already covers the new values.

## Summary for the lead

**What v018 is.** v018 reopens Gate 4 for one item. The building team hit stop S9 on TASK-025: the house view's part sizes (eave, ridge and dwarf-wall heights, door and footbath sizes) were in no table and no stored output. komy chose on 2026-12-13 to add them to the tables properly.

**Only the stated parts changed.** I compared the v017 and v018 manifests. 5 of the 64 hashes differ and nothing was added or removed.
- Changed: `04-system-design.md`, `05-data-and-risk.md`, `adr/ADR-003.md`, `adr/ADR-011.md`, `adr/ADR-024.md`.
- Unchanged: every other ADR, decision record and evidence record, and `03-options.md`.

I read the three changed ADRs next to their v017 versions. Each change is the pass-018 text and nothing more:
- ADR-003: a new point (9).
- ADR-024: a new point (1a) and the end of (8).
- ADR-011: Context, (1), (3) and (7).

In 04 and 05 I read the header, the trace rows, "Changes in pass 018", the Plan and Table version rows and the lineage line. Without a shell I could not diff the rest of 04 and 05; the lead's structural check should confirm them.

**The change is sound overall.**
- **It follows the decided records.** DEC-024 Option A already says "the tables must hold each named part's overall size". Requirements v029 "Kinds of number" ("Overall sizes on our drawing") names fixed tables with published sources and komy's approval. Pass 018 fills a gap in how the design carried out that decision. It does not make a new human decision.
- **The data path is clean.** The flow is the house-parts table, then the engine's stored outputs with table versions, then the drawing. The drawing reads only stored outputs, so the single-source rule is kept.
- **The structural ban holds.** A fixed item list is enforced by the loader, so no beam or post size, post spacing, foundation depth or roof strength can be added (Q-122, BR-003).
- **The table gets the full controls.** It has a source record, an approval record and production enforcement, as every table does. It is made up and marked unchecked on test copies (CON-004), and the build fails on a missing width row.
- **No personal data or retention changes.** Part sizes come from the tables and do not describe the farmer.

**One finding (F-073, low).** The one addition the design makes on its own is how it shows a part recorded as "no source". That rule is undefined, contradicts the drawing's own test, and brings back the scale problem DEC-024 was chosen to avoid. Details below.

**Observations (for the slicer, the builder or the lead; not defects):**
- **Where komy's choice is recorded.** komy's 2026-12-13 choice ("add them to the tables properly") is recorded only in the design's prose. The lead should file it with its user-turn receipt, as design-017 asked for Q-188.
- **Possible second source for part sizes.** 05's Table version row still lists "materials with overall part sizes". If the materials table, or the materials quantities (roof sheets, mesh), use eave, ridge or dwarf-wall heights of their own, the drawing and the materials list could disagree. The builder should take these heights only from the house-parts row the plan used, or show that the materials values are different quantities.
- **Pictures.** The OpenAI request carries house sizes and part names (FR-024). Nothing in pass 018 adds part sizes to it, and the builder should not. If part sizes are added to the "house details" fingerprint, a table refresh would trigger picture remakes under VER-035.
- **SPIKE-010.** The house view now always has seven size labels. SPIKE-010's no-overlap and 300 KB proof should use the full label set at the smallest house.
- **Delivery and readiness.** Delivery v002 and any readiness packet were built on earlier design versions. TASK-025 and the made-up table work need slicing again against v018 once it is approved.
- **Observations carried from design-017 still apply:** the "not sent (run stopped)" count for VER-205; where Q-188 is recorded; the day-365/12 x 5 decimal in VER-214 (7); the closed copy's live-client mechanism and komy's key hand-over; the brittle negative `<svg` check; the SLICE-010 test reference; and the readiness-030 change being recorded in the header only.

**Items for the lead, not design defects:**
- Before design approval, komy as risk-owner must accept the same risks design-017 listed, which pass 018 does not change:
  - RISK-208 in its pass-016 wording;
  - RISK-223 in its pass-015 wording;
  - RISK-006, RISK-020, RISK-216, RISK-222, RISK-226, RISK-016, RISK-017 and RISK-203, as design-015 gives them.
- If the rework for F-073 changes RISK-001's treatment wording, komy's acceptance of RISK-001 must be asked for again.
- This review accepts no risk and approves nothing.

## Findings

### F-073 - [low] How a "no source" house part is drawn is undefined, contradicts the drawing's own test, and brings back the scale problem DEC-024 avoided
- Where: `artifacts/adr/ADR-011.md` Decision (3) and (7); `04-system-design.md` "Changes in pass 018" (Drawing row and the note after the table); RISK-001 claim in that note; `artifacts/decisions/DEC-024.md` Option B Cons and Risks.
- Problem:
  - **The rule is undefined.** ADR-011 (3) draws a part stored as "no source" "at a neutral proportion", labelled with its name and the no-figure line. Nothing defines that proportion: no fixed rule, no table value, and not who sets it. So the builder will choose a height for, say, the eave or ridge.
  - **It contradicts the test in the same ADR.** ADR-011 (7) says the eave, ridge, dwarf-wall, door and footbath "drawn heights equal the stored house-design values" and "the drawing holds no size that is not a stored output". A part drawn at a neutral proportion is a drawn height with no stored value, so (3) breaks (7).
  - **The requirements check does not fit it.** VER-034 requires "every size on the drawing equals the table outputs". The design does not say how a no-source part meets that, and no fixture covers the case.
  - **It brings back a problem DEC-024 avoided.** komy chose Option A for a drawing that is exact at every size. Option B was set aside because a fundi can read proportions off a drawing that is not to scale (RISK-001). An unlabelled part drawn at a made-up height in the drawing to build from has that same problem. ADR-011 (3) also builds the isometric view from stored heights, so the made-up height would look real.
  - **The RISK-001 claim rests on it.** The note after the change table says RISK-001 needs no wording change because "every size [is] a table output". That is not true on this path.
  - **It is the design's own choice.** 04 calls this "the one design addition beyond komy's three points".
- Why it matters: Production allows a table value recorded as "no source" (ADR-003 (3), (5)). A real plan could then show a builder an unsourced height drawn as if measured. The builder would also have to break ADR-011 (7) or make up an exception to it.
- Requested change:
  - Define one fixed rule for showing a no-source part. It must not present unsourced geometry as if it were to scale. For example, the part is visibly marked as not to scale, or drawn in a way the page explains.
  - Write the matching exception into ADR-011 (7), and state how VER-034's "every size equals the table outputs" is met for such a part. Add a made-up fixture with a no-source part.
  - Recheck the RISK-001 note against the result.
  - If the chosen rule affects what the farmer sees beyond the existing no-figure line, put it to komy as product-owner rather than deciding it in the design.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed in pass 002, as design-017 records; not reopened by v018. |
| F-002 | 001 | fixed | Closed in pass 002, as design-017 records; not reopened by v018. |
| F-003 | 001 | fixed | Closed in pass 002, as design-017 records; not reopened by v018. |
| F-004 | 001 | fixed | Closed in pass 002, as design-017 records; not reopened by v018. |
| F-005 | 001 | fixed | Closed in pass 002, as design-017 records; not reopened by v018. |
| F-006 | 001 | fixed | Closed in pass 002, as design-017 records; not reopened by v018. |
| F-007 | 001 | fixed | Closed in pass 002, as design-017 records; not reopened by v018. |
| F-008 | 001 | fixed | Closed in pass 002, as design-017 records; not reopened by v018. |
| F-009 | 001 | fixed | Closed in pass 002, as design-017 records; not reopened by v018. |
| F-010 | 001 | fixed | Closed in pass 002, as design-017 records; not reopened by v018. |
| F-011 | 001 | fixed | Closed in pass 002, as design-017 records; not reopened by v018. |
| F-012 | 001 | fixed | Closed in pass 002, as design-017 records; not reopened by v018. |
| F-013 | 001 | fixed | Closed in pass 002, as design-017 records; not reopened by v018. |
| F-014 | 001 | fixed | Closed in pass 002, as design-017 records; not reopened by v018. |
| F-015 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-016 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-017 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-018 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-019 | 003, 004 | fixed | Closed in passes 004 and 005, as design-017 records; not reopened by v018. |
| F-020 | 003, 004 | fixed | Closed in passes 004 and 005, as design-017 records; not reopened by v018. |
| F-021 | 003, 004 | fixed | Closed in passes 004 and 005, as design-017 records; not reopened by v018. |
| F-022 | 003, 004 | fixed | Closed in passes 004 and 005, as design-017 records; not reopened by v018. |
| F-023 | 003, 004 | fixed | Closed in passes 004 and 005, as design-017 records; not reopened by v018. |
| F-024 | 003, 004 | fixed | Closed in passes 004 and 005, as design-017 records; not reopened by v018. |
| F-025 | 003, 004 | fixed | Closed in passes 004 and 005, as design-017 records; not reopened by v018. |
| F-026 | 003, 004 | fixed | Closed in passes 004 and 005, as design-017 records; not reopened by v018. |
| F-027 | 003, 004 | fixed | Closed in passes 004 and 005, as design-017 records; not reopened by v018. |
| F-028 | 003, 004 | fixed | Closed in passes 004 and 005, as design-017 records; not reopened by v018. |
| F-029 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-030 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-031 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-032 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-033 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-034 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-035 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-036 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-037 | 007 | fixed | Closed in pass 008, as design-017 records; not reopened by v018 (subjects retired by DEC-031 stay retired). |
| F-038 | 007 | fixed | Closed in pass 008, as design-017 records; not reopened by v018 (subjects retired by DEC-031 stay retired). |
| F-039 | 007 | fixed | Closed in pass 008, as design-017 records; not reopened by v018 (subjects retired by DEC-031 stay retired). |
| F-040 | 007 | fixed | Closed in pass 008, as design-017 records; not reopened by v018 (subjects retired by DEC-031 stay retired). |
| F-041 | 007 | fixed | Closed in pass 008, as design-017 records; not reopened by v018 (subjects retired by DEC-031 stay retired). |
| F-042 | 007 | fixed | Closed in pass 008, as design-017 records; not reopened by v018 (subjects retired by DEC-031 stay retired). |
| F-043 | 007 | fixed | Closed in pass 008, as design-017 records; not reopened by v018 (subjects retired by DEC-031 stay retired). |
| F-044 | 007 | fixed | Closed in pass 008, as design-017 records; not reopened by v018 (subjects retired by DEC-031 stay retired). |
| F-045 | 007 | fixed | Closed in pass 008, as design-017 records; not reopened by v018 (subjects retired by DEC-031 stay retired). |
| F-046 | 007 | fixed | Closed in pass 008, as design-017 records; not reopened by v018 (subjects retired by DEC-031 stay retired). |
| F-047 | 008 | fixed | Closed in pass 009, as design-017 records; not reopened by v018. |
| F-048 | 008 | fixed | Closed in pass 009, as design-017 records; not reopened by v018. |
| F-049 | 008 | fixed | Closed in pass 009, as design-017 records; not reopened by v018. |
| F-050 | 009 | withdrawn | As closed in design-010 to design-017; not reopened by v018. |
| F-051 | 009 | withdrawn | As closed in design-010 to design-017; not reopened by v018. |
| F-052 | 009 | withdrawn | As closed in design-010 to design-017; not reopened by v018. |
| F-053 | 010 | fixed | As closed in design-011 to design-017 (ADR-014, ADR-021 (2)); both ADRs byte-identical in v018. Not reopened. |
| F-054 | 010 | fixed | As closed in design-011 to design-017 (ADR-021 (4)); ADR-021 byte-identical in v018. Not reopened. |
| F-055 | 010 | fixed | As closed in design-011 to design-017 (ADR-017 (14), VER-214 (6)); ADR-017 byte-identical in v018. Not reopened. |
| F-056 | 010 | fixed | As closed in design-011 to design-017 (ADR-019, byte-identical in v018). Not reopened. |
| F-057 | 010 | fixed | As closed in design-011 to design-017 (ADR-020 (2), byte-identical in v018). Not reopened. |
| F-058 | 010 | fixed | As closed in design-011 to design-017 (ADR-022 (2), byte-identical in v018). Not reopened. |
| F-059 | 010 | fixed | As closed in design-011 to design-017 (ADR-021 (8)). Not reopened. |
| F-060 | 010 | fixed | As closed in design-011 to design-017 (ADR-020 (5)). Not reopened. |
| F-061 | 010 | fixed | As closed in design-011 to design-017 (ADR-020 (1)). Not reopened. |
| F-062 | 010 | fixed | As closed in design-011 to design-017; ADR-023 (6) is byte-identical in v018. Not reopened. |
| F-063 | 011 | fixed | As closed in design-012 to design-017 (ADR-007 (2), ADR-019 (3), both byte-identical in v018). Not reopened. |
| F-064 | 011 | fixed | As closed in design-012 to design-017 (ADR-020 (2), (3), ADR-019 (5)). Not reopened. |
| F-065 | 011 | fixed | As closed in design-012 to design-017 (ADR-007 (2), ADR-019 (3), (4)). Not reopened. |
| F-066 | 011 | fixed | As closed in design-012 to design-017 (ADR-021 (9), TB-9, VER-204). Not reopened. |
| F-067 | 011 | fixed | As closed in design-012 to design-017 (ADR-020 (1), VER-216 (2)). Not reopened. |
| F-068 | 011 | fixed | As closed in design-012 to design-017 (ADR-014, RISK-222, VER-217 (6)). Not reopened. |
| F-069 | 012 | fixed | As closed in design-013 to design-017 (ADR-007 (3a), ADR-012 (3b), (3c), both byte-identical in v018). Not reopened. |
| F-070 | 012 | fixed | As closed in design-013 to design-017 (04 "Capacity" (b), ADR-019 (7)). Not reopened. |
| F-071 | 013 | fixed | As closed in design-014 to design-017 (ADR-007 (3a), ADR-012 (3b), byte-identical in v018). Not reopened. |
| F-072 | 016 | fixed | As closed in design-017 (ADR-004, "Deployment" Keys, VER-205); ADR-004 byte-identical in v018. Not reopened. |
