# TASK-019: lines for komy to read

From the TASK-019 evidence (branch t-038-task019, commit 1f3faef). For each line: does the Swahili read naturally and say the same as the English? Is the English right? Mark any line that is wrong.

Two reviewer notes for your reading:
- Line 78 (the unreadable-number line) shows the largest number the form takes, 1,000,000,000,000. Keep it, or drop that part?
- On one page the budget shows as "KES 2,000,000" in one place and "KES 2000000" in another. This is saved to fix in a later piece.

## AC7: komy's reading table

komy (or a Swahili speaker he trusts) reads every line below before this task merges. "Reads naturally" and "says the same" are for the Swahili beside its English line. A line marked wrong is fixed and read again. The "Requirements' wording" column shows what the requirements give for a line, so komy can compare. Every Swahili line here is the implementer's draft, not from a translator. Pass 2 changes: the estimate line now carries the requirements' proposed English wording word for word (the pass 1 line was the implementer's own); `fr009_unreadable` is new.

Two things komy should know about the form (F6): the form works without script, so it **always shows both flock-start questions** (layers and improved kienyeji) whether or not the type is ticked, and no flock-start question for broilers; only a ticked layers or kienyeji type needs an answer, and a missing one is named. And (F2): a budget band value sent by an old form is named as "not one of the choices on this form", on its own line.

### wording.json

#### The form: headings, statements, field labels, choices, ranges

| # | Entry | English | Swahili | Requirements' wording, if it gives any | Note | Read by komy: reads naturally? says the same? (to fill) |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `form_heading` (changed) | Plan your poultry farm | Panga shamba lako la kuku | none given: the implementer's draft |  | |
| 2 | `choice_kept_layers` (changed) | Kept chickens as a business before | Nimewahi kufuga kuku kama biashara | FR-001 (Q-141): "kept chickens as a business before" |  | |
| 3 | `coverage_statement` | This planner covers layers, broilers and improved kienyeji, on deep litter only. | Mpangaji huu ni wa tabaka, broileri na kienyeji walioboreshwa, kwa taka nzito pekee. | FR-001: "The page states that it covers layers, broilers and improved kienyeji, on deep litter only." (the sentence is the implementer's) |  | |
| 4 | `field_budget` | Your budget in Kenya shillings (KES) | Bajeti yako kwa shilingi za Kenya (KES) | none given: the implementer's draft |  | |
| 5 | `field_types` | Bird types you want to keep | Aina za ndege unaotaka kufuga | none given: the implementer's draft |  | |
| 6 | `type_layers` | Layers | Tabaka | none given: the implementer's draft |  | |
| 7 | `type_broilers` | Broilers | Broileri | none given: the implementer's draft |  | |
| 8 | `type_kienyeji` | Improved kienyeji | Kienyeji walioboreshwa | none given: the implementer's draft |  | |
| 9 | `field_count_layers` | Number of layers | Idadi ya tabaka | none given: the implementer's draft |  | |
| 10 | `field_count_broilers` | Number of broilers | Idadi ya broileri | none given: the implementer's draft |  | |
| 11 | `field_count_kienyeji` | Number of improved kienyeji | Idadi ya kienyeji walioboreshwa | none given: the implementer's draft |  | |
| 12 | `field_flock_start_layers` | How the layers start | Jinsi tabaka wanavyoanza | FR-001: "how the flock starts ... asked once for each bird type chosen" (label is the implementer's) | The no-script form always shows this question; only a ticked layers type needs an answer (F6). | |
| 13 | `field_flock_start_kienyeji` | How the improved kienyeji start | Jinsi kienyeji walioboreshwa wanavyoanza | FR-001: same | The no-script form always shows this question; only a ticked kienyeji type needs an answer (F6). | |
| 14 | `range_birds` | Allowed: a whole number from {low} to {high} | Inaruhusiwa: namba nzima kuanzia {low} hadi {high} | none given: the implementer's draft |  | |
| 15 | `choose_one` | Choose one | Chagua moja | none given: the implementer's draft |  | |

#### The notice and the two money statements

| # | Entry | English | Swahili | Requirements' wording, if it gives any | Note | Read by komy: reads naturally? says the same? (to fill) |
| --- | --- | --- | --- | --- | --- | --- |
| 16 | `notice_kept` (changed) | What we keep: your answers (the length and width of your land and the budget you type, your county, the bird types and numbers, and your other choices) and the plans made from them. | Tunahifadhi nini: majibu yako (urefu na upana wa eneo lako na bajeti unayoandika, kaunti yako, aina na idadi ya ndege, na machaguo yako mengine) na mipango inayotokana nayo. | FR-011: the notice says what is kept; the new answers are named (AC3); sentence is the implementer's |  | |
| 17 | `money_warning` | All prices, costs and profits are estimates from published sources last checked in {month}. They change. Check prices locally before you spend money. We do not promise any profit. | Bei zote, gharama zote na faida zote ni makadirio kutoka vyanzo vilivyochapishwa vilivyokaguliwa mwisho mwezi {month}. Hubadilika. Angalia bei hapa kwenye eneo lako kabla ya kutumia pesa. Hatuahidi faida yoyote. | BR-010 (Q-128), word for word: "All prices, costs and profits are estimates from published sources last checked in [month]. They change. Check prices locally before you spend money. We do not promise any profit." (the month name is filled in) |  | |
| 18 | `estimate_line` | Bird numbers, sizes, feed, water and materials are estimates from published sources. They have not yet been checked by a vet or a fundi. | Namba za ndege, vipimo, chakula, maji na vifaa ni makadirio kutoka vyanzo vilivyochapishwa. Bado havijakaguliwa na daktari wa mifugo au fundi. | Q-145 (v026 line 1693), word for word, proposed: "Bird numbers, sizes, feed, water and materials are estimates from published sources. They have not yet been checked by a vet or a fundi." |  | |

#### Month names for the money warning

| # | Entry | English | Swahili | Requirements' wording, if it gives any | Note | Read by komy: reads naturally? says the same? (to fill) |
| --- | --- | --- | --- | --- | --- | --- |
| 19 | `month_1` | January | Januari | none given: the implementer's draft |  | |
| 20 | `month_2` | February | Februari | none given: the implementer's draft |  | |
| 21 | `month_3` | March | Machi | none given: the implementer's draft |  | |
| 22 | `month_4` | April | Aprili | none given: the implementer's draft |  | |
| 23 | `month_5` | May | Mei | none given: the implementer's draft |  | |
| 24 | `month_6` | June | Juni | none given: the implementer's draft |  | |
| 25 | `month_7` | July | Julai | none given: the implementer's draft |  | |
| 26 | `month_8` | August | Agosti | none given: the implementer's draft |  | |
| 27 | `month_9` | September | Septemba | none given: the implementer's draft |  | |
| 28 | `month_10` | October | Oktoba | none given: the implementer's draft |  | |
| 29 | `month_11` | November | Novemba | none given: the implementer's draft |  | |
| 30 | `month_12` | December | Desemba | none given: the implementer's draft |  | |

#### Step 1: headings, space check, budget check, row names, case names

| # | Entry | English | Swahili | Requirements' wording, if it gives any | Note | Read by komy: reads naturally? says the same? (to fill) |
| --- | --- | --- | --- | --- | --- | --- |
| 31 | `step1_space_heading` | Space check | Ukaguzi wa nafasi | none given: the implementer's draft |  | |
| 32 | `step1_budget_heading` | Budget check | Ukaguzi wa bajeti | none given: the implementer's draft |  | |
| 33 | `step1_money_heading` | Rough money figures | Makadirio ya fedha | none given: the implementer's draft |  | |
| 34 | `step1_payback_heading` | When your setup money comes back | Pesa yako ya kuanzisha inarudi lini | none given: the implementer's draft |  | |
| 35 | `step1_restock_heading` | Buying new birds later | Kununua ndege wapya baadaye | none given: the implementer's draft |  | |
| 36 | `step1_notes_heading` | Before you build | Kabla ya kujenga | none given: the implementer's draft |  | |
| 37 | `space_fits` | Your land holds the houses and the other places for the {asked} birds you asked for. | Eneo lako linatosha mabanda na sehemu nyingine kwa ndege {asked} uliowaomba. | none given: the implementer's draft |  | |
| 38 | `space_type_line` | {name}: {birds} of {asked} birds | {name}: ndege {birds} kati ya {asked} | none given: the implementer's draft |  | |
| 39 | `space_more_longer` | To hold the {asked} birds you asked for, your land would need to be about {amount} {unit} longer (about {area} {area_unit} more). | Ili kutosha ndege {asked} uliowaomba, eneo lako lingehitaji kuwa na urefu zaidi wa takriban {amount} {unit} (takriban {area} {area_unit} zaidi). | none given: the implementer's draft |  | |
| 40 | `space_more_wider` | To hold the {asked} birds you asked for, your land would need to be about {amount} {unit} wider (about {area} {area_unit} more). | Ili kutosha ndege {asked} uliowaomba, eneo lako lingehitaji kuwa na upana zaidi wa takriban {amount} {unit} (takriban {area} {area_unit} zaidi). | none given: the implementer's draft |  | |
| 41 | `space_more_area` | To hold the {asked} birds you asked for, your land would need about {area} {area_unit} more. | Ili kutosha ndege {asked} uliowaomba, eneo lako lingehitaji takriban {area} {area_unit} zaidi. | none given: the implementer's draft |  | |
| 42 | `budget_fits` | Your budget of KES {budget} covers the money needed, even at its high end. | Bajeti yako ya KES {budget} inatosha pesa zinazohitajika, hata kwa upande wa juu. | none given: the implementer's draft |  | |
| 43 | `budget_short` | Your budget of KES {budget} does not cover the money needed at its high end. For the {asked} birds you asked for you would need {more}. | Bajeti yako ya KES {budget} haitoshi pesa zinazohitajika kwa upande wa juu. Kwa ndege {asked} uliowaomba ungehitaji {more}. | none given: the implementer's draft |  | |
| 44 | `money_more_range` | about KES {low} to {high} more | takriban KES {low} hadi {high} zaidi | FR-002 example: "about KES 50,000 to 110,000 more" (TASK-018 wording item) |  | |
| 45 | `money_more_up_to` | up to about KES {high} more | hadi takriban KES {high} zaidi | FR-002 example: "up to about KES 60,000 more" (TASK-018 wording item) |  | |
| 46 | `case_bad` | Bad case | Hali mbaya | none given: the implementer's draft |  | |
| 47 | `case_typical` | Typical case | Hali ya kawaida | none given: the implementer's draft |  | |
| 48 | `case_good` | Good case | Hali nzuri | none given: the implementer's draft |  | |
| 49 | `row_setup` | Setup cost (KES) | Gharama ya kuanzisha (KES) | none given: the implementer's draft |  | |
| 50 | `row_running` | Running cost per month (KES) | Gharama ya uendeshaji kwa mwezi (KES) | none given: the implementer's draft |  | |
| 51 | `row_profit_total` | Profit per month once the birds produce (KES) | Faida kwa mwezi ndege wakianza kuzalisha (KES) | none given: the implementer's draft |  | |
| 52 | `row_profit_type` | Profit per month, {name} (KES) | Faida kwa mwezi, {name} (KES) | none given: the implementer's draft |  | |
| 53 | `row_first_year` | First-year figure after the setup cost (KES) | Takwimu ya mwaka wa kwanza baada ya gharama ya kuanzisha (KES) | none given: the implementer's draft |  | |
| 54 | `space_short` | Your land does not hold the houses and the other places for the {asked} birds you asked for. | Eneo lako halitoshi mabanda na sehemu nyingine kwa ndege {asked} uliowaomba. | none given: the implementer's draft |  | |
| 55 | `plan_cut` | The figures below are for {birds} of the {asked} birds you asked for, the most that your land and your budget hold. | Takwimu zilizo hapa chini ni za ndege {birds} kati ya {asked} uliowaomba, wengi zaidi ambao eneo lako na bajeti yako vinatosha. | none given: the implementer's draft |  | |
| 56 | `plan_all` | Your land or your budget does not hold even the smallest plan, so the figures below are for the {asked} birds you asked for. | Eneo lako au bajeti yako haitoshi hata mpango mdogo zaidi, hivyo takwimu zilizo hapa chini ni za ndege {asked} uliowaomba. | none given: the implementer's draft |  | |

#### Step 1: the sentences Claude writes around the slots (the stand-in's fixed text)

| # | Entry | English | Swahili | Requirements' wording, if it gives any | Note | Read by komy: reads naturally? says the same? (to fill) |
| --- | --- | --- | --- | --- | --- | --- |
| 57 | `standin_space` | This is a rough check of whether your land holds {birds} birds and the other places they need. | Huu ni ukaguzi wa awali wa kama eneo lako linatosha ndege {birds} na sehemu nyingine wanazohitaji. | none given: the implementer's draft |  | |
| 58 | `standin_money` | This is a rough check of whether your budget of KES {budget} covers the building, the equipment and the running costs until the birds start to earn. | Huu ni ukaguzi wa awali wa kama bajeti yako ya KES {budget} inatosha jengo, vifaa na gharama za uendeshaji hadi kuku waanze kuingiza pesa. | none given: the implementer's draft |  | |

### refusal_wording.json

#### FR-009: heading and one line per answer that is missing or cannot be read

| # | Entry | English | Swahili | Requirements' wording, if it gives any | Note | Read by komy: reads naturally? says the same? (to fill) |
| --- | --- | --- | --- | --- | --- | --- |
| 59 | `fr009_heading` (changed) | Some answers are missing or cannot be read, so the planner makes no plan: | Baadhi ya majibu hayapo au hayasomeki, hivyo mpangaji hautoi mpango: | FR-009, word for word, proposed: "Some answers are missing or cannot be read, so the planner makes no plan:" |  | |
| 60 | `fr009_name_length` | Length | Urefu | none given: the implementer's draft |  | |
| 61 | `fr009_name_width` | Width | Upana | none given: the implementer's draft |  | |
| 62 | `fr009_name_budget` | Budget | Bajeti | none given: the implementer's draft |  | |
| 63 | `fr009_name_budget_band` | Budget band | Kundi la bajeti | none given: the implementer's draft |  | |
| 64 | `fr009_name_bird_types` | Bird types | Aina za ndege | none given: the implementer's draft |  | |
| 65 | `fr009_name_layers` | Layers | Tabaka | none given: the implementer's draft |  | |
| 66 | `fr009_name_broilers` | Broilers | Broileri | none given: the implementer's draft |  | |
| 67 | `fr009_name_kienyeji` | Improved kienyeji | Kienyeji walioboreshwa | none given: the implementer's draft |  | |
| 68 | `fr009_name_unit` | Unit | Kipimo | none given: the implementer's draft |  | |
| 69 | `fr009_name_county` | County | Kaunti | none given: the implementer's draft |  | |
| 70 | `fr009_name_water_source` | Water source | Chanzo cha maji | none given: the implementer's draft |  | |
| 71 | `fr009_name_power` | Power | Umeme | none given: the implementer's draft |  | |
| 72 | `fr009_name_flock_start_layers` | How the layers start | Jinsi tabaka wanavyoanza | none given: the implementer's draft |  | |
| 73 | `fr009_name_flock_start_kienyeji` | How the improved kienyeji start | Jinsi kienyeji walioboreshwa wanavyoanza | none given: the implementer's draft |  | |
| 74 | `fr009_name_warmth` | How warm the area is | Jinsi eneo likivyo joto | none given: the implementer's draft |  | |
| 75 | `fr009_name_ground` | What the ground is like | Hali ya eneo | none given: the implementer's draft |  | |
| 76 | `fr009_name_experience` | Experience with chickens | Uzoefu wa kufuga kuku | none given: the implementer's draft |  | |
| 77 | `fr009_number` | {name}: type a number greater than 0. | {name}: andika namba kubwa kuliko 0. | FR-009 proposed pattern: "Length: type a number greater than 0." |  | |
| 78 | `fr009_unreadable` | {name}: this cannot be read as a number. Type digits only, for example 12.5, and nothing larger than 1,000,000,000,000. | {name}: hii haisomeki kama namba. Andika tarakimu tu, kwa mfano 12.5, na si zaidi ya 1,000,000,000,000. | none given: the implementer's draft | For a number that cannot be read or is above 1,000,000,000,000 (ADR-016 (2): named as unreadable) (F1). | |
| 79 | `fr009_types` | Bird types: choose at least one of layers, broilers and improved kienyeji. | Aina za ndege: chagua angalau moja kati ya tabaka, broileri na kienyeji walioboreshwa. | none given: the implementer's draft |  | |
| 80 | `fr009_count` | {name}: type a whole number from {low} to {high}. | {name}: andika namba nzima kuanzia {low} hadi {high}. | FR-009 proposed: "Layers: type a whole number from 20 to 5,000." |  | |
| 81 | `fr009_choice` | {name}: choose one of the listed choices. | {name}: chagua moja ya machaguo yaliyoorodheshwa. | none given: the implementer's draft |  | |
| 82 | `fr009_budget_band` (changed) | Budget band: this is not one of the choices on this form. Type your budget in KES instead. | Kundi la bajeti: hili si chaguo kwenye fomu hii. Andika bajeti yako kwa KES badala yake. | none given: the implementer's draft | The old band value is handled as a choice that is not on this form (FR-009 (d); ADR-016 (2)); deliberately not on the form's list (F2). | |

### The English lines the money count can write (TASK-018's wording-release items and the requirements' own words)

The owner's ruling of 2026-12-12: komy reads these before merge. They are the money count's sentences. They reach the page in English only, also on a Swahili page, marked `lang="en"`. No Swahili exists for them: **Swahili needed**. N, M and R are whole months, A and B whole KES, X a month or a week. The list is every sentence `apps/planner/money_lines.py` can write, by its forms.

Payback line (one sentence from the first group, then at most one from the second group):

| # | English line | Source | Swahili | Read by komy (to fill) |
| --- | --- | --- | --- | --- |
| E1 | Your setup money comes back in about N to M months. | implementer's form (no dip) | Swahili needed | |
| E2 | Your setup money comes back in about N months. | implementer's form (no dip, one month) | Swahili needed | |
| E3 | Your setup money comes back in about N to M months, or not within 3 years in a bad case. (also "about N months, or not ...") | implementer's form | Swahili needed | |
| E4 | Your setup money comes back in about N to M months, or not within 3 years in a typical or bad case. (also "about N months, or ...") | implementer's form; the one the requirements do not cover | Swahili needed | |
| E5 | On these figures your setup money does not come back within 3 years. | implementer's form (no case pays back, no dip) | Swahili needed | |
| E6 | On these figures your setup money is not back to stay within 3 years. | requirements, v026 line 820, word for word (no case is back to stay, one dips) | Swahili needed | |
| E7 | Your setup money is back to stay in about N to M months. (also "about N months", and the tails ", or not within 3 years in a bad case." and ", or not within 3 years in a typical or bad case.") | requirements v026 lines 818 to 819, word for word for the first two; the typical-or-bad tail is the implementer's | Swahili needed | |
| E8 | In a good case, it may come back around month R but drop below again while you raise new birds. (also "In a typical case", "In a bad case") | requirements v026 line 821 pattern, word for word | Swahili needed | |
| E9 | It may come back around month R but drop below again while you raise new birds. (when more than one case dips: no case named) | requirements v026 line 821, word for word | Swahili needed | |

Lines beside a case, and notes:

| # | English line | Source | Swahili | Read by komy (to fill) |
| --- | --- | --- | --- | --- |
| E10 | You could lose money: in a bad case this farm costs more than it earns. | requirements | Swahili needed | |
| E11 | You could lose money: your setup money may not come back within 3 years. | requirements | Swahili needed | |
| E12 | You could lose money: on these figures your setup money does not come back within 3 years, even in a good case. | implementer's (the requirements give the "may not come back" form) | Swahili needed | |
| E13 | Below zero because your setup money has not yet come back in the first year. See when it comes back below. | requirements | Swahili needed | |
| E14 | Below zero because your setup money came back but dropped again while you raise new birds. See when it is back to stay below. | requirements | Swahili needed | |
| E15 | No reliable published figure was found. | implementer's (FR-020 gives the sense) | Swahili needed | |
| E16 | No published figure for how long improved kienyeji lay was found. These figures are borrowed from layers and may be wrong for your birds. | requirements | Swahili needed | |
| E17 | By about month X (counted from when your first birds arrive) you will need about KES A to B for new chicks and feed. | requirements | Swahili needed | |
| E18 | the money from selling your old hens is not taken off | implementer's note | Swahili needed | |
| E19 | this includes months after the 3 years shown above | implementer's note | Swahili needed | |

Labels:

| # | English line | Source | Swahili | Read by komy (to fill) |
| --- | --- | --- | --- | --- |
| E20 | per month from about month X, when the hens start laying: the average over a whole flock cycle (laying, selling the old hens, about N months rearing a new flock with no eggs); income less running costs; the setup cost is not taken away | implementer's (X is the month the first sales fall in: layers 5, kienyeji 6, ready-to-lay birds 1) | Swahili needed | |
| E21 | per month from about week X, the first sale: the average over a year of batches, empty weeks included; income less running costs; the setup cost is not taken away | implementer's (week 6) | Swahili needed | |
| E22 | Whole plan, per month from about month X, when the layers start laying (or: the kienyeji start laying; the broilers are first sold): the average over each type's cycle | implementer's | Swahili needed | |
| E23 | first year: income less running costs and less the setup cost | implementer's | Swahili needed | |
| E24 | (before shared costs) | implementer's suffix | Swahili needed | |
| E25 | up to about KES N more / about KES A to B more | requirements FR-002 examples; Swahili drafted in the table above (`money_more_up_to`, `money_more_range`) | drafted | |


## Sample Swahili pages (made-up fixtures)

#### A Kiswahili page (the fits case); the count's own lines stay English

```
English
Mpango wako wa awali (rasimu)
Hii ni mwongozo wa awali, si mpango wa ujenzi wala wa daktari wa mifugo. Ipelekezwe kwa fundi mtaalamu, mhandisi na daktari wa mifugo kabla ya kujenga. Hatusimamii jinsi inavyojengwa au kutumika.

Ukaguzi wa nafasi
  Eneo lako linatosha mabanda na sehemu nyingine kwa ndege 300 uliowaomba.
  Huu ni ukaguzi wa awali wa kama eneo lako linatosha ndege 300 na sehemu nyingine wanazohitaji.

Ukaguzi wa bajeti
  Bajeti yako ya KES 2,000,000 inatosha pesa zinazohitajika, hata kwa upande wa juu.
  Huu ni ukaguzi wa awali wa kama bajeti yako ya KES 2000000 inatosha jengo, vifaa na gharama za uendeshaji hadi kuku waanze kuingiza pesa.

Makadirio ya fedha
  Gharama ya kuanzisha (KES)
    Hali mbaya: KES 322,400
    Hali ya kawaida: KES 312,000
    Hali nzuri: KES 301,700
  Gharama ya uendeshaji kwa mwezi (KES)
    Hali mbaya: KES 59,700
    Hali ya kawaida: KES 59,700
    Hali nzuri: KES 59,500
  Faida kwa mwezi ndege wakianza kuzalisha (KES)
    Hali mbaya: KES 19,100
    Hali ya kawaida: KES 26,800
    Hali nzuri: KES 32,300
    (per month from about month 1, when the hens start laying: the average over a whole flock cycle (laying, selling the old hens, about 5 months rearing a new flock with no eggs); income less running costs; the setup cost is not taken away)
  Takwimu ya mwaka wa kwanza baada ya gharama ya kuanzisha (KES)
    Hali mbaya: -KES 42,500  Below zero because your setup money has not yet come back in the first year. See when it comes back below.
    Hali ya kawaida: KES 55,700
    Hali nzuri: KES 117,200
    (first year: income less running costs and less the setup cost)

Pesa yako ya kuanzisha inarudi lini
  Your setup money is back to stay in about 10 to 24 months. It may come back around month 11 but drop below again while you raise new birds.

Kununua ndege wapya baadaye
  By about month 12 (counted from when your first birds arrive) you will need about KES 262,600 to 293,600 for new chicks and feed. (the money from selling your old hens is not taken off)
  By about month 29 (counted from when your first birds arrive) you will need about KES 262,600 to 293,600 for new chicks and feed. (the money from selling your old hens is not taken off) (this includes months after the 3 years shown above)

Kabla ya kujenga
  Bei zote, gharama zote na faida zote ni makadirio kutoka vyanzo vilivyochapishwa vilivyokaguliwa mwisho mwezi Desemba 2026. Hubadilika. Angalia bei hapa kwenye eneo lako kabla ya kutumia pesa. Hatuahidi faida yoyote.
  Namba za ndege, vipimo, chakula, maji na vifaa ni makadirio kutoka vyanzo vilivyochapishwa. Bado havijakaguliwa na daktari wa mifugo au fundi.
  Muundo unatakiwa kubuniwa na kukaguliwa na fundi mtaalamu au mhandisi aliyefaa.

Kiungo chako cha siri cha kurudi kwenye mpango huu. Kihifadhi vizuri na usimpe mtu.
testserver/planner/sw/p/ffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff/
```

#### A Kiswahili page: land holds only part (20 m by 10 m)

```
English
Mpango wako wa awali (rasimu)
Hii ni mwongozo wa awali, si mpango wa ujenzi wala wa daktari wa mifugo. Ipelekezwe kwa fundi mtaalamu, mhandisi na daktari wa mifugo kabla ya kujenga. Hatusimamii jinsi inavyojengwa au kutumika.

Ukaguzi wa nafasi
  Eneo lako halitoshi mabanda na sehemu nyingine kwa ndege 300 uliowaomba.
  Ili kutosha ndege 300 uliowaomba, eneo lako lingehitaji kuwa na urefu zaidi wa takriban 5 m (takriban 50 m² zaidi).
  Takwimu zilizo hapa chini ni za ndege 240 kati ya 300 uliowaomba, wengi zaidi ambao eneo lako na bajeti yako vinatosha.
  - Tabaka: ndege 240 kati ya 300
  Huu ni ukaguzi wa awali wa kama eneo lako linatosha ndege 240 na sehemu nyingine wanazohitaji.

Ukaguzi wa bajeti
  Bajeti yako ya KES 2,000,000 inatosha pesa zinazohitajika, hata kwa upande wa juu.
  Huu ni ukaguzi wa awali wa kama bajeti yako ya KES 2000000 inatosha jengo, vifaa na gharama za uendeshaji hadi kuku waanze kuingiza pesa.

Makadirio ya fedha
  Gharama ya kuanzisha (KES)
    Hali mbaya: KES 271,200
    Hali ya kawaida: KES 262,200
    Hali nzuri: KES 253,200
  Gharama ya uendeshaji kwa mwezi (KES)
    Hali mbaya: KES 47,700
    Hali ya kawaida: KES 47,700
    Hali nzuri: KES 47,600
  Faida kwa mwezi ndege wakianza kuzalisha (KES)
    Hali mbaya: KES 15,300
    Hali ya kawaida: KES 21,400
    Hali nzuri: KES 25,800
    (per month from about month 1, when the hens start laying: the average over a whole flock cycle (laying, selling the old hens, about 5 months rearing a new flock with no eggs); income less running costs; the setup cost is not taken away)
  Takwimu ya mwaka wa kwanza baada ya gharama ya kuanzisha (KES)
    Hali mbaya: -KES 47,300  Below zero because your setup money has not yet come back in the first year. See when it comes back below.
    Hali ya kawaida: KES 31,900
    Hali nzuri: KES 81,900
    (first year: income less running costs and less the setup cost)

Pesa yako ya kuanzisha inarudi lini
  Your setup money is back to stay in about 11 to 24 months. It may come back around month 12 but drop below again while you raise new birds.

Kununua ndege wapya baadaye
  By about month 12 (counted from when your first birds arrive) you will need about KES 210,100 to 234,900 for new chicks and feed. (the money from selling your old hens is not taken off)
  By about month 29 (counted from when your first birds arrive) you will need about KES 210,100 to 234,900 for new chicks and feed. (the money from selling your old hens is not taken off) (this includes months after the 3 years shown above)

Kabla ya kujenga
  Bei zote, gharama zote na faida zote ni makadirio kutoka vyanzo vilivyochapishwa vilivyokaguliwa mwisho mwezi Desemba 2026. Hubadilika. Angalia bei hapa kwenye eneo lako kabla ya kutumia pesa. Hatuahidi faida yoyote.
  Namba za ndege, vipimo, chakula, maji na vifaa ni makadirio kutoka vyanzo vilivyochapishwa. Bado havijakaguliwa na daktari wa mifugo au fundi.
  Muundo unatakiwa kubuniwa na kukaguliwa na fundi mtaalamu au mhandisi aliyefaa.

Kiungo chako cha siri cha kurudi kwenye mpango huu. Kihifadhi vizuri na usimpe mtu.
testserver/planner/sw/p/ffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff/
```

#### A Kiswahili page: money cuts the birds (linear fixture, KES 15,000)

```
English
Mpango wako wa awali (rasimu)
Hii ni mwongozo wa awali, si mpango wa ujenzi wala wa daktari wa mifugo. Ipelekezwe kwa fundi mtaalamu, mhandisi na daktari wa mifugo kabla ya kujenga. Hatusimamii jinsi inavyojengwa au kutumika.

Ukaguzi wa nafasi
  Eneo lako linatosha mabanda na sehemu nyingine kwa ndege 200 uliowaomba.
  Takwimu zilizo hapa chini ni za ndege 125 kati ya 200 uliowaomba, wengi zaidi ambao eneo lako na bajeti yako vinatosha.
  - Tabaka: ndege 125 kati ya 200
  Huu ni ukaguzi wa awali wa kama eneo lako linatosha ndege 125 na sehemu nyingine wanazohitaji.

Ukaguzi wa bajeti
  Bajeti yako ya KES 15,000 haitoshi pesa zinazohitajika kwa upande wa juu. Kwa ndege 200 uliowaomba ungehitaji takriban KES 5,000 hadi 9,000 zaidi.
  Huu ni ukaguzi wa awali wa kama bajeti yako ya KES 15000 inatosha jengo, vifaa na gharama za uendeshaji hadi kuku waanze kuingiza pesa.

Makadirio ya fedha
  Gharama ya kuanzisha (KES)
    Hali mbaya: KES 3,800
    Hali ya kawaida: KES 3,100
    Hali nzuri: KES 2,500
  Gharama ya uendeshaji kwa mwezi (KES)
    Hali mbaya: KES 25,500
    Hali ya kawaida: KES 24,700
    Hali nzuri: KES 23,800
  Faida kwa mwezi ndege wakianza kuzalisha (KES)
    Hali mbaya: KES 7,400
    Hali ya kawaida: KES 9,500
    Hali nzuri: KES 12,000
    (per month from about month 1, when the hens start laying: the average over a whole flock cycle (laying, selling the old hens, about 5 months rearing a new flock with no eggs); income less running costs; the setup cost is not taken away)
  Takwimu ya mwaka wa kwanza baada ya gharama ya kuanzisha (KES)
    Hali mbaya: KES 172,500
    Hali ya kawaida: KES 188,800
    Hali nzuri: KES 212,500
    (first year: income less running costs and less the setup cost)

Pesa yako ya kuanzisha inarudi lini
  Your setup money comes back in about 1 months.

Kununua ndege wapya baadaye
  By about month 12 (counted from when your first birds arrive) you will need about KES 87,800 to 104,100 for new chicks and feed. (the money from selling your old hens is not taken off)
  By about month 29 (counted from when your first birds arrive) you will need about KES 87,800 to 104,100 for new chicks and feed. (the money from selling your old hens is not taken off) (this includes months after the 3 years shown above)

Kabla ya kujenga
  Bei zote, gharama zote na faida zote ni makadirio kutoka vyanzo vilivyochapishwa vilivyokaguliwa mwisho mwezi Desemba 2026. Hubadilika. Angalia bei hapa kwenye eneo lako kabla ya kutumia pesa. Hatuahidi faida yoyote.
  Namba za ndege, vipimo, chakula, maji na vifaa ni makadirio kutoka vyanzo vilivyochapishwa. Bado havijakaguliwa na daktari wa mifugo au fundi.
  Muundo unatakiwa kubuniwa na kukaguliwa na fundi mtaalamu au mhandisi aliyefaa.

Kiungo chako cha siri cha kurudi kwenye mpango huu. Kihifadhi vizuri na usimpe mtu.
testserver/planner/sw/p/ffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff/
```

#### A Kiswahili page: the dip fixture

```
English
Mpango wako wa awali (rasimu)
Hii ni mwongozo wa awali, si mpango wa ujenzi wala wa daktari wa mifugo. Ipelekezwe kwa fundi mtaalamu, mhandisi na daktari wa mifugo kabla ya kujenga. Hatusimamii jinsi inavyojengwa au kutumika.

Ukaguzi wa nafasi
  Eneo lako linatosha mabanda na sehemu nyingine kwa ndege 1000 uliowaomba.
  Huu ni ukaguzi wa awali wa kama eneo lako linatosha ndege 1000 na sehemu nyingine wanazohitaji.

Ukaguzi wa bajeti
  Bajeti yako ya KES 50,000,000 inatosha pesa zinazohitajika, hata kwa upande wa juu.
  Huu ni ukaguzi wa awali wa kama bajeti yako ya KES 50000000 inatosha jengo, vifaa na gharama za uendeshaji hadi kuku waanze kuingiza pesa.

Makadirio ya fedha
  Gharama ya kuanzisha (KES)
    Hali mbaya: KES 1,400,000
    Hali ya kawaida: KES 1,350,000
    Hali nzuri: KES 1,250,000
  Gharama ya uendeshaji kwa mwezi (KES)
    Hali mbaya: KES 202,900
    Hali ya kawaida: KES 200,100
    Hali nzuri: KES 192,900
  Faida kwa mwezi ndege wakianza kuzalisha (KES)
    Hali mbaya: KES 59,100
    Hali ya kawaida: KES 73,500
    Hali nzuri: KES 94,800
    (per month from about month 5, when the hens start laying: the average over a whole flock cycle (laying, selling the old hens, about 5 months rearing a new flock with no eggs); income less running costs; the setup cost is not taken away)
  Takwimu ya mwaka wa kwanza baada ya gharama ya kuanzisha (KES)
    Hali mbaya: -KES 1,320,800  Below zero because your setup money has not yet come back in the first year. See when it comes back below.
    Hali ya kawaida: -KES 1,131,800  Below zero because your setup money has not yet come back in the first year. See when it comes back below.
    Hali nzuri: -KES 814,200  Below zero because your setup money has not yet come back in the first year. See when it comes back below.
    (first year: income less running costs and less the setup cost)

Pesa yako ya kuanzisha inarudi lini
  Your setup money is back to stay in about 25 to 32 months. In a good case, it may come back around month 18 but drop below again while you raise new birds.

Kununua ndege wapya baadaye
  By about month 17 (counted from when your first birds arrive) you will need about KES 742,700 to 882,500 for new chicks and feed. (the money from selling your old hens is not taken off)
  By about month 34 (counted from when your first birds arrive) you will need about KES 742,700 to 882,500 for new chicks and feed. (the money from selling your old hens is not taken off) (this includes months after the 3 years shown above)

Kabla ya kujenga
  Bei zote, gharama zote na faida zote ni makadirio kutoka vyanzo vilivyochapishwa vilivyokaguliwa mwisho mwezi Desemba 2026. Hubadilika. Angalia bei hapa kwenye eneo lako kabla ya kutumia pesa. Hatuahidi faida yoyote.
  Namba za ndege, vipimo, chakula, maji na vifaa ni makadirio kutoka vyanzo vilivyochapishwa. Bado havijakaguliwa na daktari wa mifugo au fundi.
  Muundo unatakiwa kubuniwa na kukaguliwa na fundi mtaalamu au mhandisi aliyefaa.

Kiungo chako cha siri cha kurudi kwenye mpango huu. Kihifadhi vizuri na usimpe mtu.
testserver/planner/sw/p/ffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff/
```
<!-- END GENERATED step1-samples -->

