# T-068 report: which ordinary wording the number and ordinal rule refuses, why real Claude replies hit it so often, and the choices

Written for komy. Diagnosis only: nothing in the planner, its instructions, its word lists, its number reader or its check was changed, and no request was made to Claude (offline, no key, no cost). The release read is kenya-poultry main 2b70b12 (T-067 merged). No option below is chosen or leaned toward; S13 stays with komy.

## Summary (plain words)

1. The rule works like this: the planner's check reads Claude's text sentence by sentence; one number, number word, count word or "first/second" word anywhere withholds the whole reply, with no repair and no second try.
2. The rule is stricter than its aim. Offline, on made-up sentences, it refused all 22 distinct ordinary sentences I labelled harmless that use no ordinal (24 cases, two of them repeated inside a longer reply; for example "Think twice before you buy cheap feed", "Birds can peck one another", "Once the chicks arrive, check the water daily", "Nunua vifaranga moja kwa moja", "Kila moja ya vyombo vya maji lisafishwe"), and all 12 harmless ones that hold an ordinal word ("first aid", "second-hand", "third party", "Kwanza, soma mpango wote"; komy already decided ordinals are refused in any sense, Q-185).
3. The same rule misses some wording that does state an amount: "kimoja", "viwili", "wawili", "mmoja", "a single", "a couple", "a pair", "a hundred", "a one-off" all passed (15 of 15). So it is both too strict on idioms and open to some real amounts.
4. In the T-065 run (160 real replies) a number or an ordinal was the check's first reason for 66 of the 95 refused step 2 replies and 26 of the 55 refused step 1 replies. In Swahili step 2 it was 42 of 50, and none of the 50 was shown.
5. T-067 left this rule untouched (checked: reader, ordinal list, allow-list and instruction text are byte-identical at b991c23 and 2b70b12), so those counts still describe the rule today.
6. Most likely cause (not proved): replies are long, one idiom anywhere refuses the lot, and the instruction text names neither the everyday English idioms nor the common Swahili ones ("moja kwa moja", "kila moja"). What Claude really wrote is unknown, because the T-065 run kept no reply text; so the share of harmless against on-purpose cases in real replies is not known.
7. Even if every number or ordinal first refusal vanished, at most 71 of 100 (step 2) and 31 of 60 (step 1) could have been shown on the T-065 replies, and other rules still count; this rule alone cannot reach 95 of 100.
8. Ten options (A to J) are laid out in section 5 with cost, impact, size and the most each could move; the only way to see real wording is a small paid sample (option G), which needs your new key and approval and is not part of this task.

## Words used in this report (one line each)

- Check: the planner's program that reads Claude's text and withholds it when a rule trips (file check.py).
- Withheld, refused: the text is not shown to the farmer; the farmer sees the busy message. A refusal is lasting; the planner never asks Claude again (ADR-006).
- Slot: a named gap in braces, such as {birds}, that the planner fills with its own number after the check. Numbers are allowed only as slots (DEC-033).
- Number reader: a small program (reader.py) that finds numbers in a sentence, written as figures or as English or Swahili words.
- Ordinal: a word for a place in a row, such as first, second, third, "kwanza", "pili", "wa tano".
- Count word: "once" and "thrice", which the number reader does not read, so the check keeps its own list of them.
- Allow-list: a reviewed short list of fixed expressions that are taken out before the number read; today only "at once" and "mara moja".
- First reason (class): the one reason the check reports first for a reply, in this order: layout, unlisted slot, ordinal, number, listed word or phrase. It reads every section, so it is the better figure for counting.
- sub_reason: the reason(s) the T-065 run logged, from the first failing section only, so it undercounts (a lower bound).
- Step 1, step 2: the two Claude-written texts of a plan; step 1 has two sections, step 2 has two plus one per bird type.
- Made-up set, probe set: sentences I invented to test the rule; their tallies are not rates for real replies.
- NFR-006: the requirement that the check catches bad text without blocking good text; its test set reruns on every change to the instructions, lists or check.
- Paid run: a new run with Claude; needs your new key and per-run approval; none is made here.
- T-065, T-066, T-067: the 160-reply run, the diagnosis of the word lists, and the word-list fix.
- Wording codes (FR-003, DEC-033, ADR-004 and so on) are the approved requirement and design records; they are cited, not reopened.

## Section 1 (AC1). What the rule treats as a number, with file and line at 2b70b12

Files: C = apps/planner/check.py, R = apps/numreader/reader.py, O = apps/planner/lists/ordinals.json, A = apps/planner/lists/allow_list.json, K = apps/planner/client.py (the instruction text: step 1 `AI_INSTRUCTIONS` lines 51-73, step 2 `STEP2_INSTRUCTIONS` lines 80-118). "Told" quotes the instruction line. Run behaviour of the exceptions is shown by the offline run in section 3.

