# TASK-054 sitting record (T-084)

Same sitting as TASK-032 (`../I002-TASK-032/sitting.md`); guide:
`../I002-TASK-032/guide.md`. Made-up data only. No key, link, picture address or
web address is recorded here.

- TASK-032 AC1 and AC2 passed before these parts started (lead, time):
- Big-flock pictures (question 1): komy 2026-12-25, "Yes, move it"; still open until the first real pictures, before launch.

## Outbound picture requests (AC1)

- K25 eight lines (key setting holds a value, stand-in, sender, gate): switch on: True; AI client LIVE: False; AI key set: False; picture key setting holds a value: no; picture stand-in on: True; picture sender: standin; picture gate: stand-in; admins: 0 (same as K22). Lead confirmed TASK-032 AC1 and AC2 boxes passed before Part 5.
- B12 komy page gate line and first sending time: "Picture company: gate says stand-in."; "Record fingerprint: fe8ed04a f963bd66 62a8aca0 f3a87240 4ac6163f 40fa6cef 9acc3888 ab052248."; "Launch time held: not set."; "First real sending time held: not set."
- B13 F4 confirm: "test picture" shown: yes (see the F4 English line below).
- K42 search: `picture-company-host` found yes/no:
- Outbound picture requests seen (count):

## Log search and inventory (AC2)

- L3 known / unknown / malformed / deleted picture address and "Show pictures" lines:
- K42 output (see TASK-032 record): result:
- Self-tests (real picture key found; journal read):
- `caddy version` on the copy (K20):
- K35 stopped moment: start and end (epoch); the two statuses (502); request or error lines in the front door's output (expect 0):
- Matches for the stopped-web markers in K42 (expect none; which store, which terms if any):
- Deploy stretch (from TASK-032 AC1; counted there only):
- Inventory of where the copy logs (SPIKE-005 repeat with picture addresses): log driver per service; database log_destination and logging_collector; host /var/log files; files written inside each container:
- data-owner inspection (komy):

## Readings (AC3), komy's words

- B13 F4 English shown (band, big picture above drawing, lines, pictures below, drawing is build-from): komy: "Reads as intended; band and lines match" (land holds the 4800 birds; band, picture above the drawing, illustration line, drawing, two pictures below, house lines). Drawing as build-from: yes (komy, with B14).
- B14 F4 English printed or PDF (drawing follows picture 1; page breaks): saved as PDF; komy: "printed reads well, no odd breaks". PDF not sent.
- B15 F4 Swahili shown and printed: komy: "Reads as intended; build-from; printed reads well" (band and lines as expected in Swahili). PDF not sent. Break point D reached.
- Note: the stand-in picture does not depend on the number of houses, so this does not show how a real picture of a big flock looks.

## Rehearsal (AC4)

| State | Restart | Setting holds a value | Gate | Sender |
| --- | --- | --- | --- | --- |
| 1 cleared (K27, K28) | K27: count 0; web, worker recreated, Started | no | stand-in | standin (K28; stand-in on True, AI LIVE False, admins 0) |
| 2 pretend value (K29, K30) | K29: count 1; web, worker Recreated | yes | stand-in | standin (K30; stand-in on True, AI LIVE False, admins 0) |
| 3 cleared (K32, K33) | K32: count 0; web, worker Recreated | no | stand-in | standin (K33; stand-in on True, AI LIVE False, admins 0) |

- K26 start; K34 end; time taken: K26 2026-12-27T17:55:49Z; K34 2026-12-27T18:12:19Z; 16 min 30 s. Every step K26 to K34 was done and reported (komy). Break point E reached.
- K31 picture loop (pretend value set): `picture loop running: True`.
- B16 Confirm while the pretend value was set; picture shown: F1 confirmed; "test picture shown" (komy).
- K33 app.env line count and both sha256 equal to K3: 25; `a3d5c3b5…62ffe1`; `49d8a9a5…707606`: equal to K3.
- K33 names list (K2 again) the same as at the start: yes, the same 7 + 23 names. (Screenshot showed the browser address bar; not recorded.)
- Steps komy could not do:
- No runbook at 973f784 names this setting or its restart.

## End state (AC5)

- Planner on (form opens, `form 200`):
- komy page picture counts (requested / made / not made) and pot line; no plan listed:
- Visitor activity, apart:
- Deployed head:
- Image ids (web, worker, db, caddy):
- End time (UTC):

## Stop events and deviations

-

## Result

-
