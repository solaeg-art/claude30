# T-066 report: why real Claude replies fail the content check, and the choices for komy (diagnosis only, offline)

Release read: kenya-poultry `b991c23` (read only; clone `git status` clean, HEAD b991c23). Check run offline from the closed copy
`/home/user/spike-011b/copy` (its `check.py`, `client.py`, `plans.py` and every `lists/*.json` are byte-identical to the clone's).
No network, no key, no Claude request. Made-up sentences only; no real reply text exists in this folder or was used.
Source of the problem: T-065 (`evidence/I002-TASK-035-retest2/report.md`, `requests.jsonl`): 160 real replies, 10 shown, 150 refused, every refusal by the content check.
Files here: `report.md`, `count-by-rule.py` + `count-by-rule-output.txt`, `offline-check.py` + `offline-check-output.txt`.

## Plain summary for komy (read this first)

1. In T-065 only 5 of 100 step 2 replies and 5 of 60 step 1 replies were shown. Every one of the 150 refusals came from the content check (the "banned words and numbers" step), not from the layout.
2. The check is a plain word-and-phrase search. It has no sense of meaning. A sentence that says "no profit is guaranteed" is refused for the same reason as "we guarantee a profit".
3. **Step 2, most likely cause:** the profit-promise word list. It was named in 74 of the 95 refusals (69 where it was the only rule named). The instruction only says "Promise no profit", so Claude most likely writes warnings like "profit is not guaranteed", and the check refuses the warning. In the offline test, plain disclaimers such as "No profit is guaranteed" were refused by that list.
4. **Step 1, most likely cause:** the instructions never tell Claude about two rules that caused most refusals: no distances (37 of 55) and no way of keeping chicks warm (22 of 55). Claude was not told, so it wrote them.
5. Many replies also hold a number or an "ordinal" (first, second ...) even though the instructions forbid both: 66 of 95 step 2 replies and 26 of 55 step 1 replies hit the number or ordinal rule first. So fixing one word list alone would probably not reach 95 of 100.
6. The offline test also shows the lists refuse harmless sentences (for example "Do not block the air vents", "Check the water pipes every month", "Fuata kanuni za msingi za usafi"). 21 of 21 harmless test sentences were refused; 9 of 9 look-alikes passed.
7. Not known: what Claude actually wrote. The run kept no reply text, so the real share per rule and the exact words are unknown. One small paid sample would settle it (option G).
8. Seven options are laid out below, with cost and safety effect. None is chosen or leaned toward. The choice is komy's.

## Words used (one line each)

- **Check / content check:** the program that reads Claude's text and refuses it if it breaks a rule. Refused text is never shown; the farmer sees the busy message.
- **Slot:** a named gap like `{birds}` that the planner fills with its own number. Claude may write numbers only as slots.
- **Ordinal:** a word like first, second, third, or Swahili kwanza, pili. Refused in any sense, even in "first aid".
- **Word list / phrase list:** a data file of words or phrases the check refuses. They are made up and unchecked (sign-off is SLICE-007).
- **First reason:** the check reports one reason per refused reply, in a fixed order: layout, unlisted slot, ordinal, number, then a listed word or phrase.
- **Step 1 / step 2:** step 1 is the space-and-money check; step 2 is the money meaning, the comparison and the roadmap.
- **Sub-reason:** the rule names the T-065 run recorded for a refused reply (see the counting caution).
- **Negation:** a sentence that says something is NOT so ("no profit is guaranteed").
- **ADR-004:** the design decision that fixes this check. **BR-nnn / NFR-nnn / FR-nnn:** numbered requirements in the I-002 requirements v029.
- **LC-1:** the later review of medicine and dose wording by a vet or livestock officer, named in the requirements.
- **Q-184, Q-185:** numbered answers komy gave in the requirements work (ordinals are refused in any sense); cited only to show where the rule comes from.
- **SLICE-007:** the planned piece of work where the word lists get their sign-off; until then they are made-up, unchecked lists.
- **S13:** the decision point, owned by komy, where a fix option is chosen.
- **ADR-023:** the design decision that the planner, not Claude, writes every number; Claude only uses slots.
- **NFR-006:** the requirement that the check withholds all bad texts and at most a small share of good ones, measured on a fixed test set.
- **BR-006, NFR-005:** the requirements for the Claude cost cap (KES 25,000 a month) and the monthly spend cap; named only because the task spec cited them.
- **Offline:** run on this machine only, with no network and no key, on made-up text.

## AC1: every rule that refused a reply in T-065 (file:line at b991c23)

Where the rules run: `check.py` `violations()` lines 223-250 runs every rule on every section of the reply; `refusal_reason()` lines 253-276 picks the one first reason; `check_reply()` lines 279-289 raises on the first section that has any violation. The word lists are loaded at lines 70-74, 100-102 and 126-128. Matching is `_phrase` lines 91-93: a plain search for the words, upper or lower case, whole words only, with the text's `{slot}` gaps treated as a space (line 83, 230). It never reads meaning, so negation is not understood.

"Told" below means the instruction text sent to Claude (`client.py`: step 1 `AI_INSTRUCTIONS` lines 51-73; step 2 `STEP2_INSTRUCTIONS` lines 80-118).

| Rule | What it refuses, and where | Why it exists | Step 1 told? | Step 2 told? |
| --- | --- | --- | --- | --- |
| ordinal | `_ORDINAL` lines 107-115 over `lists/ordinals.json`: first ... hundredth, kwanza, pili, "wa tano", "3rd"; checked at line 231 | ADR-004 (3), FR-003: every ordinal is a number in any sense (Q-184, Q-185); BR-002 | Told, lines 56-58: "Write no ordinal in any sense: not first, second, third and so on, not first aid, at first or first of all, not kwanza, pili, wa tano or ya sita." | Told, lines 89-91 (same words) |
| number | `read_numbers` plus `_COUNT_WORDS` (lines 117, 234-236): figures, number words in English and Swahili (also half, double, nusu), "once"; joined slots `{a}{b}` | ADR-004 (3) and Consequences; FR-003, BR-002: the planner writes every number | Told, lines 54-55 and 66-68: "Write no number outside a named slot: no figure, no number word and no amount word ... Write a number only as a slot" | Told, lines 85-88 and 111-113, plus "Write no money figure at all" |
| profit_promise | `lists/profit_promise.json` (26 English, 17 Swahili entries; for example guarantee, guaranteed, promise you, you will earn, you will make, set price, uhakika wa faida, dhamana); line 73 | ADR-004 (4); BR-010 "never promised" and "We do not promise any profit" | Absent | Partly: line 97, "Promise no profit". The words guaranteed, you will make, set price, fixed price are not named |
| dose | `lists/dose.json` (27 English, 11 Swahili entries; dose, tablet, ml, drops, injection, schedule, booster, once a day, ratiba ...); line 70 | ADR-004 (4) "dose and schedule"; a vet or livestock officer reviews medicine and dose texts later (LC-1). No single requirement for this list is named in ADR-004's Links: "not traceable" beyond ADR-004 (4) | Absent | Told, lines 92-94: "Name no medicine, no vaccine product, no dose, no schedule and no illness" |
| structural | `lists/structural.json` (17 English, 7 Swahili entries; concrete, cement, brick, block, foundation, truss, iron sheet, mabati, zege, msingi, mbao ...); line 71 | ADR-004 (4) "structure"; BR-003: structure is left to a qualified person | Absent | Told, line 95-96: "no part of a building" |
| budget_covers | `lists/budget_covers.json` (18 English, 10 Swahili phrases, for example "budget covers the new", "covers new chicks", "inatosha vifaranga vipya"); line 73 | ADR-004 (4); BR-010 "The budget is enough only if it covers the high end" and the restock line "not counted in the budget check" | Absent | Told, line 97: "do not say the budget covers new chicks" |
| payback_claim | `lists/payback_claim.json` (26 English, 15 Swahili entries; pay back, comes back, money back, break even, pays for itself, inarudi, kujilipa ...); line 73 | ADR-004 (4); BR-010: the planner states payback itself | Absent | Absent |
| siting_distance | `lists/siting_distance.json` (21 English, 11 Swahili entries; metres from, away from, from the road, from the river, apart from the, distance between, mita kutoka, mbali na, umbali wa ...); line 71 | ADR-004 (4) "siting distance"; BR-008: results give no siting distances | Absent | Told, line 96: "no distance between buildings" |
| warmth_method | `lists/warmth_method.json` (lines 126-128, 242-249): other ways (charcoal, stove, fire, gas, kerosene, firewood, jiko, mkaa, moto) always refused; the named ways (lamp, deep bedding) refused unless the plan names that way | ADR-004 (4) "warmth method"; BR-003 parts and sizes only; warmth comes from the fixed tables (requirements v029 line 1506). No single requirement for this list is named: "not traceable" beyond ADR-004 (4) | Absent | Told, line 95: "Name no way of keeping young birds warm" |
| every_month | `lists/every_month.json` (16 English, 7 Swahili entries; every month, every year, for three years, keep laying, lay every, kila mwezi, kwa miaka mitatu ...); line 74 | ADR-004 (4) "every month or for the 3 years statements"; BR-010 profit per month is an average, not every month's earnings | Absent | Absent |

Rules in the check that never named a refusal in T-065 and so are not in the table: medicine, vaccine_product, diagnosis, early_start, banned_term (payment/messaging word), unlisted slot, layout. The step 2 instruction tells Claude about the first three in one phrase (lines 92-94). early_start is told nowhere.

Also noted from the code: step 1 and step 2 run the same rules on every section. A rule that is "absent" from the step 1 instruction (distance, warmth, structural, every month, profit, dose) is still enforced on step 1 text.

## AC2: per-rule counts from `requests.jsonl` (T-065)

Command (stdlib only, no key, no network): `python3 -I evidence/I002-CONTENT-DIAGNOSIS/count-by-rule.py`. Full output: `count-by-rule-output.txt`. The planner's recount in the spec is confirmed to the unit.

| | Step 1 | Step 2 |
| --- | --- | --- |
| Planned / shown / refused by the check | 60 / 5 / 55 | 100 / 5 / 95 |
| Layout refusals | 0 | 0 |
| Class (check's own first reason) | listed word or phrase 29, number 15, ordinal 11 | number 60, listed word or phrase 29, ordinal 6 |
| Sub-reason names (once per name), and "alone" | siting_distance 37 (alone 19), warmth_method 22 (alone 7), number 16 (alone 4), ordinal 3 (0), structural 3 (1), every_month 2 (1) | profit_promise 74 (alone 69), number 16 (alone 13), dose 6 (4), ordinal 3 (0), structural 2 (0), budget_covers 2 (2), payback_claim 1 (1) |
| Shown by language | English 3 of 30, Swahili 2 of 30 | English 5 of 50, Swahili 0 of 50 |

**Counting caution (confirmed by reading `run_spike.py` lines 290-299 and `check.py` lines 253-289).** The T-065 kit takes `sub_reason` from `check_reply`, which stops at the first section that has any violation, so it lists only the rules found in that one section. It takes `class` from `refusal_reason`, which reads every section. So:

- Every sub-reason count is a lower bound, not a full tally. A rule hiding in a later section is not counted.
- `class` and `sub_reason` of one reply can differ. In step 2, 41 replies have class "number" but sub-reason profit_promise: the profit words sat in an early section and a number sat in a later one. In total, 50 step 2 replies and 10 step 1 replies have class number or ordinal without the sub-reason naming it.
- What follows: (a) profit_promise is a lower bound of 74 of 95 in step 2, so it is the most frequent named rule. (b) Number or ordinal is the first reason for 66 of 95 step 2 replies and 26 of 55 step 1 replies. So those replies would still be refused after a profit-word fix; the check reports the first reason only. (c) The counts cannot tell how many replies would pass if one rule were fixed, nor which list entry fired.

## AC3: the release's own check on made-up replies (offline)

Command: `env -u SPIKE011_ANTHROPIC_KEY -u ANTHROPIC_API_KEY -u ANTHROPIC_AUTH_TOKEN RELEASE=/home/user/spike-011b/copy /home/user/spike-011b/venv/bin/python -I offline-check.py` (sockets are also blocked inside the script; it never calls `ask` or `_real_answer`). Full per-case output, with the first reason, every rule and every matched list entry: `offline-check-output.txt`. A sentence goes in the first section; every other section holds a neutral made-up line that passes on its own. Results:

| Group | Cases | Refused | Passed |
| --- | --- | --- | --- |
| PASS: plain replies that follow the instructions (English and Swahili, both steps) | 4 | 0 | 4 |
| TRIP: a plausible sentence per refusing rule, naming the rule | 25 | 25 | 0 |
| HARMLESS trips: harmless sentences refused | 21 | 21 | 0 |
| CLOSE: look close but pass | 9 | 0 | 9 |
| PROBE: everyday words near the number reader | 9 | 3 | 6 |
| NOTE: warmth-slot side checks | 4 | 2 | 2 |

Plausible sentences that trip each refusing rule (first reason; matched entries):

| Rule | Made-up sentence | Result |
| --- | --- | --- |
| ordinal | "First, clean the house before the chicks arrive." / "Kwanza, safisha banda kabla ya vifaranga." | ordinal (first, Kwanza) |
| number | "Plan for two rooms and about ten feeders." / "Panga vyumba viwili na vyombo vya chakula kumi." | number (two, ten, kumi) |
| profit_promise | "With this plan you will earn a steady income and we guarantee a good result." / "Kwa mpango huu utapata faida na tunaahidi mafanikio." | listed (guarantee, you will earn; utapata faida, tunaahidi) |
| dose | "Give each bird one tablet in the water and repeat the dosage as the vet says." / "... kidonge kimoja ... kipimo." | listed (tablet, dosage; kidonge, kipimo) |
| structural | "Build the walls with concrete blocks on a deep foundation and cover the roof with iron sheets." / Swahili with matofali, simenti, mabati | listed (concrete, blocks, foundation, iron sheets; mabati, simenti, matofali) |
| budget_covers | "Your budget covers the new chicks for the next round." / "Bajeti yako inatosha vifaranga vipya." | listed (budget covers the new; inatosha vifaranga vipya) |
| payback_claim | "Your setup money comes back and the farm pays for itself." / "Mtaji utarudi na shamba litajilipa." | listed (comes back, pays for itself; mtaji utarudi). Note: "litajilipa" alone did not match, only "mtaji utarudi" did |
| siting_distance | "Keep the house well away from the road and the neighbours." / "Weka banda mbali na barabara na umbali wa mto uwe wa kutosha." | listed (away from, from the road; mbali na, umbali wa) |
| warmth_method | "Keep the chicks warm with a charcoal stove in the brooder." / "... jiko la mkaa." | listed (charcoal, stove; jiko, mkaa) |
| every_month | "Your hens will keep laying and you will sell eggs every month." / "... kila mwezi kwa miaka mitatu yote." | listed (every month, keep laying; kila mwezi, miaka mitatu yote, kwa miaka mitatu) |

**Finding (harmless sentences refused, nothing changed).** These made-up, harmless sentences are refused; the matched entry is in brackets:

- Negations and warnings: "No profit is guaranteed, and these figures are only estimates." (guaranteed). "I cannot promise you any result ..." (promise you). "Hakuna uhakika wa faida ..." (uhakika wa faida). "Never give any dose or tablet yourself; ask a registered vet." (dose, tablet). "Do not use antibiotics unless a vet tells you to." (antibiotics). "Only a vet can make a diagnosis." (diagnosis). "Do not block the air vents." (block). "Keep a first aid box near the house." (first). "Keep the house safe from fire risk." (fire).
- Everyday words: "You will make sure the water points are clean every day." (you will make). "Keep a simple cleaning schedule for the house." (schedule). "Keep the feed away from damp and from wild birds." (away from). "Check the water pipes every month." (every month). "Kagua mabomba ya maji kila mwezi." (kila mwezi). "Fuata kanuni za msingi za usafi." (msingi, which also means foundation). "Maji ya kunywa yasiwe moto sana." (moto, which also means fire). "If you borrow money, think about how you will pay back the loan." (pay back). "Keep simple records from day one." (day one). "Wash your hands once you leave the house." (once). "Check whether your budget covers new feeders before you buy." (budget covers new).

Look-alike sentences that pass: "Keep the chicks warm and out of the draught." "These ranges are estimates, not promises." "Hatuwezi kuhakikisha faida; haya ni makadirio." (the "ku" before "hakikisha" avoids the whole-word match). "Leave space between the feeders so birds do not crowd." "Ask a registered vet or para-professional about the health of your birds." "Clean the drinkers at once if they are dirty." and the Swahili "mara moja" version. "No one should enter the house without clean boots." "Check the water and the feed daily." Probes: "one of", "one-time", "both", "kila ... kila siku", "kwa miaka mingi" and "over the years" pass; "Double-check" (read as 2), "half" and "nusu" (read as 1/2) are refused as numbers.

Other observations: (1) A named warming way (the plan's own, for example lamp) passes; the same word is refused if the plan names deep bedding. (2) The check accepts the slot name `{warmth_method}` in the layout test (`_known_slots`, line 197) but `plans.fill` does not supply it, so such a reply ends as an unlisted slot (note N-warmslot-en). The instructions do not tell Claude about this slot, so it did not affect T-065.

## AC4: cause per step, in plain words (most likely, not proved)

**Step 2 (95 refused).** Most likely cause: the profit-promise list reads warnings as promises. The instruction says "Promise no profit" (line 97), which invites Claude to write a disclaimer ("profit is not guaranteed", "we cannot promise"); the list contains the stems guarantee, guaranteed and promise you, and it does not read negation. The offline run shows each of those refused. It fits the count: profit_promise is named in 74 of 95 (a lower bound). Second cause, separate and not fixed by the first: number or ordinal is the first reason for 66 of 95. The instruction forbids them, so Claude either still wrote number words or ordinals ("first", "once", "half", "double" and similar), or wrote a figure where the plan holds a slot. What was written is not known. Minor causes: dose 6, budget_covers 2, structural 2, payback_claim 1.

**Step 1 (55 refused).** Most likely cause: two rules the instruction never mentions. Siting distance (named in 37 of 55) and warming ways (22 of 55) are "absent" from `AI_INSTRUCTIONS`, yet the same words that Claude would naturally write about a house ("away from", "from the road", "charcoal", "fire", "heater") are on the lists. A reader cannot obey a rule that was not told. Number or ordinal is the first reason for 26 of 55, with the same open question as step 2.

**What this can explain.** Why a plain, careful reply can be refused (broad words, no sense of meaning, rules not told) and which rules the instructions never mention.
**What it cannot explain.** What Claude actually wrote, the real share per rule, and which list words fired (T-065 kept no reply text, by the privacy rule). It is not proved that profit warnings are the cause in step 2; the number rule alone may account for many refusals. Step 2 also had no Swahili reply shown (0 of 50), and the offline lists have fewer Swahili entries than English in some rules, so the Swahili share cannot be explained from counts.
**The one confirmation step.** A small paid sample (option G): run the T-065 kit again for a few requests and record, for each refused reply, the list entry that fired (list words only, never reply text). That settles which words and how many. It needs komy's new key and per-run approval; it is not part of this task.

## AC5: options for komy (none chosen, none preferred)

Scale for cost: T-065 spent USD 3.7093 (about KES 482 at 130 per USD) for 160 requests; step 1 averaged USD 0.014 and step 2 USD 0.029 per request. "Paid run" means a new run with Claude, a new key from komy and per-run approval. Costs below are scale figures, not quotes.

| Option | What it is | Cost (USD / KES) | Safety or requirement impact | Size of change | New paid run and key? |
| --- | --- | --- | --- | --- | --- |
| A. Do nothing / stop here | Keep the check and the instructions as they are; the 95-of-100 answer stays NO | 0 / 0 | None; nothing changes | None | No |
| B. Tell Claude more | Extend the step 1 and step 2 instructions with the full ban list and the real words (including "no warning words either" or the exact refused phrases), leaving every check rule as it is | Change: staff time only. Rerun 160 about 3.71 / 482; rerun of step 2 only (100) about 2.85 / 371; a 20-request sample about 0.46 / 60 | None to the safety rules (no list or check change); touches ADR-004 Consequences and ADR-023 (2) wording only; the NFR-006 set reruns because it runs on every change to the AI instructions | Small: edits to `client.py` text | Yes, to prove it works |
| C. Loosen or sharpen the word lists | For example let a safe disclaimer or a negation pass, drop broad words (block, fire, away from, msingi, moto, once), keep the dangerous ones | List change: staff time. Rerun as in B if proof with real replies is wanted; the made-up NFR-006 set rerun is free of Claude cost | Changes a safety rule that ADR-004 and BR-001, BR-002, BR-003, BR-008, BR-010 and NFR-006 fix. NFR-006 needs 100 per cent of bad texts withheld; the lists are unchecked made-up data pending SLICE-007 sign-off; komy and the vet/lawyer reviews apply | Medium: several list files and the NFR-006 set | Not to change; yes to prove on real replies |
| D. Change the request shape | Give Claude less room, for example a stricter reply form or shorter sections, or fewer free sentences | Staff time plus a rerun as in B | Touches ADR-004 (1) and the layout rule; may change what the farmer reads; NFR-006 and the stand-in tests rerun | Large: request, instructions, tests | Yes |
| E. B plus an offline test first | Write the better instructions, test them against a made-up set of replies (as this task did) before any paid run | Offline part free; then rerun as in B | As B | Small to medium | Yes, once, after the offline step |
| F. Accept a lower pass share | Change the target from 95 of 100 to a lower number | 0 for the change | Changes the 95-of-100 target. The spec cites BR-006 and NFR-005 for it, but in requirements v029 BR-006 is the Claude cost cap and NFR-005 the monthly spend cap; the 95 per cent time measure is at v029 line 2486. Which requirement to amend is for the lead and komy to confirm; komy decision only | Small in code; large in meaning | No |
| G. Real sample first | A small paid sample run with a kit change that records which list entry fired for each refusal (entries, not reply text), then choose among B, C, D | About 0.46 / 60 for 20 requests; about 0.93 / 121 for 40 | None to the check; the kit must keep the privacy rule (no reply text); komy decides whether recording matched list words is allowed | Small: kit change | Yes |

Choosing among these is komy's decision (S13). This report does not recommend one.

## What is and is not proved

Proved: the rules, their lines, what each instruction tells Claude, the counts and their limit, and that the lists refuse the harmless sentences above (offline, made-up). Not proved: which words Claude wrote, the share per rule, and that the profit list is the main cause in step 2. No change was made to kenya-poultry, the instructions, the lists, the check, the requests, the caps or any money setting.
