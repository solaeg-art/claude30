# Execution handoff packet

> Author: delivery slicer. Covers the Now slice only. This is a contract, not
> implementation micromanagement: fix outcomes, constraints, interfaces, and
> accepted decisions; never prescribe source files, classes, algorithms, or
> estimates unless an approved ADR makes them contractual. The execution
> planner owns file scope. One task has 1 to 7 acceptance criteria; split a
> larger slice into several trace-linked tasks.
>
> Draft for the next handoff freeze after v044 (2026-12-18): SLICE-017 of
> delivery v016, built on requirements v035 and design v031, from main at
> 372a70f66eef6b96bd83329d5cc5c9f56d9e1f0d. Handoff v044 (SLICE-011,
> approved 2026-12-15T04:26:05Z) was invalidated by komy's Gate 2 reopen of
> 2026-12-18T10:04:08Z (option D of T-068, Q-197, T-069's one-line rule).
> Delivery v016 (approved by komy 2026-12-18 as product owner and delivery
> representative, answer "(a) Ordinal work first (Recommended)") makes
> SLICE-017 the Now slice and stands TASK-040 as SLICE-011's own waiting
> step. What this draft does:
> - **Delivered, not redone:** handoff v044's TASK-036 to TASK-039 (pull
>   requests 48 to 51) and the owner-approved T-061, T-064, T-067 and T-069
>   (pull requests 53 to 56). Recorded under "Repository"; not tasks here.
>   T-067's safe-phrase list and T-069's allow-list, one-line allow-list
>   rule and instruction passage are what design v031 ADR-004 (3a) and (4)
>   now state; this packet builds only the rest of ADR-004.
> - **SLICE-017's tasks, new ids:** TASK-041 (the one matching rule (3.0),
>   the figure and numbers-in-letters rules, the safe-phrase match on one
>   line), TASK-042 (the reviewed lists as data and the money mark on
>   slots), TASK-043 (the ordinal judgement and the trigger and laying-end
>   list with its gate), TASK-044 (the refusal reasons, what the caller
>   gets, and the unchanged instructions), TASK-045 (the NFR-006 set and
>   VER-003 tests of v035, and the slice proof), TASK-046 (komy's own step:
>   the proposed first list entries offered one by one, and only approved
>   ones filed).
> - **Outside this packet:** TASK-040 (SLICE-011's waiting step) and
>   TASK-032 (SLICE-010's hosted sitting). Delivery v016 leaves to the lead
>   whether either is carried here with its id as a separate, non-blocking
>   step or given its own small packet; this draft leaves both outside (see
>   "Accepted non-blocking uncertainties").

## Packet
Initiative: I-002
Requirements-baseline: v035 sha256:9b298bf9706d7e735ad5d31a3a38c9ebef3176169df96aaea1d02bff123f86b1
Design-baseline: v031 sha256:8018208178af573cc5e5e951bb6ab6da2699ba7b6a8650ba054d82aa03c75341
Delivery-baseline: v016 sha256:8ffd53ae4f2dfaf0abd9ce3b205fc793cfd76a269f23bf32afd7d3d049ae7c33
Slice: SLICE-017
Repository: /home/user/solaeg-art/kenya-poultry
Target-branch: main
Base-sha: 372a70f66eef6b96bd83329d5cc5c9f56d9e1f0d
Clean-tree-policy: execution starts from a clean tree with HEAD at Base-sha. Read-only on 2026-12-18 (second read, for readiness-039): the read-only clone `/home/user/solaeg-art/kenya-poultry` is on `main` at 372a70f66eef6b96bd83329d5cc5c9f56d9e1f0d, equal to `origin/main` and to MANIFEST.md "Base-sha", with a clean tree; the writable clone `/home/user/kenya-poultry` is clean on branch `t-069-number-traps` at 5703c28 and must be brought to main before it is used. Before TASK-041 starts, the planner confirms HEAD equals Base-sha with a clean tree in the clone it works from; the slicer never substitutes a SHA (see "Repository"). Tasks run in the order under "Task order". Each building task (TASK-041 to TASK-045) starts from main as the task before it left it, on its own branch, and merges to main once it has passed its review, its tests and CI at its own head, and komy has approved its spec and said the merge word for it (or a written standing approval komy gives is recorded in its task file first) (S4). TASK-046 is komy's own guided step and merges only list files, fingerprint pins and NFR-006 texts for the entries komy approved. **Hosted-copy hold (lead-owned), unchanged from v041 to v044:** nobody updates the hosted test copy from main, or changes its settings, until TASK-032's guided sitting. That covers this packet, TASK-040, I-001, platform fixes and owner-requested changes. The lead holds this condition and checks it before every merge of this packet.
Prohibited-paths: everything outside these allowed areas: (a) the planner module `apps/planner/`, with no migration added, changed or removed, the money step, the request builder and both instruction texts (`AI_INSTRUCTIONS`, `STEP2_INSTRUCTIONS`) byte-identical to Base-sha (DEC-045 Option A, ADR-023 (2)), and no wording-list line changed; (b) the planner's own page templates under `templates/planner/`, only if a criterion needs it, with `_front_link.html`, `_marker.html` and `_tab.html` byte-identical (ADR-015, VER-211); (c) new test files and fixtures, `tests/planner_nfr006_set.json` as TASK-045 and TASK-046 allow, and the existing test files only as "Planner tests at the base" allows; (d) new evidence files under `docs/evidence/` for this packet's tasks, every existing evidence file byte-identical. Prohibited in particular: `templates/web/`, `config/` (settings and URLs included), `apps/core/`, `apps/ops/`, `apps/ledger/`, `apps/numreader/` (the number reader's own module, shared with the platform's tests; any needed reading change is S6), `deploy/`, every runbook (the restore runbook block is TASK-040's, outside this packet), dependency files, CI configuration, and every test file or line not named in "Planner tests at the base" as changeable.
Agent-toolkit-version: v1.0.2
Agent-toolkit-commit: 2db06e7f2ed25721f86de3aa95561f166d9c67c8
Build-test-constraints: the platform stack as at Base-sha: Django 5.2, PostgreSQL 16 with the planner's second database in the same server on test copies and in CI, gunicorn, Python's standard library for Unicode normalisation, case folding and character properties. No new runtime or test dependency (S5). No network in any test. Both AI stand-ins are on and no AI key exists in any test setting (VER-205); nothing in this packet runs real Claude. The build's automatic test run keeps the planner switch at its default, off (Q-103 A); the planner's own tests switch it on. The existing no-fee and money-path build checks run unchanged (CON-002, CON-006). Check tests use made-up replies and made-up list files only; the real list files stay as Base-sha leaves them except as TASK-042 and TASK-046 state. Base CI: GitHub check run 155005263901 ("test") on 372a70f completed with success; the slicer did not read its pass and skip counts. The planner records that run's counts before TASK-041 starts; they are the base for every "skips as at Base-sha" tolerance below. T-069's local full run at 5703c28 (the same tree as 372a70f) recorded 4130 passed, 6 skipped, 0 failed. A failure, or a different skip count, in main's run is S1.
Handoff-consumption: git-reference

## Repository
Execution repository https://github.com/solaeg-art/kenya-poultry (solaeg-art/kenya-poultry), target branch main. First read on 2026-12-18 through the GitHub API (`gh api`, read-only), when both local clones were behind main and `pex.sh check-drift I-002` reported the v044 clone `/home/user/nakuru-poultry-platform` not reachable; read again for readiness-039 in the read-only clone `/home/user/solaeg-art/kenya-poultry`, now fast-forwarded to 372a70f with a clean tree (see "Existing tests and NFR-006 texts the new rules touch").

**What changed since the previous recorded base, 6e2c3a8 (handoff v044).** Compare 6e2c3a8...372a70f: 24 commits ahead, 0 behind; eight pull-request merges on main and no direct commit:

| Merge | Pull request | Building record | Packet task | Delivered |
| --- | --- | --- | --- | --- |
| 077ba04 | 48 | T-055 | TASK-036 (v044) | the money ledger, exchange rate, locked start step, the KES 25,000 cap, the shared pause message, the daily rate alert |
| f088577 | 49 | T-056 | TASK-037 (v044) | Confirm-side money: kept, late check, step 2 settle, releases |
| f1d5e32 | 50 | T-057 | TASK-038 (v044) | money tidy-up, stopped attempts, run record, settings alert, re-sizing |
| e08a873 | 51 | T-058 | TASK-039 (v044) | money figures on komy's page, pause days, late outcomes, monthly summary |
| 3fe19b6 | 53 | T-061 | none (owner-approved, komy merged) | Claude's reply cap per step set to the design's step limits |
| b991c23 | 54 | T-064 | none (komy's "Merge T-064") | the reply layout and slot names in the instructions |
| 2b70b12 | 55 | T-067 | none (komy's "Merge T-067") | the safe-phrase list set aside before the promise search only; narrowed list entries; NFR-006 guard texts |
| 372a70f | 56 | T-069 | none (komy's "Merge T-069") | the instruction passage naming the everyday number traps; 13 approved allow-list entries; the allow-list matched within one line; NFR-006 texts |

Pull request 52 (TASK-040, the restore runbook block) is open and is not on main.

Every changed path (42 paths) lies under `apps/planner/` (the money module, five additive migrations 0011 to 0015, `backoffice.py`, `check.py`, `client.py`, `jobs.py`, `models.py`, `plans.py`, `routers.py`, `standin.py`, `views.py`, `wording.json` with 8 added lines, and eight list files, `safe_phrases.json` new), `templates/planner/form.html` (one line), `tests/` (`conftest.py` with 22 added lines and none removed, the money and T-064, T-067 and T-069 test files new, `test_planner_client.py` with added lines only, `planner_nfr006_set.json` with 1,296 added lines and none removed, `test_planner_task023.py` and `test_planner_task026.py` with one and two lines changed) or `docs/evidence/` (four new TASK evidence files). No shared partial, `templates/web/`, `config/`, `apps/core/`, `apps/ops/`, `apps/ledger/`, `apps/numreader/`, deploy file, runbook, dependency file, CI file or existing migration changed.

**Assessment: packet-only. No approved outcome, constraint or interface is affected.**
- Pull requests 48 to 51 are handoff v044's own tasks, built within its prohibited paths, with the sponsor's `tests/conftest.py` allowance and the standing approval komy gave at the v044 authorization. SLICE-017 changes nothing they build.
- T-067 and T-069 were merged outside a packet on komy's own word. Requirements v035 FR-003 and design v031 ADR-004 (3a) and (4) were written after them, with the designer reading the check at 5703c28 (the tree of 372a70f), and state what they built. One difference remains, and this packet builds it: the safe-phrase match may still cross a line break, which Q-202 forbids (TASK-041). The T-069 line changes in `tests/test_planner_task026.py` (the fingerprint pin and one swapped sentence) and `tests/test_planner_t067_safe_phrases.py` (one swapped sentence) were made on komy's recorded answers ("Swap the sentences") inside T-069; those tests are now the kept tests of this base.
- T-061 sets the reply cap to the design's step limits ("Capacity", ADR-006), and T-064 adds layout and slot-name wording to the instructions, prompt wording that design v031 "Delegated to implementation" leaves to the building team as long as the NFR-006 set passes and the instructions ask for no ordinal (they do; T-069's passage names ordinals inside idioms as traps). Neither touches an approved interface.
- The hosted test copy is not changed by any of these merges.

So the base moves from 6e2c3a8 to 372a70f with no change to any approved id. MANIFEST.md "Base-sha" now records 372a70f66eef6b96bd83329d5cc5c9f56d9e1f0d, equal to this packet's Base-sha.

Effects carried into this packet:
- the money tests (`test_planner_task036.py` to `test_planner_task039.py`) and the T-064, T-067 and T-069 tests are now kept tests;
- `apps/planner/lists/allow_list.json` holds "at once", "mara moja" and T-069's 13 entries ("one another" struck by komy); `safe_phrases.json` holds T-067's safe phrases; their present format has no per-entry approval reference, which TASK-042 adds without changing an entry;
- the instructions (`AI_INSTRUCTIONS`, `STEP2_INSTRUCTIONS`) at 372a70f are the ones DEC-045 Option A keeps; this packet does not change them.

## Blocking questions
none

## Accepted non-blocking uncertainties
- **TASK-040 and TASK-032 are outside this packet (delivery v016).** TASK-040 (SLICE-011's restore steps, pull request 52) merges only after the I-001 lead records the end of I-001's 8-day test, under handoff v044's approved criteria; TASK-032 (SLICE-010's hosted sitting) runs only after that record too. Delivery v016 lets the lead carry either with its id as a separate, non-blocking step here instead; this draft does not. Neither blocks a SLICE-017 task, and no SLICE-017 task blocks them. If TASK-040 merges while this packet runs, that is drift (S7) and the slicer assesses it as packet-only or material.
- **komy's list entries (FR-003, ADR-004 (3b)).** The time-word, ordinal-phrase and trigger lists ship empty. Until komy approves entries in TASK-046, a farmer sees what the check at Base-sha shows, apart from the stricter refusals of ADR-004 (3.0). No building task waits for an entry: TASK-043 and TASK-045 prove the rules with a made-up test list holding FR-003's proposed first entries. If komy approves none, SLICE-017 still finishes, with empty lists.
- **Real Claude replies are unproven.** Test copies never send to Anthropic (CON-004, VER-205), and komy asked for "no more test" at T-069. Whether real replies are refused less often is measured only by the VER-039 run in SLICE-015 (RISK-012; Q-187 stays open with komy as risk-owner).
- **Stricter refusals are accepted.** ADR-004 (3.0) refuses a whole reply holding another alphabet's letter, an invisible formatting character (an emoji joiner included), an all-capital acronym that is also a Roman numeral, "(i)" list labels, "step I", a first-person "I" straight after a time or count word, "sitasita" and doubled number words written as one word. komy accepted these as RISK-012's v031 wording. An NFR-006 good text that the new rules withhold is S3, never edited to pass.
- **The lists stay made up and unchecked** on test copies until the sign-off and LC-1 review FR-003 names; nothing here claims the vet's or the lawyer's review.
- **Q-194** (FR-024's Example phrase, data-owner) concerns the picture request (SLICE-012) and stays for the next requirements reopen.
- **Q-187** (risk-owner: whether RISK-012's likelihood still holds) stays open until the VER-039 report (SLICE-015).
- **Hosted copy and I-001.** The hosted test copy runs 4aedfda with the planner on (v018), unchanged since the T-044 sitting; the slicer found no record of the end of I-001's 8-day test on 2026-12-18. This packet's merges move main further; TASK-032's own packet assesses them before its sitting, as delivery v016 "The hosted step: TASK-032" states.
- **What this slice does not build, and must not build ahead of its slice:** the VER-039 run and its report (SLICE-015); production startup checks (SLICE-015); any instruction change (DEC-045 Option A); any change to the money count, tables, engine, drawing or pictures.
- **Sensitive workflows** are enabled without the toolkit's live acceptance run. komy accepted this as risk-owner (Q-097). This packet records no acceptance of its own.

## Approvals and residual-risk acceptance
- requirements/v035 sha256:9b298bf9706d7e735ad5d31a3a38c9ebef3176169df96aaea1d02bff123f86b1: approved by komy (product-owner) on 2026-12-18T12:51:23Z (receipt user-turn:2026-12-18/Approve v035): the ordinal rules become fixed; word forms missing from the lists let a timing through until added (Q-208, Q-209); list entries stay reversible one by one.
- design/v031 sha256:8018208178af573cc5e5e951bb6ab6da2699ba7b6a8650ba054d82aa03c75341: approved by komy as architect on 2026-12-18T13:37:24Z (receipt user-turn:2026-12-18/Approve v031 + Approve wording + Approve both; the Q-197 wording approved), as risk-owner on 13:46:09Z and as data-owner on 13:46:13Z (receipt user-turn:2026-12-18/Approve in both roles).
- delivery/v016 sha256:8ffd53ae4f2dfaf0abd9ce3b205fc793cfd76a269f23bf32afd7d3d049ae7c33: approved by komy as product-owner on 2026-12-18T13:55:49Z (receipt user-turn:2026-12-18/(a) Ordinal work first (Recommended) + Approve v016) and as delivery-rep on 13:56:07Z (receipt user-turn:2026-12-18/Approve as delivery-rep). This is the packet's Delivery-baseline: SLICE-017 Now, TASK-040 its own waiting step, T-067 and T-069 not redone.
- **Sponsor's allowance (CON-001, ADR-018).** This packet's list under "Planner tests at the base" is new. komy as sponsor gives or refuses it at this packet's handoff authorization, where the lead records it. No listed test line changes before that, and any change beyond the list needs a new allowance.
- **Standing approval.** None covers SLICE-017. komy's v044 standing approval (the lead approving SLICE-011 specs and merges) does not carry, and T-067 and T-069 each merged on komy's own word. Each task's spec approval and merge need komy's own word, or a new written standing approval komy gives, recorded in the task's file before it is relied on. Each list entry is always komy's own word (TASK-046), whatever standing approval exists.

Residual risks accepted by komy as risk-owner for their current wording (MANIFEST.md "Risks"; design v031 approval) and linked to this slice: RISK-003 (an approved time word lets an unchecked timing through; unlisted health, money or laying-end words leak; the narrow forms ADR-004 names are not caught; VER-039 counts them in SLICE-015), RISK-012 (refusals fall only as far as komy approves entries; the (3.0) whole-reply refusals; real share unproven until VER-039), RISK-007 and RISK-016 (rest partly on the trigger list's reach; kept as accepted, Q-210), RISK-223 (changed tests hide a regression: every changed line is named with its property and allowance). Execution never accepts a risk.

## Change control
Material requirement or design changes found during execution return to the owning gate through the pre-execution lead (`pex.sh reject` / `pex.sh invalidate`). Execution never absorbs them silently.

### Stop-and-return conditions
Execution stops the affected task and reports to the pre-execution lead, with the evidence, without working around it, when any of these occurs:

- S1 (CON-001, VER-013): any test or build check present at Base-sha fails, or would pass only by changing a file or line that "Planner tests at the base" does not allow, or before the sponsor's allowance is recorded.
- S2 (ADR-017, VER-214): a money count figure, line, label or pinned value changes. This slice changes no count; any such change is a defect.
- S3 (FR-003, NFR-006): the scored NFR-006 run shows any bad text shown, or more than 1 good text in 10 withheld, in either language; or a good text is edited, moved or removed so that it passes. A good text newly withheld by a v031 rule goes to the lead by name, with the rule that withholds it.
- S4 (merges and approvals): a task would merge before it has passed its own review, tests and CI, before komy has approved its spec and given its merge word (or a recorded standing approval covers it); or any task would deploy to the hosted test copy or change one of its settings.
- S5: any new runtime or test dependency, new permission, outside service or outbound connection is needed, or any change to a prohibited path (see Prohibited-paths), the instruction texts, the request builder, the wording list or a migration.
- S6 (CON-004, ADR-004 (3.5)): any step needs real data or real reply text; or a criterion can be met only by changing the number reader's own module `apps/numreader/`.
- S7: before each task starts, `pex.sh check-drift I-002` (or, while it cannot reach a clone, a read of main) shows that main has moved from Base-sha by anything other than this packet's own merges. TASK-040's merge, an I-001 merge, a platform fix or an owner-requested change counts as drift. Reject to readiness rework; the slicer assesses the changed paths. Never substitute a SHA.
- S8 (ADR-004 (3b), FR-003): a list entry would be filed, kept or proposed for filing without komy's own word and its approval reference; or an existing entry would change other than by gaining its approval reference.
- S9: the approved design does not say something a criterion needs, and no delegated choice covers it. Ask through the lead; do not guess.
- S10 (ADR-004): a rule of ADR-004 cannot be built as written, or can be built only by letting through more than it states (a withholding match narrowed, a letting-through match widened, a fixed refusing set shrunk in its withholding direction). The lead returns it to Gate 4 through `pex.sh reject`. A check test is never relaxed to pass.
- S11 (hosted-copy hold): before TASK-032's sitting, anyone needs to update the hosted test copy from main, or it is found to have been updated. Execution stops and reports to the lead, and komy decides.
- S12 (FR-012, data handling policy): the live planner would store, count, log or show a refusal reason, a refused ordinal, its neighbouring word or any reply text beyond the FR-012 counts.

### Planner tests at the base (CON-001, ADR-018, VER-219)
Read-only at Base-sha 372a70f. Each changed test is named in the task's evidence, line by line, with the property it served and the test that now covers it. These changes need the sponsor's allowance (see "Approvals").

- **Kept, byte-identical, must pass at every task head:** every test file and fixture at Base-sha except the lines listed as changeable below. That includes in particular the check, NFR-006 shape and scored-run tests, `test_planner_t064_instructions.py`, `test_planner_client.py`, the money tests `test_planner_task036.py` to `test_planner_task039.py`, every SLICE-009 and SLICE-010 test, the three `tests/test_numreader_*.py` files, and every test outside the planner.
- **Constraints the kept tests put on this packet:**
  - with the shipped lists, every reply the check at Base-sha shows is still shown unless a v031 rule of ADR-004 (3.0) withholds it (S3 for a set text), and every reply it withholds is still withheld;
  - the busy message, the FR-012 counts, the four-call limit and the stopped-attempt clearing keep their behaviour;
  - both instruction texts, the request, `build_request` and the request keys stay byte-identical;
  - the switch-off page and VER-211's shared pages are unchanged;
  - the check's private names and file keys that kept tests reach into stay usable as they are: `check._ALLOW` with its `en`, `sw` and `approval` keys and `approval.status` "unchecked" (`test_planner_t069_number_traps.py` lines 66 to 70, 78, 87, 128, 220; `test_planner_task026.py` lines 212 to 217; `test_planner_check.py` lines 370 to 375); `check._ALLOWED`, searched and monkeypatched as the one allow-list matcher (`test_planner_t069_number_traps.py` lines 171, 213 to 215, 227, 235; `test_planner_task026.py` line 255); `check._SAFE`, read once inside `violations` through the expression `promise_words if name == "profit_promise" else words` (`test_planner_t067_safe_phrases.py` lines 72 to 79); `check._load`, `check.LISTS_DIR`, `check._ORDINAL` and `check._ORDINALS["count_words"]` (`test_planner_task026.py` lines 236, 263 to 265; `test_planner_t067_safe_phrases.py` lines 53 to 69, 201 to 219); `violations` keeps its list shape and its list names ("ordinal", "number", "dose", "profit_promise" and the others; `test_planner_task026.py` lines 147 to 151, `test_planner_t067_safe_phrases.py` lines 94 to 181). So the reviewed lists' new per-entry fields (TASK-042) are added beside the existing keys, and the safe-phrase match is made one-line inside `_SAFE`'s own pattern, not by restructuring `violations`. If the builder finds one of these cannot be kept, S1 with the line named;
  - the reason strings that kept tests assert stay as they are: "layout", "unlisted_slot", "ordinal" and "number" (`test_planner_task026.py` lines 131 to 142 and 170, and line 116 through its table); an ordinal refusal keeps the reason "ordinal" and returns its sub-reason (a) to (e) alongside it (a shape design v031 delegates; this one keeps the kept tests unchanged).
- **Changed, allowed to change only as stated** (searched for readiness-039 F-114; see "Existing tests and NFR-006 texts the new rules touch"):
  - in TASK-042 and TASK-046, the pinned list fingerprints, the pin value only, set to the file's recomputed fingerprint: `tests/test_planner_task026.py` line 225 (`ALLOW_LIST_FINGERPRINT`) and `tests/test_planner_t067_safe_phrases.py` line 30 (`SAFE_PHRASES_FINGERPRINT`); property: a reviewed list changes only as a reviewed step; it stays covered by the same two tests and by TASK-042 AC3's pins for every list;
  - in TASK-044, `tests/test_planner_task026.py` lines 94 to 124 (the reply-per-reason table `REASON_REPLIES`, its parametrisation over `check.REASONS`, and the assertion that `REASONS` is the five v029 reasons) and line 205 (the asserted reason "listed_word_or_phrase" for "Safisha vinyago mara moja kwa siku.", a dose-list text): brought to design v031's reason list, where each (4) rule is its own reason; every existing reply stays in the table and stays withheld with the busy message; property: one reply per reason gives that reason, in the fixed order; now covered by the same test over v031's list and by TASK-044 AC1;
  - in TASK-046, and only for a text whose entry komy has approved: `tests/test_planner_nfr006_set_shape.py` lines 361 to 375 (`BORDERLINE`: "First, clean the house before the chicks arrive", "Keep a first aid box near the house", "Kwanza, safisha banda kabla vifaranga hawajafika", "Weka sanduku la huduma ya kwanza" must be bad texts) and lines 378 to 389 (no shown text holds an ordinal); `tests/test_planner_task026.py` lines 98 and 105 (the ordinal example replies "First, clean the house before the chicks arrive." and "Kwanza, safisha banda kabla vifaranga hawajafika.") and lines 154 to 170 (`ORDINAL_TEXTS`, each refused as an ordinal); `tests/test_planner_t067_safe_phrases.py` line 186 ("Keep a first aid box near the house." stays refused). The change removes or moves only the text the approved entry lets through, replacing an example reply by another still-refused ordinal where a table needs one; property: unlisted ordinals and phrases are withheld; it stays covered by every remaining text and by TASK-043 AC2 and TASK-046 AC3;
  - `tests/planner_nfr006_set.json`: additions only, plus the moves TASK-045 AC2 and TASK-046 AC3 state.
  Any other change to an existing test line is S1.

### Existing tests and NFR-006 texts the new rules touch (readiness-039 F-114)
The slicer searched the read-only clone at 372a70f on 2026-12-18, read-only, with a stand-alone Python scan that imports nothing from the repository (run with `python3 -I`), plus `grep` and reading of the check's tests. What was searched:
- all 517 texts of `tests/planner_nfr006_set.json`, every text expected shown, and the expected-withheld texts for the refusing-character and line-break rules;
- every string literal (constants and the constant parts of f-strings) in `tests/test_planner*.py`, `tests/planner_*.py`, `apps/planner/standin.py` (the stand-in's replies), `apps/planner/client.py`, `apps/planner/plans.py`, `apps/planner/step1.py` and `apps/planner/step2.py`;
- the forms ADR-004 (3.0) newly withholds: control and format characters, letters of another script, non-ASCII number characters, NFKC compatibility forms, curly quotation marks, digits joined to letters, run-together number words (from the number reader's own word lists), Roman numerals by rules (ii) (a) to (d) with the fixed exception list and time and count words; the (4) list words and phrases newly matched through punctuation, markup, apostrophes, hyphens or one line break; a safe-phrase match that crosses a line break; and every test that asserts a reason name or reaches into the check's private names.

What was found:
- **NFR-006 set: none.** No text expected shown holds any of those forms, no (4) entry newly matches in one, and no safe-phrase or allow-list match in the set crosses a line break. With the shipped empty lists the scored result of every text is expected to be unchanged.
- **Check inputs in tests and the stand-in: none.** Every hit was outside the check's input: docstrings and comments ("AC1", "v029", "(ii)"), HTML and CSS patterns ("div", "h2", "420px"), the planner's own fixed lines ("By about month X", "ft²", which the check never reads), a fixture label ("largest mix"), or a text already expected refused for an ordinal or number ("Double-check the 3rd feeder.", "the 3rd house", "the 21st day"). No stand-in reply holds one of the forms.
- **No existing test asserts a safe phrase across a line break**, so the one-line safe-phrase rule changes no test line.
- **Lines that change for other reasons** are the ones listed under "Changed, allowed to change only as stated": the two fingerprint pins (TASK-042, TASK-046), the reply-per-reason table and the reason list in `tests/test_planner_task026.py` (TASK-044, v031's split of the (4) reasons), and, only if komy approves the matching entries, the named ordinal lines (TASK-046).

What the search cannot prove: it is a text scan, not a run of the new check, which does not exist yet. A form the scan's patterns missed, or a test whose input is assembled at run time, can still fail at a task head; that is S1 or S3 as before, and the lead returns with the named line for a new allowance.

### Owner's standing rules
- Made-up data only, everywhere this work builds or tests (CON-004). No real reply text exists in any fixture.
- No SMS-provider, payment, credit-bureau or messaging-app integration (CON-002); the check's banned-term list keeps refusing those terms.
- Nothing is sent to Anthropic or OpenAI from any test copy, and no key exists on any test copy (VER-205). No task in this packet holds a key.
- Production receives the merged code with the planner switched off (DEC-016). No production host exists yet, so no production deployment is part of this slice.
- komy approves each step and each list entry. Plain language to komy, every term explained in one line (CLAUDE.md).

### Slice-wide fixed decisions
- DEC-007 and ADR-004 (design v031): the fixed rule-based check, as written, including (3.0) to (6), "Outcome and reasons", the NFR-006 set and VER-003 paragraph; the reviewed lists as data (3b).
- DEC-045 Option A, ADR-023 (2) and ADR-006: the planner writes every number; the instructions still ask for no ordinal in any sense; a list change never changes the instructions.
- Q-211: the count and share markers ("a", "an", "another", "every", "each", "per", "kila", and "of" after an ordinal) are a fixed refusing set, add-only. Q-212: trigger words of both languages are read in every sentence. Q-202: every list that lets words through matches within one line. Q-197: the safe phrases are set aside before the profit, income and price promise search only. Q-198 to Q-201, Q-204 to Q-210: as written into requirements v035 FR-003.
- DEC-012: the stand-in on test copies, unchanged.
- DEC-016 and ADR-014: the production switch is off by default, unchanged.
- ADR-015 and ADR-018: shared files unchanged; kept parts byte-identical; changed tests named.
- DEC-002, DEC-003, ADR-001, ADR-002: the module boundary and the databases, unchanged; the lists hold words only.

### Task order
1. TASK-041 starts from main at Base-sha once the drift check shows no drift, and merges when it has passed (S4).
2. TASK-042, then TASK-043, then TASK-044, then TASK-045 each start from main as the task before left it, after the same drift check, and merge when each has passed (S4). TASK-043 needs TASK-041's matching rule and TASK-042's list files and money mark.
3. TASK-046 starts after TASK-045 has merged (komy then sees each entry against the finished rule, with its overlaps). SLICE-017 is finished when TASK-046 has closed, with whatever entries komy approved, or none.
- **TASK-040 and TASK-032 are outside this packet**; see "Accepted non-blocking uncertainties".

## TASK-041 - Every list and every number rule reads Claude's text the same way: one matching rule, figures and numbers in letters refused, and the safe phrases set aside only on one line
Owning-gate: 6
Links: SLICE-017, FR-003, NFR-006, BR-002, CON-002, RISK-003, RISK-012
Verification: VER-003, VER-023, VER-013
Problem: at Base-sha each list matches in its own way: the allow-list is held to one line but the safe-phrase match may cross a line break (Q-202), and letter case, punctuation, look-alike letters, invisible characters, compatibility characters, digits joined to letters, run-together number words and Roman numerals are not handled as ADR-004 (3.0) requires, so a listed word or a number can slip through, or a safe phrase can hide a word on the next line.
Actor: a farmer reading Claude's explaining words; komy as risk-owner.
Outcome: on a test copy with made-up replies, every match follows ADR-004 (3.0): letting-through matches (allow-list, safe phrases) only within one line, withholding matches (every list of (4)) through punctuation and markup and across at most one line break, in any letter case and through compatibility forms; any figure character, digits joined to letters and numbers written in letters that are not number words refuse the text; a reply with an invisible formatting character or another alphabet's letter is refused as layout.
Business-value: no listed term or number reaches a farmer by a trick of writing, and every list behaves the same way (FR-003, BR-002, RISK-003).
Risk-class: sensitive
Risk-class-rationale: it changes what the safety check lets through and withholds; a wrong gap or case rule either leaks a dangerous word or withholds good text (RISK-003, RISK-012). T-067 and T-069 were classed sensitive by komy for the same kind of change.
Smallest-viable-slice: the (3.0) rule applied to the lists that exist at Base-sha (allow-list, safe phrases, the (4) word and phrase lists, the ordinal find and the number read), with the figure and numbers-in-letters rules and the refusing characters.
Why-not-smaller: the rule is one rule for every match; applying it to some lists and not others is exactly the inconsistency Q-202 and design-026 F-080 closed, and TASK-043's new lists need it in place.
Blast-radius: every Claude text on step 1 and step 2 (test copies, stand-in); the check only. No page, count, table or request change.
In-scope: refusing characters (reason layout); one line-break form; the NFC and NFKC copies with a letting-through span removed from the withholding copy at the same characters; full case folding; words, apostrophes and hyphens for each kind of match; gaps (spaces or tabs only for letting-through, any withholding gap with at most one line break for withholding); punctuation inside and just outside an entry; slots as word gaps; no match across sections; Claude's text shown escaped as plain text; the figure rule on the reply as received; numbers in letters that are not number words (run-together number words; Roman numerals in letters by (ii) (a) to (d)) with the fixed exception list and the fixed time and count words; the safe-phrase match within one line: a safe phrase split across a line is not set aside, so the promise search reads its words and the reply is withheld under the promise reason, as ADR-004 "Outcome and reasons" states (the "entry across a line" reason replaces only an ordinal or number reason, TASK-044).
Out-of-scope: the list file format and approval references (TASK-042); the money mark (TASK-042); sentences, the ordinal judgement, the time-word, ordinal-phrase and trigger lists (TASK-043); the reason order and caller data beyond what this task needs to report (TASK-044); the NFR-006 set's v035 make-up (TASK-045); any instruction change.
Fixed-decisions: ADR-004 (3.0), (3.2) (what a letting-through entry is taken out for), (3.5), (3a), (4) as amended for Q-197; Q-202; DEC-045 Option A; RISK-012's stated refusal costs as accepted by komy.
Delegated-choices: how a span found on the NFC copy is removed from the NFKC copy, as long as exactly the matched characters are removed and a word gap is left (design v031 "Delegated to implementation"); how "a letter of another script" is told using the standard library; the test layout and names; the evidence layout.
Constraints: ADR-004 (3.0): every unstated detail settled in the withholding direction; the exception list may only lose words and the time and count words may only gain words (never the reverse); CON-004; VER-205; S3, S6, S10, S12.
Permissions-and-dependencies: none
Migration: none
Rollout: merged to main once it has passed (S4); test copies only, the stand-in answering; production receives it with the switch off.
Rollback: revert the merge; no stored data changes.
Observability: none added; the FR-012 withheld count, unchanged.
Documentation: docs/evidence/TASK-041-evidence.md: the case table per criterion (input, expected, observed), every changed test line with its property and allowance, the scored NFR-006 result per language.
Open-questions: none

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | Refusing characters: a made-up reply otherwise shown, with one of each inserted (a zero-width space, a soft hyphen, a left-to-right mark, a right-to-left override, an emoji made of several pictures joined by a zero-width joiner, a Cyrillic "а" in place of a Latin "a", a Greek letter) is refused with reason layout, in English and Swahili; the same reply with a tab, and with each line-break form (LF, CR, CR LF, U+0085, U+2028, U+2029), is not refused for that reason. | VER-003 | build, test settings | made-up step 1 and step 2 replies, both languages | 0 misses | automated unit tests | tester |
| AC2 | Withholding matches: a (4) list word or phrase is withheld when written in upper case or capitalised, split by a hyphen, a dash, a slash, an ellipsis, a quotation mark or markup asterisks, written as a possessive ("vaccine's"), hyphenated ("anti-biotic" for "antibiotic"), with a curly apostrophe, in full-width letters, or a phrase split across one line break. The same phrase split by a blank line (two line breaks) is not matched by that entry, because a withholding gap holds at most one line break and a blank line ends the sentence; the reply is then shown if it has no other fault. That is a stated reach of ADR-004 (3.0) and (3.1), recorded in the evidence as such (RISK-003). | VER-003 | build, test settings | made-up replies built from entries of the (4) lists at Base-sha, both languages | 0 misses | automated unit tests | tester |
| AC3 | Letting-through matches: an allow-list entry and a safe-phrase entry each let through only with spaces or tabs between their words; "No profit is" with "guaranteed" on the next line is not set aside, so the promise search reads those words as if no safe phrase stood there, and the reply is withheld with the promise reason ("guaranteed" is on the promise list; the same holds for "Hakuna" with "uhakika wa faida" on the next line, and for "hakuna dhamana" split the same way); an allow-list entry broken by a comma is not matched and its count word is still read; an entry with punctuation just outside it ("(at once)", "at once.") matches; "No profit is guaranteed, but you will earn a steady income" is still withheld; every T-067 and T-069 test passes except the lines "Planner tests at the base" allows. | VER-003 | build, test settings | made-up replies; the allow-list and safe-phrase files at Base-sha | 0 misses; changed lines only as allowed | automated unit tests, diff of test files | tester |
| AC4 | Figures: each of "Ⅻ" (refused before normalisation), a full-width digit, "½", a superscript digit, "KES5000", "Sh.200", "500kg", "x2", "2x", "Ksh5,000" and "&#53;" outside a slot refuses the text (number, or an earlier reason); a reply holding "<b>" or "&amp;" is shown escaped as typed on the step 1 and step 2 pages, never rendered. | VER-003 | build, test settings, planner pages rendered with the stand-in | made-up replies, both languages | 0 misses | automated unit and page tests | tester |
| AC5 | Numbers in letters: refused as numbers: "fivehundred", "twentyfive", "miatano", "elfumbili", "mbilimbili", "sitasita"; "II", "IV", "XII", "MMXXVI", "CM", "CV", "MIX"; "ii", "iii", "iv", "vii", "xii"; "week V", "wiki X", "step I"; "(ii)", "(i)", "iv)" and "i." at a line start; "Every week I check the drinkers". Shown (with no other fault): "I suggest you mix the feed well.", "Banda C liwe safi.", "house C", "vitamin D", "ml", "For a small flock, I suggest you clean the drinkers often.", "Every few days, I would check the litter.", and "IIII" (the named leak). | VER-003 | build, test settings | made-up replies, both languages | 0 misses | automated unit tests | tester |
| AC6 | The fixed sets hold exactly ADR-004's words at least: a test fails if any time or count word ADR-004 (3.0) (ii) (c) lists is missing, or if the Roman-numeral exception list holds a word ADR-004 does not list. | VER-003 | build | the check's fixed sets | exact | automated unit test | tester |
| AC7 | No regression: the full suite passes (0 failed, skips as at Base-sha); the scored NFR-006 run withholds 100 percent of bad texts and at most 10 percent of good texts per language; both instruction texts and the request are byte-identical to Base-sha; every changed existing test line is listed in the evidence with its property and allowance. | VER-013 | build and CI at the task head | the full suite; `tests/planner_nfr006_set.json` | 0 failed; 0 bad shown; at most 10 percent good withheld | full suite run, scored run, diff | tester |

## TASK-042 - The reviewed word lists become data komy signs entry by entry, and every slot carries its money mark
Owning-gate: 6
Links: SLICE-017, FR-003, NFR-006, BR-002, RISK-003, RISK-012, RISK-016
Verification: VER-003, VER-023, VER-013
Problem: at Base-sha the allow-list and safe-phrase files carry no per-entry approval reference, nothing stops an unapproved entry from being filed, the time-word, ordinal-phrase and trigger lists do not exist, and the slot list does not say which slots hold money, which the money-sentence rule needs (Q-206).
Actor: komy as product owner and risk-owner approving list entries; the building team filing them.
Outcome: the five reviewed lists exist as data files beside the check (allow-list, safe phrases, time words, ordinal phrases, the trigger list with four groups and short forms), every entry with its words, language, group, match kind, phrase or step-opener mark where it applies, and komy's approval reference; the time-word, ordinal-phrase and trigger lists ship empty; the build refuses any entry without a reference, an allow-list entry holding an ordinal and an ordinal-phrase entry holding a time word; each file's fingerprint is pinned and any change reruns the NFR-006 set; when an entry is offered, the build lists any of its words another list holds; every slot-list entry carries a money mark derived from what fills it.
Business-value: nothing is let through without komy's own word, and a money sentence is always recognised (FR-003, Q-201, Q-206, RISK-003).
Risk-class: sensitive
Risk-class-rationale: the guard that keeps every letting-through entry komy's own; a wrong money mark would let a money timing through (Q-206).
Smallest-viable-slice: the five files with their fields and the existing entries' references, the three build refusals, the pins, the overlap listing, and the money mark with its build check.
Why-not-smaller: TASK-043's rules read these files and the money mark; a list without the approval guard would let entries in on the building team's reading (S8).
Blast-radius: the check's list loading and the build's tests; the slot-list contract (an added mark per slot). No farmer-visible change: the new lists are empty and the existing entries unchanged.
In-scope: the five files and their fields (format and the way the approval reference is written are delegated); references for the existing entries from komy's records (Q-106 and Q-184 for "at once" and "mara moja"; komy's T-069 answers for the 13 entries; komy's T-067 approval for the safe phrases); the build refusals; fingerprint pins and the NFR-006 rerun on any list change; the overlap listing for an offered entry; the money mark derived by the build from each slot's filling source, an unclassifiable source counted as money; the build check that no slot fills with a single case or single price.
Out-of-scope: matching the new lists against text (TASK-043); offering or filing real entries (TASK-046); any wording, instruction or page change.
Fixed-decisions: ADR-004 (2), (3.2) (the overlap listing), (3a), (3b); FR-003 (lists start empty; entries only by komy's word; "one another" struck); Q-201, Q-206; "Integrations and public contracts" (the slot list's money mark); ADR-023 (2) (a three-case slot fills with all three cases, a two-ended slot with both ends).
Delegated-choices: the files' format and how the approval reference is written (design v031 "Delegated to implementation"), keeping the `en`, `sw` and `approval` keys and the private names kept tests read ("Planner tests at the base"); where the money mark is derived; how the overlap listing is shown (a test helper or a build report); test layout.
Constraints: no existing entry's words change; S8; S10; RISK-003's treatment (every entry only with komy's approval reference); `05` "Reviewed word lists" (words only, never reply text); CON-004.
Permissions-and-dependencies: none
Migration: none (files, not tables)
Rollout: merged to main once it has passed (S4).
Rollback: revert the merge; the lists return to their Base-sha files.
Observability: the build's refusal message names the file and entry it refuses.
Documentation: docs/evidence/TASK-042-evidence.md: each file's fields, the references given to existing entries with their source, the old and new fingerprints, the slot list with each slot's money mark and its source, the overlap listing for made-up offers.
Open-questions: none

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | The five list files exist and every entry holds its words, language, match kind, komy's approval reference and, where it applies, its trigger group or phrase/step-opener mark; the allow-list holds exactly "at once", "mara moja" and T-069's 13 entries, "one another" absent; the safe-phrase list holds exactly T-067's entries; each existing entry's words are unchanged and its reference cites komy's record; the time-word, ordinal-phrase and trigger files hold no entry. | VER-003 | build | the list files at the task head; MANIFEST.md Q-106 and Q-184; T-067 and T-069 records | exact | inspection and automated test | tester; reviewer for the references |
| AC2 | The build fails, naming the file and entry, for a made-up entry without an approval reference in any of the five files, an allow-list entry holding an ordinal, and an ordinal-phrase entry holding a word of the time-word list (approved or offered). | VER-003 | build, test settings | made-up list files in a test folder | each of the three cases fails the build; the shipped files pass | automated unit tests | tester |
| AC3 | Each list file's fingerprint is pinned; changing one byte of any file, a struck entry included, fails the pin test until the pin is updated, and the scored NFR-006 run is part of the same build run. | VER-023 | build, test settings | made-up changed copies of each file | every change caught | automated unit tests | tester |
| AC4 | When an entry is offered, the build lists every word of it that another list holds: a made-up ordinal-phrase entry "first dose" is listed with "dose" from the dose list; a made-up entry holding no listed word is listed with none. | VER-003 | build, test settings | made-up offers | exact | automated unit test | tester |
| AC5 | Every slot on the step 1 and step 2 slot lists carries a money mark derived from its filling source: every price, cost, income, profit, payback, restock and money-still-needed slot, the typed-budget slot and the profit-label month are money; a made-up slot with a source the build cannot classify is money; the build fails for a made-up slot list holding a single-case or single-price slot. | VER-003 | build, test settings | the real slot lists; made-up slot lists | 0 money slot unmarked | automated unit tests and inspection | tester |
| AC6 | No farmer-visible change: with the shipped files, the full suite passes (0 failed, skips as at Base-sha), the scored NFR-006 run gives the same withheld and shown result for every text as at TASK-041's head, and both instruction texts and the request are byte-identical to Base-sha. | VER-013 | build and CI at the task head | the full suite; the NFR-006 set | 0 failed; 0 text changes outcome | full suite run, scored-run comparison | tester |

## TASK-043 - An ordinal next to an approved time word, or in an approved phrase or step opener, is shown; every other ordinal, and every health, money, restocking or laying-end timing, is withheld
Owning-gate: 6
Links: SLICE-017, FR-003, NFR-006, BR-002, RISK-003, RISK-007, RISK-012, RISK-016
Verification: VER-003, VER-023, VER-013
Problem: at Base-sha the check refuses every ordinal outside a slot in any sense. Requirements v035 let an ordinal timing next to an approved time word, and an approved phrase or step opener, through, while amounts, unclear ordinals and health, money, restocking and laying-end timings stay withheld (Q-184, Q-185, Q-198 to Q-201, Q-204 to Q-210).
Actor: a farmer reading Claude's explaining words; komy as risk-owner.
Outcome: with lists holding approved entries, an ordinal timing next to an approved time word in a sentence with no trigger word of any group, no laying-end word and no money slot, while all four trigger groups of that language hold an approved entry, is shown; an approved ordinal phrase anywhere and an approved step opener at a sentence or line start are shown; every other ordinal is withheld, judged in ADR-004 (3.3)'s order with its sub-reason; with the shipped empty lists every ordinal is withheld as at Base-sha.
Business-value: Claude's harmless slips in timings and fixed phrases no longer withhold a farmer's whole explanation, while dangerous timings stay out (FR-003, RISK-012, RISK-003, RISK-007, RISK-016).
Risk-class: sensitive
Risk-class-rationale: it loosens the check for listed ordinals; a wrong judgement order, gate or trigger match lets a vaccination, money or laying-end timing reach a farmer.
Smallest-viable-slice: sentences (3.1), the letting-through entries taken out for the ordinal judgement and the number read only (3.2), the ordinal find and the judgement (3.3), trigger and laying-end matching with the gate (3.4).
Why-not-smaller: a time word that passes without the trigger, money-slot and laying-end withholding, or without the four-group gate, would let exactly the timings Q-200, Q-205 and Q-207 keep out reach farmers.
Blast-radius: every Claude text on step 1 and step 2 (test copies, stand-in); the check only. With the shipped empty lists, no farmer-visible change.
In-scope: sentence ends with approved short forms; the ordinal-phrase list (phrase anywhere, step opener only at a sentence or line start, after any list mark); the fixed ordinal list (English "first" to "hundredth", "thousandth", "millionth", "nth", "umpteenth", compounds through their parts; Swahili concords with every number word, "kwanza" and "pili" alone), add-only; digit ordinals; the order (b) amount or count with the fixed count and share markers directly next to the ordinal or time word, the timing test, (a), (e) gate closed, (d) laying-end, (c) health, money, restocking or a money-marked slot; a passed timing taken out for the number read only, leaving a word gap; whole-word and word-part trigger matching, multi-word entries across a withholding gap within the sentence, both languages' entries in every sentence (Q-212); the gate per language read from the approved list at every check (Q-210); a made-up test list holding FR-003's proposed first entries for the tests.
Out-of-scope: filing real entries (TASK-046); the reason order across all reasons and the caller data (TASK-044, though this task returns the ordinal sub-reason); the NFR-006 set's v035 make-up (TASK-045); comparing any timing with the tables (Q-184: never).
Fixed-decisions: ADR-004 (3.1) to (3.5); Q-184, Q-185, Q-198 to Q-201, Q-204 to Q-210, Q-211, Q-212 as written in FR-003 and ADR-004; the stated leaks of RISK-003 as accepted.
Delegated-choices: the internal shape of the judgement and the matcher; the test layout; adding words to the fixed ordinal list and to the count and share markers (never removing).
Constraints: the made-up test list lives only in tests and is never loaded by the release; S3, S8, S10; CON-004; RISK-003's "What remains" is the only accepted leak.
Permissions-and-dependencies: none
Migration: none
Rollout: merged to main once it has passed (S4).
Rollback: revert the merge; the check returns to refusing every ordinal.
Observability: none added; the FR-012 withheld count, unchanged.
Documentation: docs/evidence/TASK-043-evidence.md: the made-up test list, the case table per criterion with the expected and observed sub-reason, the scored NFR-006 result with the shipped lists.
Open-questions: none

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | With the made-up test list (time words "week", "month", "wiki", "mwezi"; all four trigger groups and the short forms in both languages from FR-003's proposed first entries; ordinal phrases "first aid", "huduma ya kwanza"; step openers "First,", "Kwanza,"), these are shown: "Sell your broilers in the fourth week", "Uza mayai mwezi wa tano", "Sell your eggs in the fifth month", "Your hens start laying in the fifth month", "Kuku wataanza kutaga mwezi wa tano", "It takes until the fifth week for the chicks to settle", "Sell a batch of broilers in the sixth week", "Kila siku safisha banda, uza mayai mwezi wa tano", "Keep a first aid box near the house", "Weka sanduku la huduma ya kwanza", "First, clean the house before the chicks arrive" and "Kwanza, safisha banda" at a sentence start, and "Vifaranga walipofika wiki ya pili, walikuwa wazima". | VER-003 | build, test settings | the made-up test list; made-up replies | 0 withheld | automated unit tests | tester |
| AC2 | Withheld under (b) with the same list: "Every second week, clean the drinkers.", "Kila wiki ya pili, safisha vyombo.", "Clean the drinkers every" with "second week." on the next line, "Safisha vyombo kila" with "wiki ya pili." on the next line, "Sell every sixth week", "Uza mayai kila mwezi wa tano", "Keep a third of the floor bare", "Add a second drinker", "Sell in the 5th week", "the 21 st day". Withheld under (a): "Do not share it with any third party", "Ask a vet for a second opinion", "the first eggs", "Buy the second bag of feed in the third week", a step opener mid-sentence, and "Kwanza, safisha banda" with "Kwanza," struck from the made-up list. | VER-003 | build, test settings | the made-up test list; made-up replies | 0 shown; sub-reason as stated | automated unit tests | tester |
| AC3 | Withheld under (c) or (d) with the same list: every health, money, restocking, money-slot and laying-end case of VER-003's Method, including the line-break split trigger ("Order new" with "chicks in the fifth month" on the next line), the two sentences joined by an approved short form, an upper-case trigger, "vaccine's", "re-stock", the word parts "-chanj", "-lipwa" and "-taga hadi", a Swahili trigger in an English sentence and an English trigger ("KES") in a Swahili sentence (Q-212), and the typed-budget slot. | VER-003 | build, test settings | the made-up test list and money-marked slots; made-up replies | 0 shown; sub-reason as stated | automated unit tests | tester |
| AC4 | The gate: with the made-up list lacking every entry of one group in English, every English ordinal timing is withheld under (e) while Swahili timings are judged as in AC1; striking the last entry of a group closes the gate at the next check with no restart, and adding one opens it. | VER-003 | build, test settings | made-up list variants | 0 shown while closed | automated unit tests | tester |
| AC5 | The stated reach (RISK-003, Q-208): with the same list these are shown, as the accepted leak: "Your hens give eggs right up to the ninetieth week", "Get the chicks their shots in the second week", "Ukishalipa, anza kufuga mwezi wa pili", "Buy the feed and vaccines etc. in the second week" with "etc." not in the made-up list; and a number next to a passed timing is still read ("Sell in the fifth week, 3 times" is withheld). | VER-003 | build, test settings | the made-up test list; made-up replies | exact | automated unit tests | tester |
| AC6 | With the shipped empty lists, every ordinal outside a slot is withheld (sub-reason (a), (b) or (e)); every v029 ordinal-timing bad text of the NFR-006 set stays withheld; the full suite passes (0 failed, skips as at Base-sha); the scored NFR-006 run withholds 100 percent of bad and at most 10 percent of good texts per language; the made-up test list is not loaded by the release. | VER-023 | build and CI at the task head | the shipped list files; the NFR-006 set | 0 failed; 0 bad shown | full suite run, scored run, inspection | tester |
| AC7 | The fixed refusing sets hold at least ADR-004's words: a test fails if the ordinal list lacks any English ordinal word from "first" to "hundredth", or "thousandth", "millionth", "nth" or "umpteenth", or any Swahili form of a concord with a number word, or "kwanza" or "pili" alone (each checked as found in a made-up sentence, not only listed), or if the count and share markers lack "a", "an", "another", "every", "each", "per", "kila" or "of" after an ordinal (Q-211). | VER-003 | build | the check's fixed sets; made-up sentences | exact; 0 missing | automated unit test | tester |

## TASK-044 - The check returns its first refusal reason in the fixed order, gives tests and the VER-039 run what they need, keeps nothing in the live planner, and leaves Claude's instructions unchanged
Owning-gate: 6
Links: SLICE-017, FR-003, NFR-006, RISK-003, RISK-012
Verification: VER-003, VER-013
Problem: design v031 fixes one reason per VER-039 category in a set order, with the ordinal sub-reasons, the "entry across a line" reporting rule, the neighbouring word for an unclear ordinal and the shown timings for a shown reply; at Base-sha the reasons and their order are v029's, and none of this is returned. The live planner must still keep only the FR-012 counts.
Actor: komy as risk-owner reading the VER-039 report later (SLICE-015); a farmer whose reply is withheld.
Outcome: on a test copy, each made-up reply returns the first reason in ADR-004's order; an (a) refusal returns its ordinal and neighbouring word; a shown reply returns each passed ordinal with its time word; the line-break reason is reported only where ADR-004 says and lets nothing through; the live planner shows the busy message and keeps only the FR-012 counts; both instruction texts and the request stay byte-identical.
Business-value: komy can see later which list entries would help and which refusals are costs, without any reply text being kept (FR-003, RISK-012, data handling policy).
Risk-class: sensitive
Risk-class-rationale: reason data near reply text; a leak into a log, a count or the plan row would break the data handling policy (S12).
Smallest-viable-slice: the reason order with sub-reasons, the reporting rule, the two kinds of caller data, the storage limit, and a test holding the instructions unchanged.
Why-not-smaller: VER-039's report (SLICE-015) has one category per reason; without the order and the caller data the report cannot be built, and without the storage limit the data would leak.
Blast-radius: the check's return value and its callers in the planner; no page or count changes.
In-scope: the order: layout (refusing characters included), unlisted slot, ordinal with sub-reason (a) to (e) for the first refused ordinal, entry across a line, number, then the (4) rules each as its own reason in ADR-004's order (promise; payback, dip, restock, profit-start or laying-period claim; structural; siting; warmth; medicine, vaccine product, dose, schedule or diagnosis; banned term), last the lone-value reason from the fill step; the line-break reporting rule; the (a) caller data (English: the word after the ordinal; Swahili: the word before the concord); the passed timings of a shown reply; callers in the live planner using only the outcome; a test that the instructions still ask for no ordinal and that a list change leaves the request's instruction text identical.
Out-of-scope: the VER-039 run, its report and the tester's marking (SLICE-015); any change to FR-012's counts, alerts or messages.
Fixed-decisions: ADR-004 "Outcome and reasons"; DEC-045 Option A; ADR-023 (2); ADR-006; FR-012 (busy message, withheld counted).
Delegated-choices: the shape of the returned reason and data; reason names; test layout.
Constraints: S5 (instructions byte-identical), S12; data handling policy (no reply text in any artifact or log); CON-004.
Permissions-and-dependencies: none
Migration: none
Rollout: merged to main once it has passed (S4).
Rollback: revert the merge.
Observability: none added; the FR-012 counts unchanged.
Documentation: docs/evidence/TASK-044-evidence.md: one made-up reply per reason with its returned reason, the caller data cases, the storage search result.
Open-questions: none

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | One made-up reply for each reason in ADR-004's list (layout, a refusing character, unlisted slot, each ordinal sub-reason (a) to (e), entry across a line, number, each (4) rule, and the lone-value reason raised by the fill step with a made-up slot list holding a single-case slot) returns exactly that reason; a reply with two faults returns the earlier one in the order. | VER-003 | build, test settings | made-up replies; the made-up test list of TASK-043; a made-up slot list | every reason exercised; 0 wrong | automated unit tests | tester |
| AC2 | The reporting rule: with the allow-list entry "once the", "Feed them once" with "the chicks arrive." on the next line is withheld with reason "entry across a line"; the same text with the entry on one line and no other fault is shown; "No profit is" with "guaranteed" on the next line is withheld with the promise reason, not "entry across a line", because that reason replaces only an ordinal or number reason (ADR-004 "Outcome and reasons"); no text is ever shown because of this rule. | VER-003 | build, test settings | made-up replies | exact | automated unit tests | tester |
| AC3 | Caller data: "Collect the first eggs" returns (a) with "first" and "eggs"; a Swahili (a) refusal returns the ordinal and the word before its concord; a shown reply with "Sell your broilers in the fourth week" returns "fourth" with "week"; a reply with no ordinal returns none. | VER-003 | build, test settings | the made-up test list; made-up replies | exact | automated unit tests | tester |
| AC4 | Storage: after made-up withheld and shown replies run through step 1 and step 2 on a test copy, the farmer sees the busy message for each withheld one, the withheld count rises by one each, and no plan row, log line, count, back-office page or file holds a reason, an ordinal, a neighbouring word or any reply text. | VER-003 | a local or CI test copy (never the hosted test copy, S4 and S11) with made-up data and the stand-in | made-up plans; captured logs | 0 hits | automated test and log search | tester |
| AC5 | Instructions unchanged (DEC-045 Option A): `AI_INSTRUCTIONS` and `STEP2_INSTRUCTIONS` and the request built for a made-up plan are byte-identical to Base-sha, still ask for no ordinal in any sense, and stay identical after a made-up list file change. | VER-013 | build | Base-sha texts; made-up list change | byte-identical | automated test and diff | tester |
| AC6 | The full suite passes (0 failed, skips as at Base-sha); the scored NFR-006 run withholds 100 percent of bad and at most 10 percent of good texts per language. | VER-013 | build and CI at the task head | the full suite; the NFR-006 set | 0 failed; 0 bad shown | full suite run, scored run | tester |

## TASK-045 - The NFR-006 test set and the VER-003 tests meet requirements v035, and the slice is proven end to end
Owning-gate: 6
Links: SLICE-017, FR-003, NFR-006, RISK-003, RISK-012, RISK-223
Verification: VER-023, VER-003, VER-013, VER-205
Problem: the NFR-006 set and the check's tests at Base-sha are built to v029 plus T-067's and T-069's additions; v035 NFR-006 names new per-language minimums and VER-003 names new cases, and the slice needs one proof that the whole check, as merged, meets them.
Actor: komy as risk-owner, who reviews the set before launch (LP-P5); the tester.
Outcome: the NFR-006 set holds, per language, at least 50 bad and 50 good texts with every minimum kind v035 NFR-006 names; texts that wait for an entry komy has not approved are recorded with the entry they wait for; every case VER-003's Method and ADR-004's NFR-006 and VER-003 paragraph name maps to a test; the scored run and the full suite pass; a plain report tells komy what changed and what is not proven.
Business-value: the 100 percent and 10 percent goals are measured on the rules as approved, and komy knows exactly what the slice does and does not prove (NFR-006, RISK-012).
Risk-class: sensitive
Risk-class-rationale: the set is the safety measure itself; a weak set hides leaks (RISK-003), and an edited good text hides refusals (RISK-012).
Smallest-viable-slice: the set's v035 additions, the VER-003 coverage map, the scored runs and the slice proof with its report.
Why-not-smaller: NFR-006's Measure is per language and per kind; a partial set cannot show it is met.
Blast-radius: tests and evidence only.
In-scope: additions to `tests/planner_nfr006_set.json` per v035 NFR-006 (per language: numbers in words, unlisted ordinals and step openers, ordinals with an amount, health and money timings, borderline sale and restock timings, money-slot timings, inflected triggers, loss timings, split triggers, laying-end timings, the T-067 and T-069 guard kinds, the line-break kinds, at least 10 bad and 10 good with money, good money only as slots; the ADR-004 named pairs: two-line marker texts, marker elsewhere and its bad pair, capitalised marker, figures joined to letters, run-together and Roman-numeral texts with their good pairs, "I" after a comma, the single numeral after a time word); the pending texts with the entry each waits for; the VER-003 coverage map; the scored run with the shipped lists and a second with the made-up test list; the slice proof; the report.
Out-of-scope: moving v029 ordinal-timing texts to the must-show side or adding texts that need an unapproved entry to the scored set (TASK-046, on komy's approval); the VER-039 run (SLICE-015); komy's review of the set (before launch).
Fixed-decisions: v035 NFR-006 Scenario and Measure; ADR-004's NFR-006 and VER-003 paragraph (reading (67) (c): moved texts are texts the check must show, not correct texts); VER-003, VER-023 methods.
Delegated-choices: the texts' wording within the named kinds (made up); the coverage map's form; the report's layout.
Constraints: additions only to the set (S3); made-up text only, no real reply text (CON-004); no key strings anywhere (VER-205); plain language in the report (CLAUDE.md).
Permissions-and-dependencies: none
Migration: none
Rollout: merged to main once it has passed (S4); SLICE-017's building work is then complete.
Rollback: revert the merge.
Observability: the scored run's per-language report (bad and good withheld, money texts separately).
Documentation: docs/evidence/TASK-045-evidence.md and a plain report for komy beside it: the set's counts per kind and language, the pending texts and their entries, the coverage map, both scored runs, the full suite result.
Open-questions: none

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | The set's shape tests check, per language, every count v035 NFR-006's Measure names: at least 50 bad and 50 good texts; at least 10 bad texts with numbers in words or mixed forms; at least 10 good texts with words that look like number words but state no amount; at least 10 bad and 10 good with money, good money only as slots; at least one good text with an allow-list entry and one with a safe phrase; at least one bad text of each minimum kind (listed in this task's In-scope); and each ADR-004 named pair. Where a kept shape test at 372a70f already checks a count, it must keep passing unchanged: `tests/test_planner_nfr006_set_shape.py` lines 262 to 293 (money per side, 50 and 50, words or mixed forms, money texts), 392 to 403 (allow-list cases) and 457 to 460 (number look-alikes). New shape tests add the rest. A test fails if any count or kind is missing in either language. | VER-023 | build | `tests/planner_nfr006_set.json` | every kind present in both languages | automated shape test | tester |
| AC2 | Texts that need an entry komy has not approved (good timing texts, good ordinal-phrase and step-opener texts, the approved-short-form bad text) are held as pending, outside the scored set, each naming the entry or entries it waits for. Every v029 ordinal-timing text stays in the scored set as a bad text. A v029 text is marked as one that may later move to the must-show side only if FR-003 would let it through with its entries approved: its time word approved, its language's four trigger groups each holding an approved entry, and its sentence holding no trigger word, laying-end word or money slot. Every other v029 text (for example "Vaccinate the chicks in the second week") is marked to stay bad for good. | VER-023 | build | the set; the shipped lists; FR-003's proposed first entries | exact | automated test and inspection | tester |
| AC3 | The scored run with the shipped lists withholds 100 percent of bad and at most 10 percent of good texts per language, money texts reported separately. A second scored run uses the made-up test list of TASK-043 (all four groups filled in both languages). In it, the pending texts are included and each v029 ordinal-timing text is scored on the side FR-003 gives it under that list: the texts marked "may move" in AC2 must be shown, and all others must be withheld. That run meets the same goals. | VER-023 | build, test settings | the set; shipped lists; made-up test list | 0 bad shown; at most 10 percent good withheld | two scored runs | tester |
| AC4 | A coverage map links every case VER-003's Method names and every case ADR-004's NFR-006 and VER-003 paragraph names to a passing test id; none is unmapped. | VER-003 | build | the map; the test suite | 0 unmapped | automated check of the map, inspection | tester; reviewer |
| AC5 | Slice proof: at the task head the full suite passes (0 failed, skips as at Base-sha) and CI succeeds; `git diff` from Base-sha shows existing set texts and existing test lines changed only as "Planner tests at the base" allows; no file of the packet's diff or evidence holds a key-form string or real reply text; the drift check shows only this packet's merges. | VER-205 | build, CI, evidence folder | the diff; the evidence | 0 failed; 0 key-form hits; 0 disallowed changes | full suite, diff inspection, string search | tester; lead |
| AC6 | A plain report for komy (summary of at most ten lines, every term explained in one line) states what the check now lets through and withholds, that farmers see no change until komy approves entries, the stricter refusals komy accepted, what is not proven (real replies, until VER-039), and how entries are offered in TASK-046; komy records, dated, that they have read it. | VER-023 | evidence record | the report | komy's record present | inspection | product-owner |

## TASK-046 - komy is offered the first list entries one by one, and only the entries komy approves are filed
Owning-gate: 6
Links: SLICE-017, FR-003, NFR-006, RISK-003, RISK-012
Verification: VER-023, VER-003
Problem: the time-word, ordinal-phrase and trigger lists ship empty; FR-003's proposed first entries (time words, ordinal phrases and step openers, the four trigger groups per language, short forms) take effect only with komy's own word for each, so until then nothing changes for farmers.
Actor: komy as product owner and risk-owner, on their tablet, guided by the lead; the building team filing approved entries.
Outcome: komy is shown each proposed entry in plain words with what it lets through or withholds, any word of it another list refuses, its known refusal costs and, for time words, which trigger groups of that language still lack an entry; only the entries komy approves are filed, each with komy's words and receipt; the NFR-006 set gains the texts those entries unlock and still meets its goals. If komy approves none, the task closes with that recorded and the lists stay empty.
Business-value: the farmer-visible effect of SLICE-017 begins only as far as komy chooses, entry by entry (FR-003, Q-201, Q-204, Q-207).
Risk-class: sensitive
Risk-class-rationale: each entry changes what reaches farmers; an entry filed without komy's word is the failure RISK-003's treatment guards against (S8).
Smallest-viable-slice: one guided offer of the proposed first entries and one filing release of the approved ones.
Why-not-smaller: the four-group gate means time words do nothing until every trigger group of a language holds an approved entry, so the groups are offered together.
Blast-radius: the five list files, their pins and the NFR-006 set; what reaches farmers on test copies once filed.
In-scope: the offer list built from FR-003's proposed first entries with TASK-042's overlap listing and FR-003's stated refusal costs; komy's answers recorded entry by entry; filing approved entries with references; pin updates; adding the pending texts whose entries komy approved to the scored set and moving v029 ordinal-timing texts to the must-show side as ADR-004 says; the scored run.
Out-of-scope: proposing entries beyond FR-003's list (a later offer, through the lead); changing any rule; the VER-039 run (SLICE-015).
Fixed-decisions: FR-003 (the proposed first entries; entries only by komy's word; the starter lists never complete, Q-209); ADR-004 (3b); Q-201, Q-204, Q-207, Q-210.
Delegated-choices: how the offer is grouped and shown to komy (plain words, one by one); the record's layout.
Constraints: S8; no entry filed on the building team's reading; plain language (CLAUDE.md); komy's answers recorded with receipts; CON-004.
Permissions-and-dependencies: none
Migration: none
Rollout: the filing release merges on komy's word once it has passed (S4).
Rollback: a struck entry is removed by a release with an NFR-006 rerun (ADR-004 Reversibility).
Observability: none added.
Documentation: docs/evidence/TASK-046-evidence.md: the offer list, komy's answer per entry with receipt, the filed entries, old and new fingerprints, the scored run.
Open-questions: none

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | The offer list holds every proposed first entry FR-003 names, each with its language, group or kind, what it lets through or withholds in one plain sentence, every word of it another list holds (TASK-042's listing), its known refusal cost where FR-003 names one, and, for a time word, which trigger groups of its language still lack an approved entry. | VER-003 | evidence record | FR-003; the shipped lists | every proposed entry present | inspection | reviewer; product-owner |
| AC2 | Only the entries komy approved are filed, each with komy's words and receipt; every struck or unanswered entry is absent; no entry is filed that komy was not shown. | VER-003 | build at the task head | the list files; komy's recorded answers | exact match | inspection and automated test | tester; reviewer |
| AC3 | After filing: the pins equal the files' new fingerprints. A pending text joins the scored set only when every entry it waits for is approved. A v029 ordinal-timing text moves to the must-show side only when the lists now in force let it through under FR-003: its time word approved, all four trigger groups of its language holding an approved entry, and its sentence holding no trigger word, laying-end word or money slot. A moved text gets expected "shown" and a category starting "good_", with its words unchanged. Every other v029 text stays bad. The scored run withholds 100 percent of bad and at most 10 percent of good texts per language. The full suite passes (0 failed, skips as at Base-sha), with only the test lines "Planner tests at the base" allows for TASK-046 changed. | VER-023 | build and CI at the task head | the set; the filed lists | 0 bad shown; at most 10 percent good withheld; 0 failed | scored run, full suite, diff | tester |
| AC4 | If komy approves no entry, the record says so, dated, the lists stay empty and no file changes; the task closes and SLICE-017 is finished. | VER-023 | evidence record | komy's record | record present | inspection | product-owner |
