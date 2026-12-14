# SLICE-010 reading table (every new English and Swahili line, TASK-025 to TASK-030)

Generated from the final-head wording files (apps/planner/wording.json, apps/planner/step2_wording.json) against Base-sha 4aedfda, so it shows
what ships, not an older copy. Every Swahili value is made up and unchecked until komy (or a Swahili
speaker komy trusts) has read it. Slots like {n} are filled by the planner from its tables.
The last two columns are for komy: mark each line natural and the same, or wrong, with the date.

## Completeness check

- New lines in the final-head files not in Base-sha: **118** (`wording.json` 71, `step2_wording.json` 47).
- By task: TASK-025 18, TASK-026 2, TASK-027 30, TASK-028 47, TASK-029 12, TASK-030 9 (sum 118).
- Removed since Base-sha: `choice_none` (replaced by the two `choice_none_*` lines of TASK-026). Changed in place: none (0).
- Every new key appears below exactly once, with both languages non-empty: yes
- TASK-025's lines are marked read: komy read them on 2026-12-13 (T-045 AC7); they are listed so the table is whole.

## TASK-025: 18 lines (already read by komy on 2026-12-13)

| # | Key | English | Swahili | Natural and the same? | Date |
| --- | --- | --- | --- | --- | --- |
| 1 | `drawing.part_roof` | Roof | Paa | read 2026-12-13 | 2026-12-13 |
| 2 | `drawing.part_ridge` | Ridge | Kigongo | read 2026-12-13 | 2026-12-13 |
| 3 | `drawing.part_frame` | Frame | Fremu | read 2026-12-13 | 2026-12-13 |
| 4 | `drawing.part_mesh_walls` | Mesh walls | Kuta za wavu | read 2026-12-13 | 2026-12-13 |
| 5 | `drawing.part_dwarf_wall` | Dwarf wall | Ukuta mfupi | read 2026-12-13 | 2026-12-13 |
| 6 | `drawing.part_mesh_door` | Mesh door | Mlango wa wavu | read 2026-12-13 | 2026-12-13 |
| 7 | `drawing.part_footbath` | Footbath | Bafu la miguu | read 2026-12-13 | 2026-12-13 |
| 8 | `drawing.size_eave_height` | Eave height | Urefu wa kingo za paa | read 2026-12-13 | 2026-12-13 |
| 9 | `drawing.size_ridge_height` | Ridge height | Urefu wa kigongo | read 2026-12-13 | 2026-12-13 |
| 10 | `drawing.size_dwarf_wall_height` | Dwarf-wall height | Urefu wa ukuta mfupi | read 2026-12-13 | 2026-12-13 |
| 11 | `drawing.size_door_width` | Door width | Upana wa mlango | read 2026-12-13 | 2026-12-13 |
| 12 | `drawing.size_door_height` | Door height | Urefu wa mlango | read 2026-12-13 | 2026-12-13 |
| 13 | `drawing.size_footbath_length` | Footbath length | Urefu wa bafu la miguu | read 2026-12-13 | 2026-12-13 |
| 14 | `drawing.size_footbath_width` | Footbath width | Upana wa bafu la miguu | read 2026-12-13 | 2026-12-13 |
| 15 | `drawing.part_not_to_scale` | No reliable published figure was found. Not to scale. | Hakuna takwimu ya kuaminika iliyochapishwa iliyopatikana. Si kwa kipimo. | read 2026-12-13 | 2026-12-13 |
| 16 | `drawing.house_title` | Drawing of the house | Mchoro wa banda | read 2026-12-13 | 2026-12-13 |
| 17 | `drawing.callout_heading` | Parts of the house | Sehemu za banda | read 2026-12-13 | 2026-12-13 |
| 18 | `drawing.length_shortened` | Length shortened to fit (real length [length]) | Urefu umefupishwa ili ulingane (urefu halisi [length]) | read 2026-12-13 | 2026-12-13 |

## TASK-026: 2 lines

| # | Key | English | Swahili | Natural and the same? | Date |
| --- | --- | --- | --- | --- | --- |
| 19 | `choice_none_water` | None | Hakuna chanzo cha maji | natural and the same (komy: "all good") | 2026-12-14 |
| 20 | `choice_none_power` | None | Hakuna umeme | natural and the same (komy: "all good") | 2026-12-14 |

## TASK-027: 30 lines

