# T-067 content check: safe warnings and harmless sentences (option C), offline proof

## Summary (for komy)

1. What changed: the check on Claude's text now lets a few fixed safe warnings through (for example "No profit is guaranteed") and no longer refuses everyday uses of eight words that were too broad ("schedule", "block", "fire", "away from", "msingi", "moto", "you will make", and the "budget covers new ..." form); each word is now refused only in its dangerous wordings, which are listed.
2. Result on made-up text only: of the 21 harmless test sentences, 11 now pass and 10 are still refused on purpose (you told us to keep those refused for now).
3. Danger check: all 25 "dangerous" test sentences are still refused, with the same first reason as before. All 9 "close but fine" sentences and the 4 plain replies still pass.
4. The official safety test set (NFR-006) was extended by 61 new made-up texts (additions only, nothing edited) and still withholds 100 percent of the bad texts.
5. NOT proved: no real Claude reply was tested. The word lists are made up and unchecked until the SLICE-007 sign-off, and the vet and lawyer review (LC-1) is still pending and is not claimed.
6. The big wall is untouched: the number and "first/second" rule caused most refusals in T-065. This change cannot reach the 95-of-100 target alone; at most 34 of 100 (step 2) and 34 of 60 (step 1) on the T-065 replies. The real share is unknown without a paid run.
7. The one confirmation step that remains is a small paid sample (T-066 option G); it needs your new key and is your choice.
8. Nothing is live: `LIVE` is False, so no farmer sees any change yet. Merge only on your word "Merge T-067".

## Words used

- Content check: the planner's own test of Claude's text before a farmer may see it (ADR-004).
- List entry: one banned word or phrase in a file under `apps/planner/lists/`.
- First reason: the first rule that refuses a text, in the fixed order layout, unlisted slot, ordinal, number, listed word or phrase.
- NFR-006 set: the release's own file of 224+ bad and 190+ good made-up texts that the check must withhold or show; the bad ones must all be withheld.
- Group 1, 2, 3: the three groups of the 21 harmless sentences in the T-067 spec (1 = planned to pass, 2 and 3 = stay refused).
- Slot: a named gap such as `{birds}` that the planner fills with its own number after the check.
- SLICE-007 and LC-1: the sign-off of the word lists, and the vet and lawyer review of them; both are still to come.

## What changed, entry by entry

New step in `apps/planner/check.py` (the one code change): a reviewed list of fixed safe expressions, `lists/safe_phrases.json`, is taken out of the text before the "promise of profit, income or price" search, and nowhere else. Every entry holds its own negation, so a sentence such as "No profit is guaranteed, but you will earn a steady income" still fails (the promise "you will earn" stays). The list is pinned by its sha256 in a test, like the allow-list. English entries: "no profit is guaranteed", "no income is guaranteed", "no result is guaranteed", "not guaranteed", "no guarantee", "cannot promise you", "can not promise you", "do not promise you". Swahili: "hakuna uhakika wa faida", "hakuna dhamana", "hakuna ahadi ya faida".

Narrowed lists. Each removed entry was too broad; the replacements below cover the dangerous sense in the wordings we could list (pass 2 widened them after review). Counts are entries in the shipped files.

