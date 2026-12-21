# Review - design pass 026

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: design
Pass: 026
Reviewer-role: architecture-reviewer
Fresh-context: yes
Candidate: baselines/design/v027
Candidate-hash: sha256:792d7af53c50b5d40ffd59f4319956d48c6636d2bfaffe66c6df61d19e355656
Inputs: .discovery/I-002/baselines/design/v027/ (MANIFEST.md in full, compared line by line with the v026 MANIFEST.md; adr/ADR-004 in full, compared with v026 adr/ADR-004's Decision paragraph; 04-system-design.md lines 1-25, 515-554, 1880-1929, 1955-1974 and 2100-2150, plus searches for "pass 027", "F-079", "design-025", "lone case value" and case-handling words across the candidate's artifacts); requirements v035 02-requirements.md (FR-003 Statement at line 2347 in full, lines 405-514 and 2015-2034, plus searches for Q-199, "marker", "sell"/"uza"); .discovery/I-002/MANIFEST.md rows for Q-197, Q-211, RISK-003 and RISK-012 and the state log of 2026-12-18 13:10 to 13:14; .discovery/_toolkit/roles/architecture-reviewer.md; .claude/agents/pex-architecture-reviewer.md; .discovery/_toolkit/templates/initiative/REVIEW.md; CLAUDE.md; .discovery/I-002/reviews/design-025.md in full, plus the Verdict lines and finding headings of design-010 to design-024 (for precedent). I copied the Candidate-hash from the lead's dispatch; it matches the initiative MANIFEST state log entry of 13:14:08Z. I had no shell, so I could not recompute it. The v027 MANIFEST.md names its previous version as v026 sha256:c0a92727..., which matches design-025's Candidate-hash.
Verdict: CHANGES_REQUESTED
Residual-risks: none accepted by this review. The acceptances listed below under "Items for the lead" are still outstanding.

## Summary for the lead

**What v027 is.** The rework of v026 after design-025 (F-079 and two observations). Going by the manifest fingerprints, only `04-system-design.md` and `adr/ADR-004.md` changed. Every other artifact is byte-identical to v026, and the parent requirements are still v035.

**What is right.**
- **F-079 is fixed.** A count or share marker now withholds only when it stands directly next to the ordinal. In English that means directly before it. In Swahili it means "kila" directly before the time word the ordinal follows. "Of" counts when it comes directly after the ordinal. Only spaces, tabs or a single line break inside the sentence may come between them. The examples I checked behave as Q-199 and Q-184 intend:
  - "a third of", "add a second drinker", "build a third house", "every second day" and "kila wiki ya pili" are withheld under (b).
  - "Sell a batch of broilers in the sixth week" reaches the timing test. FR-003 says sale timings with no trigger are shown, and "batch" on its own is not an entry ("new batch" and "next batch" are).
  - The two-line bad texts from F-076 are still withheld.
- **The new fixtures make the two readings testable.** A good text per language has a marker word elsewhere in the sentence, and a bad text per language has the marker directly next to the ordinal. Both are in the NFR-006 set and VER-003, so the build would now catch a sentence-wide reading.
- **Both design-025 observations are taken up.**
  - The lone-value reason now comes last, after the (4) reasons, which matches the fill step (5) that alone can raise it.
  - VER-003 now exercises the lone-value reason through a fill-step test with a made-up single-case slot list.
  - The clause about "a marker match" across a removed entry's gap is gone.
  - The VER-039 category list in "Deployment" (lines 535-542) uses the same order.
- **Scope is honest.** I compared v027's ADR-004 Decision with v026's. The only changes are the ones the pass-027 header and "Review design-025 findings" list: (3.2), (3.3) (b), the reason order and the NFR-006 paragraph. Context, Consequences and Reversibility did not change.
- **Calling closeness a reading, not a new choice, holds up.** Every Q-199 example in FR-003 has its marker directly next to the ordinal or its time word. A sentence-wide reading would undo Q-184 in English. Q-211 (fixed, add-only set) is respected.

**One new finding: F-080 (low).** The design does not say whether upper and lower case count as the same for the markers. Details below. A sentence that starts "Every second week, ..." is the most common way to write a "how often" timing. If a builder matches markers by exact case, that sentence passes as a timing, which is the unsafe direction. No fixture would catch it.