| # | Key | English | Swahili | Natural and the same? | Date |
| --- | --- | --- | --- | --- | --- |
| 21 | `step2.confirm_note` | Happy with this? Press Confirm to get your full plan: the costs item by item, the profit, the first-year figure, when your setup money comes back, and the materials list. | Umeridhika? Bonyeza Thibitisha upate mpango wako kamili: gharama moja moja, faida, takwimu ya mwaka wa kwanza, lini pesa za kuanzisha zitarudi, na orodha ya vifaa. | natural and the same (komy: "all good") | 2026-12-14 |
| 22 | `step2.confirm_button` | Confirm | Thibitisha | natural and the same (komy: "all good") | 2026-12-14 |
| 23 | `step2.title` | Your full plan (draft) | Mpango wako kamili (rasimu) | natural and the same (komy: "all good") | 2026-12-14 |
| 24 | `step2.setup_heading` | Setup costs, item by item | Gharama za kuanzisha, moja moja | natural and the same (komy: "all good") | 2026-12-14 |
| 25 | `step2.item_houses` | Houses | Mabanda | natural and the same (komy: "all good") | 2026-12-14 |
| 26 | `step2.item_places` | Other places | Sehemu nyingine | natural and the same (komy: "all good") | 2026-12-14 |
| 27 | `step2.item_equipment` | Equipment | Vifaa | natural and the same (komy: "all good") | 2026-12-14 |
| 28 | `step2.item_first_birds` | First birds | Ndege wa kwanza | natural and the same (komy: "all good") | 2026-12-14 |
| 29 | `step2.first_birds_note` | These are already counted in the first-year figure below. They are not added to the setup total. | Hizi tayari zimehesabiwa kwenye takwimu ya mwaka wa kwanza hapa chini. Hazijaongezwa kwenye jumla ya gharama ya kuanzisha. | natural and the same (komy: "all good") | 2026-12-14 |
| 30 | `step2.running_heading` | Running costs per month, item by item | Gharama za uendeshaji kwa mwezi, moja moja | natural and the same (komy: "all good") | 2026-12-14 |
| 31 | `step2.item_feed` | Feed | Chakula | natural and the same (komy: "all good") | 2026-12-14 |
| 32 | `step2.item_labour` | Labour | Wafanyakazi | natural and the same (komy: "all good") | 2026-12-14 |
| 33 | `step2.item_health` | Vaccination (plan with your vet) | Chanjo (panga na daktari wako wa mifugo) | natural and the same (komy: "all good") | 2026-12-14 |
| 34 | `step2.item_water_power` | Water and power | Maji na umeme | natural and the same (komy: "all good") | 2026-12-14 |
| 35 | `step2.item_chicks` | New chicks (average per month) | Vifaranga vipya (wastani kwa mwezi) | natural and the same (komy: "all good") | 2026-12-14 |
| 36 | `step2.item_shared` | Costs shared by the whole plan | Gharama za pamoja za mpango mzima | natural and the same (komy: "all good") | 2026-12-14 |
| 37 | `step2.item_total_running` | Running cost per month, {name} (KES) | Gharama ya uendeshaji kwa mwezi, {name} (KES) | natural and the same (komy: "all good") | 2026-12-14 |
| 38 | `step2.feed_bag_heading` | Feed bag size | Ukubwa wa mfuko wa chakula | natural and the same (komy: "all good") | 2026-12-14 |
| 39 | `step2.income_heading` | Income and profit per month once the birds produce | Mapato na faida kwa mwezi ndege wakianza kuzalisha | natural and the same (komy: "all good") | 2026-12-14 |
| 40 | `step2.income_type` | Income per month, {name} (KES) | Mapato kwa mwezi, {name} (KES) | natural and the same (komy: "all good") | 2026-12-14 |
| 41 | `step2.income_total` | Income per month (KES) | Mapato kwa mwezi (KES) | natural and the same (komy: "all good") | 2026-12-14 |
| 42 | `step2.meaning_heading` | What the money means | Maana ya pesa hizi | natural and the same (komy: "all good") | 2026-12-14 |
| 43 | `step2.materials_heading` | Materials list | Orodha ya vifaa | natural and the same (komy: "all good") | 2026-12-14 |
| 44 | `step2.materials_label` | Approximate; confirm with your fundi. | Makadirio; thibitisha na fundi wako. | natural and the same (komy: "all good") | 2026-12-14 |
| 45 | `step2.mat_roof_sheets` | Roof sheets | Mabati ya paa | natural and the same (komy: "all good") | 2026-12-14 |
| 46 | `step2.mat_ridge_caps` | Ridge caps | Vifuniko vya kigongo cha paa | natural and the same (komy: "all good") | 2026-12-14 |
| 47 | `step2.mat_wire_mesh` | Wire mesh (square metres) | Wavu wa waya (mita za mraba) | natural and the same (komy: "all good") | 2026-12-14 |
| 48 | `step2.mat_dwarf_blocks` | Dwarf-wall blocks | Matofali ya ukuta mfupi | natural and the same (komy: "all good") | 2026-12-14 |
| 49 | `step2.mat_cement_bags` | Cement bags | Mifuko ya saruji | natural and the same (komy: "all good") | 2026-12-14 |
| 50 | `step2.standin_money_meaning` | These figures are rough. They are for the {birds} birds your land and your budget of KES {budget} can carry. Prices and results change, so check each figure with your fundi and a registered vet before you spend. | Takwimu hizi ni za makadirio. Ni za ndege {birds} ambao eneo lako na bajeti yako ya KES {budget} vinaweza kubeba. Bei na matokeo hubadilika, kwa hiyo hakiki kila takwimu na fundi wako na daktari wa mifugo aliyesajiliwa kabla ya kutumia pesa. | natural and the same (komy: "all good") | 2026-12-14 |