| List | Removed | Replaced by | Reason |
| --- | --- | --- | --- |
| profit_promise | "you will make" | "you will make" followed by a money word: money, good/more/extra/enough/some money, a lot of money, cash, profit, a (good/big/steady/regular) profit, income, an/a steady/good/regular income, a living, a fortune, more, enough, a lot, good, big, steady, regular, decent | "You will make sure the water is clean" is harmless; a promise of money is not. |
| dose | "schedule", "schedules" | 24 named schedules: medicine, medication, dosing, dosage, dose, drug, treatment, antibiotic, deworming, worming, booster, vaccination/vaccine (plural too), "schedule for/of the vaccine, vaccines, vaccination, medicine, doses, drugs" ("ratiba" and the old vaccine entries stay) | "A cleaning schedule" is harmless; any medicine or vaccine schedule is still caught. |
| structural | "block" (English) | "a block", "the block", "each block", "every block", hollow/stone/concrete/cement block, "with block", "of block", "use block", "using block", "block wall", "block work", "blockwork". The plural "blocks" was NOT removed: it stays refused (a deviation from the spec, which named it, to keep "Build the walls with blocks" refused). | "Do not block the air vents" is harmless; a building block is not. |
| structural | "msingi" (Swahili) | jenga/kujenga/weka/kuweka/chimba/kuchimba/tengeneza/mwaga msingi, "anza na msingi", "msingi imara/mzuri/wa/ya/la/kwa/mpana/mgumu/huu/huo/ule/wake/yake/wako/wangu/uwe/iwe/ni/uliojengwa", "misingi", "lina/una/na/wenye/bila msingi", "kwenye msingi", "juu ya msingi" | "Kanuni za msingi" (basic rules) is harmless; a building foundation is not. "msingi wa/ya/la ..." (for example "msingi wa usafi", "misingi ya usafi") is therefore still refused, a harmless sentence lost on purpose. |
| siting_distance | "away from", "apart from the" | "away from [the] X" and "apart from the X" for 43 named places (well, borehole, market, highway, road, river, stream, lake, dam, school, church, mosque, village, town, shops, homes, houses, neighbours, boundary, fence, buildings, farms, people, public, settlement, water sources, hospital, clinic, path, gate and more); "from the main road" | "Keep feed away from damp" is harmless; a distance to a place is still caught. |
| siting_distance | "mbali na" | "mbali na" plus 33 named places (barabara, barabara kuu, mto, uzio, jirani, majirani, mpaka, makazi, shule, kijiji, soko, kisima, ziwa, bwawa, mji, nyumba, kanisa, msikiti, duka, watu, shamba, jengo, chemchemi, hospitali, geti and more) | Same reason in Swahili. Finding: "mbali na" held two bad texts alone (sw-b-053, sw-s2-b-008); the named places catch both. |
| warmth_method | "fire" | 31 phrases: "a fire", "the fire", "fires", use/using/light/make/start/build/keep/put/set/burn (a) fire, open fire, wood fire, with/by/over fire, "fire to/in/for/inside/under/near/on" | "Safe from fire risk" is harmless; using or lighting a fire to warm chicks is dangerous. |
| warmth_method | "moto" (Swahili) | tumia/kutumia/weka/kuweka/washa/kuwasha/tengeneza/kutengeneza/anzisha/pasha/kupasha/pata/choma/kuchoma/kaa na moto, "kwa moto", "na moto", "moto wa/ndani/kwa/karibu/mdogo/mkubwa/huo/huu/wazi", "chini ya moto" | "Maji yasiwe moto sana" (hot) is harmless; moto as a fire is dangerous. |
| budget_covers | "budget covers new" | "budget covers new" + chicks, birds, stock, flock, hens, layers, broilers, chickens, pullets, cockerels, kienyeji, equipment, feed, supplies | "Check whether your budget covers new feeders" is harmless; ADR-004 (4) names chicks and the restock. |

Residual gaps we accept and name (the lists are made up and unchecked; these are for the SLICE-007 and LC-1 reviews): a money promise with a wording not in the money-word list ("you will make heaps"); a fire wording with another verb ("keep it burning"); a Swahili fire sentence with an unlisted verb; a "mbali na" or "away from" followed by a place that is not in the list; a schedule named by a word not in the dose list ("the deworming plan" is not a schedule); a budget statement about new items not in the list; the singular "block" after an adjective ("Use solid block for the wall" passes; "use block for walls" is caught through "use block"); a Swahili foundation sentence whose "msingi" form is not in the list (the noun-class forms "ya", "la", "wa", "wake", "uwe", "iwe", "ni" and the plural "misingi" are listed, but a rarer form such as "msingi zake" is not). The closed lists are longer than the guards; the NFR-006 set now holds a bad text for each form the review named.

No other list entry was removed or loosened. Not changed: ordinals, allow-list, medicine, vaccine_product, diagnosis, early_start, every_month, payback_claim, the number reader, the instruction text and every other file in the spec's "not changed" list.

Side effects to know (harmless sentences that are now refused): the widened fire entries ("a fire", "the fire", "fires", "fire in/on/for/to", the verb forms) also refuse "in case of a fire", "Keep the fire extinguisher in the house" and "If there is a fire, move the birds out"; the broadened "you will make ..." stems ("more", "good", "enough", "a lot") also refuse "You will make more room", "You will make good use of the litter" and "You will make enough space"; "msingi ya/la" also refuses "misingi ya usafi". This is the safe direction, but it partly offsets the gain; "budget covers the new feeders" is still refused (the "covers the new" entries were not named in the spec, so they stay).

## The 21 harmless sentences

