# SPIKE-012 report (TASK-047)

Prices: Standard tier, USD per 1M tokens: text input 5, image input 8, image output 30; SRC-067 Q5, read 2026-12-21. Model requested: `gpt-image-2.6-flare`, `complexity` medium, no `safety_identifier`, no `user`.
Total counted spend: USD 1.557265 (stop at USD 2.60; sunburst picture included). Resends used: 0 of 5.
Returned `model` of the first flare picture (measured version): gpt-image-2.6-flare

## Each round's sizes (flare, criteria pictures; round 0 is the probe)
| round | setting | pictures | largest bytes | over 300,000 | over 307,200 |
|---|---|---|---|---|---|
| 1 | jpeg 80 | 10 | 451564 | 10 | 10 |
| 2 | jpeg 60 | 10 | 349485 | 9 | 8 |
| 3 | jpeg 40 | 10 | 230999 | 0 | 0 |

Limit used: 300,000 bytes (stricter); 307,200 shown too.

## Every recorded picture (flare and sunburst; sunburst rows marked in the model column of results.jsonl)
| round | fixture | lang | subject | setting | outcome | bytes | KB(x1000) | seconds | image output tokens | cost USD | model returned | billed |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | layers-only | en | s1 | jpeg 80 | ok | 386371 | 386.4 | 8.449 | 1132 | 0.035325 | gpt-image-2.6-flare | yes (picture made) |
| 1 | layers-only | en | s1 | jpeg 80 | ok | 334809 | 334.8 | 7.468 | 1132 | 0.035325 | gpt-image-2.6-flare | yes (picture made) |
| 1 | layers-only | sw | s1 | jpeg 80 | ok | 407692 | 407.7 | 56.103 | 1132 | 0.03545 | gpt-image-2.6-flare | yes (picture made) |
| 1 | broilers-only | en | s1 | jpeg 80 | ok | 428068 | 428.1 | 8.022 | 1132 | 0.03534 | gpt-image-2.6-flare | yes (picture made) |
| 1 | broilers-only | sw | s1 | jpeg 80 | ok | 400908 | 400.9 | 6.53 | 1132 | 0.035445 | gpt-image-2.6-flare | yes (picture made) |
| 1 | kienyeji-only | en | s1 | jpeg 80 | ok | 373635 | 373.6 | 7.872 | 1132 | 0.03536 | gpt-image-2.6-flare | yes (picture made) |
| 1 | kienyeji-only | sw | s1 | jpeg 80 | ok | 407652 | 407.7 | 8.967 | 1132 | 0.035475 | gpt-image-2.6-flare | yes (picture made) |
| 1 | mix | en | s1 | jpeg 80 | ok | 425902 | 425.9 | 7.665 | 1132 | 0.0357 | gpt-image-2.6-flare | yes (picture made) |
| 1 | mix | sw | s1 | jpeg 80 | ok | 420966 | 421.0 | 7.74 | 1132 | 0.035925 | gpt-image-2.6-flare | yes (picture made) |
| 1 | large-flock | en | s1 | jpeg 80 | ok | 451564 | 451.6 | 6.82 | 1132 | 0.035335 | gpt-image-2.6-flare | yes (picture made) |
| 1 | large-flock | sw | s1 | jpeg 80 | ok | 431628 | 431.6 | 7.203 | 1132 | 0.03546 | gpt-image-2.6-flare | yes (picture made) |
| 2 | layers-only | en | s1 | jpeg 60 | ok | 289035 | 289.0 | 7.205 | 1132 | 0.035325 | gpt-image-2.6-flare | yes (picture made) |
| 2 | layers-only | sw | s1 | jpeg 60 | ok | 347330 | 347.3 | 6.414 | 1132 | 0.03545 | gpt-image-2.6-flare | yes (picture made) |
| 2 | broilers-only | en | s1 | jpeg 60 | ok | 306012 | 306.0 | 6.667 | 1132 | 0.03534 | gpt-image-2.6-flare | yes (picture made) |
| 2 | broilers-only | sw | s1 | jpeg 60 | ok | 347654 | 347.7 | 6.4 | 1132 | 0.035445 | gpt-image-2.6-flare | yes (picture made) |
| 2 | kienyeji-only | en | s1 | jpeg 60 | ok | 307625 | 307.6 | 6.863 | 1132 | 0.03536 | gpt-image-2.6-flare | yes (picture made) |
| 2 | kienyeji-only | sw | s1 | jpeg 60 | ok | 309710 | 309.7 | 7.108 | 1132 | 0.035475 | gpt-image-2.6-flare | yes (picture made) |
| 2 | mix | en | s1 | jpeg 60 | ok | 348361 | 348.4 | 6.854 | 1132 | 0.0357 | gpt-image-2.6-flare | yes (picture made) |
| 2 | mix | sw | s1 | jpeg 60 | ok | 349485 | 349.5 | 6.346 | 1132 | 0.035925 | gpt-image-2.6-flare | yes (picture made) |
| 2 | large-flock | en | s1 | jpeg 60 | ok | 325869 | 325.9 | 6.438 | 1132 | 0.035335 | gpt-image-2.6-flare | yes (picture made) |
| 2 | large-flock | sw | s1 | jpeg 60 | ok | 309983 | 310.0 | 7.12 | 1132 | 0.03546 | gpt-image-2.6-flare | yes (picture made) |
| 3 | layers-only | en | s1 | jpeg 40 | ok | 204560 | 204.6 | 6.193 | 1132 | 0.035325 | gpt-image-2.6-flare | yes (picture made) |
| 3 | layers-only | sw | s1 | jpeg 40 | ok | 227844 | 227.8 | 7.31 | 1132 | 0.03545 | gpt-image-2.6-flare | yes (picture made) |
| 3 | broilers-only | en | s1 | jpeg 40 | ok | 203376 | 203.4 | 7.163 | 1132 | 0.03534 | gpt-image-2.6-flare | yes (picture made) |
| 3 | broilers-only | sw | s1 | jpeg 40 | ok | 195392 | 195.4 | 7.087 | 1132 | 0.035445 | gpt-image-2.6-flare | yes (picture made) |
| 3 | kienyeji-only | en | s1 | jpeg 40 | ok | 187220 | 187.2 | 5.815 | 1132 | 0.03536 | gpt-image-2.6-flare | yes (picture made) |
| 3 | kienyeji-only | sw | s1 | jpeg 40 | ok | 206971 | 207.0 | 7.226 | 1132 | 0.035475 | gpt-image-2.6-flare | yes (picture made) |
| 3 | mix | en | s1 | jpeg 40 | ok | 230999 | 231.0 | 7.788 | 1132 | 0.0357 | gpt-image-2.6-flare | yes (picture made) |
| 3 | mix | sw | s1 | jpeg 40 | ok | 227490 | 227.5 | 6.942 | 1132 | 0.035925 | gpt-image-2.6-flare | yes (picture made) |
| 3 | large-flock | en | s1 | jpeg 40 | ok | 219217 | 219.2 | 6.421 | 1132 | 0.035335 | gpt-image-2.6-flare | yes (picture made) |
| 3 | large-flock | sw | s1 | jpeg 40 | ok | 212605 | 212.6 | 6.418 | 1132 | 0.03546 | gpt-image-2.6-flare | yes (picture made) |
| 3 | mix | en | s2 layers | jpeg 40 | ok | 229447 | 229.4 | 6.92 | 1132 | 0.035125 | gpt-image-2.6-flare | yes (picture made) |
| 3 | mix | sw | s2 layers | jpeg 40 | ok | 236386 | 236.4 | 7.822 | 1132 | 0.035235 | gpt-image-2.6-flare | yes (picture made) |
| 3 | mix | en | s2 broilers | jpeg 40 | ok | 215074 | 215.1 | 6.393 | 1132 | 0.035145 | gpt-image-2.6-flare | yes (picture made) |
| 3 | mix | sw | s2 broilers | jpeg 40 | ok | 222697 | 222.7 | 6.16 | 1132 | 0.035235 | gpt-image-2.6-flare | yes (picture made) |
| 3 | mix | en | s2 kienyeji | jpeg 40 | ok | 226326 | 226.3 | 6.614 | 1132 | 0.03516 | gpt-image-2.6-flare | yes (picture made) |
| 3 | mix | sw | s2 kienyeji | jpeg 40 | ok | 267308 | 267.3 | 8.013 | 1132 | 0.03526 | gpt-image-2.6-flare | yes (picture made) |
| 3 | mix | en | s3 layers | jpeg 40 | ok | 200579 | 200.6 | 6.497 | 1132 | 0.0351 | gpt-image-2.6-flare | yes (picture made) |
| 3 | mix | sw | s3 layers | jpeg 40 | ok | 233177 | 233.2 | 6.62 | 1132 | 0.03521 | gpt-image-2.6-flare | yes (picture made) |
| 3 | mix | en | s3 broilers | jpeg 40 | ok | 225762 | 225.8 | 6.656 | 1132 | 0.03512 | gpt-image-2.6-flare | yes (picture made) |
| 3 | mix | sw | s3 broilers | jpeg 40 | ok | 226080 | 226.1 | 6.339 | 1132 | 0.03521 | gpt-image-2.6-flare | yes (picture made) |
| 3 | mix | en | s3 kienyeji | jpeg 40 | ok | 214195 | 214.2 | 6.88 | 1132 | 0.035135 | gpt-image-2.6-flare | yes (picture made) |
| 3 | mix | sw | s3 kienyeji | jpeg 40 | ok | 229447 | 229.4 | 6.19 | 1132 | 0.035235 | gpt-image-2.6-flare | yes (picture made) |
| 3 | layers-only | en | s1 | jpeg 40 | ok | 191570 | 191.6 | 14.369 | 1132 | 0.035325 | gpt-image-2.6-sunburst | yes (picture made) |