## TASK-028: 47 lines

| # | Key | English | Swahili | Natural and the same? | Date |
| --- | --- | --- | --- | --- | --- |
| 51 | `comparison.heading` | Renting, leasing or building | Kukodisha, kukodi ardhi au kujenga | natural and the same (komy: "all good"); lead had flagged "Kukodisha" (renting out), komy kept it | 2026-12-14 |
| 52 | `comparison.note` | The same birds and the same figures are used for every way. Rent and lease are paid to the owner of the house or the land, never to this planner. | Ndege wale wale na takwimu zile zile zinatumika kwa kila njia. Kodi inalipwa kwa mwenye banda au mwenye ardhi, kamwe si kwa mpango huu. | natural and the same (komy: "all good") | 2026-12-14 |
| 53 | `comparison.way_rent` | Rent a ready-built house | Kukodi banda lililokwisha jengwa | natural and the same (komy: "all good") | 2026-12-14 |
| 54 | `comparison.way_lease` | Lease land and build | Kukodi ardhi na kujenga | natural and the same (komy: "all good") | 2026-12-14 |
| 55 | `comparison.way_build` | Build on your own land | Kujenga kwenye ardhi yako mwenyewe | natural and the same (komy: "all good") | 2026-12-14 |
| 56 | `comparison.row_setup_rent` | Setup cost, equipment only (KES) | Gharama ya kuanzisha, vifaa tu (KES) | natural and the same (komy: "all good") | 2026-12-14 |
| 57 | `comparison.row_setup` | Setup cost (KES) | Gharama ya kuanzisha (KES) | natural and the same (komy: "all good") | 2026-12-14 |
| 58 | `comparison.row_item_rent` | Rent of the ready-built house per month (KES) | Kodi ya banda lililokwisha jengwa kwa mwezi (KES) | natural and the same (komy: "all good") | 2026-12-14 |
| 59 | `comparison.row_item_lease` | Lease of the land per month (KES) | Kodi ya ardhi kwa mwezi (KES) | natural and the same (komy: "all good") | 2026-12-14 |
| 60 | `comparison.row_running` | Running cost per month (KES) | Gharama ya uendeshaji kwa mwezi (KES) | natural and the same (komy: "all good") | 2026-12-14 |
| 61 | `comparison.row_running_rent` | Running cost per month, with the rent (KES) | Gharama ya uendeshaji kwa mwezi, pamoja na kodi (KES) | natural and the same (komy: "all good") | 2026-12-14 |
| 62 | `comparison.row_running_lease` | Running cost per month, with the land lease (KES) | Gharama ya uendeshaji kwa mwezi, pamoja na kodi ya ardhi (KES) | natural and the same (komy: "all good") | 2026-12-14 |
| 63 | `comparison.profit_build` | Profit per month from about month {start}, once the birds produce: income less running costs; the setup cost is not taken away | Faida kwa mwezi kuanzia takriban mwezi {start}, ndege wakianza kuzalisha: mapato bila gharama za uendeshaji; gharama ya kuanzisha haijaondolewa | natural and the same (komy: "all good") | 2026-12-14 |
| 64 | `comparison.profit_lease` | Profit per month from about month {start}, once the birds produce: income less running costs and the land lease; the setup cost is not taken away | Faida kwa mwezi kuanzia takriban mwezi {start}, ndege wakianza kuzalisha: mapato bila gharama za uendeshaji na kodi ya ardhi; gharama ya kuanzisha haijaondolewa | natural and the same (komy: "all good") | 2026-12-14 |
| 65 | `comparison.profit_rent` | Profit per month from about month {start}, once the birds produce: income less running costs and the rent; the setup cost is not taken away | Faida kwa mwezi kuanzia takriban mwezi {start}, ndege wakianza kuzalisha: mapato bila gharama za uendeshaji na kodi; gharama ya kuanzisha haijaondolewa | natural and the same (komy: "all good") | 2026-12-14 |
| 66 | `comparison.profit_build_mix` | Whole plan, profit per month from about month {start}, once the birds produce: income less running costs; the setup cost is not taken away | Mpango mzima, faida kwa mwezi kuanzia takriban mwezi {start}, ndege wakianza kuzalisha: mapato bila gharama za uendeshaji; gharama ya kuanzisha haijaondolewa | natural and the same (komy: "all good") | 2026-12-14 |
| 67 | `comparison.profit_lease_mix` | Whole plan, profit per month from about month {start}, once the birds produce: income less running costs and the land lease; the setup cost is not taken away | Mpango mzima, faida kwa mwezi kuanzia takriban mwezi {start}, ndege wakianza kuzalisha: mapato bila gharama za uendeshaji na kodi ya ardhi; gharama ya kuanzisha haijaondolewa | natural and the same (komy: "all good") | 2026-12-14 |
| 68 | `comparison.profit_rent_mix` | Whole plan, profit per month from about month {start}, once the birds produce: income less running costs and the rent; the setup cost is not taken away | Mpango mzima, faida kwa mwezi kuanzia takriban mwezi {start}, ndege wakianza kuzalisha: mapato bila gharama za uendeshaji na kodi; gharama ya kuanzisha haijaondolewa | natural and the same (komy: "all good") | 2026-12-14 |
| 69 | `comparison.standin` | Renting, leasing and building cost different amounts to start and to run. Look at the figures for each way and ask your fundi to check them before you decide. | Kukodisha, kukodi ardhi na kujenga kuna gharama tofauti za kuanza na kuendesha. Angalia takwimu za kila njia na umwombe fundi wako azihakiki kabla ya kuamua. | natural and the same (komy: "all good") | 2026-12-14 |
| 70 | `roadmap.heading` | Your roadmap, step by step | Ramani yako, hatua kwa hatua | natural and the same (komy: "all good") | 2026-12-14 |
| 71 | `roadmap.standin` | Do the steps below in the order shown for your {birds} birds. For anything about the health of your birds, ask a registered vet or para-professional. | Fanya hatua zilizo hapa chini kwa mpangilio kwa ndege wako {birds}. Kwa jambo lolote kuhusu afya ya ndege wako, muulize daktari wa mifugo aliyesajiliwa au msaidizi wa mifugo. | natural and the same (komy: "all good") | 2026-12-14 |
| 72 | `roadmap.timing_label_none` | When the birds arrive and when they start to produce: | Lini ndege watafika na lini wataanza kuzalisha: | natural and the same (komy: "all good") | 2026-12-14 |
| 73 | `roadmap.site` | Mark out on your land where the houses and the work places will go, as shown in your plan. | Weka alama kwenye eneo lako mahali mabanda na sehemu za kazi zitakapokuwa, kama inavyoonekana kwenye mpango wako. | natural and the same (komy: "all good") | 2026-12-14 |
| 74 | `roadmap.drain_note_flat` | Your ground is flat and dry. Ask your fundi to check where rain water will run before you build. | Ardhi yako ni tambarare na kavu. Mwombe fundi wako aangalie mahali maji ya mvua yatakapopita kabla ya kujenga. | natural and the same (komy: "all good") | 2026-12-14 |
| 75 | `roadmap.drain_note_slope` | Your ground slopes. Ask your fundi to check where rain water will run, and to make sure it does not run into the houses. | Ardhi yako ina mteremko. Mwombe fundi wako aangalie mahali maji ya mvua yatakapopita, na ahakikishe hayaingii kwenye mabanda. | natural and the same (komy: "all good") | 2026-12-14 |
| 76 | `roadmap.drain_note_wet` | Your ground stays wet after rain. Ask your fundi to check how the water will drain before you build. | Ardhi yako hubaki na maji baada ya mvua. Mwombe fundi wako aangalie jinsi maji yatakavyotoka kabla ya kujenga. | natural and the same (komy: "all good") | 2026-12-14 |
| 77 | `roadmap.drain_note_not_sure` | You are not sure how your ground drains. Watch it after rain and ask your fundi to check it before you build. | Huna uhakika maji hutoka vipi kwenye ardhi yako. Iangalie baada ya mvua na umwombe fundi wako aikague kabla ya kujenga. | natural and the same (komy: "all good") | 2026-12-14 |
| 78 | `roadmap.brood` | Your plan adds {pct} percent more floor for the young birds, as a brooding corner. They need it for about {weeks} weeks. | Mpango wako unaongeza sakafu kwa asilimia {pct} kwa ajili ya ndege wachanga, kama kona ya kulea. Wanaihitaji kwa takriban wiki {weeks}. | natural and the same (komy: "all good") | 2026-12-14 |
| 79 | `roadmap.brood_none` | Your birds are old enough when they arrive, so you need no brooding corner. | Ndege wako wamekomaa wanapofika, kwa hiyo huhitaji kona ya kulea. | natural and the same (komy: "all good") | 2026-12-14 |
| 80 | `roadmap.warmth_electric_brooder_lamp` | Keep the young birds warm with an electric brooder lamp for about {weeks} weeks. | Wape ndege wachanga joto kwa taa ya umeme ya kulea kwa takriban wiki {weeks}. | natural and the same (komy: "all good") | 2026-12-14 |
| 81 | `roadmap.warmth_extra_bedding` | Keep the young birds warm with extra bedding for about {weeks} weeks. | Wape ndege wachanga joto kwa kuongeza matandiko kwa takriban wiki {weeks}. | natural and the same (komy: "all good") | 2026-12-14 |
| 82 | `roadmap.warmth_deep_bedding_and_cover` | Keep the young birds warm with deep bedding and a cover for about {weeks} weeks. | Wape ndege wachanga joto kwa matandiko mazito na kifuniko kwa takriban wiki {weeks}. | natural and the same (komy: "all good") | 2026-12-14 |
| 83 | `roadmap.warmth_none_needed` | Your birds need no extra warmth. | Ndege wako hawahitaji joto la ziada. | natural and the same (komy: "all good") | 2026-12-14 |
| 84 | `roadmap.needs_power` | This way needs power, so have your power ready before the birds arrive. | Njia hii inahitaji umeme, kwa hiyo uwe na umeme tayari kabla ndege hawajafika. | natural and the same (komy: "all good") | 2026-12-14 |
| 85 | `roadmap.timing_day_old` | The chicks arrive. They start laying at about {weeks} weeks old. | Vifaranga vinafika. Vinaanza kutaga vikiwa na takriban wiki {weeks}. | natural and the same (komy: "all good") | 2026-12-14 |
| 86 | `roadmap.timing_young` | The young birds arrive at about {arrival} weeks old. They start laying at about {weeks} weeks old. | Ndege wachanga wanafika wakiwa na takriban wiki {arrival}. Wanaanza kutaga wakiwa na takriban wiki {weeks}. | natural and the same (komy: "all good") | 2026-12-14 |
| 87 | `roadmap.timing_ready` | The birds arrive at about {arrival} weeks old, ready to lay. | Ndege wanafika wakiwa na takriban wiki {arrival}, tayari kutaga. | natural and the same (komy: "all good") | 2026-12-14 |
| 88 | `roadmap.timing_ready_lag` | The birds arrive at about {arrival} weeks old. They start laying about {lag} weeks later. | Ndege wanafika wakiwa na takriban wiki {arrival}. Wanaanza kutaga baada ya takriban wiki {lag}. | natural and the same (komy: "all good") | 2026-12-14 |
| 89 | `roadmap.timing_broiler` | The chicks arrive. The birds are ready to sell about {weeks} weeks later. | Vifaranga vinafika. Ndege wako tayari kuuzwa baada ya takriban wiki {weeks}. | natural and the same (komy: "all good") | 2026-12-14 |
| 90 | `roadmap.health_plan` | Plan your vaccinations with a vet: a registered vet or para-professional. What they cost is in the running costs above. | Panga chanjo zako na daktari wa mifugo: daktari wa mifugo aliyesajiliwa au msaidizi wa mifugo. Gharama zake ziko kwenye gharama za uendeshaji hapo juu. | natural and the same (komy: "all good") | 2026-12-14 |
| 91 | `roadmap.health_sick` | If a bird looks ill or dies, ask a registered vet or para-professional what to do. Do not guess. | Ndege akionekana mgonjwa au akifa, muulize daktari wa mifugo aliyesajiliwa au msaidizi wa mifugo cha kufanya. Usikisie. | natural and the same (komy: "all good") | 2026-12-14 |
| 92 | `roadmap.roadmap_first_time.a` | You are new to keeping birds. Visit a farmer who keeps this kind of bird and ask what a normal day is like. | Wewe ni mgeni katika ufugaji wa ndege. Mtembelee mfugaji wa ndege wa aina hii umuulize siku ya kawaida ikoje. | natural and the same (komy: "all good") | 2026-12-14 |
| 93 | `roadmap.roadmap_first_time.b` | Write a note each day of the feed used and the birds lost, so you can see how you are doing. | Andika kila siku chakula kilichotumika na ndege waliopotea, ili uone unavyoendelea. | natural and the same (komy: "all good") | 2026-12-14 |
| 94 | `roadmap.roadmap_few_home_chickens.a` | You keep a few chickens at home. A whole flock needs more of your time each day, so ask a farmer with a flock like this what their day is like. | Unafuga kuku wachache nyumbani. Kundi zima linahitaji muda wako zaidi kila siku, kwa hiyo muulize mfugaji mwenye kundi kama hili siku yake ikoje. | natural and the same (komy: "all good") | 2026-12-14 |
| 95 | `roadmap.roadmap_few_home_chickens.b` | Write a note each day of the feed used and the birds lost, so you can see how the flock is doing. | Andika kila siku chakula kilichotumika na ndege waliopotea, ili uone kundi linavyoendelea. | natural and the same (komy: "all good") | 2026-12-14 |
| 96 | `roadmap.roadmap_kept_layers.a` | You have kept layers before. Compare what you know with this plan, and write down what is different for this flock. | Umewahi kufuga tabaka. Linganisha unachokijua na mpango huu, na uandike kinachotofautiana kwa kundi hili. | natural and the same (komy: "all good"); lead had flagged "tabaka" (usual term: kuku wa mayai), komy kept it | 2026-12-14 |
| 97 | `roadmap.roadmap_kept_layers.b` | Write a note each day of the feed used and the eggs, and compare it with this plan. | Andika kila siku chakula kilichotumika na mayai, na ulinganishe na mpango huu. | natural and the same (komy: "all good") | 2026-12-14 |

