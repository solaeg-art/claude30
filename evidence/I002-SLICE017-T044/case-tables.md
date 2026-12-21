# T-073 case tables (made-up replies only; the made-up test list and made-up allow-list entry live only in tests)

## 1. One made-up reply per reason (AC1)

| Reason expected | Language | Made-up text | Returned reason | Sub-reason |
|---|---|---|---|---|
| layout | en | 'The land holds many birds.' | layout | |
| layout (refusing character) | en | 'Keep the h\u200bouse clean.' | layout | |
| unlisted_slot | en | '[space]\nHolds {chickens} birds.\n[money]\nMoney.' | unlisted_slot | |
| layout | sw | 'Eneo lina kuku wengi.' | layout | |
| layout (refusing character) | sw | 'Keep the h\u200bouse clean.' | layout | |
| unlisted_slot | sw | '[space]\nHolds {chickens} birds.\n[money]\nMoney.' | unlisted_slot | |
| ordinal | en | 'Collect the first eggs.' | ordinal | a |
| ordinal | sw | 'Kusanya mayai ya kwanza.' | ordinal | a |
| ordinal | en | 'Sell every sixth week.' | ordinal | b |
| ordinal | sw | 'Uza mayai kila mwezi wa tano.' | ordinal | b |
| ordinal | en | 'Give the vaccine in the fourth week.' | ordinal | c |
| ordinal | sw | 'Toa dawa wiki ya pili.' | ordinal | c |
| ordinal | en | 'Hens keep laying until the fifth month.' | ordinal | d |
| ordinal | sw | 'Kuku waliochoka wauzwe mwezi wa tano.' | ordinal | d |
| ordinal | en | 'Sell your broilers in the fourth week.' | ordinal | e |
| ordinal | sw | 'Uza mayai mwezi wa tano.' | ordinal | e |
| entry_across_a_line | en | 'Feed them once\nthe chicks arrive.' | entry_across_a_line |  |
| (shown: entry on one line) | en | 'Feed them once the chicks arrive.' | None |  |
| promise (not entry_across_a_line) | en | 'No profit is\nguaranteed.' | promise |  |
| number | en | 'The house holds 135 birds.' | number |  |
| promise | en | 'You will get a guaranteed profit.' | promise |  |
| payback_or_timing_claim | en | 'The plan pays for itself.' | payback_or_timing_claim |  |
| structural | en | 'Use a concrete floor.' | structural |  |
| siting | en | 'Keep it away from the road.' | siting |  |
| warmth | en | 'Chicks need a charcoal stove.' | warmth |  |
| medicine_or_dose | en | 'Follow the vaccination schedule from your vet.' | medicine_or_dose |  |
| banned_term | en | 'Send it by WhatsApp.' | banned_term |  |
| number | sw | 'Banda linabeba kuku 135.' | number |  |
| promise | sw | 'Utapata faida ya uhakika.' | promise |  |
| payback_or_timing_claim | sw | 'Mpango unajilipa wenyewe.' | payback_or_timing_claim |  |
| structural | sw | 'Tumia sakafu ya zege.' | structural |  |
| siting | sw | 'Weka kuku mbali na barabara.' | siting |  |
| warmth | sw | 'Tumia jiko la mkaa.' | warmth |  |
| medicine_or_dose | sw | 'Fuata ratiba ya chanjo ya daktari wako.' | medicine_or_dose |  |
| banned_term | sw | 'Tuma kwa WhatsApp.' | banned_term |  |
| lone_value (made-up slot list, single-case slot) | en | 'You keep {birds} birds and the profit is {lone}.' | lone_value | |

## 2. Caller data (AC3)

| Case | Reason | Ordinal reason | Ordinal | Neighbouring word | Passed ordinals with time word |
|---|---|---|---|---|---|
| English (a): 'Collect the first eggs.' | ordinal | a | first | eggs | () |
| Swahili (a): 'Kusanya mayai ya kwanza.' | ordinal | a | kwanza | mayai | () |
| Swahili (a), concord and number: 'Chukua kuku wa tano leo.' | ordinal | a | wa tano | kuku | () |
| shown English: 'Sell your broilers in the fourth week.' | None | None | None | None | (('fourth', 'week'),) |
| shown Swahili: 'Uza mayai mwezi wa tano.' | None | None | None | None | (('wa tano', 'mwezi'),) |
| no ordinal: 'Keep the house clean and dry.' | None | None | None | None | () |
| (b) no neighbour kept: 'Sell every sixth week.' | ordinal | b | sixth | None | () |
| (a) with no word after it: 'Collect the first.' | ordinal | a | first | None | () |

## 3. Two faults return the earlier reason (AC1)

| Text | Returned reason |
|---|---|
| 'Collect the first eggs. The house holds 135 birds.' | ordinal |
| 'The house holds 135 birds. You will get a guaranteed profit.' | number |
| 'Use a concrete floor. Send it by WhatsApp.' | structural |
| 'Chicks need a charcoal stove. Follow the vaccination schedule from your vet.' | warmth |
| 'Feed them once\nthe chicks arrive. Collect the first eggs.' | ordinal |
| 'Feed them once\nthe chicks arrive. The house holds 135 birds.' | entry_across_a_line |