## Cost and tokens (all recorded flare pictures, sunburst apart)
Pictures with cost by usage: 43; highest cost USD 0.035925; most image output tokens 1132 (line: about 1650); pictures over the line (K9 sponsor decision, DEC-041): none.
Pictures with usage missing (finding, counted at highest cost seen or USD 0.07): none.

## Proposed picture hold (K9)
Highest flare cost plus 10 per cent: USD 0.03951750; at komy's rate 130 KES per USD, rounded up to the next shilling: KES 6
Per-plan limit: KES 20 unless 3 holds do not fit; komy decides.

## Failed or refused requests: billed?
None: all 44 requests (43 flare, 1 sunburst) returned status 200 and a picture; no request failed or was refused, so there is no failed or refused request to check for billing. Resends used: 0 of 5.

## Sunburst comparison picture (apart, information only, in no flare measure)
| round | fixture | lang | subject | setting | outcome | bytes | KB(x1000) | seconds | image output tokens | cost USD | model returned | billed |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | layers-only | en | s1 | jpeg 40 | ok | 191570 | 191.6 | 14.369 | 1132 | 0.035325 | gpt-image-2.6-sunburst | yes (picture made) |

## Judged set
Chosen round 3: the 10 criteria pictures; supplementary and sunburst marked the same way, reported apart.

