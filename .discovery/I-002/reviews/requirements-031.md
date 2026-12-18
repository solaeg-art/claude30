# Review - requirements pass 031

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: requirements
Pass: 031
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/requirements/v032
Candidate-hash: sha256:7c10b7e0d387173f968317775fa3883548a3cbc0b0a0ebc29af2cbb18b127cd9
Inputs: .discovery/I-002/baselines/requirements/v032/, compared with v031, which pass 030 reviewed.

How I found what changed:
- I compared the per-file SHA-256 tables of the v032 and v031 MANIFEST.md files. Only artifacts/02-requirements.md differs. The brief, the stakeholder map, the decisions and all evidence files are byte for byte as in v031.
- Inside 02-requirements.md I used the twentieth-pass note and its change-table row as the list of changed places, and read each of them in v032.

What I read in v032:
- the twentieth-pass note and change-table row;
- FR-003 (Statement, Source, Acceptance-oracle, Open-questions), NFR-006 (Scenario, Measure), VER-003, VER-039;
- RISK-003, RISK-007, RISK-012, RISK-016;
- "Kinds of number in a plan" (opening paragraph), "Approval preconditions" points 4 to 6;
- "Open questions": the twentieth-pass table and PQ-206 to PQ-208, and the nineteenth-pass table.

Other inputs:
- .discovery/_toolkit/roles/independent-challenger.md and .claude/agents/pex-independent-challenger.md;
- the project CLAUDE.md and .discovery/_toolkit/SYSTEM.md;
- requirements-030.md in full, which carries the closure of every earlier finding;
- from .discovery/I-002/MANIFEST.md: the Latest-handoff line and the Questions rows Q-187 and Q-204 to Q-208.

The dispatch gave no drafts and no author reasoning. I did not open drafts/, design files, task files or evidence reports outside the bundle. I have no shell, so I did not recompute the aggregate hash. The hash above matches the dispatch and the MANIFEST.md Latest-handoff line.
Verdict: CHANGES_REQUESTED
Residual-risks: none

## Summary
The twentieth pass deals with all four findings of pass 030:
- Q-204 to Q-208 are recorded as answered, with receipts that match MANIFEST.md, and no blocking question is left open;
- FR-003 now gives the sentence rule, the matching rule and the starting state, and time words only start working once all four groups have entries;
- money slots count as money;
- FR-003, RISK-003 and point 5 say plainly what still passes.

F-097 to F-100 are closed. Three smaller gaps remain. Each is about what komy is actually agreeing to when he approves list entries:
- **F-101 (medium):** English entries match whole words only (Q-207 keeps word parts for Swahili). The example words FR-003 offers komy as the first entries therefore miss the most common English forms ("vaccination", "vaccinated", "prices", "costs", "paid"). Inside FR-003 the examples also disagree on whether "chanja" and "lipa" are offered as whole words or as word parts.
- **F-102 (low):** komy answered "any money slot" (Q-206). FR-003 instead lists the money slots in brackets and leaves out the farmer's typed budget, so a reader cannot tell whether the list is complete.
- **F-103 (low):** an unlisted short form such as "etc." ends a sentence and can cut a listed trigger off from its timing. This leak is not named in "What still passes", and it is not covered by the reach komy accepted in Q-208.

## Findings

### F-101 - [medium] The example trigger words offered as komy's first entries miss the common English forms, and FR-003 disagrees with itself on whether "chanja" and "lipa" are whole words or word parts
- Where: artifacts/02-requirements.md:
  - FR-003 Statement: the three groups' example words ("vaccine, vaccinate, medicine, dewormer, antibiotic, dose; chanjo, chanja, dawa, dozi"; "KES, shillings, money, price, cost, profit, income, earn, pay, loan; ... lipa, mkopo");
  - Q-207 (2), where an English entry "is a whole word" and the word-part examples are "-taga", "-chanj" and "-lip";
  - Q-207 (3): "the example words above offered to komy as its first proposed entries";
  - NFR-006 Scenario and Measure; VER-003.
  
  MANIFEST.md Q-207 says word-part entries "match inside Swahili words".
