# Review - design pass 025

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: design
Pass: 025
Reviewer-role: architecture-reviewer
Fresh-context: yes
Candidate: baselines/design/v026
Candidate-hash: sha256:c0a927277e32ed34e05c5a4da090af056d77298d3de26350a0463c97bbc75998
Inputs: .discovery/I-002/baselines/design/v026/ (MANIFEST.md in full, compared line by line with the v025 MANIFEST.md; adr/ADR-004 in full; 04-system-design.md lines 1-30, 520-549, 1900-1924 and 2105-2134, plus a search for "pass 026", "F-076", "F-077", "F-078" and "design-024"); for comparison, v025 adr/ADR-004 (the count and share marker wording); requirements v035 02-requirements.md (VER-039 in full, plus searches for "dip", "marker", Q-199 and Q-211); .discovery/I-002/MANIFEST.md rows for Q-197, Q-211, RISK-003 and RISK-012 and the state log of 2026-12-18 13:02 to 13:10; .discovery/_toolkit/roles/architecture-reviewer.md; .claude/agents/pex-architecture-reviewer.md; .discovery/_toolkit/SYSTEM.md; .discovery/_toolkit/templates/initiative/REVIEW.md; CLAUDE.md; .discovery/I-002/reviews/design-024.md in full, plus the Verdict lines of design-001 to design-024 and the finding headings of design-009, design-018 and design-019 (for precedent on low findings). I copied the Candidate-hash from the lead's dispatch and the initiative MANIFEST state log (13:10:36Z). I had no shell, so I could not recompute it. The v026 MANIFEST.md names its previous version as v025 sha256:c38f5c34..., which matches design-024's Candidate-hash.
Verdict: CHANGES_REQUESTED
Residual-risks: none accepted by this review. The acceptances listed below under "Items for the lead" are still outstanding.

## Summary for the lead

**What v026 is.** The rework of v025 after design-024 (F-076 to F-078). Going by the manifest fingerprints, only `04-system-design.md` and `adr/ADR-004.md` changed. Every other artifact is byte-identical to v025, and the parent requirements are still v035.

**What is right.**
- **F-076 is fixed.** The count and share markers withhold, so they now read a single line break inside the sentence as a space, the same way trigger and laying-end words do. That follows the design's own principle that rules which withhold must not be hidden by a line break. Each language gets a bad text split across two lines, in both the NFR-006 set and VER-003.
- **F-077 is fixed.** The refusal reasons now match v035 VER-039 category for category. I checked them one by one: layout; unlisted slot; ordinal (a) to (e); entry across a line; number; single money figure or lone case value; promise (a promise next to a safe phrase included); payback, dip, restock, profit-start or laying-period claim; structural detail; siting distance; warmth method; medicine, vaccine product, dose, schedule or diagnosis; banned term. Each (4) category says which lists feed it. "Dip" belongs to the payback line in the requirements, and the payback-phrase lists cover it. The design argues that a single money figure or lone case value cannot happen under slots, the build checks that, and the reason is still kept so the report shows it as 0. The VER-039 run in "Deployment" carries the same list.
- **F-078 is fixed.** Allow-list entries, ordinal-phrase entries and passed timings are taken out only for the ordinal judgement and the number read, and each leaves a word gap. The markers, trigger and laying-end matching, every (4) list and the promise search read the reply's own words. A new build step shows komy any listed word inside an offered entry before he approves it. VER-003 holds a made-up entry that contains a dose word.
- **Scope is honest.** The pass-026 header and "Review design-024 findings" list exactly what changed, and nothing else moved.

**One new finding: F-079 (low).** The new wording says markers are "matched within the sentence", the same phrase used for trigger words. It never says the marker must stand directly next to the ordinal. Read as "anywhere in the sentence", "a" alone would withhold almost every English ordinal timing, which would quietly undo Q-184. Details below.

