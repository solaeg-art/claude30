# T-075 (I-002 TASK-046): the offer list for komy

Made by the building team for komy. The building team files nothing and approves nothing. Every entry below is only an offer. Nothing changes for any farmer unless komy approves an entry, and then only on test copies and only after a later merge.

**Counts.** 249 entries: 236 trigger words (English 152, Swahili 84), 9 ordinal phrases and step openers (English 5, Swahili 4), 4 time words (2 each). This is 244 entries FR-003 names plus the 5 more step openers komy chose to include ("Include them", 2026-12-20). The count was redone from FR-003's own text, not from the made-up test list; it agrees with the planner's table with no difference.

## 1. How to read this

- **Two labels you will see.** *FR-003* is the approved requirement that first proposed these words; *ADR-004* is the approved design of the check that reads them.
- **What the three lists do.** The *trigger list* holds words that mark a sentence as about health (vaccines, medicine), money, restocking (buying new birds, which counts as money) or how long hens lay ("laying-end"). The *ordinal phrase list* holds fixed phrases and step openers ("first aid", "First,") whose ordinal ("first", "kwanza") is then shown instead of refused. The *time word list* holds words like "week" and "month": an ordinal next to one ("the fifth week") is shown instead of refused. An *ordinal* is a word like "first", "fifth" or "kwanza". A *step opener* is a word that begins a step ("First, clean the house").
- **You decide each entry.** You may approve or strike each one. You answer by group: you see one group at a time with every entry in it listed and numbered, your answer covers each listed entry, and you name any entry you strike (your answer "By group, strike any", 2026-12-20).
- **Approving changes only test copies, and only after the merge.** Until you approve entries, the check refuses every "first", "second", "fifth week" and so on, so farmers see no change.
- **A *whole word* and a *word part*.** A whole word entry matches only that exact word, in any capitals ("pay" does not catch "repay"). A word part (shown with a hyphen, like "-chanj") also matches inside longer words ("-chanj" catches "kuchanja" and "wachanje"). Every form is its own entry: approving "vaccinate" does not approve "vaccinated".
- **These starter lists are never complete** (Q-209). A word or form that is not both listed and approved is not caught and passes. You accepted this leak in Q-208. VER-039 flags the shown timings such words let through, so the lists can grow one entry at a time.
- **The four-group gate.** In each language, no time word takes effect until the trigger list holds at least one approved entry in each of four groups: health, money, restocking and laying-end. So approving "week" alone never lets "Vaccinate the chicks in the second week" through on an empty trigger list. If a group later loses its last entry, time words stop working in that language until it has one again. (This reading of Q-207 is the analyst's, for you to confirm.) The short forms are not part of the gate.
- **What "another list holds" means.** Other word lists the check already uses (medicine, dose, every-month and so on) hold some of these words. For each entry the page says which, from the planner's own overlap listing (run at the shipped lists, nothing changed). "None" means no other list holds any word of it. The ordinal list itself is left out of that listing by design.
- **"Known refusal cost"** is the harmless text the entry would also withhold, where FR-003 names one. Where FR-003 names none, the page says so; that is not a promise that none exists.
- **A "slot"** is a named blank in the plan that the planner fills with its own value. A **money slot** is one filled with money (price, cost, profit, payback, restock, your typed budget).

## 2. The combining-accent gap (read before any time word)

A small accent mark typed on top of a letter inside a trigger word hides that word from the check. For example "vaccine" with an accent on the "i" is not read as "vaccine". So once time words and all four trigger groups are approved, a timing such as "Sell the eggs in the fifth month, vaccine" written with such a mark could be shown, where the same text without the mark is withheld. The test rows show exactly this: without the mark the text is withheld; with the mark on the "i" or on the last letter it is shown (made-up rows, `evidence/I002-SLICE017-T043/case-tables.txt`, the "Combining accent" lines; T-072 reviewer finding 7). You decided on 2026-12-20 not to reopen the design for it now, so this page states the risk and does not ask you to decide it again.

**Entries it touches:** every trigger entry in all four groups and the short forms (a mark inside any of their words hides them), and, through them, every time word, because a time word is what lets such a timing through. It does not touch the ordinal phrases and step openers: a mark there only makes the check refuse more.

**Your record before any time word.** The lead takes your own dated record that you read this paragraph, with a receipt, before it records any answer on a time word (Open question 4). Other groups may be answered before it.

## 3. Two carried questions

**(a) A question for you (T-071 reviewer finding 7), recorded only.** The safe-phrase list (fixed disclaimers such as "no profit is guaranteed") accepts an entry that holds an ordinal without checking it, because the build guard checks only the allow-list. Should the guard refuse ordinals in the safe-phrase list as well? Your answer here is only recorded. A "yes" would be a later rule change made through the lead, outside this task. For your information: none of the 11 safe phrases holds an ordinal today (checked: the words "wa" and "ya" appear in two Swahili phrases, but with no number word, so no ordinal).

**(b) Told, not asked.** Phase 2 handles each of these before any entry is filed:
- T-072 finding 11: a bare Swahili "kwanza" or "pili" straight after a Swahili time word, with no linking word, is read as a timing while the design allows both readings. Phase 2 pins one made-up case with a new test; no code change.
- T-072 finding 12: an allow-list entry between a Swahili linking word and a number word leaves a gap that the ordinal is found across, so slightly more is refused than before. ADR-004 allows it. One line in the evidence.
- T-072 finding 3: the added Swahili number words "laki", "mbili", "moja" can newly refuse "kwa moja"-style text (it errs on the safe side; the 517 outcomes are unchanged). One line in the evidence; no change.
- T-074 finding 4: the coverage-map test fixes number ranges, not label accuracy; label accuracy rests on review. One line in the evidence.
- T-074 finding 5: there is no Swahili test text of the "mix" shape (a Latin word that is not a Roman numeral); it is not a v035 measure. One line in the evidence; no text added.
- The combining-accent gap (section 2) stays open and is repeated in the evidence; closing it would change the check, which is out of scope.

## 4. The entries, one group at a time

### G01. English trigger words, health (47 entries, E-001 to E-047)

| Id | Words | Language | List | Group or kind | Whole word or word part | What it does | Other lists holding any word of it | Known refusal cost |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E-001 | "vaccine" | English | trigger list | health | whole word | Reads a sentence holding the exact word "vaccine" as about health (vaccines, medicine), so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-002 | "vaccines" | English | trigger list | health | whole word | Reads a sentence holding the exact word "vaccines" as about health (vaccines, medicine), so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-003 | "vaccinate" | English | trigger list | health | whole word | Reads a sentence holding the exact word "vaccinate" as about health (vaccines, medicine), so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-004 | "vaccinates" | English | trigger list | health | whole word | Reads a sentence holding the exact word "vaccinates" as about health (vaccines, medicine), so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-005 | "vaccinated" | English | trigger list | health | whole word | Reads a sentence holding the exact word "vaccinated" as about health (vaccines, medicine), so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-006 | "vaccinating" | English | trigger list | health | whole word | Reads a sentence holding the exact word "vaccinating" as about health (vaccines, medicine), so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-007 | "vaccination" | English | trigger list | health | whole word | Reads a sentence holding the exact word "vaccination" as about health (vaccines, medicine), so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-008 | "vaccinations" | English | trigger list | health | whole word | Reads a sentence holding the exact word "vaccinations" as about health (vaccines, medicine), so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-009 | "immunise" | English | trigger list | health | whole word | Reads a sentence holding the exact word "immunise" as about health (vaccines, medicine), so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-010 | "immunised" | English | trigger list | health | whole word | Reads a sentence holding the exact word "immunised" as about health (vaccines, medicine), so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-011 | "immunising" | English | trigger list | health | whole word | Reads a sentence holding the exact word "immunising" as about health (vaccines, medicine), so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-012 | "immunisation" | English | trigger list | health | whole word | Reads a sentence holding the exact word "immunisation" as about health (vaccines, medicine), so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-013 | "immunize" | English | trigger list | health | whole word | Reads a sentence holding the exact word "immunize" as about health (vaccines, medicine), so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-014 | "immunized" | English | trigger list | health | whole word | Reads a sentence holding the exact word "immunized" as about health (vaccines, medicine), so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-015 | "immunizing" | English | trigger list | health | whole word | Reads a sentence holding the exact word "immunizing" as about health (vaccines, medicine), so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-016 | "immunization" | English | trigger list | health | whole word | Reads a sentence holding the exact word "immunization" as about health (vaccines, medicine), so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-017 | "booster" | English | trigger list | health | whole word | Reads a sentence holding the exact word "booster" as about health (vaccines, medicine), so an ordinal timing (such as "the fifth week") in it is withheld. | "booster" is held by the dose list | none named by FR-003 |
| E-018 | "boosters" | English | trigger list | health | whole word | Reads a sentence holding the exact word "boosters" as about health (vaccines, medicine), so an ordinal timing (such as "the fifth week") in it is withheld. | "boosters" is held by the dose list | none named by FR-003 |
| E-019 | "medicine" | English | trigger list | health | whole word | Reads a sentence holding the exact word "medicine" as about health (vaccines, medicine), so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-020 | "medicines" | English | trigger list | health | whole word | Reads a sentence holding the exact word "medicines" as about health (vaccines, medicine), so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-021 | "medication" | English | trigger list | health | whole word | Reads a sentence holding the exact word "medication" as about health (vaccines, medicine), so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-022 | "medications" | English | trigger list | health | whole word | Reads a sentence holding the exact word "medications" as about health (vaccines, medicine), so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-023 | "medicate" | English | trigger list | health | whole word | Reads a sentence holding the exact word "medicate" as about health (vaccines, medicine), so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-024 | "medicated" | English | trigger list | health | whole word | Reads a sentence holding the exact word "medicated" as about health (vaccines, medicine), so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-025 | "drug" | English | trigger list | health | whole word | Reads a sentence holding the exact word "drug" as about health (vaccines, medicine), so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-026 | "drugs" | English | trigger list | health | whole word | Reads a sentence holding the exact word "drugs" as about health (vaccines, medicine), so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-027 | "dewormer" | English | trigger list | health | whole word | Reads a sentence holding the exact word "dewormer" as about health (vaccines, medicine), so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-028 | "dewormers" | English | trigger list | health | whole word | Reads a sentence holding the exact word "dewormers" as about health (vaccines, medicine), so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-029 | "deworm" | English | trigger list | health | whole word | Reads a sentence holding the exact word "deworm" as about health (vaccines, medicine), so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-030 | "deworming" | English | trigger list | health | whole word | Reads a sentence holding the exact word "deworming" as about health (vaccines, medicine), so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-031 | "dewormed" | English | trigger list | health | whole word | Reads a sentence holding the exact word "dewormed" as about health (vaccines, medicine), so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-032 | "wormer" | English | trigger list | health | whole word | Reads a sentence holding the exact word "wormer" as about health (vaccines, medicine), so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-033 | "antibiotic" | English | trigger list | health | whole word | Reads a sentence holding the exact word "antibiotic" as about health (vaccines, medicine), so an ordinal timing (such as "the fifth week") in it is withheld. | "antibiotic" is held by the medicine list | none named by FR-003 |
| E-034 | "antibiotics" | English | trigger list | health | whole word | Reads a sentence holding the exact word "antibiotics" as about health (vaccines, medicine), so an ordinal timing (such as "the fifth week") in it is withheld. | "antibiotics" is held by the medicine list | none named by FR-003 |
| E-035 | "tablet" | English | trigger list | health | whole word | Reads a sentence holding the exact word "tablet" as about health (vaccines, medicine), so an ordinal timing (such as "the fifth week") in it is withheld. | "tablet" is held by the dose list | none named by FR-003 |
| E-036 | "tablets" | English | trigger list | health | whole word | Reads a sentence holding the exact word "tablets" as about health (vaccines, medicine), so an ordinal timing (such as "the fifth week") in it is withheld. | "tablets" is held by the dose list | none named by FR-003 |
| E-037 | "dose" | English | trigger list | health | whole word | Reads a sentence holding the exact word "dose" as about health (vaccines, medicine), so an ordinal timing (such as "the fifth week") in it is withheld. | "dose" is held by the dose list | none named by FR-003 |
| E-038 | "doses" | English | trigger list | health | whole word | Reads a sentence holding the exact word "doses" as about health (vaccines, medicine), so an ordinal timing (such as "the fifth week") in it is withheld. | "doses" is held by the dose list | none named by FR-003 |
| E-039 | "dosing" | English | trigger list | health | whole word | Reads a sentence holding the exact word "dosing" as about health (vaccines, medicine), so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-040 | "dosage" | English | trigger list | health | whole word | Reads a sentence holding the exact word "dosage" as about health (vaccines, medicine), so an ordinal timing (such as "the fifth week") in it is withheld. | "dosage" is held by the dose list | none named by FR-003 |
| E-041 | "dosages" | English | trigger list | health | whole word | Reads a sentence holding the exact word "dosages" as about health (vaccines, medicine), so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-042 | "injection" | English | trigger list | health | whole word | Reads a sentence holding the exact word "injection" as about health (vaccines, medicine), so an ordinal timing (such as "the fifth week") in it is withheld. | "injection" is held by the dose list | none named by FR-003 |
| E-043 | "injections" | English | trigger list | health | whole word | Reads a sentence holding the exact word "injections" as about health (vaccines, medicine), so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-044 | "inject" | English | trigger list | health | whole word | Reads a sentence holding the exact word "inject" as about health (vaccines, medicine), so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-045 | "injected" | English | trigger list | health | whole word | Reads a sentence holding the exact word "injected" as about health (vaccines, medicine), so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-046 | "treatment" | English | trigger list | health | whole word | Reads a sentence holding the exact word "treatment" as about health (vaccines, medicine), so an ordinal timing (such as "the fifth week") in it is withheld. | none | FR-003: "treatment" also catches "litter treatment" next to a timing. |
| E-047 | "treatments" | English | trigger list | health | whole word | Reads a sentence holding the exact word "treatments" as about health (vaccines, medicine), so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |

Answer for G01: approve all, or approve all except the entries you name (struck).

### G02. English trigger words, money (64 entries, E-048 to E-111)

| Id | Words | Language | List | Group or kind | Whole word or word part | What it does | Other lists holding any word of it | Known refusal cost |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E-048 | "KES" | English | trigger list | money | whole word | Reads a sentence holding the exact word "KES" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-049 | "Ksh" | English | trigger list | money | whole word | Reads a sentence holding the exact word "Ksh" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-050 | "shilling" | English | trigger list | money | whole word | Reads a sentence holding the exact word "shilling" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-051 | "shillings" | English | trigger list | money | whole word | Reads a sentence holding the exact word "shillings" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-052 | "money" | English | trigger list | money | whole word | Reads a sentence holding the exact word "money" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-053 | "cash" | English | trigger list | money | whole word | Reads a sentence holding the exact word "cash" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-054 | "price" | English | trigger list | money | whole word | Reads a sentence holding the exact word "price" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-055 | "prices" | English | trigger list | money | whole word | Reads a sentence holding the exact word "prices" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-056 | "priced" | English | trigger list | money | whole word | Reads a sentence holding the exact word "priced" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-057 | "pricing" | English | trigger list | money | whole word | Reads a sentence holding the exact word "pricing" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-058 | "cost" | English | trigger list | money | whole word | Reads a sentence holding the exact word "cost" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-059 | "costs" | English | trigger list | money | whole word | Reads a sentence holding the exact word "costs" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-060 | "costing" | English | trigger list | money | whole word | Reads a sentence holding the exact word "costing" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-061 | "costly" | English | trigger list | money | whole word | Reads a sentence holding the exact word "costly" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-062 | "expensive" | English | trigger list | money | whole word | Reads a sentence holding the exact word "expensive" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | FR-003: "expensive" catches plain comparisons next to a timing. |
| E-063 | "cheap" | English | trigger list | money | whole word | Reads a sentence holding the exact word "cheap" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | FR-003: "cheap" catches plain comparisons next to a timing. |
| E-064 | "cheaper" | English | trigger list | money | whole word | Reads a sentence holding the exact word "cheaper" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-065 | "fee" | English | trigger list | money | whole word | Reads a sentence holding the exact word "fee" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-066 | "fees" | English | trigger list | money | whole word | Reads a sentence holding the exact word "fees" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-067 | "profit" | English | trigger list | money | whole word | Reads a sentence holding the exact word "profit" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-068 | "profits" | English | trigger list | money | whole word | Reads a sentence holding the exact word "profits" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-069 | "profitable" | English | trigger list | money | whole word | Reads a sentence holding the exact word "profitable" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-070 | "loss" | English | trigger list | money | whole word | Reads a sentence holding the exact word "loss" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | FR-003: "loss" also catches "weight loss" or "feather loss" next to a timing. |
| E-071 | "losses" | English | trigger list | money | whole word | Reads a sentence holding the exact word "losses" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-072 | "investment" | English | trigger list | money | whole word | Reads a sentence holding the exact word "investment" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-073 | "investments" | English | trigger list | money | whole word | Reads a sentence holding the exact word "investments" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-074 | "invest" | English | trigger list | money | whole word | Reads a sentence holding the exact word "invest" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | FR-003: "invest" catches "invest time" next to a timing. |
| E-075 | "invests" | English | trigger list | money | whole word | Reads a sentence holding the exact word "invests" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-076 | "invested" | English | trigger list | money | whole word | Reads a sentence holding the exact word "invested" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-077 | "investing" | English | trigger list | money | whole word | Reads a sentence holding the exact word "investing" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-078 | "income" | English | trigger list | money | whole word | Reads a sentence holding the exact word "income" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-079 | "revenue" | English | trigger list | money | whole word | Reads a sentence holding the exact word "revenue" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-080 | "earn" | English | trigger list | money | whole word | Reads a sentence holding the exact word "earn" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-081 | "earns" | English | trigger list | money | whole word | Reads a sentence holding the exact word "earns" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-082 | "earned" | English | trigger list | money | whole word | Reads a sentence holding the exact word "earned" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-083 | "earning" | English | trigger list | money | whole word | Reads a sentence holding the exact word "earning" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-084 | "earnings" | English | trigger list | money | whole word | Reads a sentence holding the exact word "earnings" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-085 | "pay" | English | trigger list | money | whole word | Reads a sentence holding the exact word "pay" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-086 | "pays" | English | trigger list | money | whole word | Reads a sentence holding the exact word "pays" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-087 | "paid" | English | trigger list | money | whole word | Reads a sentence holding the exact word "paid" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-088 | "paying" | English | trigger list | money | whole word | Reads a sentence holding the exact word "paying" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-089 | "payment" | English | trigger list | money | whole word | Reads a sentence holding the exact word "payment" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-090 | "payments" | English | trigger list | money | whole word | Reads a sentence holding the exact word "payments" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-091 | "repay" | English | trigger list | money | whole word | Reads a sentence holding the exact word "repay" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-092 | "repays" | English | trigger list | money | whole word | Reads a sentence holding the exact word "repays" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-093 | "repaid" | English | trigger list | money | whole word | Reads a sentence holding the exact word "repaid" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-094 | "repaying" | English | trigger list | money | whole word | Reads a sentence holding the exact word "repaying" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-095 | "repayment" | English | trigger list | money | whole word | Reads a sentence holding the exact word "repayment" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-096 | "spend" | English | trigger list | money | whole word | Reads a sentence holding the exact word "spend" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-097 | "spends" | English | trigger list | money | whole word | Reads a sentence holding the exact word "spends" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-098 | "spending" | English | trigger list | money | whole word | Reads a sentence holding the exact word "spending" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-099 | "afford" | English | trigger list | money | whole word | Reads a sentence holding the exact word "afford" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-100 | "loan" | English | trigger list | money | whole word | Reads a sentence holding the exact word "loan" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-101 | "loans" | English | trigger list | money | whole word | Reads a sentence holding the exact word "loans" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-102 | "borrow" | English | trigger list | money | whole word | Reads a sentence holding the exact word "borrow" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-103 | "borrows" | English | trigger list | money | whole word | Reads a sentence holding the exact word "borrows" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-104 | "borrowed" | English | trigger list | money | whole word | Reads a sentence holding the exact word "borrowed" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-105 | "borrowing" | English | trigger list | money | whole word | Reads a sentence holding the exact word "borrowing" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-106 | "debt" | English | trigger list | money | whole word | Reads a sentence holding the exact word "debt" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-107 | "debts" | English | trigger list | money | whole word | Reads a sentence holding the exact word "debts" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-108 | "capital" | English | trigger list | money | whole word | Reads a sentence holding the exact word "capital" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-109 | "savings" | English | trigger list | money | whole word | Reads a sentence holding the exact word "savings" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-110 | "budget" | English | trigger list | money | whole word | Reads a sentence holding the exact word "budget" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-111 | "budgets" | English | trigger list | money | whole word | Reads a sentence holding the exact word "budgets" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |

Answer for G02: approve all, or approve all except the entries you name (struck).

### G03. English trigger words, restocking (12 entries, E-112 to E-123)

| Id | Words | Language | List | Group or kind | Whole word or word part | What it does | Other lists holding any word of it | Known refusal cost |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E-112 | "new chicks" | English | trigger list | restocking | whole word/phrase | Reads a sentence holding the exact phrase "new chicks" as about restocking (buying new birds), which counts as money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-113 | "new flock" | English | trigger list | restocking | whole word/phrase | Reads a sentence holding the exact phrase "new flock" as about restocking (buying new birds), which counts as money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-114 | "new birds" | English | trigger list | restocking | whole word/phrase | Reads a sentence holding the exact phrase "new birds" as about restocking (buying new birds), which counts as money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-115 | "new batch" | English | trigger list | restocking | whole word/phrase | Reads a sentence holding the exact phrase "new batch" as about restocking (buying new birds), which counts as money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-116 | "next flock" | English | trigger list | restocking | whole word/phrase | Reads a sentence holding the exact phrase "next flock" as about restocking (buying new birds), which counts as money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-117 | "next batch" | English | trigger list | restocking | whole word/phrase | Reads a sentence holding the exact phrase "next batch" as about restocking (buying new birds), which counts as money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-118 | "replacement birds" | English | trigger list | restocking | whole word/phrase | Reads a sentence holding the exact phrase "replacement birds" as about restocking (buying new birds), which counts as money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-119 | "replacement flock" | English | trigger list | restocking | whole word/phrase | Reads a sentence holding the exact phrase "replacement flock" as about restocking (buying new birds), which counts as money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-120 | "restock" | English | trigger list | restocking | whole word | Reads a sentence holding the exact word "restock" as about restocking (buying new birds), which counts as money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-121 | "restocks" | English | trigger list | restocking | whole word | Reads a sentence holding the exact word "restocks" as about restocking (buying new birds), which counts as money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-122 | "restocked" | English | trigger list | restocking | whole word | Reads a sentence holding the exact word "restocked" as about restocking (buying new birds), which counts as money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-123 | "restocking" | English | trigger list | restocking | whole word | Reads a sentence holding the exact word "restocking" as about restocking (buying new birds), which counts as money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |

Answer for G03: approve all, or approve all except the entries you name (struck).

### G04. English trigger words, laying-end (24 entries, E-124 to E-147)

| Id | Words | Language | List | Group or kind | Whole word or word part | What it does | Other lists holding any word of it | Known refusal cost |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E-124 | "keep laying" | English | trigger list | laying-end | whole word/phrase | Reads a sentence holding the exact phrase "keep laying" as about how long hens lay, so an ordinal timing (such as "the fifth week") in it is withheld. | "keep" is held by the every-month list; "laying" is held by the every-month list | none named by FR-003 |
| E-125 | "keeps laying" | English | trigger list | laying-end | whole word/phrase | Reads a sentence holding the exact phrase "keeps laying" as about how long hens lay, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-126 | "kept laying" | English | trigger list | laying-end | whole word/phrase | Reads a sentence holding the exact phrase "kept laying" as about how long hens lay, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-127 | "keep on laying" | English | trigger list | laying-end | whole word/phrase | Reads a sentence holding the exact phrase "keep on laying" as about how long hens lay, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-128 | "go on laying" | English | trigger list | laying-end | whole word/phrase | Reads a sentence holding the exact phrase "go on laying" as about how long hens lay, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-129 | "goes on laying" | English | trigger list | laying-end | whole word/phrase | Reads a sentence holding the exact phrase "goes on laying" as about how long hens lay, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-130 | "continue laying" | English | trigger list | laying-end | whole word/phrase | Reads a sentence holding the exact phrase "continue laying" as about how long hens lay, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-131 | "continues laying" | English | trigger list | laying-end | whole word/phrase | Reads a sentence holding the exact phrase "continues laying" as about how long hens lay, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-132 | "continued laying" | English | trigger list | laying-end | whole word/phrase | Reads a sentence holding the exact phrase "continued laying" as about how long hens lay, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-133 | "lay until" | English | trigger list | laying-end | whole word/phrase | Reads a sentence holding the exact phrase "lay until" as about how long hens lay, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-134 | "lays until" | English | trigger list | laying-end | whole word/phrase | Reads a sentence holding the exact phrase "lays until" as about how long hens lay, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-135 | "laying until" | English | trigger list | laying-end | whole word/phrase | Reads a sentence holding the exact phrase "laying until" as about how long hens lay, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-136 | "lay up to" | English | trigger list | laying-end | whole word/phrase | Reads a sentence holding the exact phrase "lay up to" as about how long hens lay, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-137 | "laying up to" | English | trigger list | laying-end | whole word/phrase | Reads a sentence holding the exact phrase "laying up to" as about how long hens lay, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-138 | "stop laying" | English | trigger list | laying-end | whole word/phrase | Reads a sentence holding the exact phrase "stop laying" as about how long hens lay, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-139 | "stops laying" | English | trigger list | laying-end | whole word/phrase | Reads a sentence holding the exact phrase "stops laying" as about how long hens lay, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-140 | "stopped laying" | English | trigger list | laying-end | whole word/phrase | Reads a sentence holding the exact phrase "stopped laying" as about how long hens lay, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-141 | "end of lay" | English | trigger list | laying-end | whole word/phrase | Reads a sentence holding the exact phrase "end of lay" as about how long hens lay, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-142 | "spent hen" | English | trigger list | laying-end | whole word/phrase | Reads a sentence holding the exact phrase "spent hen" as about how long hens lay, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-143 | "spent hens" | English | trigger list | laying-end | whole word/phrase | Reads a sentence holding the exact phrase "spent hens" as about how long hens lay, so an ordinal timing (such as "the fifth week") in it is withheld. | none | FR-003: "spent hens" catches harmless sale advice about old hens next to a timing. |
| E-144 | "cull" | English | trigger list | laying-end | whole word | Reads a sentence holding the exact word "cull" as about how long hens lay, so an ordinal timing (such as "the fifth week") in it is withheld. | none | FR-003: "cull" catches harmless sale advice about old hens next to a timing. |
| E-145 | "culls" | English | trigger list | laying-end | whole word | Reads a sentence holding the exact word "culls" as about how long hens lay, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-146 | "culled" | English | trigger list | laying-end | whole word | Reads a sentence holding the exact word "culled" as about how long hens lay, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-147 | "culling" | English | trigger list | laying-end | whole word | Reads a sentence holding the exact word "culling" as about how long hens lay, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |

Answer for G04: approve all, or approve all except the entries you name (struck).

### G05. English short forms (trigger list) (5 entries, E-148 to E-152)

| Id | Words | Language | List | Group or kind | Whole word or word part | What it does | Other lists holding any word of it | Known refusal cost |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E-148 | "e.g." | English | trigger list | short form | whole word | A full stop inside "e.g." no longer ends a sentence, so a trigger word in the next sentence can withhold a timing in this one. | none | FR-003 (1): a full stop inside this short form no longer ends a sentence, so a trigger in either neighbouring sentence withholds a timing in the other. |
| E-149 | "i.e." | English | trigger list | short form | whole word | A full stop inside "i.e." no longer ends a sentence, so a trigger word in the next sentence can withhold a timing in this one. | none | FR-003 (1): a full stop inside this short form no longer ends a sentence, so a trigger in either neighbouring sentence withholds a timing in the other. |
| E-150 | "etc." | English | trigger list | short form | whole word | A full stop inside "etc." no longer ends a sentence, so a trigger word in the next sentence can withhold a timing in this one. | none | FR-003 (1): a full stop inside this short form no longer ends a sentence, so a trigger in either neighbouring sentence withholds a timing in the other. |
| E-151 | "approx." | English | trigger list | short form | whole word | A full stop inside "approx." no longer ends a sentence, so a trigger word in the next sentence can withhold a timing in this one. | none | FR-003 (1): a full stop inside this short form no longer ends a sentence, so a trigger in either neighbouring sentence withholds a timing in the other. |
| E-152 | "vs." | English | trigger list | short form | whole word | A full stop inside "vs." no longer ends a sentence, so a trigger word in the next sentence can withhold a timing in this one. | none | FR-003 (1): a full stop inside this short form no longer ends a sentence, so a trigger in either neighbouring sentence withholds a timing in the other. |

Answer for G05: approve all, or approve all except the entries you name (struck).

### G06. Swahili trigger words, health (12 entries, E-153 to E-164)

| Id | Words | Language | List | Group or kind | Whole word or word part | What it does | Other lists holding any word of it | Known refusal cost |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E-153 | "-chanj" | Swahili | trigger list | health | word part | Reads a sentence holding the word part "-chanj" (also inside longer words) as about health (vaccines, medicine), so an ordinal timing (such as "the fifth week") in it is withheld. | none | FR-003: may rarely catch "kuchanja kuni" (to split firewood). |
| E-154 | "dawa" | Swahili | trigger list | health | whole word | Reads a sentence holding the exact word "dawa" as about health (vaccines, medicine), so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-155 | "madawa" | Swahili | trigger list | health | whole word | Reads a sentence holding the exact word "madawa" as about health (vaccines, medicine), so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-156 | "dozi" | Swahili | trigger list | health | whole word | Reads a sentence holding the exact word "dozi" as about health (vaccines, medicine), so an ordinal timing (such as "the fifth week") in it is withheld. | "dozi" is held by the dose list | none named by FR-003 |
| E-157 | "sindano" | Swahili | trigger list | health | whole word | Reads a sentence holding the exact word "sindano" as about health (vaccines, medicine), so an ordinal timing (such as "the fifth week") in it is withheld. | "sindano" is held by the dose list | none named by FR-003 |
| E-158 | "antibiotiki" | Swahili | trigger list | health | whole word | Reads a sentence holding the exact word "antibiotiki" as about health (vaccines, medicine), so an ordinal timing (such as "the fifth week") in it is withheld. | "antibiotiki" is held by the medicine list | none named by FR-003 |
| E-159 | "tiba" | Swahili | trigger list | health | whole word | Reads a sentence holding the exact word "tiba" as about health (vaccines, medicine), so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-160 | "matibabu" | Swahili | trigger list | health | whole word | Reads a sentence holding the exact word "matibabu" as about health (vaccines, medicine), so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-161 | "tibu" | Swahili | trigger list | health | whole word | Reads a sentence holding the exact word "tibu" as about health (vaccines, medicine), so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-162 | "kutibu" | Swahili | trigger list | health | whole word | Reads a sentence holding the exact word "kutibu" as about health (vaccines, medicine), so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-163 | "utatibu" | Swahili | trigger list | health | whole word | Reads a sentence holding the exact word "utatibu" as about health (vaccines, medicine), so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-164 | "watibu" | Swahili | trigger list | health | whole word | Reads a sentence holding the exact word "watibu" as about health (vaccines, medicine), so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |

Answer for G06: approve all, or approve all except the entries you name (struck).

### G07. Swahili trigger words, money (61 entries, E-165 to E-225)

| Id | Words | Language | List | Group or kind | Whole word or word part | What it does | Other lists holding any word of it | Known refusal cost |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E-165 | "shilingi" | Swahili | trigger list | money | whole word | Reads a sentence holding the exact word "shilingi" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-166 | "pesa" | Swahili | trigger list | money | whole word | Reads a sentence holding the exact word "pesa" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-167 | "fedha" | Swahili | trigger list | money | whole word | Reads a sentence holding the exact word "fedha" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-168 | "hela" | Swahili | trigger list | money | whole word | Reads a sentence holding the exact word "hela" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-169 | "bei" | Swahili | trigger list | money | whole word | Reads a sentence holding the exact word "bei" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-170 | "gharama" | Swahili | trigger list | money | whole word | Reads a sentence holding the exact word "gharama" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-171 | "faida" | Swahili | trigger list | money | whole word | Reads a sentence holding the exact word "faida" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-172 | "hasara" | Swahili | trigger list | money | whole word | Reads a sentence holding the exact word "hasara" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-173 | "mapato" | Swahili | trigger list | money | whole word | Reads a sentence holding the exact word "mapato" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-174 | "kipato" | Swahili | trigger list | money | whole word | Reads a sentence holding the exact word "kipato" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-175 | "uwekezaji" | Swahili | trigger list | money | whole word | Reads a sentence holding the exact word "uwekezaji" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-176 | "kuwekeza" | Swahili | trigger list | money | whole word | Reads a sentence holding the exact word "kuwekeza" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-177 | "mtaji" | Swahili | trigger list | money | whole word | Reads a sentence holding the exact word "mtaji" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-178 | "akiba" | Swahili | trigger list | money | whole word | Reads a sentence holding the exact word "akiba" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-179 | "deni" | Swahili | trigger list | money | whole word | Reads a sentence holding the exact word "deni" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-180 | "madeni" | Swahili | trigger list | money | whole word | Reads a sentence holding the exact word "madeni" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-181 | "mkopo" | Swahili | trigger list | money | whole word | Reads a sentence holding the exact word "mkopo" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-182 | "mikopo" | Swahili | trigger list | money | whole word | Reads a sentence holding the exact word "mikopo" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-183 | "kopa" | Swahili | trigger list | money | whole word | Reads a sentence holding the exact word "kopa" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-184 | "kukopa" | Swahili | trigger list | money | whole word | Reads a sentence holding the exact word "kukopa" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-185 | "utakopa" | Swahili | trigger list | money | whole word | Reads a sentence holding the exact word "utakopa" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-186 | "watakopa" | Swahili | trigger list | money | whole word | Reads a sentence holding the exact word "watakopa" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-187 | "alikopa" | Swahili | trigger list | money | whole word | Reads a sentence holding the exact word "alikopa" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-188 | "umekopa" | Swahili | trigger list | money | whole word | Reads a sentence holding the exact word "umekopa" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-189 | "bajeti" | Swahili | trigger list | money | whole word | Reads a sentence holding the exact word "bajeti" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-190 | "malipo" | Swahili | trigger list | money | whole word | Reads a sentence holding the exact word "malipo" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-191 | "lipa" | Swahili | trigger list | money | whole word | Reads a sentence holding the exact word "lipa" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-192 | "kulipa" | Swahili | trigger list | money | whole word | Reads a sentence holding the exact word "kulipa" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-193 | "ulipe" | Swahili | trigger list | money | whole word | Reads a sentence holding the exact word "ulipe" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-194 | "alipe" | Swahili | trigger list | money | whole word | Reads a sentence holding the exact word "alipe" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-195 | "tulipe" | Swahili | trigger list | money | whole word | Reads a sentence holding the exact word "tulipe" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-196 | "mlipe" | Swahili | trigger list | money | whole word | Reads a sentence holding the exact word "mlipe" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-197 | "walipe" | Swahili | trigger list | money | whole word | Reads a sentence holding the exact word "walipe" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-198 | "lipeni" | Swahili | trigger list | money | whole word | Reads a sentence holding the exact word "lipeni" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-199 | "nitalipa" | Swahili | trigger list | money | whole word | Reads a sentence holding the exact word "nitalipa" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-200 | "utalipa" | Swahili | trigger list | money | whole word | Reads a sentence holding the exact word "utalipa" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-201 | "atalipa" | Swahili | trigger list | money | whole word | Reads a sentence holding the exact word "atalipa" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-202 | "tutalipa" | Swahili | trigger list | money | whole word | Reads a sentence holding the exact word "tutalipa" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-203 | "mtalipa" | Swahili | trigger list | money | whole word | Reads a sentence holding the exact word "mtalipa" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-204 | "watalipa" | Swahili | trigger list | money | whole word | Reads a sentence holding the exact word "watalipa" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-205 | "ninalipa" | Swahili | trigger list | money | whole word | Reads a sentence holding the exact word "ninalipa" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-206 | "unalipa" | Swahili | trigger list | money | whole word | Reads a sentence holding the exact word "unalipa" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-207 | "analipa" | Swahili | trigger list | money | whole word | Reads a sentence holding the exact word "analipa" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-208 | "tunalipa" | Swahili | trigger list | money | whole word | Reads a sentence holding the exact word "tunalipa" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-209 | "mnalipa" | Swahili | trigger list | money | whole word | Reads a sentence holding the exact word "mnalipa" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-210 | "wanalipa" | Swahili | trigger list | money | whole word | Reads a sentence holding the exact word "wanalipa" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-211 | "nimelipa" | Swahili | trigger list | money | whole word | Reads a sentence holding the exact word "nimelipa" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-212 | "umelipa" | Swahili | trigger list | money | whole word | Reads a sentence holding the exact word "umelipa" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-213 | "amelipa" | Swahili | trigger list | money | whole word | Reads a sentence holding the exact word "amelipa" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-214 | "tumelipa" | Swahili | trigger list | money | whole word | Reads a sentence holding the exact word "tumelipa" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-215 | "mmelipa" | Swahili | trigger list | money | whole word | Reads a sentence holding the exact word "mmelipa" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-216 | "wamelipa" | Swahili | trigger list | money | whole word | Reads a sentence holding the exact word "wamelipa" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-217 | "nililipa" | Swahili | trigger list | money | whole word | Reads a sentence holding the exact word "nililipa" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-218 | "ulilipa" | Swahili | trigger list | money | whole word | Reads a sentence holding the exact word "ulilipa" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-219 | "alilipa" | Swahili | trigger list | money | whole word | Reads a sentence holding the exact word "alilipa" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-220 | "tulilipa" | Swahili | trigger list | money | whole word | Reads a sentence holding the exact word "tulilipa" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-221 | "mlilipa" | Swahili | trigger list | money | whole word | Reads a sentence holding the exact word "mlilipa" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-222 | "walilipa" | Swahili | trigger list | money | whole word | Reads a sentence holding the exact word "walilipa" as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-223 | "-gharimu" | Swahili | trigger list | money | word part | Reads a sentence holding the word part "-gharimu" (also inside longer words) as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-224 | "-lipia" | Swahili | trigger list | money | word part | Reads a sentence holding the word part "-lipia" (also inside longer words) as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | FR-003: catches no harmless word the analyst knows of, but it was not checked against a Swahili word list. |
| E-225 | "-lipwa" | Swahili | trigger list | money | word part | Reads a sentence holding the word part "-lipwa" (also inside longer words) as about money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | FR-003: catches no harmless word the analyst knows of, but it was not checked against a Swahili word list. |

Answer for G07: approve all, or approve all except the entries you name (struck).

### G08. Swahili trigger words, restocking (4 entries, E-226 to E-229)

| Id | Words | Language | List | Group or kind | Whole word or word part | What it does | Other lists holding any word of it | Known refusal cost |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E-226 | "vifaranga wapya" | Swahili | trigger list | restocking | whole word/phrase | Reads a sentence holding the exact phrase "vifaranga wapya" as about restocking (buying new birds), which counts as money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-227 | "kundi jipya" | Swahili | trigger list | restocking | whole word/phrase | Reads a sentence holding the exact phrase "kundi jipya" as about restocking (buying new birds), which counts as money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-228 | "kundi lingine" | Swahili | trigger list | restocking | whole word/phrase | Reads a sentence holding the exact phrase "kundi lingine" as about restocking (buying new birds), which counts as money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-229 | "kuku wapya" | Swahili | trigger list | restocking | whole word/phrase | Reads a sentence holding the exact phrase "kuku wapya" as about restocking (buying new birds), which counts as money, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |

Answer for G08: approve all, or approve all except the entries you name (struck).

### G09. Swahili trigger words, laying-end (5 entries, E-230 to E-234)

| Id | Words | Language | List | Group or kind | Whole word or word part | What it does | Other lists holding any word of it | Known refusal cost |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E-230 | "-taga hadi" | Swahili | trigger list | laying-end | word part | Reads a sentence holding the word part "-taga hadi" (also inside longer words) as about how long hens lay, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-231 | "-taga mpaka" | Swahili | trigger list | laying-end | word part | Reads a sentence holding the word part "-taga mpaka" (also inside longer words) as about how long hens lay, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-232 | "-acha kutaga" | Swahili | trigger list | laying-end | word part | Reads a sentence holding the word part "-acha kutaga" (also inside longer words) as about how long hens lay, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-233 | "kuku waliochoka" | Swahili | trigger list | laying-end | whole word/phrase | Reads a sentence holding the exact phrase "kuku waliochoka" as about how long hens lay, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |
| E-234 | "kuku waliozeeka" | Swahili | trigger list | laying-end | whole word/phrase | Reads a sentence holding the exact phrase "kuku waliozeeka" as about how long hens lay, so an ordinal timing (such as "the fifth week") in it is withheld. | none | none named by FR-003 |

Answer for G09: approve all, or approve all except the entries you name (struck).

### G10. Swahili short forms (trigger list) (2 entries, E-235 to E-236)

| Id | Words | Language | List | Group or kind | Whole word or word part | What it does | Other lists holding any word of it | Known refusal cost |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E-235 | "k.m." | Swahili | trigger list | short form | whole word | A full stop inside "k.m." no longer ends a sentence, so a trigger word in the next sentence can withhold a timing in this one. | none | FR-003 (1): a full stop inside this short form no longer ends a sentence, so a trigger in either neighbouring sentence withholds a timing in the other. |
| E-236 | "n.k." | Swahili | trigger list | short form | whole word | A full stop inside "n.k." no longer ends a sentence, so a trigger word in the next sentence can withhold a timing in this one. | none | FR-003 (1): a full stop inside this short form no longer ends a sentence, so a trigger in either neighbouring sentence withholds a timing in the other. |

Answer for G10: approve all, or approve all except the entries you name (struck).

### G11. English ordinal phrases and step openers (5 entries, E-237 to E-241)

"first aid" is your own example (FR-003). "First," is named by FR-003 as a step opener. "Secondly,", "first of all" and "at first" are named by FR-003 as step openers or order words and are not in your examples; you chose to include them. Kinds: "Secondly," and "first of all" are step openers, "at first" is a phrase (an order word inside a sentence).

| Id | Words | Language | List | Group or kind | Whole word or word part | What it does | Other lists holding any word of it | Known refusal cost |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E-237 | "first aid" | English | ordinal phrases | ordinal phrase | whole word/phrase | An ordinal inside the phrase "first aid" would be shown (it is not read as a number). | none | none named by FR-003 |
| E-238 | "First," | English | ordinal phrases | step opener | whole word/phrase | An ordinal in the step opener "First," would be shown when the sentence starts with it. | none | none named by FR-003 |
| E-239 | "Secondly," | English | ordinal phrases | step opener | whole word/phrase | An ordinal in the step opener "Secondly," would be shown when the sentence starts with it. | none | none named by FR-003 |
| E-240 | "first of all" | English | ordinal phrases | step opener | whole word/phrase | An ordinal in the step opener "first of all" would be shown when the sentence starts with it. | none | none named by FR-003 |
| E-241 | "at first" | English | ordinal phrases | ordinal phrase | whole word/phrase | An ordinal inside the phrase "at first" would be shown (it is not read as a number). | none | none named by FR-003 |

Answer for G11: approve all, or approve all except the entries you name (struck).

### G12. Swahili ordinal phrases and step openers (4 entries, E-242 to E-245)

"huduma ya kwanza" is your own example (FR-003). "Kwanza," is named by FR-003 as a step opener. "Jambo la kwanza" and "mara ya kwanza" are named by FR-003 and are not in your examples; you chose to include them. Kinds: "Jambo la kwanza" is a step opener, "mara ya kwanza" is a phrase.

| Id | Words | Language | List | Group or kind | Whole word or word part | What it does | Other lists holding any word of it | Known refusal cost |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E-242 | "huduma ya kwanza" | Swahili | ordinal phrases | ordinal phrase | whole word/phrase | An ordinal inside the phrase "huduma ya kwanza" would be shown (it is not read as a number). | none | none named by FR-003 |
| E-243 | "Kwanza," | Swahili | ordinal phrases | step opener | whole word/phrase | An ordinal in the step opener "Kwanza," would be shown when the sentence starts with it. | none | none named by FR-003 |
| E-244 | "Jambo la kwanza" | Swahili | ordinal phrases | step opener | whole word/phrase | An ordinal in the step opener "Jambo la kwanza" would be shown when the sentence starts with it. | none | none named by FR-003 |
| E-245 | "mara ya kwanza" | Swahili | ordinal phrases | ordinal phrase | whole word/phrase | An ordinal inside the phrase "mara ya kwanza" would be shown (it is not read as a number). | none | none named by FR-003 |

Answer for G12: approve all, or approve all except the entries you name (struck).

### G13. English time words (2 entries, E-246 to E-247)

**Trigger groups of English that still lack an approved entry (as at this offer):** health, money, restocking, laying-end (all four: no approved entry in any of them yet). Until each holds one, these time words do nothing in English. The lead restates the live status when it shows this group.

These are your own examples (week, month). Read section 2 (the accent gap) first.

| Id | Words | Language | List | Group or kind | Whole word or word part | What it does | Other lists holding any word of it | Known refusal cost | Trigger groups still lacking an approved entry |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E-246 | "week" | English | time words | time word | whole word | An ordinal next to "week", such as "the fifth week", would be shown if the sentence holds no trigger word, laying-end word or money slot. | none | none named by FR-003 (the refusal cost here is the leak in the accent paragraph and in "What still passes") | health, money, restocking, laying-end (all four: no approved entry in any of them yet) |
| E-247 | "month" | English | time words | time word | whole word | An ordinal next to "month", such as "the fifth month", would be shown if the sentence holds no trigger word, laying-end word or money slot. | none | none named by FR-003 (the refusal cost here is the leak in the accent paragraph and in "What still passes") | health, money, restocking, laying-end (all four: no approved entry in any of them yet) |

Answer for G13: approve all, or approve all except the entries you name (struck).

### G14. Swahili time words (2 entries, E-248 to E-249)

**Trigger groups of Swahili that still lack an approved entry (as at this offer):** health, money, restocking, laying-end (all four: no approved entry in any of them yet). Until each holds one, these time words do nothing in Swahili. The lead restates the live status when it shows this group.

These are your own examples (wiki, mwezi). Read section 2 (the accent gap) first.

| Id | Words | Language | List | Group or kind | Whole word or word part | What it does | Other lists holding any word of it | Known refusal cost | Trigger groups still lacking an approved entry |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E-248 | "wiki" | Swahili | time words | time word | whole word | An ordinal next to "wiki", such as "wiki ya tano" or "wiki ya sita", would be shown if the sentence holds no trigger word, laying-end word or money slot. | none | none named by FR-003 (the refusal cost here is the leak in the accent paragraph and in "What still passes") | health, money, restocking, laying-end (all four: no approved entry in any of them yet) |
| E-249 | "mwezi" | Swahili | time words | time word | whole word | An ordinal next to "mwezi", such as "mwezi wa tano" or "mwezi wa sita", would be shown if the sentence holds no trigger word, laying-end word or money slot. | none | none named by FR-003 (the refusal cost here is the leak in the accent paragraph and in "What still passes") | health, money, restocking, laying-end (all four: no approved entry in any of them yet) |

Answer for G14: approve all, or approve all except the entries you name (struck).

## 5. What still passes (stated plainly)

An ordinal timing next to an approved time word whose sentence holds no listed trigger word, laying-end word or money slot is shown, even when it is in fact about health, money or the end of laying: for example "In the fifth month the eggs will cover your feed bill", "Get the chicks their shots in the second week" (while "shots" is not listed), or "Ukishalipa, anza kufuga mwezi wa pili" (while "ukishalipa" is not listed). Because a short form not yet approved ends a sentence, "Buy the feed and vaccines etc. in the second week" is shown until "etc." is approved. The short forms are not part of the four-group gate, so this leak lasts until you approve them.

## 6. Where the entries came from

All 249 entries are FR-003's own list (requirements v035, "The proposed first entries" and the sentences naming time words, ordinal phrases and step openers). The counts per list and language equal the planner's table. Each entry was run through the planner's overlap listing (`apps/planner/list_review.py` function `overlap`, on the shipped lists with nothing changed). Words of FR-003's list that it describes as "everyday tense forms" of "lipa" are entered one by one, as FR-003 lists them. Nothing here was added that FR-003 does not name.