- Problem:
  - Under Q-207, every English form needs its own entry. The candidate states that rule. But the first entries it offers komy are exactly the example words, and those miss the forms Claude is most likely to write. With "week" approved and only the offered entries listed, all of these pass under (i):
    - "Plan the vaccination in the second week";
    - "Get the chicks vaccinated in the second week";
    - "Give the medicines in the first week";
    - "Sell when prices are best in the fourth week".
  - None of these is the "worded without a listed word" case komy was shown in PQ-208. Each holds a plain inflected form of a listed word.
  - The NFR-006 test set has no English inflected fixture on either side, so nothing shows komy or the tester what the whole-word rule does in English.
  - The Swahili examples disagree. The health group offers "chanja" and the money group offers "lipa", both as plain words. Q-207 (2) gives "-chanj" and "-lip" as word-part entries. The NFR-006 Measure requires "Wachanje vifaranga wiki ya pili" to be caught "by a word-part entry". If "chanja" is offered as a whole word, as the group list reads, that fixture is shown, not withheld.
  - "-lip" as a word part matching anywhere inside a word also catches common forms that have nothing to do with money, such as "alipofika" and "alipo". That adds refusals (RISK-012) that nobody has pointed out to komy.
- Why it matters:
  - The four-group gate (Q-207 (3)) is komy's protection against health and money timings leaking, and it opens after one entry per group. If he approves the offered list as written, the vaccination timings RISK-007 rests on can still pass in English.
  - Q-207 left the entries to komy. He can only choose well if the offered entries, and what they miss, are shown to him plainly.
- Requested change:
  - Give the offered first entries as one list per language, marking each entry as whole word or word part, and make the group examples and the Q-207 (2) examples agree.
  - Either add the common English forms (plural, -ed, -ing, -ion) of each offered English word, or tell komy plainly, in FR-003 and the approval brief (point 6), that each English form needs its own entry.
  - Add English inflected fixtures to NFR-006 and VER-003: a bad text caught by a listed form, and a stated-reach example for an unlisted form.
  - Name the refusal cost of broad Swahili word parts such as "-lip" in point 6 (RISK-012).

### F-102 - [low] FR-003 lists the money slots in brackets, while komy answered "any money slot", and the farmer's typed budget slot is not among them
- Where: artifacts/02-requirements.md FR-003 Statement ("a slot the planner fills with money or with a money month (a price, cost, income, profit, payback, restock or money-still-needed slot)"). FR-003 Acceptance-oracle ("the farmer's own answer repeated back (his typed budget included)" fills a slot). MANIFEST.md Q-206 ("Recommended: yes, any money slot"). The twentieth-pass answered table ("a sentence holding any money slot counts as a money sentence").
- Problem:
  - The bracketed list reads as complete. It does not include the slot that repeats the farmer's typed budget, nor the month in a profit label ("from about month 6").
  - So it is unstated whether "With [budget slot] you can buy your chicks in the second month" is withheld, as "any money slot" says, or shown, as the list says.
- Why it matters:
  - The builder decides which slots are marked as money slots, and the tester cannot settle the oracle.
  - komy's answer was the wider one.
- Requested change:
  - Say that the list is examples and that every slot filled with money or a money month counts. Name the typed budget slot and the profit-label month either way.
  - Add one fixture with the budget slot.

### F-103 - [low] An unlisted short form ends a sentence and can cut a listed trigger off from its timing. This leak is not named among what still passes
- Where: artifacts/02-requirements.md FR-003 Statement:
  - Q-207 (1): a full stop followed by a space ends a sentence; "a full stop inside a short form komy approves on the same list ('e.g.', 'i.e.', 'k.m.') does not end a sentence";
  - Q-207 (3): the four-group starting state;
  - "What still passes (stated plainly)".
  
  RISK-003 Treatment. Point 5.
- Problem:
  - Until komy lists a short form, it ends a sentence. Take "Buy the feed and vaccines etc. in the second week", or "Chanja (k.m. dhidi ya Newcastle) wiki ya pili" before "k.m." is listed. Either is split into two sentences: one with the trigger, one with the ordinal timing. The timing then passes under (i).
  - The four-group gate does not require any short form, so time words can start working before any short form is approved.
  - This is not the case komy accepted in Q-208. That case was timings "worded without a listed word", and these sentences hold a listed word.
