# Stage an empty room (web app)

A small Next.js app for estate agents: upload a photo of an empty room, pick a
room type and a style, and get back a virtually staged image with a visible
"Virtually staged" label burned into the image pixels.

## Run it

```bash
cd web
npm install
npm run dev
```

Open http://localhost:3000 on your phone or a phone-sized browser window.

Other commands: `npm run build` and `npm run start` (production server).

## Mock or real AI

Which path is used is picked by the `STAGE_PROVIDER` environment variable
(see `.env.example`; copy it to `.env.local` and edit there — `.env*` files
with values are never committed):

- `STAGE_PROVIDER=mock` — returns a fixed sample image, no network call, no
  API key needed. This is what the automated tests use.
- unset — the real provider path. **It is not built yet**: it returns the plain
  error "the AI service is not set up yet".

The later real provider is FLUX Kontext via fal.ai (owner-approved). The AI
call lives in one file, `web/lib/ai-provider.ts`, so switching providers is a
one-file change. No provider SDK is installed.

## Limits and privacy

- Photos: JPEG, PNG or WebP, at most 8 MB.
- The uploaded photo and the result are processed in memory only. Nothing is
  written to disk or a database, and no image data, API key or provider
  response body is logged.
- The result image always carries a "Virtually staged" label in the pixels
  (white text on a dark strip, bottom-left), added on the server with `sharp`.
- The staging prompt asks the AI to keep walls, windows, floors, views and any
  damage unchanged and to add furniture and decor only. That is a request to
  the provider, not a guarantee — it still needs to be checked with a real
  provider (owner's quality test).

## Not built yet

- The real AI provider call (no API key yet).
- Photo rights tick box and privacy notice (planned for the launch build).
- Login, payments, history, regenerate, before/after slider.

## Tests

Automated browser tests live in `../e2e` (Playwright, phone-sized viewport,
AI mocked). See `../e2e/README.md` if present, or run `npm install && npx
playwright test` inside `../e2e`.
