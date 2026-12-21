# Handover 2026-12-21: start SLICE-012 (AI pictures)

The previous session grew too long, so a new session continues from this note.

## Where things stand

- **Done and merged:**
  - SLICE-017, TASK-041 to TASK-046. The last was T-075, PR 62, main 395f40d.
  - SLICE-011, TASK-040 (T-059), PR 52, main **e9ba68d**.
- **I-001's 8-day test is cancelled by komy.** See I-001 Q-095 and I-002 Q-175, which was re-answered.
- **Standing approval up to launch:** `docs/standing-approval-2026-12-21-to-launch.md`.
  - The lead may approve plans, specs and merges, each after review, tester and CI pass.
  - komy is still asked about money, accounts, tablet sittings, new risk acceptances and launch.
  - The same file holds the end-of-step list.
- **Handoff:** v048 is authorized for SLICE-012 at Base-sha e9ba68db22d30f3dc37f810c0cd66e1b08e8ebfc.
  - Packet: `.discovery/I-002/baselines/handoff/v048/artifacts/07-execution-handoff.md`.
  - Exported at commit 81ee697.
  - Tasks: TASK-047 (SPIKE-012, sitting A), TASK-048 to TASK-053, TASK-032 (carried, sitting B) and TASK-054 (sitting B).
- **Readiness-041 findings to carry into the specs:**
  - **F-122 (medium):** TASK-050 must reuse the spike's recorded picture instructions word for word, or the spike must name the subjects it covers.
  - **F-123:** the compression tries allowed within USD 3.
  - **F-124:** TASK-051's 60-second bound when two plans run in one test.
  - **F-125:** RISK-213 is accepted (MANIFEST row 570).
  - **F-126:** check-drift base.
- **K8 is answered:** komy chose "Allow them (Recommended)" for the listed test lines and the three shared files.

## komy's picture trial setup (K1, K2)

- komy created an OpenAI project, "kenya-poultry-spike", with a key "spike".
- Saving the key through the chat form failed because the session was too long. komy was told to replace the **api.openai.com** network secret in the environment settings.
- **First check in the new session:** one tiny request to api.openai.com, such as listing models. Do not ask for, print or log the key. If it works, the key is in place.
- After the trial, guide komy to delete the key in the OpenAI console, and record the deletion.

## Housekeeping

- The writable clone `/home/user/kenya-poultry` may be behind. Fetch it and fast-forward main to e9ba68d before building. The read-only clone `/home/user/solaeg-art/kenya-poultry` is at e9ba68d.
- No open PR.
- Still open from before:
  - The accent gap. komy declined reopening the design for now.
  - The packet AC2 labelling error from T-072, which is to be passed back to discovery.
