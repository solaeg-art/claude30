# Review - design pass 024

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: design
Pass: 024
Reviewer-role: architecture-reviewer
Fresh-context: yes
Candidate: baselines/design/v025
Candidate-hash: sha256:c38f5c344f98314d6a59fedac1ea68b1c4e7cec50f8a5d216783ddfac237a7c8
Inputs: .discovery/I-002/baselines/design/v025/ (MANIFEST.md in full, compared line by line with the v024 MANIFEST.md; adr/ADR-004 in full, compared with v024's ADR-004 in full; adr/ADR-023 and adr/ADR-006 in full; decisions/DEC-045 and DEC-033 in full; 03-options.md "Gate 3 check against requirements v035" in full; 05-data-and-risk.md lines 385-421 plus searches for "pass 025", "v035", "approval reference" and "open gate"; 04-system-design.md lines 1-60, 270-339, 380, 484-485, 510-539, 1499-1568, 1893-1931, 2069-2101, plus searches for the impact-set trace rows, "time-word", "trigger list", "Q-197", "Q-211", "Q-212", "VER-039 run", "same line", "line break", "one category", "lone case" and the F-075 anchors); requirements v035 (MANIFEST.md header; 02-requirements.md FR-003, NFR-006, RISK-003, RISK-012, VER-003, VER-039 in full); for comparison, requirements v029 VER-039 Method; .discovery/I-002/MANIFEST.md rows for Q-197, Q-211, Q-212, DEC-033, DEC-045, RISK-003, RISK-012, the requirements v035 approval and the state log of 2026-12-18; .discovery/_toolkit/roles/architecture-reviewer.md; .claude/agents/pex-architecture-reviewer.md; .discovery/_toolkit/SYSTEM.md; .discovery/_toolkit/templates/initiative/REVIEW.md; CLAUDE.md; .discovery/I-002/reviews/design-022.md (summary and F-075) and design-023.md in full. I copied the Candidate-hash from the lead's dispatch and the initiative MANIFEST.md. I had no shell, so I could not recompute it. The v025 MANIFEST.md names its previous version as v024 sha256:aa9753fd..., which matches design-023's Candidate-hash.
Verdict: CHANGES_REQUESTED
Residual-risks: none accepted by this review. The acceptances listed below under "Items for the lead" are still outstanding.

## Summary for the lead

**What v025 is.** The Gate 4 rework for approved requirements v035. v035 brings komy's new rule for ordinals: approved time words, approved ordinal phrases, a trigger list in four groups, the one-line rule, and the Q-197 safe-phrase exception. The rework also builds DEC-045 (decided, Option A), Q-211 and Q-212.

**What changed, v024 to v025 (by the manifest fingerprints).**
- **Changed:** `03`, `04`, `05`, ADR-004, ADR-006, ADR-023 and DEC-033 (now marked superseded).
- **Added:** DEC-045.
- **Unchanged:** every other ADR, decision and evidence record is byte-identical.
- **Parent requirements:** v029 became v035.

**What is right.**
- **Decisions are recorded, not made quietly.** Gate 3 found that DEC-033's main choice still fits but its record no longer does. DEC-045 sets out the real new choice: what Claude is told about ordinals. It has two options plus defer, and komy decided it as architect with a receipt (Record 2, user-turn:2026-12-18/Option A (Recommended)). DEC-033 carries a superseded record. Q-211 (product-owner) and Q-212 (risk-owner) are answered in the initiative MANIFEST with receipts. Q-197 is still open and non-blocking. The design writes the wording and says komy answers Q-197 when he approves the design. That is honest, and it leaves no gap.
- **The ADR-004 rule follows FR-003 closely.** It decides an ordinal by asking these questions in turn:
  - Is it written with figures, or does a count or share marker come before it? If so, it is withheld as (b).
  - Otherwise, is it next to an approved time word? If not, it is withheld as (a).
  - If it is, is the trigger gate closed (e), is there a laying-end word (d), or is there a health, money or restocking word or a money slot (c)?

  I checked every FR-003 example against this order. All of them land on the side FR-003 gives, "Buy the second bag of feed in the third week" included (it is withheld under (a)). Other parts also match FR-003:
  - Sentence splitting, with approved short forms.
  - A line break read as a space for trigger and laying-end words only.
  - Whole-word and word-part matching.
  - The gate per language, re-read at every check.
  - Any money slot making a money sentence, through the money mark on each slot.
  - Lists that start empty and need komy's approval reference for each entry.
- **The safe-phrase exception (ADR-004 (4))** is limited to the promise search. It says plainly that every other rule reads the same words, and it keeps the "No profit is guaranteed, but you will earn ..." case. This matches FR-003 and Q-197's subject.
- **Instructions (ADR-023 (2), ADR-006)** follow DEC-045 Option A, and "Delegated to implementation" keeps "no ordinal in any sense" as a limit.
- **Risk rows.** The RISK-003 and RISK-012 rows now follow v035. They are honestly marked for komy's re-acceptance, because their treatment changed after his acceptance of the v035 requirement nodes. TB-9 and the new failure-mode row cover a list entry filed without approval and a gate opened wrongly.
- **Operability.** Each list has a fingerprint. Any list change reruns NFR-006, and also VER-039 before launch. The VER-039 report gets the list fingerprints. VER-003 proves the gate, word parts, line-break rules, short forms and money slots against a made-up test list before any real entry exists.
- **Earlier fixes hold.** The F-075 runbook placement is still in 04 "Rollback". ADR-018 and ADR-014 are byte-identical. ADR-023 (6) and ADR-004's reason order (design-016 F-072) are kept.

**Three new findings, F-076 to F-078.** Details below.
- **F-076 (medium).** The count and share markers only work "on the same line". A line break between "every" or "kila" and an ordinal timing therefore lets a "how often" ordinal through, which FR-003 requires to be withheld.
- **F-077 (medium).** The refusal reasons the design returns do not give the categories that v035 VER-039 now names for the listed-word rules.
- **F-078 (low).** "Taken out of the text before any reading" leaves unstated whether the trigger list and the (4) word lists still see the words of allow-list and ordinal-phrase entries.

**Observations (not defects):**
- **Section end.** ADR-004 (3.1) also ends a sentence at the end of a named section. FR-003 says "the end of the text". The check works per section, so this is a reasonable reading. The slicer may want to say that a trigger in one section never reaches a timing in another.
- **Stale readiness wording.** "Readiness for design review" still opens with "every finding of design-010 to design-013" and "built against approved requirements v029". The pass-025 paragraph and the header's "read v035 for the impact set" make the intent clear.
- **Who approves list entries.** The "Reviewed word lists" contract row says product-owner approves entries, with risk-owner for the trigger groups. FR-003 says only "komy". komy holds both capacities, so nothing changes in practice. The lead may want the capacity confirmed when the first entries are offered.
- **Earlier observations still apply,** as design-021 to design-023 list them.

**Items for the lead, not design defects.** Before design approval:
- komy answers Q-197 by approving or changing the ADR-004 (4) wording;
- komy, as risk-owner, accepts the RISK-003 and RISK-012 rows in their pass-025 wording;
- the acceptances and evidence that design-021 to design-023 list are still outstanding (the SPIKE-013 measured evidence for ADR-011 (6), komy's approval of the three new wording lines, and RISK-018, RISK-001 and RISK-227 in their stated wordings), unless the initiative MANIFEST already records them.

This review approves nothing and accepts no risk.

## Findings

### F-076 - [medium] A line break between a count marker and an ordinal timing lets a "how often" ordinal through
- Where: `adr/ADR-004.md` Decision (3.3) (b) ("standing after a fixed count or share marker on the same line"); 04 "How the decisions and observations land" (Q-211 row).
- Problem: FR-003 (iii) and Q-199 require that an ordinal carrying an amount or a count is withheld even next to a time word, for example "every second day" and "kila wiki ya pili". ADR-004 applies the markers only on the same line as the ordinal (in Swahili, as the time word). Two examples show the effect:
  - "Clean the drinkers every" followed by "second week." on the next line: "second week" passes the timing test, because it is on one line. "every" is on the line before, so (b) does not apply. With no trigger word in the sentence, the timing is shown.
  - "Safisha vyombo kila" followed by "wiki ya pili." on the next line: the same thing happens.

  The same applies to "each", "per", "another" and to "a"/"an" before a timing ("wait a / second week"). Q-211 fixed the marker set but said nothing about lines, so the same-line limit is the design's own choice. It also runs against the design's own principle: lists that let words through match within one line (Q-202), while matches that withhold read a single line break as a space (Q-207 (1), ADR-004 (3.1), (3.4)), precisely so that a line break cannot hide them. The markers only ever withhold (Q-211), so they belong with the second kind.
- Why it matters: A "how often" or count ordinal reaches the farmer unchecked against the tables. Q-199 records that komy chose to keep these withheld, and this gap was not stated or accepted under Q-208. None of the NFR-006 bad texts or VER-003 cases puts a line break between marker and ordinal, so the build would not catch it.
- Requested change: Make the count and share markers (and "of" after an ordinal) apply across a single line break within the sentence, as trigger and laying-end words do. Alternatively, state the gap as residual so the risk-owner can accept it. Add a bad text per language with the marker and the ordinal timing on two lines to the NFR-006 set and VER-003.

### F-077 - [medium] The refusal reasons do not give v035 VER-039's categories for the listed-word rules
- Where: `adr/ADR-004.md` "Outcome and reasons" ("a listed word or phrase (4), a promise next to a safe phrase included"); 04 "Deployment", the VER-039 run ("each refusal's reason in ADR-004's order"); 04 "Changes in pass 025", VER-039 row.
- Problem: v029 VER-039 asked for four reasons. v035 VER-039 asks for "one category for each FR-003 refusal rule", and names these besides layout, slot, number, ordinal (a) to (e) and line break:
  - a promise of profit, income or price, including one next to a safe phrase;
  - a single money figure or lone case value;
  - a payback, dip, restock, profit-start or laying-period claim;
  - structural detail;
  - siting distance;
  - warmth method;
  - medicine, vaccine product, dose, schedule or diagnosis;
  - a banned payment or messaging-app term.

  The design still returns one reason, "a listed word or phrase (4)", for all of the listed-word ones. The pass-025 VER-039 change adds only the ordinal sub-reasons, the neighbouring word and the shown-timing count. The design also does not say where "a single money figure or lone case value" falls. Under slots it may be impossible by construction, or it may be the number reason (3.5).
- Why it matters: VER-039's report is what komy reads before deciding on launch (LP-P5, Q-186). Without these categories he cannot see which list (for example medicine words or promise phrases) causes the refusals (RISK-012), and the run would not meet its approved method.
- Requested change: Have the check return, for a (4) refusal, which rule or list refused it, in the VER-039 categories. State how a single money figure or lone case value is reported, or that it cannot arise. Carry this into the VER-039 run in "Deployment".

### F-078 - [low] Which rules still see the words of allow-list and ordinal-phrase entries is not stated
- Where: `adr/ADR-004.md` Decision (3.2) ("taken out of the text before any reading"), compared with (4)'s safe-phrase paragraph.
- Problem: For safe phrases, ADR-004 says plainly that only the promise search sets them aside, and every other rule, the trigger list included, reads the same words. For allow-list and ordinal-phrase entries it says they are removed "before any reading". Read literally, this means three things:
  - the trigger and laying-end match (3.4) does not see their words;
  - the (4) word lists (medicine, dose, diagnosis, banned terms and so on) do not see them;
  - nothing says whether the removed span leaves a word gap. Without a gap, words on either side of it would join for the timing test's "spaces or tabs only".

  No proposed entry holds a trigger or a listed term today, but the lists grow entry by entry. A future entry with a health or money word in it ("first dose") would hide that word from the health-tips rule. FR-003 requires that rule to cover the whole text.
- Why it matters: The behaviour is a contract, because it decides what an approved entry can let through. Without a stated rule, the building team decides it.
- Requested change: State that allow-list and ordinal-phrase entries are taken out for the number and ordinal read only, and that the trigger, laying-end and (4) lists read their words. If the design intends otherwise, say so with the reason. State that a removed entry leaves a word gap, as a slot does.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v025. |
| F-002 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v025. |
| F-003 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v025. |
| F-004 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v025. |
| F-005 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v025. |
| F-006 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v025. |
| F-007 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v025. |
| F-008 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v025. |
| F-009 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v025. |
| F-010 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v025. |
| F-011 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v025. |
| F-012 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v025. |
| F-013 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v025. |
| F-014 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v025. |
| F-015 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-016 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-017 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-018 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-019 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v025. |
| F-020 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v025. |
| F-021 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v025. |
| F-022 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v025. |
| F-023 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v025. |
| F-024 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v025. |
| F-025 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v025. |
| F-026 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v025. |
| F-027 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v025. |
| F-028 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v025. |
| F-029 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-030 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-031 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-032 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-033 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-034 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-035 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-036 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-037 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v025. |
| F-038 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v025. |
| F-039 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v025. |
| F-040 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v025. |
| F-041 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v025. |
| F-042 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v025. |
| F-043 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v025. |
| F-044 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v025. |
| F-045 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v025. |
| F-046 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v025. |
| F-047 | 008 | fixed | Closed in pass 009, as design-021 records; not reopened by v025. |
| F-048 | 008 | fixed | Closed in pass 009, as design-021 records; not reopened by v025. |
| F-049 | 008 | fixed | Closed in pass 009, as design-021 records; not reopened by v025. |
| F-050 | 009 | withdrawn | As closed in design-010 to design-023; not reopened by v025. |
| F-051 | 009 | withdrawn | As closed in design-010 to design-023; not reopened by v025. |
| F-052 | 009 | withdrawn | As closed in design-010 to design-023; not reopened by v025. |
| F-053 | 010 | fixed | ADR-014 and ADR-021 byte-identical in v025. Not reopened. |
| F-054 | 010 | fixed | ADR-021 byte-identical in v025. Not reopened. |
| F-055 | 010 | fixed | ADR-017 byte-identical in v025. Not reopened. |
| F-056 | 010 | fixed | ADR-019 byte-identical in v025. Not reopened. |
| F-057 | 010 | fixed | ADR-020 byte-identical in v025. Not reopened. |
| F-058 | 010 | fixed | ADR-022 byte-identical in v025. Not reopened. |
| F-059 | 010 | fixed | ADR-021 byte-identical in v025. Not reopened. |
| F-060 | 010 | fixed | ADR-020 byte-identical in v025. Not reopened. |
| F-061 | 010 | fixed | ADR-020 byte-identical in v025. Not reopened. |
| F-062 | 010 | fixed | ADR-023 changed in (2) and its governing decision only; (6), the retired guard replaced by the build's pinned VER-214 lines, is unchanged. Not reopened. |
| F-063 | 011 | fixed | ADR-007 and ADR-019 byte-identical in v025. Not reopened. |
| F-064 | 011 | fixed | ADR-019 and ADR-020 byte-identical in v025. Not reopened. |
| F-065 | 011 | fixed | ADR-007 and ADR-019 byte-identical in v025. Not reopened. |
| F-066 | 011 | fixed | ADR-021 byte-identical in v025. Not reopened. |
| F-067 | 011 | fixed | ADR-020 byte-identical in v025. Not reopened. |
| F-068 | 011 | fixed | ADR-014 byte-identical in v025; 04 changed only in the impact set. Not reopened. |
| F-069 | 012 | fixed | ADR-007 and ADR-012 byte-identical in v025. Not reopened. |
| F-070 | 012 | fixed | ADR-019 byte-identical in v025. Not reopened. |
| F-071 | 013 | fixed | ADR-007 and ADR-012 byte-identical in v025. Not reopened. |
| F-072 | 016 | fixed | ADR-004 changed, but "Outcome and reasons" still returns the first reason that applies, in a stated order, with the check stopping there (design-016 F-072). The missing VER-039 categories are a new matter (F-077). Not reopened. |
| F-073 | 018 | fixed | ADR-011 byte-identical in v025. Not reopened. |
| F-074 | 019 | fixed | ADR-011 and ADR-003 byte-identical in v025. Not reopened. |
| F-075 | 022 | fixed | ADR-018 byte-identical in v025; 04 "Rollback" still places the one planner block before step 5's line, with its first line turning the switch off or confirming it off. Not reopened. |
