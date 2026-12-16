# T-063 report: why real Claude replies fail the layout check (diagnosis only, offline)

Release read: kenya-poultry `3fe19b6` (read only; its `git status` is clean). Check run offline from the closed copy
`/home/user/spike-011/copy` (its `check.py`, `client.py`, `standin.py`, `plans.py` are byte-identical to the clone's).
No network, no key, no Claude request. Script `offline-check.py`, its recorded output `offline-check-output.txt`.
Source of the problem: T-062 (`evidence/I002-TASK-035-retest/report.md`, `requests.jsonl`): 160 of 160 real replies refused with class `layout:layout`.

## Plain answer for komy

**Most likely cause: nobody ever told Claude the layout.** The check accepts a reply only if it is built from lines like `[space]` and `[money]`
(step 1) or `[money_meaning]`, `[comparison]`, `[roadmap_layers]` ... (step 2), each alone on its own line, nothing before the first one.
The instructions the release sends to Claude say "in the fixed layout" but never show those lines, their square brackets, their names, or
their order. Nothing else in the request shows them either. A model cannot be expected to guess `[roadmap_kienyeji]`, so replies written
in a normal way are refused. Only the made-up stand-in writer used in tests knows the layout.

How sure: **certain from the code** that the layout was never told (checked in the instruction text, the request, the wording files and the tests);
**certain from the offline run** that a reply written in any natural way, other than exactly the marker lines, is refused as `layout` (see the table).
**Not proved:** that this is the *only* cause of the 160 refusals, and which exact way Claude's replies broke the layout, because the run kept
only numbers and never kept reply text. So the wording is: "most likely and sufficient cause; one optional confirmation left" (below).

What the cause explains: any reply that does not guess the layout fails; for such replies the reason is almost always "text before the first
marker" (any opening line, heading, bold name, or prose), or "sections" / "section name" if it guessed some marker names wrongly. This fits 160 of 160
for step 2 (names that are internal and cannot be guessed) and for step 1 (only partly guessable). It does not tell the real share per sub-reason.
Clue only (not proof): step 1 replies wrote a median of 1,745 word-pieces and step 2 a median of 2,679 (T-062 `requests.jsonl`), far more than the short stand-in replies, so
Claude wrote full free text rather than two short sections; 3 of 60 step 1 replies were also cut short at the 2,500 cap.

Next likely wall (a reading from the code, not tested on real replies): even after the layout is told, the **slot names** inside the text must be exactly
`land_length`, `land_width`, `asked`, `birds`, `budget` (plus `warmth_method`). The request carries the numbers under other keys (`asked_total`, `birds_total`),
and the instructions only say "use only the slots you are given", so Claude would again have to guess two of them. A wrong name is refused as a different reason (`unlisted_slot`).

## AC1: what the check accepts, and what Claude is told (file:line at 3fe19b6)

Check, `apps/planner/check.py`:

| Item | Step 1 | Step 2 |
| --- | --- | --- |
| Section names, in order | `space`, `money` (`SECTIONS`, line 48) | `money_meaning`, `comparison`, then one `roadmap_<kind>` per bird type of the plan, always in the order layers, broilers, kienyeji (`step2_layout`, lines 57-64; `_STEP2_TYPES` line 54) |
| Marker line | The stripped line must be exactly `[name]` with letters, digits or `_` inside (`_MARKER = ^\[(\w+)\]$`, line 67; used line 151). Text on the same line, a colon, bold, `##`, spaces inside the brackets, or a capital letter all fail. Leading or trailing spaces on the line are allowed. | same |
| Before the first marker | Blank lines only; any text raises "text before the first marker" (lines 159-161) | same |
| Names | An unknown or repeated name raises "section name" (lines 154-155); a missing or out-of-order set raises "sections" (lines 164-165) | same |
| Empty section | A section with no text raises "empty section" (lines 167-168) | same |
| Not text | "not text" (lines 145-146) | same |
| Slot braces | `{name}` only: no format spec, no conversion, no positional, indexed or attribute form, no broken brace (lines 180-193); known names `land_length, land_width, asked, birds, budget` (`plans._SLOTS`, `plans.py` lines 281-287) plus `warmth_method` (`_known_slots`, line 196-197). A wrong slot is the different reason `unlisted_slot` (line 189, 192), checked after the layout. | same |
| Order of reasons | `REASONS` (line 124); `refusal_reason` (line 253-) stops at the layout reason first; a reply failing the layout never reaches the number or word-list checks | same |

What Claude is sent, `apps/planner/client.py`:

| Item | Step 1 | Step 2 |
| --- | --- | --- |
| System text | `AI_INSTRUCTIONS` lines 51-59: "Write the space and the money sections in the fixed layout, in the language the request names ..." (the words "space" and "money" appear only as prose; no brackets) | `STEP2_INSTRUCTIONS` lines 66-85: "Write the section on what the money means, the section on renting, leasing and building, and one roadmap section for each bird type, in the fixed layout ..." (no section names at all) |
| User message | `repr(request)` of `{lang, inputs, rules}` (`build_request` lines 109-118, `_real_messages_kwargs` lines 136-146); no section list, no slot list | same |
| Marker names or brackets sent | none (run: 0 hits in the system text of both steps and in the user message for 6 made-up fixtures x 2 steps x 2 languages) | none |
| Slot names sent | not named; the rule outputs are carried under `asked_total`, `birds_total`, `land_length`, `land_width`, `budget` (`step1.claude_outputs`, `step1.py` lines 249-253; test `tests/test_planner_task021.py::test_ac4_the_slot_names_claude_writes_and_the_request_sources_come_from_one_table`) | same |

The only place the layout is written out for a writer is `apps/planner/standin.py` lines 127-150 (`text`), which is the test stand-in, not Claude.

## AC2: asked of Claude against expected by the check

| # | Asked of Claude (sent) | Expected by the check | Difference | Enough alone to refuse a reply that does not guess it? |
| --- | --- | --- | --- | --- |
| 1 | "in the fixed layout" (step 1), "one roadmap section for each bird type, in the fixed layout" (step 2) | Marker lines with exact names | Names never sent | Yes |
| 2 | no marker form mentioned | A line that is only `[name]` | Bracket form never sent | Yes (a heading, bold name or colon fails) |
| 3 | no order given | Names in one fixed order; step 2 order layers, broilers, kienyeji | Order never sent | Yes if names guessed in a different order |
| 4 | no rule about an opening line | Nothing but blank lines before the first marker | A friendly opening line is normal for a model and is refused | Yes |
| 5 | step 2: "one roadmap section for each bird type" | Names `roadmap_layers`, `roadmap_broilers`, `roadmap_kienyeji` for the plan's own types | Internal names, cannot be inferred | Yes |
| 6 | "Use only the slots you are given" | Exact `{name}` slots: `land_length, land_width, asked, birds, budget` | Request carries `asked_total`, `birds_total`; names for two of the five differ (reading, comes after the layout) | Not for the layout reason; a separate later wall (`unlisted_slot`) |
| 7 | no ban on closing text | A closing line after the last section is read as part of that section and passes the layout step | none (no refusal from this) | No |
| 8 | the check's own rules (does the check refuse a well-formed reply?) | A well-formed reply passes (offline run: PASS in all three layouts) | none: no check defect found | No |

Rows 1 to 5 each are enough on their own. No row is unexplained. Open question 4 (a check defect refusing a well-formed reply) was tested: **none found**.

## AC3: the release's own tests and stand-in

Files that call the check module (found by `import` search in `tests/`): `test_planner_check.py`, `test_planner_task021.py`, `test_planner_task026.py`,
`test_planner_task027.py`, `test_planner_task028.py`, `test_planner_task030.py`, `test_planner_nfr006_set_shape.py`, `test_numreader_score.py`. Also calling it
from code: `apps/planner/standin.py` (line 137), `apps/planner/views.py` (lines 350, 397, 1001). Tests that show a passing reply or the layout:

- `test_planner_check.py`: `test_ac1_a_reply_that_does_not_parse_is_withheld` (lines 175-186 table: `text_before_marker`, `missing_section`, `wrong_order`, `unknown_section`, `repeated_section`, `empty_section`, slot cases), `test_ac2_every_good_text_is_shown_except_the_known_gap`, `test_ac2_the_stand_in_default_reply_is_shown`, `test_ac2_the_stored_plan_shows_the_same_text_again`.
- `test_planner_rules.py::test_the_standin_returns_slot_only_text` (the stand-in writes `[space]`, `[money]`).
- `test_planner_task026.py`: `refusal_reason` per reason (lines 113-144); `test_ac2_the_instruction_text_names_the_kinds_of_number_and_ordinal_it_forbids` (line 283: checks the instruction names kinds of number and ordinal only; it does not check any layout name); `test_ac2_the_real_request_sends_the_instruction_text`.
- `test_planner_task027.py` lines 979-1008 and `test_planner_task028.py` lines 816-855 (step 2 layout and refusal reasons); `test_planner_task028.py` line 942-949 (instruction sentences, no layout names).
- `test_planner_client.py::test_reply_cap_follows_the_design_step_limits` (line 150-170: the real request holds the instruction text as `system`).

Finding: **no test, fixture, wording file or document in the release shows or tells the real model the layout.** Every test that holds a passing reply gets it from the stand-in
or from a test-written text with the markers. The tests check that the instruction names kinds of numbers to avoid, but none checks that it names the layout. The real path was
never exercised before T-062 (`LIVE` is False in the release), so the gap was never met.

## AC4: offline run (made-up text only; full output in `offline-check-output.txt`)

Command: `RELEASE=/home/user/spike-011/copy /home/user/spike-011/venv/bin/python -I offline-check.py > offline-check-output.txt`
(run from this folder; the cloud key variable removed from the environment for the run, never read). Result per case, same for step 1, step 2 with layers only and step 2 with all three types
unless noted:

| Case | Result (layout step) |
| --- | --- |
| well-formed reply | PASS |
| no marker lines (plain prose; labelled prose "name: text") | text before the first marker |
| friendly opening line, then correct markers | text before the first marker |
| blank lines only before the first marker | PASS |
| bold `**[name]**` or `**name**`; heading `## name` or `## [name]`; plain name on its own line | text before the first marker |
| fenced block (with or without a language tag) | text before the first marker (the fence line is text) |
| `[name]:` with colon, `[ name ]` with spaces, `[name] text` on the same line | text before the first marker |
| `[Name]` capital letter | section name |
| names hyphenated or spaced (`[money-meaning]`, `[roadmap layers]`; step 2 only) | text before the first marker |
| missing last or first section; swapped order | sections |
| repeated section; unknown extra section at start or end | section name |
| empty last or middle section | empty section |
| closing line after the last section | PASS (read as part of the last section) |
| not text (None) | not text |
| step 1 reply read as step 2, and the reverse | section name |
| slot after a good layout: `{birds}` PASS; `{chickens}`, `{birds:d}`, `{}` | unlisted_slot ("slot name"); `{birds` broken: unlisted_slot ("braces") |

Every layout failure is reported by `refusal_reason` as `layout`, the same class as the 160 real refusals. The sub-reason a normal-looking reply gets is overwhelmingly
"text before the first marker".

## AC5: fix choices (none chosen; S13 stays with komy) and whether real requests are needed

Plain terms: a "marker line" is a line such as `[space]` that opens a section. "Slot" is a named place such as `{birds}` where the planner puts a number.

Choices, each a later task:
1. **Tell Claude the layout in the instructions** (names, brackets, order, nothing before the first marker, and the exact slot names). Smallest change; keeps the strict check as the safety net.
2. **Let the check accept more forms** (for example bold or heading names, or an opening line). Changes a safety check (ADR-004), so it needs komy's approval and more testing; it does not remove the need to name the sections.
3. **Ask Claude for a structured reply instead of marker lines** (a different request shape). Largest change; touches the request and the check.
4. Choices can combine (1 alone is the obvious first try); whichever komy chooses, the slot names gap above should be handled in the same task.

Are real requests needed to confirm? **Not needed to name the cause** (the code proves nobody told Claude the layout). They are the only way to confirm that this is the whole
story and to see the actual share of sub-reasons. The cheapest confirmation is the test after fix choice 1: the same run as T-062 on a few requests. If komy still wants
the confirmation before choosing: about 8 requests (4 step 1, 4 step 2, made-up fixtures, reply text kept only outside the repository), about USD 0.2 to 0.3 (about KES 26 to 39), at most about USD 0.4
(about KES 52), proposed limit USD 2 (KES 260), at KES 130 per USD; needs a new key from komy and komy's approval for the run, with the key deleted afterwards. **No real request was made and no key was used in this task.**

## AC6: scope

New files only under `evidence/I002-LAYOUT-DIAGNOSIS/` plus this task record. kenya-poultry `git status` clean at `3fe19b6`; T-060 and T-062 evidence not touched; no key-form string in this folder.