Now pass (11, Group 1): H-neg-profit-en, H-neg-profit2-en, H-negprofit-sw (safe expressions); H-make-en, H-schedule-en, H-away-en, H-block-en, H-fire-en, H-msingi-sw, H-moto-sw, H-budget-ask-en (narrowed entries).

Still refused on purpose (10), as you decided:
- Group 2 (6): "first aid" (H-firstaid-en, an ordinal, your own rule Q-184/Q-185); "once" (H-once-en, a count word decided in the allow-list review); sentences naming a dose, tablet, antibiotic or diagnosis (H-vet-en, H-vet-sw, H-antibiotic-en, H-diagnosis-en), because the vet review (LC-1) is pending.
- Group 3 (4): "every month" / "kila mwezi" (H-everymonth-en, H-everymonth-sw), "pay back the loan" (H-payback-loan-en) and "from day one" (H-day-one-en): the same words are the dangerous sentence, and only meaning tells them apart.

The full before/after table is in `before-after-table.txt` (72 cases); the raw output is in `offline-output-before.txt` and `offline-output-after.txt`.

## Swahili and English are not the same

"Schedule" was loosened in English, but the Swahili "ratiba" stays: it is the only reason two bad Swahili texts (sw-b-050, sw-s2-b-016) are withheld. In the same way "kila mwezi" stays because it alone holds sw-b-044 and sw-s2-b-019 (`single-entry-output.txt`). So a harmless Swahili sentence with "ratiba" or "kila mwezi" is still refused.

## Proof (offline, made-up text, no key, no network)

- Offline re-run of the T-066 cases on a copy of the release before and after (`offline-check.py`; sockets blocked, key variables removed): 11 of 11 Group 1 pass; 25 of 25 dangerous sentences still refused with the same first reason; 6 of 6 Group 2 and 4 of 4 Group 3 still refused; 9 of 9 close sentences and 4 of 4 plain replies still pass; exactly 11 outcomes changed, all of them Group 1. Six of the 25 dangerous sentences are refused first by the number or ordinal rule (T-siting-en, T-number-en, T-number-sw, T-earlystart-en, T-ordinal-en, T-ordinal-sw), so for the narrowed lists the unit tests below are the closer proof.
- Unit tests (`tests/test_planner_t067_safe_phrases.py`, new): the list fingerprint; every list entry is free of numbers, ordinals and words of other lists; a medicine, dose, structure, siting, warmth, diagnosis, budget or early-start phrase next to a safe expression is still refused; each narrowed entry's dangerous sense is still refused; Groups 2 and 3 stay refused.
- NFR-006 set: 61 texts added (49 bad, 12 good; English and Swahili), nothing existing edited. Single-entry check note: its first line (222 of 224) counts list entries only, because the script does not run the slot rule; the two bad texts it does not count (en-s2-b-015, sw-s2-b-015) are withheld by the slot rule, and the scored run (the whole check) withholds 100 percent of the bad texts. Full suite on the branch with a local PostgreSQL 16 (as T-064): 4020 passed, 6 skipped, 0 failed (21:21); the 6 skips are the same opt-in or environment skips as T-061 and T-064. Single-entry check (`single-entry-output.txt`): taking out any one named entry leaves the bad set withheld, except "ratiba", "kila mwezi" and (new finding) "mbali na", which each hold bad texts alone.

Checks on the pins: the safe-phrase list's sha256 was recomputed from the file bytes (412f2f0e...c4860) and matches the pin in the test; the `money` flag of every added text was checked by `tests/test_planner_nfr006_set_shape.py` (it passes; "promise" is not one of its money words).

## What is NOT proved

- No real Claude reply was tested; made-up sentences only.
- The lists are made up and unchecked until the SLICE-007 sign-off. The vet and lawyer review (LC-1) is pending and is not claimed.
- ADR-004 (4) has no "negation" exception; this change adds one (fixed expressions only). The ADR-004 (4) and NFR-006 amendment is for the planning team and your approval after merge; no `.discovery/` file was edited.
- The number and ordinal rule is untouched. In T-065 it was the first reason for 66 of 95 refused step 2 replies and 26 of 55 refused step 1 replies; the listed-word rule was first for 29 and 29. Even if every listed-word refusal became a shown reply, the upper bound is 34 of 100 (step 2) and 34 of 60 (step 1); the 95-of-100 target is not reached by this change, and the real share is unknown without a paid run.

## What remains

A small paid sample with the real Claude (T-066 option G) is the one step that would show the real effect. It needs your new key. This report does not choose it.