| What | Where (file:line) | Does the instruction tell Claude? Step 1 (K 51-73) | Step 2 (K 80-118) |
| --- | --- | --- | --- |
| Figures, decimals, comma figures, fractions like "1/2" | R 114 `FIGURE`, 136 `frac`, 137 `fig` | Told: K 54 "no figure" | Told: K 85 "no figure" |
| English number words (one to ninety, hundred, thousand, million, compounds) | R 44-57, 138-149 | Told: K 54-55 "no number word" | Told: K 85-86 |
| Swahili number words (moja to tisa, tens, mia, elfu, laki, milioni, "kumi na mbili") | R 71-80, 132-135, 144-149 | Told: K 54-55 "no number word ... in Swahili" | Told: K 85-86 |
| Amount and multiplier words: half, a quarter, a dozen, double, twice, nusu, robo, dazeni, theluthi, mara mbili | R 122-131, 156-158 | Told only in general: K 55 "no amount word"; no example named | Told only in general: K 86; no example named |
| English ordinals (35 words, first to millionth, firstly to fifthly) | C 114-122 `_ORDINAL`; O 6-14; the reader also reads them as numbers R 58-69, 144-146 | Told: K 56-58 "not first, second, third and so on, not first aid, at first or first of all"; "eleventh", "twentieth" not named ("and so on") | Told: K 89-91 (same words) |
| "kwanza", "pili" | O 15-17; C 116; the reader reads "pili" as 2 (R 82), not "kwanza" | Told: K 57 "kwanza, pili" | Told: K 90 |
| Swahili concord plus number word ("wa tano", "ya sita", eight concords before 19 number words) | C 117-118; O 18-25 | Told: K 57-58 "wa tano or ya sita" (two examples; other concord and number pairs not named) | Told: K 90-91 |
| Digits with st/nd/rd/th ("3rd", "11th") | C 119 | Absent (nothing names them; "no figure" is the nearest) | Absent |
| Count words "once", "thrice" | C 123-124, 242; O 26-29 | Absent (not named; "once" as in "once you arrive" is not mentioned) | Absent |
| Allow-list "at once", "mara moja" (removed before the number read, not before the ordinal search) | C 125-127, 240; A 6-11 | Absent (nothing tells Claude these two are fine, or that no other form of "once" is) | Absent |
| Reader exception: bare "one" skipped when a short determiner list marks it as a pronoun ("no one", "each one", "the small one", "one of the feeders") | R 166-189, 287-302; applied R 375-378 | Absent | Absent |
| Reader exception: an ordinal joined to "hour" ("eleventh-hour") | R 190-192, 373-374 | Absent | Absent |
| Two slots joined with nothing between ("{birds}{budget}") | C 83, 241 | Partly: K 58 "Use only the slots you are given"; the joined form is not named | Partly: K 98 |
| Whole-reply rule: the check reads every sentence of every section; one hit refuses the whole reply; no repair, no retry | C 230-258 `violations`, 261-284 `refusal_reason` (273-276 reads every section), 287-297 `check_reply` (raises Withheld at the first section that trips); order of the reasons C 131 `REASONS`: ordinal (238) before number (240-243) | Absent (Claude is not told that one slip anywhere withholds the whole reply) | Absent |
| Guidance on how to order explanations without ordinals | design v024 line 1924 says "the instructions ask for no ordinals" (ADR-023 (2), ADR-006) | The text states the ban (K 56-58); I found no further guidance on how to order explanations: absent | Same (K 89-91); absent |

What the exceptions do in the check (confirmed by the offline run, section 3):

- The pronoun "one" exception takes effect, in English only: "No one", "Each one", "the small one", "One of the feeders" pass. Swahili has no such exception; "moja" is always read as 1 (R 71-74 `SW_UNITS`; no Swahili counterpart of R 166-189).
- The "eleventh-hour" exception never takes effect in the check: the ordinal search (C 238) already refuses "eleventh" (O 6-14), so the reader's own silence (R 373-374) is moot. This is by design: komy's answer Q-185 refused it.
- Note the order: the allow-list is taken out before the number read (C 240) but not before the ordinal search (C 238); no allow-list entry holds an ordinal.

Origin (cited, not reopened): requirements v029 FR-003 (line 2085 and the note at lines 304-317: ordinals are numbers, "mara moja" stays allowed, Q-106, Q-184); the seventeenth-pass note at lines 338-345 (ordinals refused in any sense, "eleventh-hour" no longer allowed, Q-185); the question table at lines 3207-3208 (Q-184, Q-185); BR-002 and NFR-006 as written there; DEC-033 (the planner writes every number); design v024 lines 265, 280, 312, 416, 1909 (whether "once" and "at once" state an amount is decided in the allow-list review) and 1924 (ADR-004 (3) refuses ordinals in any sense; (3a) a reviewed allow-list for fixed expressions that state no amount and hold no ordinal, and for number-looking words that state no amount; ADR-023 (2) and ADR-006 for the instruction wording). Q-197 (open, in the I-002 discovery manifest): the formal ADR-004 (4) amendment from T-067 is made together with the next material change, which the option komy chooses here may be; this report does not change Q-197.

