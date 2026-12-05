import path from "node:path";
import { defineConfig } from "@playwright/test";

// Chromium for tests is pre-installed on this machine (no download needed).
// This Playwright version expects browser revision 1243, which lives here.
process.env.PLAYWRIGHT_BROWSERS_PATH ??= "/opt/pw-browsers";

// Build the web app once so both test servers can start from the same build.
const webDir = path.resolve(__dirname, "../web");

export default defineConfig({
  testDir: __dirname,
  globalTeardown: "./global-teardown.ts",
  timeout: 30_000,
  retries: 0,
  use: {
    // Phone-sized viewport: the page must be usable with no horizontal scrolling.
    viewport: { width: 360, height: 640 },
  },
  projects: [
    {
      // Happy path: server runs with the mock provider (STAGE_PROVIDER=mock).
      name: "mock",
      testMatch: /(stage|adapter|in-memory)\.spec\.ts/,
      use: { baseURL: "http://127.0.0.1:3100" },
    },
    {
      // Validation and failure path: server runs without STAGE_PROVIDER, so the
      // real-provider stub is active. A validation rejection returning its own
      // 400 message (not the stub's 503 message) proves the AI provider was
      // not called.
      name: "real-stub",
      testMatch: /failures\.spec\.ts/,
      use: { baseURL: "http://127.0.0.1:3101" },
    },
  ],
  // Playwright starts both webServers before global setup would run, so the
  // first server builds the app itself (always a fresh build, warm or cold
  // checkout) and the second waits for the build marker before starting.
  webServer: [
    {
      command: "npm run build && npm run start -- --port 3100 --hostname 127.0.0.1",
      cwd: webDir,
      port: 3100,
      env: { ...process.env, NEXT_TELEMETRY_DISABLED: "1", STAGE_PROVIDER: "mock" },
      reuseExistingServer: false,
      timeout: 120_000,
    },
    {
      command:
        "sh -c 'i=0; while [ $i -lt 240 ] && [ ! -f .next/BUILD_ID ]; do i=$((i+1)); sleep 0.5; done; exec npm run start -- --port 3101 --hostname 127.0.0.1'",
      cwd: webDir,
      port: 3101,
      env: { ...process.env, NEXT_TELEMETRY_DISABLED: "1", STAGE_PROVIDER: "" },
      reuseExistingServer: false,
      timeout: 120_000,
    },
  ],
});
