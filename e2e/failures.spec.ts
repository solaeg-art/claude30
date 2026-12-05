import { readFile } from "node:fs/promises";
import path from "node:path";
import { test, expect } from "@playwright/test";
import { MESSAGES } from "../web/lib/stage-options";

// These tests run against a server WITHOUT STAGE_PROVIDER, so the AI provider
// path is the real-provider stub. Each validation rejection below asserts its
// own plain-English 400/413 message; if the route had called the AI provider
// the answer would instead be the stub's 503 "not set up yet" message. That
// difference is the proof that the provider was not called.

const ENDPOINT = "/api/stage";

let roomJpeg: Buffer;

test.beforeAll(async () => {
  roomJpeg = await readFile(path.resolve(__dirname, "fixtures", "room.jpg"));
});

function photoPart(mimeType: string, buffer: Buffer, name = "room.jpg") {
  return { name, mimeType, buffer };
}

test("AC3: rejects a missing photo without calling the provider", async ({ request }) => {
  const response = await request.post(ENDPOINT, {
    multipart: { roomType: "living-room", style: "nairobi-modern" },
  });
  expect(response.status()).toBe(400);
  const body = await response.json();
  expect(body.error).toBe(MESSAGES.missingPhoto);
  expect(body.error).not.toBe(MESSAGES.providerNotSetUp);
});

test("AC3: rejects a declared non-image upload without calling the provider", async ({
  request,
}) => {
  const text = Buffer.from("definitely not a picture, just some text bytes");
  const response = await request.post(ENDPOINT, {
    multipart: {
      photo: photoPart("text/plain", text, "notes.txt"),
      roomType: "living-room",
      style: "nairobi-modern",
    },
  });
  expect(response.status()).toBe(400);
  const body = await response.json();
  expect(body.error).toBe(MESSAGES.wrongType);
  expect(body.error).not.toBe(MESSAGES.providerNotSetUp);
});

test("AC3: rejects bytes that are not a real photo even with an image content type", async ({
  request,
}) => {
  const fake = Buffer.from("this file pretends to be a jpeg but has no image bytes at all");
  const response = await request.post(ENDPOINT, {
    multipart: {
      photo: photoPart("image/jpeg", fake),
      roomType: "bedroom",
      style: "classic",
    },
  });
  expect(response.status()).toBe(400);
  const body = await response.json();
  expect(body.error).toBe(MESSAGES.notAnImage);
  expect(body.error).not.toBe(MESSAGES.providerNotSetUp);
});

test("AC3: rejects an upload larger than 8 MB without calling the provider", async ({
  request,
}) => {
  const tooLarge = Buffer.alloc(8 * 1024 * 1024 + 1, 0);
  tooLarge[0] = 0xff;
  tooLarge[1] = 0xd8;
  tooLarge[2] = 0xff;
  const response = await request.post(ENDPOINT, {
    multipart: {
      photo: photoPart("image/jpeg", tooLarge, "big.jpg"),
      roomType: "kitchen",
      style: "modern-minimal",
    },
  });
  expect(response.status()).toBe(413);
  const body = await response.json();
  expect(body.error).toBe(MESSAGES.tooLarge);
  expect(body.error).not.toBe(MESSAGES.providerNotSetUp);
});

test("AC3: rejects an unknown room type without calling the provider", async ({ request }) => {
  const response = await request.post(ENDPOINT, {
    multipart: {
      photo: photoPart("image/jpeg", roomJpeg),
      roomType: "bathroom",
      style: "nairobi-modern",
    },
  });
  expect(response.status()).toBe(400);
  const body = await response.json();
  expect(body.error).toBe(MESSAGES.missingRoomType);
  expect(body.error).not.toBe(MESSAGES.providerNotSetUp);
});

test("AC3: rejects an unknown style without calling the provider", async ({ request }) => {
  const response = await request.post(ENDPOINT, {
    multipart: {
      photo: photoPart("image/jpeg", roomJpeg),
      roomType: "living-room",
      style: "tuscan",
    },
  });
  expect(response.status()).toBe(400);
  const body = await response.json();
  expect(body.error).toBe(MESSAGES.missingStyle);
  expect(body.error).not.toBe(MESSAGES.providerNotSetUp);
});

test("AC5: a valid request on the stub server shows a plain error with a retry path", async ({
  page,
}) => {
  await page.goto("/");
  await page
    .locator('main[data-hydrated="true"]')
    .waitFor({ timeout: 5_000 })
    .catch(() => undefined);
  if ((await page.locator('main[data-hydrated="true"]').count()) === 0) {
    await page.reload();
    await page.locator('main[data-hydrated="true"]').waitFor();
  }
  await page.locator("#photo-input").setInputFiles(path.resolve(__dirname, "fixtures", "room.jpg"));
  await page.locator('input[name="roomType"][value="dining"]').check();
  await page.locator('input[name="style"][value="classic"]').check();
  await page.getByRole("button", { name: "Stage this room" }).click();

  await expect(page.locator(".error-message")).toHaveText(/AI service is not set up yet/);

  const retry = page.getByRole("button", { name: "Try again" });
  await expect(retry).toBeVisible();
  await expect(page.getByRole("button", { name: "Stage this room" })).toBeEnabled();

  await retry.click();
  await expect(page.locator(".error-message")).toBeHidden();
  await expect(page.getByRole("button", { name: "Stage this room" })).toBeEnabled();
});