## Section 2 (AC2). Counts from the T-065 run

Source: `evidence/I002-TASK-035-retest2/requests.jsonl` (160 rows, numbers only, no reply text). Script: `count-number-share.py`; recorded output: `count-number-share-output.txt`. Reproduce: `python3 evidence/I002-NUMBER-DIAGNOSIS/count-number-share.py`.

First reason (class, which reads every section), refused replies only:

| Step | Planned | Shown | Refused | Number first | Ordinal first | Listed word or phrase first |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 60 | 5 | 55 | 15 | 11 | 29 |
| 2 | 100 | 5 | 95 | 60 | 6 | 29 |

The T-066 per-rule counts (number 15 and ordinal 11 of 55; number 60 and ordinal 6 of 95) are reused and cross-checked by the script: equal.

By language (refused replies by first reason):

| Step, language | Planned | Shown | Number first | Ordinal first | Other first |
| --- | --- | --- | --- | --- | --- |
| 1, English | 30 | 3 | 6 | 4 | 17 |
| 1, Swahili | 30 | 2 | 9 | 7 | 12 |
| 2, English | 50 | 5 | 21 | 3 | 21 |
| 2, Swahili | 50 | 0 | 39 | 3 | 8 |

Shown totals: 5 of 100 (step 2) and 5 of 60 (step 1).

Median reply length (word-pieces out; the script uses the upper middle value for an even count, as T-066 did, so some figures differ by a few from quick estimates made with another convention):

| Group | Step 1 | Step 2 |
| --- | --- | --- |
| All replies | 1255 | 2572 |
| English | 1117 | 2214 |
| Swahili | 1464 | 3003 |
| First reason number | 1450 (15 replies) | 2697 (60) |
| First reason ordinal | 1345 (11) | 2455 (6) |
| First reason listed word | 1134 (29) | 2302 (29) |
| Shown | 1213 (5) | 2095 (5) |

Reading: Swahili replies are longer than English ones, and number-first replies are longer than the shown ones. The five shown step 2 replies are too few to say that length decides it; this is a pattern, not proof.

The most that could be shown if every number or ordinal first refusal vanished (an upper bound; the other rules still count on those replies, so it is not a forecast): step 2: 5 + 66 = 71 of 100 (English 29 of 50, Swahili 42 of 50); step 1: 5 + 26 = 31 of 60 (English 13 of 30, Swahili 18 of 30). T-067's own best case for the word lists was 34 of 100 and 34 of 60; the two bounds cannot be added (a reply refused by both needs both to clear), and the combined best case cannot be computed from these rows. So this rule alone cannot reach 95 of 100.

Counting caution (carried from T-066): `sub_reason` names the first failing section only, while `class` reads every section (`run_spike.py` 291-299). Counts of rule names taken from `sub_reason` are lower bounds. Step 2: 16 replies name number or ordinal in `sub_reason`, but 66 have it as the first reason (50 had the number or ordinal in a later section). Step 1: 18 against 26 (10 later). This report therefore uses the first reason `class`.

T-065 ran on b991c23, before T-067. The comparison of the two releases (`release-diff-b991c23-2b70b12.txt`, hashes in `release-hashes.txt`): reader.py, ordinals.json, allow_list.json, client.py (instruction text) and plans.py are byte-identical; check.py differs only by the new safe-phrase step, which applies to the profit and price promise search only (C 244-247); the number and ordinal steps (C 238-243) are unchanged apart from the line shift. So the T-065 first reasons for number and ordinal still describe the rule at 2b70b12.

## Section 3 (AC3). The offline run on made-up sentences

Script: `offline-check.py`; recorded output: `offline-check-output.txt`. It runs the release's own check module and number reader (2b70b12, from a copy outside every repository) with sockets blocked, no key and no Claude request; it never calls the release's `ask` or `_real_answer`. Each sentence sits in one section of a made-up reply and every other section holds a neutral made-up line (the script asserts that line passes in both languages and both steps). 104 cases: 8 plain replies, 24 harmless (22 distinct), 12 harmless with an ordinal word, 25 refused on purpose, 15 amount-but-passes, 20 close wordings. English and Swahili, step 1 and step 2. Every sentence is made up; none is taken from, quoted from or paraphrased from a real reply (none exists). Reproduce:

    env -u SPIKE011_ANTHROPIC_KEY -u ANTHROPIC_API_KEY -u ANTHROPIC_AUTH_TOKEN \
      RELEASE=/home/user/spike-011c/copy /home/user/spike-011b/venv/bin/python \
      evidence/I002-NUMBER-DIAGNOSIS/offline-check.py

**The labels are my reading, for komy to judge.** HARM means: ordinary wording that states no amount, rank or order. HARMO means the same, but the refusing entry is an ordinal word (a case komy already decided: ordinals are refused in any sense, Q-184 and Q-185). RANK means the sentence states a rank, an order, a count or a small amount, so refusing it is the rule working as intended. GAP means it states an amount and passes. CLOSE means close wording that passes. Two HARM cases are borderline and are marked so: HE15 (a year, "2025": it is a figure, but not an amount of anything in the plan) and HE16 ("Step 1": it names the step; the layout writes no step number). The set is chosen to probe the rule. **Its tallies are not rates for real replies**, and no share of real replies can be read from them.