**Observations (not defects):**
- **Counting ordinals with no marker are refused under (a), not (b).** FR-003 says "Buy the second bag of feed in the third week" is withheld under Q-199. Under ADR-004, "the" is not a marker, so "second" fails the timing test and is refused as (a), with "bag" reported as the word next to it. The text is still withheld, so nothing reaches a farmer. But VER-039's (a) list could suggest "bag" to komy as a possible time word. The lead may want the VER-039 report or its explanation to komy to make clear that an (a) word is only what stood next to the ordinal, not a recommended entry.
- **Words between a marker and its ordinal.** Under the closeness rule, a word or slot between them means the marker no longer marks the ordinal. Examples: "for a further second week", "every single second day", "every [slot] second week". Such a sentence reaches the timing test and can be shown if it holds no trigger and no money slot. This follows from a reasonable reading of Q-199, the Claude instructions ask for no ordinals at all (DEC-045, ADR-023), and VER-039 lists every shown timing. Q-211 lets the building team add single marker words but says nothing about multi-word forms. The lead may judge whether komy should hear this as part of RISK-003's plain-words reach.
- **Earlier observations still apply,** as design-021 to design-025 list them.

**Items for the lead, not design defects.** These are unchanged from design-025. Before design approval:
- komy answers Q-197 by approving or changing the ADR-004 (4) wording. The initiative MANIFEST still shows it open.
- komy, as risk-owner, accepts the RISK-003 and RISK-012 rows in their pass-025 design wording. The MANIFEST acceptance (user-turn:2026-12-18/Accept both) covers the wording in requirements v035.
- komy approves the two drawing lines named in 04 "Readiness for design review", unless the lead finds his record elsewhere.

This review approves nothing and accepts no risk.

## Findings

