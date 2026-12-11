# Handover: planner rework (I-002), 2026-12-11

Plain-language status for the next session. The record of truth is
`.discovery/I-002/MANIFEST.md`. Run `bash scripts/pex/pex.sh status I-002`.

## Done today

- **Gate 1:** I-002 was reopened at gate 1 for komy's planner rework, and komy re-confirmed the framing.
- **Requirements:** **v022** was approved by komy (sha256:504faf23…c45b) after 7 independent reviews (requirements-015 to -021).
- **Risks:** RISK-001 to RISK-020 were accepted by komy. RISK-017 was accepted on its own: the picture company may receive house sizes, bird numbers and county against the lawyer's advice, for at most 1 month (DEC-021) or 3 months from launch or first real sending.
- **Gate 3 decisions made by komy, all Option A:**
  - DEC-021: 1 month.
  - DEC-022: one monthly count.
  - DEC-024: site plan plus 3D-style view.
  - DEC-025: keep privacy parts, rewrite the rest.
  - DEC-030: reissue of DEC-023, tables as files with refresh through chat.
  - DEC-031: reissue of DEC-026, simple form checks.
  - DEC-032: reissue of DEC-027, background worker makes the pictures.
  - DEC-033: reissue of DEC-028, the planner writes every number.
  - DEC-034: reissue of DEC-029, one shared status record that stops pictures automatically.
  - DEC-006 and DEC-018 are superseded.
  - Why the reissues: the pex-guard refuses any command containing `;`, so a DEC whose option heading contains a semicolon cannot be decided. Reissue it without semicolons, then use `decision-supersede`.
- **Research:**
  - I-002: SRC-058 to SRC-065. SRC-065 compares the picture companies: Amazon is ruled out, OpenAI vs Google, low confidence.
  - I-001: SRC-057 and SRC-058, academy sources.
- **Academy:** 5 draft articles (English plus Swahili) are in `docs/academy-drafts/`, waiting for komy to approve, change or reject each one.

## Next steps

1. **SPIKE-009 picture test.** komy said yes, made-up houses only. komy has OpenAI and Google accounts and is adding the keys as Network secrets:
   - `api.openai.com`
   - `generativelanguage.googleapis.com`

   In a new session, generate about 3 made-up labelled house pictures with each company and record cost, label accuracy and timing as evidence (next free SRC number after SRC-065).
2. **DEC-019 (picture company, product-owner) and then DEC-020 (picture budget, sponsor).** Put both to komy after the test. DEC-019's Option C (Amazon) is no longer available, see SRC-065. If a heading contains `;`, reissue the decision first.
3. **Gate 3 → Gate 4.** The system designer writes the design. Then the architecture review, then komy's design approval.
4. **Academy.** komy reviews the 5 drafts. More articles come after that.
5. **Unchanged:** the I-001 day-8 sitting (T-025) is on or after 2026-12-19. The test server must not be changed before then.