## TASK-029: 12 lines

| # | Key | English | Swahili | Natural and the same? | Date |
| --- | --- | --- | --- | --- | --- |
| 98 | `drawing.part_eave` | Eave | Kingo za paa | natural and the same (komy: "all good") | 2026-12-14 |
| 99 | `drawing.heading` | Your drawing | Mchoro wako | natural and the same (komy: "all good") | 2026-12-14 |
| 100 | `drawing.build_from` | This is the drawing to build from | Huu ndio mchoro wa kujengea | natural and the same (komy: "all good") | 2026-12-14 |
| 101 | `drawing.land_short` | This drawing is for the birds you asked for. It does not fit your land. | Mchoro huu ni wa ndege uliowaomba. Haulingani na ardhi yako. | natural and the same (komy: "all good") | 2026-12-14 |
| 102 | `drawing.site_title` | Your land and buildings, seen from above | Ardhi yako na majengo, vikionekana kutoka juu | natural and the same (komy: "all good") | 2026-12-14 |
| 103 | `drawing.land_length` | Land length | Urefu wa ardhi | natural and the same (komy: "all good") | 2026-12-14 |
| 104 | `drawing.land_width` | Land width | Upana wa ardhi | natural and the same (komy: "all good") | 2026-12-14 |
| 105 | `drawing.scale_bar` | Scale | Mizani | natural and the same (komy: "all good") | 2026-12-14 |
| 106 | `drawing.house_site` | [type] house | Banda la [type] | natural and the same (komy: "all good") | 2026-12-14 |
| 107 | `drawing.water_tank` | Water storage tank | Tanki la kuhifadhi maji | natural and the same (komy: "all good") | 2026-12-14 |
| 108 | `drawing.drain_strip` | Drain strip | Mfereji wa maji | natural and the same (komy: "all good") | 2026-12-14 |
| 109 | `drawing.house_design` | House drawing: [type] | Mchoro wa banda: [type] | natural and the same (komy: "all good") | 2026-12-14 |