- Why it matters:
  - "What still passes", RISK-003 and point 5 tell komy that the withholding reaches as far as the trigger list does. Here the list does reach the sentence, but the sentence rule cuts it off. That gap is not shown to him.
- Requested change:
  - Either make the short forms part of the offered first entries, with their approval before time words work, or name this leak in "What still passes", RISK-003 and point 5.
  - Add a fixture.
  - If the choice is not covered by Q-207, put it to komy.

## Observations (not findings)
- **The "three groups" wording.** FR-003 introduces the trigger list "in three groups" and the laying-end words separately "from the same reviewed list", then gates on "four groups". It reads correctly, but one sentence naming the four groups would remove the hesitation.
- **Whether the four-group gate is checked only once.** If komy later removes the last entry of a group, it is not said whether time words stop working again. A Gate 6 fixture can settle this.
- **Headings followed by a blank line.** A heading such as "Vaccination" followed by a blank line ends its sentence, so a timing in the next paragraph passes. This falls within the reach komy accepted in Q-208. It is worth showing in the VER-039 marking.
- **Still standing from earlier passes:**
  - VER-039 reruns only for changes "made before launch", while NFR-006 reruns after any list entry, before and after launch;
  - VER-039's "the event the sentence names" is the tester's judgement;
  - DEC-033 against Q-184 (reading (67) (f));
  - the stale MANIFEST.md Q-187 row;
  - Q-194.