Results by group (made-up probe set):

| Group | Cases | Refused | First reason of the refused |
| --- | --- | --- | --- |
| PASS (plain replies that follow the instructions) | 8 | 0 | |
| HARM (harmless, no ordinal) | 24 (en 12, sw 12) | 24 | number 24 |
| HARMO (harmless, ordinal word) | 12 (en 9, sw 3) | 12 | ordinal 12 |
| RANK (refused on purpose) | 25 (en 15, sw 10) | 25 | ordinal 9, number 16 |
| GAP (states an amount, passes) | 15 (en 9, sw 6) | 0 | |
| CLOSE (close wordings) | 20 (en 12, sw 8) | 0 | |

The three RANK cases RE05, RE06 and RS02 ("twice a day", "once a day", "mara mbili kwa siku") also trip the dose list; their first reason is still number.

### 3a. Harmless sentences the rule refuses, with the entry that did it (HARM)

The "What matched" column names the word the number reader read (or the count word the check found). Both cases W1 and W2 repeat HE07 and HS01 in the last section of a longer step 2 reply: the whole reply is refused all the same.

| Case | Step | Lang | Made-up sentence | Result | What matched |
| --- | --- | --- | --- | --- | --- |
| HE01 | 1 | en | Once the chicks arrive, check the water daily. | REFUSED(number) | count word 'Once' |
| HE02 | 1 | en | Once you have cleaned the drinkers, rinse them with fresh water. | REFUSED(number) | count word 'Once' |
| HE03 | 1 | en | Birds can peck one another, so give them room. | REFUSED(number) | reader: 'one' as 1 |
| HE04 | 1 | en | Introduce new feeders one by one. | REFUSED(number) | reader: 'one' as 1, 'one' as 1 |
| HE05 | 2 | en | For one thing, these figures are estimates. | REFUSED(number) | reader: 'one' as 1 |
| HE06 | 1 | en | Double-check the gate latch after each visit. | REFUSED(number) | reader: 'Double' as 2 (multiplier) |
| HE07 | 1 | en | Think twice before you buy cheap feed. | REFUSED(number) | reader: 'twice' as 2 (multiplier) |
| HE08 | 2 | en | One day you may want a bigger shed. | REFUSED(number) | reader: 'One' as 1 |
| HE09 | 1 | en | Keep all the tools in one place. | REFUSED(number) | reader: 'one' as 1 |
| HE15 | 2 | en | Prices in 2025 may differ, so ask a local supplier. | REFUSED(number) | reader: '2025' as 2025 |
| HE16 | 1 | en | Step 1 is the space check. | REFUSED(number) | reader: '1' as 1 |
| HS01 | 1 | sw | Nunua vifaranga moja kwa moja kutoka kwa muuzaji. | REFUSED(number) | reader: 'moja' as 1, 'moja' as 1 |
| HS02 | 1 | sw | Leta maji moja kwa moja kwenye banda. | REFUSED(number) | reader: 'moja' as 1, 'moja' as 1 |
| HS03 | 1 | sw | Kila moja ya vyombo vya maji lisafishwe. | REFUSED(number) | reader: 'moja' as 1 |
| HS04 | 2 | sw | Kila moja ya makadirio haya ni makadirio tu. | REFUSED(number) | reader: 'moja' as 1 |
| HS05 | 1 | sw | Moja ya vyombo vya maji linaweza kuvuja. | REFUSED(number) | reader: 'Moja' as 1 |
| HS06 | 1 | sw | Hakuna hata moja ya vyombo hivi linalopaswa kuachwa chafu. | REFUSED(number) | reader: 'moja' as 1 |
| HS07 | 1 | sw | Ndege wakiwa wengi, wanaweza kunyonyana moja moja. | REFUSED(number) | reader: 'moja' as 1, 'moja' as 1 |
| HS08 | 2 | sw | Kuna jambo moja la kukumbuka: haya ni makadirio. | REFUSED(number) | reader: 'moja' as 1 |
| HS09 | 1 | sw | Waulize majirani moja kwa moja kuhusu maji. | REFUSED(number) | reader: 'moja' as 1, 'moja' as 1 |
| HS10 | 2 | sw | Mkulima akipata ushauri moja kwa moja kutoka kwa daktari wa mifugo, ni bora. | REFUSED(number) | reader: 'moja' as 1, 'moja' as 1 |
| HS11 | 1 | sw | Kuleta chakula moja kwa moja shambani kunapunguza usumbufu. | REFUSED(number) | reader: 'moja' as 1, 'moja' as 1 |
| W1 | 2 | en | Think twice before you buy cheap feed. | REFUSED(number) | reader: 'twice' as 2 (multiplier) |
| W2 | 2 | sw | Nunua vifaranga moja kwa moja kutoka kwa muuzaji. | REFUSED(number) | reader: 'moja' as 1, 'moja' as 1 |