## TASK-030: 9 lines

| # | Key | English | Swahili | Natural and the same? | Date |
| --- | --- | --- | --- | --- | --- |
| 110 | `keep.heading` | What we keep | Tunachohifadhi | natural and the same (komy: "all good") | 2026-12-14 |
| 111 | `keep.answers` | Your answers, with the budget you typed, and your plan and its drawing. | Majibu yako, pamoja na bajeti uliyoandika, na mpango wako na mchoro wake. | natural and the same (komy: "all good") | 2026-12-14 |
| 112 | `keep.due` | Your plan is due for deletion on [date], 30 days after your last visit. | Mpango wako utafutwa tarehe [date], siku 30 baada ya ulipotembelea mara ya mwisho. | natural and the same (komy: "all good") | 2026-12-14 |
| 113 | `keep.delete_lead` | You can delete your plan now. It is removed at once and cannot be brought back. | Unaweza kufuta mpango wako sasa. Unaondolewa mara moja na hauwezi kurudishwa. | natural and the same (komy: "all good") | 2026-12-14 |
| 114 | `keep.delete_button` | Delete my plan now | Futa mpango wangu sasa | natural and the same (komy: "all good") | 2026-12-14 |
| 115 | `keep.confirm_heading` | Delete your plan? | Futa mpango wako? | natural and the same (komy: "all good") | 2026-12-14 |
| 116 | `keep.confirm_text` | Your answers and your plan will be removed at once. We keep no copy, so it cannot be brought back. | Majibu yako na mpango wako vitaondolewa mara moja. Hatuhifadhi nakala, kwa hiyo hauwezi kurudishwa. | natural and the same (komy: "all good") | 2026-12-14 |
| 117 | `keep.confirm_yes` | Yes, delete my plan now | Ndiyo, futa mpango wangu sasa | natural and the same (komy: "all good") | 2026-12-14 |
| 118 | `keep.confirm_no` | No, keep my plan | Hapana, uache mpango wangu | natural and the same (komy: "all good") | 2026-12-14 |