- **RISK-007 and RISK-016.** Point 5 leaves rewording them to the lead and komy, as F-100 asked. F-101 bears on that choice for RISK-007.
- **This verdict approves nothing.** komy decides on the exact hash. The acceptance of RISK-003 and RISK-012 (and of RISK-007 or RISK-016, if the lead puts them to him again) is his.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Not affected. |
| F-002 | 001 | fixed | Not affected. |
| F-003 | 001 | fixed | Not affected. |
| F-004 | 001 | fixed | Not affected. |
| F-005 | 001 | fixed | Not affected. |
| F-006 | 001 | fixed | Not affected. |
| F-007 | 001 | fixed | Not affected. |
| F-008 | 001 | fixed | Q-204 to Q-208 are now recorded as answered in the candidate, matching MANIFEST.md. |
| F-009 | 001 | fixed | Not affected. |
| F-010 | 001 | fixed | Not affected. |
| F-011 | 001 | fixed | Not affected. |
| F-012 | 001 | fixed | Not affected. |
| F-013 | 001 | fixed | Not affected. |
| F-014 | 001 | fixed | Not affected. |
| F-015 | 002 | fixed | Not affected. |
| F-016 | 002 | fixed | Not affected. |
| F-017 | 002 | fixed | Not affected. |
| F-018 | 002 | fixed | Not affected. |
| F-019 | 002 | fixed | Not affected. |
| F-020 | 002 | fixed | Not affected. |
| F-021 | 002 | fixed | Not affected. |
| F-022 | 002 | fixed | Not affected. |
| F-023 | 003 | fixed | Not affected. |
| F-024 | 003 | fixed | Not affected. |
| F-025 | 005 | fixed | Not affected. |
| F-026 | 005 | fixed | Not affected. |
| F-027 | 005 | fixed | Not affected. |
| F-028 | 005 | fixed | Not affected. |
| F-029 | 005 | fixed | Not affected. |
| F-030 | 007 | fixed | Not affected. |
| F-031 | 007 | fixed | Not affected. |
| F-032 | 007 | fixed | Not affected. |
| F-033 | 007 | fixed | Not affected. |
| F-034 | 008 | fixed | Not affected. |
| F-035 | 008 | fixed | Not affected. |
| F-036 | 008 | fixed | Not affected. |
| F-037 | 008 | fixed | Not affected. |
| F-038 | 009 | fixed | Not affected. |
| F-039 | 009 | fixed | Not affected. |
| F-040 | 009 | fixed | Not affected. |
| F-041 | 010 | fixed | Not affected. |
| F-042 | 011 | fixed | Not affected. |
| F-043 | 011 | fixed | Not affected. |
| F-044 | 011 | fixed | Not affected. |
| F-045 | 013 | fixed | Not affected. |
| F-046 | 013 | fixed | Not affected. |
| F-047 | 013 | fixed | Not affected. |
| F-048 | 013 | fixed | Not affected. |
| F-049 | 013 | fixed | Not affected. |
| F-050 | 013 | fixed | Not affected. |
| F-051 | 014 | withdrawn | Lapsed, as recorded in pass 015. |
| F-052 | 014 | withdrawn | Lapsed, as recorded in pass 015. |
| F-053 | 014 | fixed | Not affected. |
| F-054 | 015 | fixed | Not affected. |
| F-055 | 015 | fixed | Not affected. |
| F-056 | 015 | fixed | Not affected. |
| F-057 | 015 | fixed | Not affected. |
| F-058 | 015 | fixed | Not affected. |
| F-059 | 015 | fixed | Not affected. |
| F-060 | 015 | fixed | Not affected. |
| F-061 | 015 | fixed | Still fixed. Point 5 lists RISK-003 and RISK-012 for acceptance again and says plainly what RISK-007 and RISK-016 now rest on. |
| F-062 | 015 | fixed | Not affected. |
| F-063 | 015 | fixed | Not affected. |
| F-064 | 015 | fixed | Not affected. |
| F-065 | 015 | fixed | Not affected. |
| F-066 | 015 | fixed | Not affected. |
| F-067 | 016 | fixed | Not affected. |
| F-068 | 016 | fixed | Not affected. |
| F-069 | 016 | fixed | Not affected. |
| F-070 | 016 | fixed | Not affected. |
| F-071 | 016 | fixed | Not affected. |
| F-072 | 016 | fixed | Not affected. |
| F-073 | 017 | fixed | Not affected. |
| F-074 | 017 | fixed | Not affected. |
| F-075 | 017 | fixed | Not affected. |
| F-076 | 017 | fixed | Not affected. |
| F-077 | 018 | fixed | The laying-period rule now reaches ordinal timings only through laying-end words, stated plainly (Q-205, Q-208). |
| F-078 | 018 | fixed | Not affected. |
| F-079 | 019 | fixed | Not affected. |
| F-080 | 020 | fixed | Not affected. |
| F-081 | 020 | fixed | Not affected. |
| F-082 | 022 | fixed | Not affected. |
| F-083 | 023 | fixed | Not affected. |
| F-084 | 023 | fixed | Not affected. |
| F-085 | 026 | fixed | Not affected. |
| F-086 | 026 | fixed | Superseded by Q-184's re-answer, as recorded in pass 029. |
| F-087 | 027 | fixed | Superseded by Q-185 and Q-201, as recorded in pass 029. |
| F-088 | 027 | fixed | Not affected. |
| F-089 | 027 | fixed | Not affected. |
| F-090 | 028 | withdrawn | Restated as F-096 in pass 029, which is fixed. |
| F-091 | 028 | withdrawn | Restated as F-095 in pass 029, which is fixed. |
| F-092 | 029 | fixed | Not affected beyond F-101 and F-103. |
| F-093 | 029 | fixed | Not affected. |
| F-094 | 029 | fixed | VER-039 now also marks shown timings that the tester reads as about health, money or the end of laying (Q-208). |
| F-095 | 029 | fixed | VER-039 adds category (e) and money slots under (c). |
| F-096 | 029 | fixed | Not affected. |
| F-097 | 030 | fixed | Point 4 is Met; Q-204 to Q-208 are answered, with receipts that match MANIFEST.md, in FR-003 Source, Statement and Open-questions, "Kinds of number", RISK-003, points 4 and 5 and the answered tables. No blocking question is open. |
| F-098 | 030 | fixed | FR-003 states the sentence end (a single line break counts as a space), whole-word matching in any case, Swahili word-part entries, an empty starting list, and the four-group gate before any time word works (Q-207). The Swahili laying-end example is now "-taga hadi". There are fixtures for inflected forms, split lines and whole-word misses. English forms and the inconsistent Swahili examples are raised as F-101, and short forms as F-103. |
| F-099 | 030 | fixed | A sentence holding a money slot counts as a money sentence (Q-206), with fixtures on both sides and VER-039 (c). Whether the bracketed list is complete is raised as F-102. |
| F-100 | 030 | fixed | FR-003 "What still passes", RISK-003 and point 5 state the reach plainly. komy accepted it (Q-208). Rewording RISK-007 and RISK-016 is left to the lead and komy, as requested. |