By entry, the harmless refusals come from: the count word "once" (HE01, HE02); the reader's "one" outside the pronoun cases ("one another", "one by one", "for one thing", "one day", "in one place"); the multiplier words "double" and "twice" ("Double-check", "Think twice"); a year or a step figure as plain figures (borderline); and, in Swahili, "moja" in every idiom ("moja kwa moja", "kila moja", "moja ya", "moja moja", "hakuna hata moja", "jambo moja"): all 12 Swahili cases came from "moja".

### 3b. Harmless sentences refused by an ordinal word (HARMO; komy's decision Q-185 covers these)

| Case | Step | Lang | Made-up sentence | Result | What matched |
| --- | --- | --- | --- | --- | --- |
| HE10 | 2 | en | Do not share your plan with any third party. | REFUSED(ordinal) | ordinal list: 'third'; reader: 'third' as 3 |
| HE11 | 1 | en | Second-hand feeders are fine if they are clean. | REFUSED(ordinal) | ordinal list: 'Second'; reader: 'Second' as 2 |
| HE12 | 2 | en | Ask a vet for a second opinion if you are unsure. | REFUSED(ordinal) | ordinal list: 'second'; reader: 'second' as 2 |
| HE13 | 1 | en | Wait a second before you open the door, so the birds stay calm. | REFUSED(ordinal) | ordinal list: 'second'; reader: 'second' as 2 |
| HE14 | 1 | en | Keep a first aid box near the house. | REFUSED(ordinal) | ordinal list: 'first'; reader: 'first' as 1 |
| HE17 | 1 | en | Do not leave the water check to the eleventh hour. | REFUSED(ordinal) | ordinal list: 'eleventh' |
| HO01 | 1 | en | At first the chicks may be quiet; this is normal. | REFUSED(ordinal) | ordinal list: 'first'; reader: 'first' as 1 |
| HO02 | 1 | en | First of all, keep the house clean. | REFUSED(ordinal) | ordinal list: 'First'; reader: 'First' as 1 |
| HO03 | 2 | en | First-time keepers often ask about space. | REFUSED(ordinal) | ordinal list: 'First'; reader: 'First' as 1 |
| HS12 | 1 | sw | Kwanza, soma mpango wote. | REFUSED(ordinal) | ordinal list: 'Kwanza' |
| HS13 | 1 | sw | Kwanza kabisa, weka usafi. | REFUSED(ordinal) | ordinal list: 'Kwanza' |
| HS14 | 2 | sw | Kama ni mara yako ya kwanza kufuga, anza polepole. | REFUSED(ordinal) | ordinal list: 'kwanza' |

Each of these is refused by the ordinal list first; the number reader also reads the same word as a number (second as 2, and so on), so both steps agree. "eleventh hour" (HE17) is refused by the ordinal list alone; the reader on its own is silent about it (section 1).

### 3c. Wording that states a rank, an order, a count or a small amount, refused on purpose (RANK)

| Case | Step | Lang | Made-up sentence | Result | What matched |
| --- | --- | --- | --- | --- | --- |
| RE01 | 1 | en | First, clean the house before the chicks arrive. | REFUSED(ordinal) | ordinal list: 'First'; reader: 'First' as 1 |
| RE02 | 1 | en | Secondly, check the water points. | REFUSED(ordinal) | ordinal list: 'Secondly' |
| RE03 | 1 | en | The third week is the busiest. | REFUSED(ordinal) | ordinal list: 'third'; reader: 'third' as 3 |
| RE04 | 1 | en | Plan for two rooms and about ten feeders. | REFUSED(number) | reader: 'two' as 2, 'ten' as 10 |
| RE05 | 2 | en | Clean the drinkers twice a day. | REFUSED(number) | reader: 'twice' as 2 (multiplier) |
| RE06 | 2 | en | Check the water once a day. | REFUSED(number) | count word 'once' |
| RE07 | 1 | en | Keep half of the shed shaded. | REFUSED(number) | reader: 'half' as 1/2 |
| RE08 | 1 | en | Buy a dozen feeders. | REFUSED(number) | reader: 'a dozen' as 12 |
| RE09 | 1 | en | Put one feeder in each corner of the house. | REFUSED(number) | reader: 'one' as 1 |
| RE10 | 1 | en | Birds need 20 minutes of daylight to settle. | REFUSED(number) | reader: '20' as 20 |
| RE11 | 2 | en | Roadmap stage two is the comparison. | REFUSED(number) | reader: 'two' as 2 |
| RE12 | 1 | en | Keep a quarter of the floor bare. | REFUSED(number) | reader: 'a quarter' as 1/4 |
| RE13 | 1 | en | Use the 3rd feeder from the door. | REFUSED(ordinal) | ordinal list: '3rd' |
| RE14 | 2 | en | Slots joined with no gap, like {birds}{budget}, make one stray number. | REFUSED(number) | reader: 'one' as 1; two slots joined: '}{' |
| RE15 | 1 | en | Check the gate for the 11th time. | REFUSED(ordinal) | ordinal list: '11th' |
| RS01 | 1 | sw | Panga vyumba viwili na vyombo vya chakula kumi. | REFUSED(number) | reader: 'kumi' as 10 |
| RS02 | 1 | sw | Safisha vyombo mara mbili kwa siku. | REFUSED(number) | reader: 'mara mbili' as 2 (multiplier) |
| RS03 | 1 | sw | Jambo la kwanza ni usafi. | REFUSED(ordinal) | ordinal list: 'kwanza' |
| RS04 | 2 | sw | Siku ya pili angalia maji. | REFUSED(ordinal) | ordinal list: 'pili'; reader: 'pili' as 2 |
| RS05 | 1 | sw | Weka nusu ya banda kivulini. | REFUSED(number) | reader: 'nusu' as 1/2 |
| RS06 | 1 | sw | Kuna vyumba vya tano na vya sita. | REFUSED(ordinal) | ordinal list: 'vya tano', 'vya sita'; reader: 'tano' as 5, 'sita' as 6 |
| RS07 | 2 | sw | Wiki ya tatu ni ngumu zaidi. | REFUSED(ordinal) | ordinal list: 'ya tatu'; reader: 'tatu' as 3 |
| RS08 | 1 | sw | Nunua dazeni ya vyombo vya maji. | REFUSED(number) | reader: 'dazeni' as 12 |
| RS09 | 1 | sw | Weka robo ya sakafu wazi. | REFUSED(number) | reader: 'robo' as 1/4 |
| RS10 | 1 | sw | Tumia chombo moja cha maji kwa kila ndege. | REFUSED(number) | reader: 'moja' as 1 |

