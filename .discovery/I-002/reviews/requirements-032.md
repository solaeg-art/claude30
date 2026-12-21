# Review - requirements pass 032

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: requirements
Pass: 032
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/requirements/v033
Candidate-hash: sha256:084fe0cfd5a241bef1505407fa4f91c4c882047324703a6f5cf61f169ce6210c
Inputs: .discovery/I-002/baselines/requirements/v033/, compared with v032, which pass 031 reviewed.

How I found what changed:
- I compared the per-file SHA-256 tables of the v033 and v032 MANIFEST.md files. Only artifacts/02-requirements.md differs. The brief, the stakeholder map, the decisions and all evidence files are byte for byte as in v032.
- Inside 02-requirements.md I used the twenty-first-pass note and its change-table row as the list of changed places, and read each of them in v033.

What I read in v033:
- the twenty-first-pass note and change-table row;
- FR-003 (Statement, Source, Acceptance-oracle, Open-questions), NFR-006 (Scenario, Measure), VER-003;
- RISK-003;
- "Approval preconditions" points 4 to 6;
- the twentieth-pass answered table and PQ-204 to PQ-208 (kept for the record);
- "Notes for the lead", readings (66) and (67).

Other inputs:
- .discovery/_toolkit/roles/independent-challenger.md and .claude/agents/pex-independent-challenger.md;
- the project CLAUDE.md and .discovery/_toolkit/SYSTEM.md;
- requirements-031.md in full, which carries the closure of every earlier finding;
- from .discovery/I-002/MANIFEST.md: the Questions rows Q-206 to Q-208.

The dispatch gave no drafts and no author reasoning. I did not open drafts/, design files, task files or evidence reports outside the bundle. I have no shell, so I did not recompute the aggregate hash. The hash above is the one the dispatch gave.
Verdict: CHANGES_REQUESTED
Residual-risks: none

## Summary
The twenty-first pass deals with all three findings of pass 031:
- FR-003 now offers komy one list of proposed first entries per language. Each entry is marked whole word (W) or word part (P). The common English forms are listed, and the broad "-lip" is dropped.
- Point 6 (a) to (d) tells komy what the list misses and what word parts cost in refusals.
- "Any money slot" is now open-ended and names the typed budget slot, with a fixture.
- The short-form leak is named in "What still passes", RISK-003 and point 5, with fixtures on both sides.

F-101 to F-103 are closed. Two smaller gaps remain, both in the list komy will be shown:
- **F-104 (medium):** the Swahili whole-word money entries for "lipa" have the same gap F-101 found in English. The everyday tense forms ("utalipa", "unalipa", "umelipa", "atalipa", "watalipa") are not listed. Point 6 (a) warns komy only that *English* forms each need an entry.
- **F-105 (low):** approving a short form has a refusal cost that komy is not told about. Short forms such as "etc." and "n.k." often end a real sentence, and once approved they join it to the next one.

## Findings

### F-104 - [medium] The proposed Swahili money entries miss the everyday tense forms of "lipa", and point 6 tells komy that only English forms need their own entries
- Where: artifacts/02-requirements.md:
  - FR-003 Statement, "The proposed first entries", Swahili money, W: "lipa, kulipa, kulipia, ulipe, walipe" (no broad word part "-lip");
  - FR-003 Statement, Q-207 (2): "because English entries are whole words, each English word form needs its own entry";
  - "Approval preconditions" point 6 (a): "each English word form needs its own entry" and (d): "the Swahili word parts are kept narrow";
  - NFR-006 Measure ("in Swahili, a word-part entry"); VER-003.
- Problem:
  - In Swahili, whole-word entries work the same way as in English: every form needs its own entry.
  - The lipa forms offered are the infinitive and subjunctive forms. The future, present and perfect forms are left out, and these are the forms advice text uses most: "utalipa" (you will pay), "unalipa", "umelipa", "atalipa", "watalipa", "tutalipa".
  - With "mwezi" approved, a sentence such as "Utalipa vifaranga mwezi wa pili" holds a plain inflected form of a listed word. It still passes under (i).
  - This is the same kind of case as F-101's "vaccinated" and "prices". It is not the "worded without a listed word" case komy accepted in Q-208.
  - The analyst was right to drop "-lip". But nothing in the list replaces it, and the trade-off is not shown to komy. Point 6 (a) frames the whole-word problem as English only. Point 6 (d) frames Swahili as handled by narrow word parts. Read together, they tell komy that Swahili forms are covered, and they are not.
  - The money group carries the most weight in this list (Q-200, Q-206, RISK-016).
  - Nearby gaps that are synonyms rather than forms, and so fall within Q-208's reach, but which komy would likely want offered:
    - "fedha", the standard written Swahili word for money;
    - "mpaka", as common as "hadi" in "kutaga mpaka wiki ya tisini".
- Why it matters:
  - komy approves entries one by one and cannot judge Swahili morphology from a list on a tablet. If the brief says only English forms need care, he will believe the Swahili money group is complete once he approves it.
  - The four-group gate opens on one entry per group. So approving "lipa" opens time words in Swahili while the common money forms still leak.
