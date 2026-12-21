# TASK-035 re-test 2 (T-065) / SPIKE-011 fixtures (made-up inputs only, CON-004)

No real farmer, place or phone data. Every fixture is a set of answers as the planner form posts them; the run
script reads each through the release's own checks (`validate.read`, `step1.allowed_inputs`, `step1.build`, `step2.build`).
Same six fixtures as T-060 and T-062 (`fixtures.py` copied unchanged; komy 2026-12-17: same six farms). Release under test: kenya-poultry b991c23. Source of the values: `/home/user/spike-011b/fixtures.py (copied unchanged from the kit)`. Each is used in English (`en`) and Swahili (`sw`).
Counties are only names from the form's own list. Money is KES, land in metres.

| Fixture | Land (m) | Budget (KES) | Birds | What the release makes of it (checked offline) |
| --- | --- | --- | --- | --- |
| layers-only | 60 x 30 | 6,000,000 | layers 800, day-old chicks | plan fits (case 1), step 2 layout: layers |
| broilers-only | 50 x 25 | 4,000,000 | broilers 1,500 | plan fits (case 1), step 2: broilers |
| kienyeji-only | 40 x 25 | 3,000,000 | kienyeji 500, young birds | plan fits (case 1), step 2: kienyeji |
| mix | 120 x 80 | 30,000,000 | layers 1,200 + broilers 2,000 + kienyeji 800 | plan fits (case 1), step 2: all three types |
| large-flock | 400 x 250 | 300,000,000 | layers 4,800 (form limit is 5,000) | plan fits (case 1), longest reply, step 2: layers |
| far-too-small | 12 x 8 | 150,000 | layers 300 + broilers 400 | not enough land and money (case 3), step 2: layers and broilers |

Other answers (water, power, warmth, ground, experience, county) vary across the fixtures and are listed in the source file.

Note for the report (from T-062; the Q-182 cut-plan path is again not exercised unless the run shows otherwise): at the release's tables the far-too-small fixture comes out as case 3 (not enough land and money) with the
asked birds still shown in the plan's `birds`; no fixture I tried made the fit rule cut the bird numbers (Q-182). The lead may ask
the planner for a fixture that does, if the cut-plan path must be exact.

## Request plan

- Step 2: 100 requests, round-robin over the 6 fixtures x 2 languages (12 combinations; the first 4 get 9, the rest 8).
- Step 1: 60 requests = 6 fixtures x 2 languages x 5.
- Order: all step 2 first, then step 1; at most 4 at once. Ids `s2-001..s2-100`, `s1-001..s1-060`.
- Probe (not counted): one step 1 request, layers-only, English.