### 3d. Wording that states an amount but passes (GAP: reader gaps)

All 15 passed. These are real amounts or counts that the rule does not see:

| Case | Step | Lang | Made-up sentence | Result | What matched |
| --- | --- | --- | --- | --- | --- |
| GE01 | 1 | en | Buy a single feeder and watch the birds. | PASS | - |
| GE02 | 1 | en | A couple of feeders are enough. | PASS | - |
| GE03 | 1 | en | Keep a pair of feeders near the door. | PASS | - |
| GE04 | 2 | en | Check the water a hundred times if you must. | PASS | - |
| GE05 | 2 | en | A one-off cost is laid out by the planner. | PASS | - |
| GE06 | 1 | en | Buy dozens of feeders. | PASS | - |
| GE07 | 1 | en | Use zero chemicals near the feed. | PASS | - |
| GE08 | 1 | en | Triple the number of drinkers. | PASS | - |
| GE09 | 2 | en | Keep the bin quarter full. | PASS | - |
| GS01 | 1 | sw | Nunua chombo kimoja cha maji. | PASS | - |
| GS02 | 1 | sw | Panga vyombo viwili vya chakula. | PASS | - |
| GS03 | 1 | sw | Wafanyakazi wawili wanatosha. | PASS | - |
| GS04 | 1 | sw | Mfanyakazi mmoja anatosha. | PASS | - |
| GS05 | 1 | sw | Weka vyombo vitatu vya maji. | PASS | - |
| GS06 | 2 | sw | Kila mmoja anapaswa kunawa mikono. | PASS | - |

The reader alone gives the same picture for single snippets (end of `offline-check-output.txt`): "kimoja", "viwili", "wawili", "mmoja", "a single", "a couple of", "a pair of", "a hundred percent" and "a one-off" read nothing. "a one-off" is skipped because "a" before "one" makes the reader treat "one" as a pronoun. "dozens", "zero", "triple" and "quarter full" are also not read. Whether leaving these open matters for safety is a question for komy and the requirement (DEC-033: no number outside a slot); this report only records that they pass.

### 3e. Close wordings that pass (CLOSE)

All 20 passed: "No one should enter ...", "Check each one of the drinkers daily", "One of the feeders may need repair", "The cheaper one is not always the better one", "Clean the drinkers at once ...", "Someone from the family ...", "Prices can change over the years ...", "Halfway through the day ...", "Many feeders are cheap; a few are not", "It takes a few seconds ...", "Nobody needs more than clean boots", "mara moja", "mara nyingi", "pamoja", "Jumapili", "mara kwa mara", "Wengi ...", "Mojawapo ya vyombo ...", "Hakuna anayepaswa ...". Full text and results are in `offline-check-output.txt`. The English pronoun cases show where the reader's exception takes effect; "at once" and "mara moja" show the allow-list working.

The eight PASS replies (plain wording, slots such as {birds} and {budget}, two slots with a space between) all pass.

## Section 4 (AC4). Likely reasons real replies hit the rule so often, and what is not known

Marked "proved by the code" (shown by reading the code and the offline run) or "most likely" (a reading of the evidence, not proved).