## For the one SLICE-010 sitting: inspections still open (komy's own record)

- TASK-026 to TASK-030 AC7: this table, the one Swahili reading (TASK-025's 18 lines already read).
- TASK-028 AC2: the product owner reads the roadmap samples. TASK-028 AC4: komy reads the extra-answer roadmap summary.
- TASK-029 AC4: komy inspects a printed drawing in each language (mixed and far-too-small fixtures). TASK-029 AC5 (the removed and changed test inventory) is folded into TASK-031 AC1: komy, as architect, inspects the inventory in `docs/evidence/TASK-031-evidence.md`.
- TASK-031 AC7: komy, as data-owner, inspects the settings by name (no AI key value anywhere) and that the fixtures are made up.

## For the sitting: komy's end-list items (from the standing-approval file)

- TASK-026: "up to about KES N more" stays without month or flag.
- TASK-027: the materials table is new, made up and unchecked (item rules shown for later inspection); "first birds" is its own line outside the setup total; no timber posts (post spacing is forbidden, BR-003); equipment stays a cost line.
- TASK-028: the comparison table is new and made up; house rent ships with no source (the page says no reliable figure was found); land lease is made up.
  - The shipped roadmap line `roadmap.roadmap_few_home_chickens.a` says "what his day is like" (English). komy to say whether to make it neutral ("what their day is like") in a later task. The wording is not changed here.
- TASK-029: with no published eave height the drawing dashes the roof, mesh walls, gable and everything at or above the eave line, shows no eave size and marks it not to scale; the wide 9 m "no eave height" test drawing looks flat and open at one end (check when inspecting the printed drawings).
- TASK-030: the delete button also shows on the "Open for help" view; if deleting fails the farmer sees the busy message and the plan is never reported deleted; "What we keep" says it keeps "your answers, with the budget you typed, and your plan and its drawing" without listing each answer or the budget figure (komy to say whether that is enough); the privacy contact line stays the unapproved placeholder (SLICE-015 and SLICE-016 settle it).
- Anything the lead decided under standing approval point 3 is on that file's end list.
