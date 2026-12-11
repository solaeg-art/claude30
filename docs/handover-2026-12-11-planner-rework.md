# Handover: planner rework (I-002), 2026-12-11

Plain-language status for the next session. The record of truth is
`.discovery/I-002/MANIFEST.md`; run `bash scripts/pex/pex.sh status I-002`.

## Where things stand

- **Approved planning baselines:**

  | Baseline | Version | Hash or note |
  | --- | --- | --- |
  | Requirements | v026 | sha256:18ebe37a… |
  | Design | v015 | sha256:cddb9739… |
  | Delivery map | v009 | Now slice: SLICE-009, honest step 1 |
  | Execution packet | v037 | sha256:6fb109c2… |

  The execution packet v037 is approved by komy and exported at claude30 commit baa801c.
- **Next: build SLICE-009 with the building team** (`/feature`), packet
  `.discovery/I-002/baselines/handoff/v037/artifacts/07-execution-handoff.md`.
  - **Tasks:** TASK-017 to TASK-024. The building-team task numbers continue from T-035.
  - **Merging:** merge each task to kenya-poultry main as soon as it passes, in task order (Q-176).
  - **Swahili:** komy reads any new or changed Swahili lines before each task merges (Q-177).
  - **Hosted-copy hold (Q-177, stop S11):** nobody updates the hosted test copy from main until TASK-024's single guided sitting.
  - **Tests:** the kept privacy tests stay byte-identical, except the one `"<svg" in opened` line in `tests/test_planner_link.py`, which the sponsor allowed.
  - **After the sitting:** the planner stays on (v018, Q-177).
- **I-001:** komy stopped the 8-day test that began with day 0 on 2026-12-11. T-025 is paused. After the SLICE-009 sitting, I-001 needs a refreshed packet and a new day-0 sitting.
- **Open for komy** before later slices, not this one:
  - readings 59 (b), 59 (d) and 64 (a) to (f);
  - SLICE-011's restore-guide design addition;
  - paid test accounts: Anthropic before SLICE-011, OpenAI before SLICE-012.
- **Academy:** komy has not yet answered approve, change or reject on the 5 drafts in `docs/academy-drafts/`.
- **Tooling gotchas:**
  - The pex-guard refuses any command whose text contains `;` or `|`. Keep decision headings and approval texts free of them; separate capacities with ". ".
  - Packet `Repository:` must be a plain path.
  - A review's closure table must list every earlier finding by number, as fixed, withdrawn, disputed or accepted-risk.
  - A review's `Residual-risks:` field must hold only RISK ids.
