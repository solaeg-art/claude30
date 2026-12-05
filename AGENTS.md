# claude30 — project guidance

Read `CLAUDE.md` when present for project constraints.
Follow the project's applicable architecture, style, and test guidance.
If required project constraints are missing, ask before making assumptions.

## Product: AI virtual staging for Kenyan real-estate agents (owner-approved 2026-12-05)

Background and decisions: `.discovery/I-001/notes/validation-report-2026-12-05.md`
(sections 3 and 6). The owner chose to build without market validation.

| Topic | Guidance |
| --- | --- |
| Location | All app code lives in `web/` |
| Stack | Next.js with TypeScript; mobile-first, works on low-end Android phones and slow networks |
| Hosting (later) | Vercel free tier |
| AI image editing | An online image-editing API; the provider is proposed per task in the spec and approved by the owner |
| Secrets | API keys only via environment variables supplied through the secure credential form; never in code, commits, logs, or chat |
| Tests | Automated browser tests in `e2e/` (Playwright), run at a phone-sized viewport; external AI calls are mocked in tests |
| Product rules | Every output image carries a visible "Virtually staged" label; never remove damage or change walls, windows, floors, or views; do not keep uploaded photos longer than needed |
| Language | English first, plain wording for Kenyan agents |