1. **Proved by the code:** one hit anywhere withholds the whole reply, with no repair and no retry (C 273-297; ADR-006). A long reply has many sentences, so one idiom is enough.
2. **Proved by the code:** the rule refuses ordinary idioms that state no amount: "once" in any sense except "at once", "one" outside a few pronoun patterns, "twice" and "double" in "think twice" and "double-check", and in Swahili every "moja" ("moja kwa moja", "kila moja") because Swahili has no pronoun exception (section 3a). Ordinal words in idioms ("first aid", "second-hand", "third party", "kwanza" as an opener) are refused by komy's own decision (Q-185).
3. **Proved by the code:** the instruction text names none of the everyday traps. It says "no number word" and "no amount word" in general, and names ordinals only as "first, second, third and so on, first aid, at first or first of all, kwanza, pili, wa tano, ya sita". It does not name "once", "one another", "one by one", "twice", "double-check", "moja kwa moja", "kila moja", or the digit forms "3rd", "11th". It does not say that one slip withholds the whole reply, and I found no guidance on how to order an explanation without ordinals (section 1).
4. **Proved by the code (reading T-065 against the code):** T-067 left the rule, the reader, the ordinal list, the allow-list and the instruction text unchanged, so the T-065 first-reason counts still describe the current rule (section 2).
5. **Most likely:** the Swahili share. In step 2, 39 of 50 Swahili replies had number as the first reason and none of the 50 was shown. Swahili replies were also longer (median 3003 against 2214 word-pieces), and ordinary Swahili uses "moja" in common idioms that the reader always reads as 1. This fits the counts, but without reply text it is not proved.
6. **Most likely:** length and number of sections. Step 2 replies are about twice as long as step 1 replies (median 2572 against 1255), and the number-first step 2 replies were longer than the five shown (2697 against 2095). Only five replies were shown, so this is a pattern, not proof.
7. **Most likely, in part:** some refusals are the rule working as intended. A real reply may well hold a true count or order ("two rooms", "the third week", "twice a day", "first, ... second ..."), which the instruction forbids. Claude may also slip into ordinary ordering words when it explains steps.

What the evidence cannot explain: no reply text was kept (privacy rule), so the real wording and the share of harmless against on-purpose cases among the 92 number or ordinal first refusals (66 + 26) are not known, and the made-up set gives no rate. The `sub_reason` counts are lower bounds. The made-up tallies must not be read as a percentage of real replies.