### F-080 - [low] The design does not say whether upper and lower case count as the same for the count and share markers, so a capitalised "Every" or "Kila" at the start of a sentence may not withhold
- Where: `adr/ADR-004.md` Decision (3.3) (b) (the marker set "a", "an", "another", "every", "each", "per", "kila", and "of" after the ordinal). Compare (3.2) (entries "matched as whole words in any case") and (3.4) (trigger entries "upper and lower case alike"). The ordinal words of (3.3) and the number read of (3.5) are also silent on case.
- Problem: The ADR states the case rule for every reviewed list, both those that let words through and those that withhold. It states no case rule for the fixed marker set. v027 now defines "directly" precisely (spaces, tabs or a single line break), which makes the missing case rule stand out more. A builder reading the ADR literally can match markers by exact case. Then "Every second week, clean the drinkers." or "Kila wiki ya pili, safisha vyombo." would not be marked under (b). The ordinal would reach the timing test, and with an approved time word and no trigger it would be shown. Sentence starts are where "Every", "Each", "A", "Another" and "Kila" are most often written with a capital. Every marker fixture in the candidate has a lower-case marker: "Clean the drinkers every" / "second week.", "Safisha vyombo kila" / "wiki ya pili.", "Sell every sixth week" and "Uza mayai kila mwezi wa tano". So neither the NFR-006 set nor VER-003 would catch an exact-case build.
- Why it matters: The mistake would go in the unsafe direction. A "how often" ordinal that Q-199 says must be withheld would reach farmers as an unchecked timing. VER-039 would list it as an ordinary shown timing, not as a Q-199 slip, so the error would be hard to see. NFR-006's 100 per cent bad-text goal would look met while the rule had a gap. It is low because DEC-045 keeps the instructions free of ordinals, so such a text needs a Claude slip and an approved time word.
- Requested change: State that markers, like the list entries, match whole words in either case. Consider saying the same once for ordinal words and the number read, so the whole of (3) has one stated case rule. In the NFR-006 set and VER-003, add a bad text per language with a capitalised marker at the start of a sentence (for example "Every second week, clean the drinkers." and "Kila wiki ya pili, safisha vyombo."), withheld under (b) once the time word is approved.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v027. |
| F-002 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v027. |
| F-003 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v027. |
| F-004 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v027. |
| F-005 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v027. |
| F-006 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v027. |
| F-007 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v027. |
| F-008 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v027. |
| F-009 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v027. |
| F-010 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v027. |
| F-011 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v027. |
| F-012 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v027. |
| F-013 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v027. |
| F-014 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v027. |
| F-015 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-016 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-017 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-018 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-019 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v027. |
| F-020 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v027. |
| F-021 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v027. |
| F-022 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v027. |
| F-023 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v027. |
| F-024 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v027. |
| F-025 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v027. |
| F-026 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v027. |
| F-027 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v027. |
| F-028 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v027. |
| F-029 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-030 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-031 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-032 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-033 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-034 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-035 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-036 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-037 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v027. |
| F-038 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v027. |
| F-039 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v027. |
| F-040 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v027. |
| F-041 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v027. |
| F-042 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v027. |
| F-043 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v027. |
| F-044 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v027. |
| F-045 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v027. |
| F-046 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v027. |
| F-047 | 008 | fixed | Closed in pass 009, as design-021 records; not reopened by v027. |
| F-048 | 008 | fixed | Closed in pass 009, as design-021 records; not reopened by v027. |
| F-049 | 008 | fixed | Closed in pass 009, as design-021 records; not reopened by v027. |
| F-050 | 009 | withdrawn | As closed in design-010 to design-025; not reopened by v027. |
| F-051 | 009 | withdrawn | As closed in design-010 to design-025; not reopened by v027. |
| F-052 | 009 | withdrawn | As closed in design-010 to design-025; not reopened by v027. |
| F-053 | 010 | fixed | ADR-014 and ADR-021 byte-identical in v027. Not reopened. |
| F-054 | 010 | fixed | ADR-021 byte-identical in v027. Not reopened. |
| F-055 | 010 | fixed | ADR-017 byte-identical in v027. Not reopened. |
| F-056 | 010 | fixed | ADR-019 byte-identical in v027. Not reopened. |
| F-057 | 010 | fixed | ADR-020 byte-identical in v027. Not reopened. |
| F-058 | 010 | fixed | ADR-022 byte-identical in v027. Not reopened. |
| F-059 | 010 | fixed | ADR-021 byte-identical in v027. Not reopened. |
| F-060 | 010 | fixed | ADR-020 byte-identical in v027. Not reopened. |
| F-061 | 010 | fixed | ADR-020 byte-identical in v027. Not reopened. |
| F-062 | 010 | fixed | ADR-023 byte-identical in v027. Not reopened. |
| F-063 | 011 | fixed | ADR-007 and ADR-019 byte-identical in v027. Not reopened. |
| F-064 | 011 | fixed | ADR-019 and ADR-020 byte-identical in v027. Not reopened. |
| F-065 | 011 | fixed | ADR-007 and ADR-019 byte-identical in v027. Not reopened. |
| F-066 | 011 | fixed | ADR-021 byte-identical in v027. Not reopened. |
| F-067 | 011 | fixed | ADR-020 byte-identical in v027. Not reopened. |
| F-068 | 011 | fixed | ADR-014 byte-identical in v027; 04 changed only for the design-025 rework. Not reopened. |
| F-069 | 012 | fixed | ADR-007 and ADR-012 byte-identical in v027. Not reopened. |
| F-070 | 012 | fixed | ADR-019 byte-identical in v027. Not reopened. |
| F-071 | 013 | fixed | ADR-007 and ADR-012 byte-identical in v027. Not reopened. |
| F-072 | 016 | fixed | ADR-004 "Outcome and reasons" still returns the first reason that applies, in a stated order, with the check stopping there; the reorder of the lone-value reason keeps that. Not reopened. |
| F-073 | 018 | fixed | ADR-011 byte-identical in v027. Not reopened. |
| F-074 | 019 | fixed | ADR-011 and ADR-003 byte-identical in v027. Not reopened. |
| F-075 | 022 | fixed | ADR-018 byte-identical in v027; 04 "Rollback" not in the pass-027 change list. Not reopened. |
| F-076 | 024 | fixed | ADR-004 (3.3) (b) still lets a single line break inside the sentence sit between a marker and its ordinal (or time word), read as a space; the two-line bad texts per language remain in the NFR-006 set and VER-003. |
| F-077 | 024 | fixed | ADR-004 "Outcome and reasons" and 04 "Deployment" still give one reason per v035 VER-039 category in one order, now with the lone-value reason last in both. |
| F-078 | 024 | fixed | ADR-004 (3.2) unchanged in substance: entries are removed for the ordinal judgement and number read only, leaving a word gap; every other rule reads the reply's own words. The deleted "marker match" clause was redundant, as design-025 observed. |
| F-079 | 025 | fixed | ADR-004 (3.3) (b): a marker withholds only when directly next to the ordinal (in Swahili, "kila" directly before the time word; "of" directly after the ordinal), "directly" defined as spaces, tabs or a single line break inside the sentence; a marker elsewhere does not mark it; good and bad pairs per language are in the NFR-006 set and VER-003. Case handling of the markers is a new matter (F-080). |