**Observations (not defects):**
- **Order of the lone-value reason.** "Outcome and reasons" puts the single-money-figure reason before the (4) reasons. But the fill step (5) that would raise it runs only after (4) has passed. Since the reason cannot arise today, nothing changes in practice. If it ever could arise, the stated order and the order the steps run in would disagree.
- **VER-003 and the lone-value reason.** "One reply for each refusal reason" can only cover the lone-value reason with a made-up slot list or a test of the fill step, because no real reply can trigger it. The slicer may want to say which.
- **A clause with nothing to do.** (3.2) says a removed entry's gap stops words joining into "a marker match". The same paragraph says the markers read the reply's own words with nothing removed, so for markers that clause never applies. This is harmless.
- **Earlier observations still apply,** as design-021 to design-024 list them. The section-end reading is now noted in 04.

**Items for the lead, not design defects.** These are unchanged from design-024. Before design approval:
- komy answers Q-197 by approving or changing the ADR-004 (4) wording. The MANIFEST still shows it open.
- komy, as risk-owner, accepts the RISK-003 and RISK-012 rows in their pass-025 design wording. The MANIFEST acceptance (user-turn:2026-12-18/Accept both) covers the wording in requirements v035.
- komy approves the two drawing lines named in 04 "Readiness for design review", unless the lead finds his record elsewhere.

This review approves nothing and accepts no risk.

## Findings

### F-079 - [low] The count and share markers are not tied to the ordinal they mark, and the new wording reads like a sentence-wide match
- Where: `adr/ADR-004.md` Decision (3.3) (b) ("standing after a fixed count or share marker ... before the ordinal or, in Swahili, before the time word), or before "of" ...; like the trigger and laying-end words, these markers withhold, so they are matched within the sentence with a single line break read as a space"); 04 "Review design-024 findings", F-076 row.
- Problem: Trigger and laying-end entries match anywhere in the sentence (3.4). In v026, (b) says the markers are matched "like the trigger and laying-end words ... within the sentence", and it never says how close the marker must stand to the ordinal. v025's "on the same line" had the same gap, but over a shorter span. The examples ("every second day", "a third of", "kila wiki ya pili") point to the marker standing directly before the ordinal, or in Swahili directly before the time word, with "of" directly after the ordinal. The text does not say so. A builder can therefore read it two ways:
  - **Next to the ordinal:** "Sell a batch of broilers in the sixth week" passes once "week" is approved.
  - **Anywhere in the sentence:** the same sentence is withheld under (b), because "a" and "of" come before the ordinal. In English this withholds nearly every ordinal timing.
