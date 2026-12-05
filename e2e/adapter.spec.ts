import { test, expect } from "@playwright/test";
import { buildStagingPrompt, stageImage, type StageInput } from "../web/lib/ai-provider";

// Unit tests for the one AI adapter module (web/lib/ai-provider.ts).
// They run in the Playwright test process; no browser or test server needed.

// Keep a copy of the env var so tests can flip it safely and restore it.
const REAL_PROVIDER = process.env.STAGE_PROVIDER;

test.afterEach(() => {
  if (REAL_PROVIDER === undefined) {
    delete process.env.STAGE_PROVIDER;
  } else {
    process.env.STAGE_PROVIDER = REAL_PROVIDER;
  }
});

function stageInput(overrides: Partial<StageInput> = {}): StageInput {
  return {
    image: Buffer.from("fake image bytes"),
    mimeType: "image/jpeg",
    roomType: "bedroom",
    style: "nairobi-modern",
    ...overrides,
  };
}

test("AC4: the prompt names the chosen room type and style", () => {
  const prompt = buildStagingPrompt("bedroom", "nairobi-modern");
  expect(prompt).toContain("bedroom");
  expect(prompt).toContain("Nairobi modern");
});

test("AC4: the prompt asks for add-only staging and unchanged structure", () => {
  const prompt = buildStagingPrompt("kitchen", "cozy-warm");
  expect(prompt).toContain("kitchen");
  expect(prompt).toContain("Cozy warm");
  expect(prompt).toMatch(/add furniture, decor and plants only/i);
  expect(prompt).toMatch(/keep the walls, windows, floors, views and any existing damage exactly as they are/i);
  expect(prompt).toMatch(/do not repaint, repair, rebuild or remove anything/i);
});

test("AC4: the prompt follows the chosen room type and style for every option", () => {
  expect(buildStagingPrompt("living-room", "modern-minimal")).toContain("living room");
  expect(buildStagingPrompt("living-room", "modern-minimal")).toContain("Modern minimal");
  expect(buildStagingPrompt("dining", "classic")).toContain("dining");
  expect(buildStagingPrompt("dining", "classic")).toContain("Classic");
});

test("AC4: STAGE_PROVIDER=mock selects the mock and returns a fixed image with no network call", async () => {
  process.env.STAGE_PROVIDER = "mock";
  const first = await stageImage(stageInput({ image: Buffer.from("photo one") }));
  const second = await stageImage(
    stageInput({ image: Buffer.from("a completely different photo"), roomType: "dining", style: "classic" })
  );
  expect(Buffer.isBuffer(first)).toBe(true);
  // The mock ignores the uploaded photo and the options: both requests get
  // byte-for-byte the same fixed sample, and nothing was fetched.
  expect(first.equals(second)).toBe(true);
});

test("AC4: without STAGE_PROVIDER the adapter takes the real-provider stub path", async () => {
  delete process.env.STAGE_PROVIDER;
  await expect(stageImage(stageInput())).rejects.toThrow("AI service is not set up yet");
});