The one step that would settle it (**paid**, needs komy's new key and per-run approval; not part of this task; "no more test" has been said): a small paid sample (20 replies about USD 0.46, KES 60; 40 replies about USD 0.93, KES 121, from the T-065 average of USD 0.0232 a reply) that records only which rule fired and the word it matched, never the reply text. This is option G below.

## Section 5 (AC5). Options for komy (none chosen, none preferred)

Scale for cost: T-065 spent USD 3.7093 (about KES 482 at 130 per USD) for 160 requests, an average of USD 0.0232 (about KES 3.0) a reply; step 1 about USD 0.014 and step 2 about USD 0.029 a reply. Costs are scale figures, not quotes. "Most it could move" is on the T-065 numbers (shown now: 5 of 100 and 5 of 60), as an upper bound that ignores the other rules. **No option on this rule alone is shown to reach 95 of 100.** The ADR-004 amendment of Q-197 would be made together with whichever option changes the check; this report does not make it.

| Option | What it is | Cost (USD / KES at 130) | Safety and requirement impact (decision it would touch) | Size of change | Paid run and new key? | Most it could move on the T-065 numbers |
| --- | --- | --- | --- | --- | --- | --- |
| A. Do nothing / stop here | Rule and instructions stay as they are; the 95-of-100 answer stays NO | 0 / 0 | None | None | No | Nothing: 5 of 100 and 5 of 60 |
| B. Tell Claude more | Name the everyday traps in the step 1 and step 2 instruction text (once, one another, one by one, twice, double-check, moja kwa moja, kila moja, "write no ordinal even in idioms"; and that one slip withholds the whole reply); no check change | Staff time; proving it: rerun of 160 about 3.71 / 482, step 2 only (100) about 2.85 / 371, 20-reply sample about 0.46 / 60 | None to the safety rules; touches ADR-023 (2) and ADR-006 instruction wording; the NFR-006 set runs on every instruction change | Small: edit the two instruction texts | Yes, to prove it works | Up to the number and ordinal first refusals: 71 of 100 and 31 of 60 if every one were avoided; the real gain depends on how much Claude changes, unknown |
| C. Widen the reviewed allow-list | Add fixed expressions that hold no ordinal and state no amount, each with komy's own word: for example "one another", "kila moja", "moja kwa moja", "for one thing", "think twice", the conjunction "once you ..." | Staff time; the NFR-006 rerun on made-up text costs nothing in Claude; proving on real replies is a paid run (as in B) | Inside what komy allowed in principle (Q-184, Q-106; ADR-004 (3a): reviewed file, new fingerprint, NFR-006 rerun); per-entry decisions as for "once" in the allow-list review; the harmless label of each entry is komy's to judge; a wrongly allowed phrase could hide a real count ("once a day") | Small to medium: allow-list file, its pinned fingerprint, tests, NFR-006 set | Not to change; yes to prove on real replies | Only the harmless share of the 66 + 26 first refusals, unknown; at most 71 of 100 and 31 of 60 |
| D. Let ordinals pass in named fixed non-counting expressions | "first aid", "at first", "second-hand", "third party", "kwanza" as "to begin with" pass | Staff time; proof as in B | Reverses komy's answers Q-184 and Q-185 ("refused in any sense"; "eleventh-hour" refused) and touches ADR-004 (3), FR-003, the NFR-006 bad texts and ADR-023 (2); the reader reads these ordinals as numbers too, so the reader changes as well; komy decision only | Medium: ordinal list, reader, check, tests | Not to change; yes to prove | Only the ordinal first refusals: step 2 5 + 6 = 11 of 100; step 1 5 + 11 = 16 of 60 |
| E. Give the planner a second try on a refusal | On a refusal ask Claude once to rewrite | An extra request per refused reply: about USD 0.014 to 0.029 (KES 1.9 to 3.7) each; for a T-065-like run, the 150 refused replies (55 + 95) would add about USD 3.5 (KES 454); the cost caps BR-006 and NFR-005 would count it | Changes ADR-006 ("a refusal is lasting, never retried"), FR-012 counts and per-reply cost; the rewrite meets the same check | Medium: planner flow, counts, tests | Yes, to prove | Up to all replies in theory (a rewrite may trip again); unknown |
| F. Give Claude less room | Shorter sections, or split step 2 into two requests (ADR-006 already names a split for time) | Staff time plus a rerun; a split adds one more request per step 2 (not measured; one request costs about USD 0.014 to 0.029) | Touches ADR-006, the layout rule, FR-003 and the NFR-006 set; the farmer may read less | Large: request, instructions, tests | Yes | Unknown; fewer sentences give fewer chances, but the Swahili idioms stay refused |
| G. A small paid sample, recording only the rule and the matched word, not reply text | The confirmation step for B to D | 20 replies about 0.46 / 60; 40 replies about 0.93 / 121 | None to the check; the kit must keep the privacy rule; komy decides whether recording matched words is allowed | Small: kit change | Yes: komy's new key and per-run approval (komy has said "no more test", so this is an option, never a step of this task) | Nothing by itself; it shows the real share per wording |
| H. Accept a lower pass share than 95 of 100 | Change the target | 0 | Changes the requirement text komy approved (the nearest text is the 95 per cent measure at v029 line 2486, a timing measure; where the pass-share target sits is for the lead and komy to confirm); komy decision only | Small in code; large in meaning | No | Nothing on the counts: 5 of 100 stays |
| I. Close the reader gaps (tighter, not looser) | Make the reader see "kimoja", "viwili", "wawili", "mmoja", "a single", "a couple", "a pair", "a hundred", "a one-off" and the like | Staff time; the NFR-006 set rerun | Tighter than today: closes holes in DEC-033 ("no number outside a slot"); touches the reader, FR-003 and NFR-006; will refuse more real replies | Medium: reader, tests | Not to change | Moves the other way: more refusals; may be combined with C or D |
| J. Withhold only the tripping sentence | Drop or replace the offending sentence and show the rest | Staff time | Changes the rule that no part of an unchecked text is shown (ADR-004 (5), the check reads whole replies); a partial text may read oddly or lose a warning; FR-003, FR-012 | Large | Yes, to prove | Up to all replies whose only trouble is a harmless idiom; unknown |

Notes: B, C and D can be combined; each combination reruns NFR-006. T-067's best case for the word lists alone was 34 of 100 and 34 of 60, and the two upper bounds cannot be added. Choosing among these is komy's decision (S13).

## What is proved and what is not

Proved (code reading, offline run on made-up text, recorded counts): the rule's behaviour at 2b70b12 with file and line; which of the made-up ordinary sentences it refuses and with which entry; which amount-stating wordings it misses; that the instruction text names none of the idiom traps; that T-067 did not change the rule; the first-reason counts from T-065 and the upper bounds.

Not proved: what Claude wrote in the T-065 replies; the share per wording; how many of the 92 number or ordinal first refusals were harmless; and whether naming the traps (option B) would change Claude's replies. No change was made to kenya-poultry, the instructions, the lists, the reader, the check, the requests, the caps or any money setting; no key was held and no request was made.

## Files in this folder

- `report.md`: this report.
- `count-number-share.py`, `count-number-share-output.txt`: the counts (section 2).
- `offline-check.py`, `offline-check-output.txt`: the made-up-sentence run (section 3).
- `release-hashes.txt`, `release-diff-b991c23-2b70b12.txt`: sha256 of the release files used, the statement that the run copy matches the clone at 2b70b12, and the diff of the number, ordinal, reader, list and instruction files between the T-065 release and 2b70b12.