- Why it matters: Which reading is built decides whether komy's Q-184 (approved time words let ordinal timings through) works in English at all. Without a stated rule, the building team makes that product choice. No NFR-006 good text or VER-003 case is described as having a marker elsewhere in the sentence, so the build would not catch the wrong reading. The wrong reading errs on the safe side, so this is low, but it would show up as unexplained refusals (RISK-012).
- Requested change: State how close a marker must be. For example: directly before the ordinal (in Swahili, directly before the time word), or "of" directly after the ordinal, with only spaces, tabs or a single line break between, inside the sentence. If the designer intends something else, say what and why. Once the time word is approved, add a good text per language to the NFR-006 set and VER-003 where a marker word appears elsewhere in a sentence whose timing must be shown (for example "Sell a batch in the sixth week").

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v026. |
| F-002 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v026. |
| F-003 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v026. |
| F-004 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v026. |
| F-005 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v026. |
| F-006 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v026. |
| F-007 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v026. |
| F-008 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v026. |
| F-009 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v026. |
| F-010 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v026. |
| F-011 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v026. |
| F-012 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v026. |
| F-013 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v026. |
| F-014 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v026. |
| F-015 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-016 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-017 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-018 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-019 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v026. |
| F-020 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v026. |
| F-021 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v026. |
| F-022 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v026. |
| F-023 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v026. |
| F-024 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v026. |
| F-025 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v026. |
| F-026 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v026. |
| F-027 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v026. |
| F-028 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v026. |
| F-029 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-030 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-031 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-032 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-033 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-034 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-035 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-036 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-037 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v026. |
| F-038 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v026. |
| F-039 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v026. |
| F-040 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v026. |
| F-041 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v026. |
| F-042 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v026. |
| F-043 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v026. |
| F-044 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v026. |
| F-045 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v026. |
| F-046 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v026. |
| F-047 | 008 | fixed | Closed in pass 009, as design-021 records; not reopened by v026. |
| F-048 | 008 | fixed | Closed in pass 009, as design-021 records; not reopened by v026. |
| F-049 | 008 | fixed | Closed in pass 009, as design-021 records; not reopened by v026. |
| F-050 | 009 | withdrawn | As closed in design-010 to design-024; not reopened by v026. |
| F-051 | 009 | withdrawn | As closed in design-010 to design-024; not reopened by v026. |
| F-052 | 009 | withdrawn | As closed in design-010 to design-024; not reopened by v026. |
| F-053 | 010 | fixed | ADR-014 and ADR-021 byte-identical in v026. Not reopened. |
| F-054 | 010 | fixed | ADR-021 byte-identical in v026. Not reopened. |
| F-055 | 010 | fixed | ADR-017 byte-identical in v026. Not reopened. |
| F-056 | 010 | fixed | ADR-019 byte-identical in v026. Not reopened. |
| F-057 | 010 | fixed | ADR-020 byte-identical in v026. Not reopened. |
| F-058 | 010 | fixed | ADR-022 byte-identical in v026. Not reopened. |
| F-059 | 010 | fixed | ADR-021 byte-identical in v026. Not reopened. |
| F-060 | 010 | fixed | ADR-020 byte-identical in v026. Not reopened. |
| F-061 | 010 | fixed | ADR-020 byte-identical in v026. Not reopened. |
| F-062 | 010 | fixed | ADR-023 byte-identical in v026. Not reopened. |
| F-063 | 011 | fixed | ADR-007 and ADR-019 byte-identical in v026. Not reopened. |
| F-064 | 011 | fixed | ADR-019 and ADR-020 byte-identical in v026. Not reopened. |
| F-065 | 011 | fixed | ADR-007 and ADR-019 byte-identical in v026. Not reopened. |
| F-066 | 011 | fixed | ADR-021 byte-identical in v026. Not reopened. |
| F-067 | 011 | fixed | ADR-020 byte-identical in v026. Not reopened. |
| F-068 | 011 | fixed | ADR-014 byte-identical in v026; 04 changed only for the design-024 rework. Not reopened. |
| F-069 | 012 | fixed | ADR-007 and ADR-012 byte-identical in v026. Not reopened. |
| F-070 | 012 | fixed | ADR-019 byte-identical in v026. Not reopened. |
| F-071 | 013 | fixed | ADR-007 and ADR-012 byte-identical in v026. Not reopened. |
| F-072 | 016 | fixed | ADR-004 "Outcome and reasons" still returns the first reason that applies, in a stated order, with the check stopping there. Not reopened. |
| F-073 | 018 | fixed | ADR-011 byte-identical in v026. Not reopened. |
| F-074 | 019 | fixed | ADR-011 and ADR-003 byte-identical in v026. Not reopened. |
| F-075 | 022 | fixed | ADR-018 byte-identical in v026; 04 "Rollback" not in the pass-026 change list. Not reopened. |
| F-076 | 024 | fixed | ADR-004 (3.3) (b): the markers and "of" read a single line break inside the sentence as a space; a two-line bad text per language is in the NFR-006 set and VER-003. How close a marker must be is a new matter (F-079). |
| F-077 | 024 | fixed | ADR-004 "Outcome and reasons" and 04 "Deployment" give one reason per v035 VER-039 category, in a fixed order. The lone-value reason is stated as impossible under slots, checked by the build, and reported as 0. VER-003 exercises each reason. |
| F-078 | 024 | fixed | ADR-004 (3.2): entries are removed for the ordinal judgement and number read only, leaving a word gap; every other rule reads the reply's own words; offered entries show any listed word they contain; VER-003 holds a made-up entry with a dose word. |