- Requested change:
  - Either offer the common tense forms of "lipa" as their own whole-word entries, or offer a narrower word part that catches them, with its refusal cost named in point 6 (d). A narrower part such as one built on the tense marker is one way. Note that "-lipa" alone would also catch "alipata" and "walipata".
  - Make point 6 (a), and the matching sentence in FR-003 Q-207 (2), say that whole-word entries need each form in both languages, with a Swahili example.
  - Add one Swahili fixture on each side to NFR-006 and VER-003: a tense form caught by its entry, and, if any form is left unlisted, a stated-reach example of it.
  - Consider offering "fedha" and "mpaka" (in "-taga mpaka") among the proposed first entries.

### F-105 - [low] Approving a short form joins a real sentence end to the next sentence, and komy is not told about this refusal cost
- Where: artifacts/02-requirements.md:
  - FR-003 Statement, Q-207 (1): "a full stop inside a short form komy approves ... does not end a sentence";
  - "The proposed first entries", short forms: "e.g., i.e., etc., approx., no., k.m., n.k.";
  - "Approval preconditions" point 6 (c): "short forms ('etc.', 'k.m.') cut sentences until he approves them".
- Problem:
  - Once a short form is approved, its full stop never ends a sentence. "etc." and "n.k." very often close a real sentence ("Buy feeders, drinkers, vaccines etc. Sell your broilers in the fourth week."). "no." can end one too ("The answer is no.").
  - After approval, such a pair is read as one sentence. A trigger in the first sentence then withholds a harmless sale timing in the second (RISK-012).
  - Point 6 (c) shows komy only one side of the choice, the leak before approval. Point 6 already names the refusal cost of "new flock" and of the word parts, but not this one.
- Why it matters:
  - These short forms are entries komy approves one by one (Q-207). Each approval trades a leak for refusals. He should see both sides, as he does for the word parts.
  - The direction is safe: it only withholds more. That is why this finding is low.
- Requested change:
  - Name this refusal cost in point 6 (c), with one example, and say which offered short forms are most likely to end a real sentence ("etc.", "n.k.", "no.").
  - Optionally, add one NFR-006 good-side fixture that shows the effect, or record it as known in RISK-012.

## Observations (not findings)
- **Sentence typo in FR-003 "Money slots".** "so ... is withheld, and so are 'Sell your eggs ...' and 'In the fifth month ...' are withheld" repeats "are withheld".
- **NFR-006 and the stated-reach fixture.** The twenty-first-pass note says the stated-reach unlisted form was added to NFR-006, VER-003 and the oracle. It is in VER-003 ("immunised") and in the oracle, but NFR-006's good texts do not hold it, nor the unapproved "etc." case. That may be deliberate, since NFR-006's good set is "a text the check must show". If so, the note should say so. F-101 is closed on VER-003 and the oracle.
- **The "holding at all times" reading of the four-group gate** is labelled an analyst reading of Q-207, but it is not listed in "Notes for the lead". Point 6 puts to komy only the readings listed there. It is the strict side, so this is not a finding, but komy should see it.
- **Still standing from earlier passes:**
  - VER-039 reruns only for changes "made before launch", while NFR-006 reruns after any list entry;
  - VER-039's "the event the sentence names" is the tester's judgement;
  - DEC-033 against Q-184 (reading (67) (f));
  - the stale MANIFEST.md Q-187 row;
  - Q-194.
- **RISK-003 changed wording again** in this pass (the short-form leak), so komy accepts it for the frozen wording, as point 5 says. Rewording RISK-007 and RISK-016 is still left to the lead and komy.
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
| F-008 | 001 | fixed | Not affected; no new question, and no blocking question is open. |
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
| F-061 | 015 | fixed | Still fixed. Point 5 lists RISK-003 and RISK-012 for acceptance again, and RISK-003's new wording now carries the short-form leak. |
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
| F-077 | 018 | fixed | Not affected; the laying-end group now lists its English forms and narrow Swahili parts. |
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
| F-092 | 029 | fixed | Not affected beyond F-104. |
| F-093 | 029 | fixed | Not affected. |
| F-094 | 029 | fixed | Not affected. |
| F-095 | 029 | fixed | Not affected. |
| F-096 | 029 | fixed | Not affected. |
| F-097 | 030 | fixed | Not affected; no blocking question is open. |
| F-098 | 030 | fixed | Not affected beyond F-104 and F-105. |
| F-099 | 030 | fixed | Not affected; see F-102. |
| F-100 | 030 | fixed | "What still passes", RISK-003 and point 5 now also name the unlisted-form and short-form leaks. |
| F-101 | 031 | fixed | FR-003 offers one list of entries per language, each marked W or P. The English health, money, restocking and laying-end groups list their common forms, the Swahili examples agree with Q-207 (2) ("-chanj", "-taga hadi", "-acha kutaga"; no "-lip"), and point 6 (a), (b) and (d) tells komy what the list misses and what word parts cost. English inflected fixtures are on the bad side of the oracle, NFR-006 and VER-003, and the stated-reach "immunised" is in the oracle and VER-003 (see the NFR-006 observation). The same gap in Swahili whole-word forms is raised as F-104. |
| F-102 | 031 | fixed | "Any money slot" is now open-ended. It names the typed budget slot and the profit-label month, with a budget-slot fixture in the oracle, NFR-006 and VER-003. |
| F-103 | 031 | fixed | Short forms are among the proposed first entries. The leak before approval is named in "What still passes", RISK-003 and point 5, with a stated-reach fixture (oracle, VER-003) and an approved-form bad fixture (oracle, NFR-006, VER-003). The refusal side of approval is raised as F-105. |