## Chosen format and compression (or S13 or the USD 2.60 stop)
**jpeg, compression 40** (round 3). Round 1 jpeg 80: 10 of 10 over 300,000 bytes (largest 451,564). Round 2 jpeg 60: 9 of 10 over 300,000 (largest 349,485). Round 3 jpeg 40: 0 of 10 over 300,000 (largest 230,999), so it is the highest-quality rung with all 10 within the limit. S13 does not apply; the USD 2.60 stop was not reached (total USD 1.557265). Rungs jpeg 20 and webp 40 were not needed.

## Supplementary subjects not made (if the stop came first)
None left unmade: all 12 supplementary pictures (subjects 2 and 3, 3 bird types, 2 languages) were made at jpeg 40.

## Tester (marker) marks: number / size / regular row, per picture, share per language and overall
Source: `marks.md` (picture marker, a Claude subagent, 2026-12-21; each picture opened and looked at; every picture has its one-line reason there).

| Set | Number | Size | Regular row | Marked (any) English | Marked Swahili | Marked overall |
|---|---|---|---|---|---|---|
| 10 criteria pictures (subject 1, round 3) | 0 of 10 | 0 of 10 | 10 of 10 | 5 of 5 (100%) | 5 of 5 (100%) | 10 of 10 (100%) |
| 12 supplementary pictures (subjects 2, 3) | 0 of 12 | 0 of 12 | 12 of 12 | 6 of 6 (100%) | 6 of 6 (100%) | 12 of 12 (100%) |
| Sunburst comparison picture (apart, information only) | no | no | yes | 1 of 1 (100%) | n/a | 1 of 1 (100%) |

All 23 pictures: number 0 of 23, size 0 of 23, regular row 23 of 23. Marked only for a regular row of evenly spaced posts or rafters; no picture shows a number, a written size or a measurement. The sunburst picture's labels are words only (marker's reason in `marks.md`: evenly spaced posts along the long side, equal bays). Note: the Swahili mix picture shows one house.

## Swahili spelling (komy, K4) and the Q-167 result
komy (K4, user-turn:2026-12-21/None wrong): all 5 Swahili criteria pictures (layers-only, broilers-only, kienyeji-only, mix, large-flock) spelled right; 0 of 5 misspelled. The lead had pointed out "mlangoo" on the mix picture before komy answered. Q-167 rule: misspelled in more than 1 of 5 would switch the labels to English; 0 of 5 does not, so **labels stay in the farmer's language**.

## komy's K3 and K9 answers
- **K3** (komy as risk-owner, user-turn:2026-12-21/Go on): **go on**, after seeing the review page, the marker result (0 of 23 with numbers or sizes; 23 of 23 with regular post or rafter rows) and the note that the Swahili mix picture shows one house.
- **K9** (komy as sponsor, user-turn:2026-12-21/Confirm KES 6 and 20): picture hold **KES 6** (highest flare cost USD 0.035925 plus 10% = USD 0.0395175, at KES 130 per USD, rounded up) and per-plan limit **KES 20** (3 holds = KES 18). No picture over the 1,650-token line (most 1,132), so no sponsor token decision was needed; the sunburst picture was seen as information only. An earlier answer was given to a question in which the lead misstated the hold; the lead corrected it and komy confirmed KES 6 (see `receipts.md`).

## Decisions written for TASK-050 and TASK-048
- Picture format **jpeg**, compression **40**, `output_format` jpeg and `output_compression` 40.
- Label language: **the farmer's language** (Q-167; 0 of 5 Swahili pictures misspelled).
- Picture hold **KES 6**; per-plan limit **KES 20** (K9).
- Model `gpt-image-2.6-flare` (alias; returned model recorded as `gpt-image-2.6-flare`), `complexity` medium, quality medium, size 1536x1024, n 1, no `user`, no `safety_identifier`.
- Fixed instruction texts: `instructions.md` (sha256 per block). The `s1.type` blocks are reused in their sent form (singular `1 house`, plural `<n> houses`), listed with their own sha256 at the end of that file; any change reruns SPIKE-012 (S15).
- The sunburst comparison picture is information only and changes none of the above.
