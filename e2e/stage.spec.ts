import { test, expect } from "@playwright/test";
import sharp from "sharp";

const FIXTURE = "fixtures/room.jpg";
const NOT_A_PHOTO = "fixtures/not-a-photo.txt";

const REMINDER = "Do not upload photos with people or documents.";

// The file input is a React-controlled element, so wait until React has
// hydrated before feeding it files; a change event before that is lost.
// Rarely the first load serves the page without React taking over (an
// intermittently missing client chunk); one reload recovers, so retry once
// before giving up.
async function openApp(page: import("@playwright/test").Page) {
  await page.goto("/");
  await page
    .locator('main[data-hydrated="true"]')
    .waitFor({ timeout: 5_000 })
    .catch(() => undefined);
  const hydrated = await page.locator('main[data-hydrated="true"]').count();
  if (hydrated === 0) {
    await page.reload();
    await page.locator('main[data-hydrated="true"]').waitFor();
  }
}

test.beforeEach(async ({ page }) => {
  await openApp(page);
});

test("AC1: page fits a 360x640 viewport with no horizontal scrolling", async ({ page }) => {
  await expect(page).toHaveTitle(/Stage an empty room/);
  await expect(page.getByRole("note")).toHaveText(REMINDER);
  const scrollWidth = await page.evaluate(
    () => document.documentElement.scrollWidth - document.documentElement.clientWidth
  );
  expect(scrollWidth).toBeLessThanOrEqual(0);
});

test("AC2: four room types, four styles including Nairobi modern; submit disabled until all chosen", async ({
  page,
}) => {
  const submit = page.getByRole("button", { name: "Stage this room" });

  await expect(page.locator('input[name="roomType"]')).toHaveCount(4);
  await expect(page.locator('input[name="style"]')).toHaveCount(4);
  await expect(page.getByText("Nairobi modern")).toBeVisible();
  await expect(submit).toBeDisabled();

  await page.locator("#photo-input").setInputFiles(FIXTURE);
  await expect(submit).toBeDisabled(); // photo alone is not enough

  await page.locator('input[name="roomType"][value="living-room"]').check();
  await expect(submit).toBeDisabled(); // still missing the style

  await page.locator('input[name="style"][value="nairobi-modern"]').check();
  await expect(submit).toBeEnabled();
});

test("AC5: valid request returns a JPEG whose pixels carry the label, shown on the page", async ({
  page,
}) => {
  const responsePromise = page.waitForResponse(
    (response) => response.url().includes("/api/stage") && response.status() === 200
  );

  await page.locator("#photo-input").setInputFiles(FIXTURE);
  await page.locator('input[name="roomType"][value="bedroom"]').check();
  await page.locator('input[name="style"][value="cozy-warm"]').check();
  await page.getByRole("button", { name: "Stage this room" }).click();

  const response = await responsePromise;
  expect(response.headers()["content-type"]).toContain("image/jpeg");

  const image = Buffer.from(await response.body());

  // Image-level check: the bottom-left area of the returned bytes must contain
  // both the dark strip and the white text of the "Virtually staged" label.
  const meta = await sharp(image).metadata();
  const region = await sharp(image)
    .greyscale()
    .extract({
      left: 0,
      top: Math.round(meta.height! * 0.7),
      width: Math.round(meta.width! * 0.6),
      height: Math.round(meta.height! * 0.3),
    })
    .raw()
    .toBuffer();
  let darkest = 255;
  let brightest = 0;
  for (const value of region) {
    if (value < darkest) darkest = value;
    if (value > brightest) brightest = value;
  }
  expect(darkest).toBeLessThanOrEqual(70); // dark strip present
  expect(brightest).toBeGreaterThanOrEqual(230); // white text present

  // The result is shown on the page with a download path.
  const result = page.locator(".result");
  await expect(result).toBeVisible();
  await expect(result.locator("img")).toBeVisible();
  await expect(result.getByText("Download photo")).toBeVisible();
});

test("AC3 (page side): an unsupported file type shows a plain error before upload", async ({
  page,
}) => {
  await page.locator("#photo-input").setInputFiles(NOT_A_PHOTO);
  await expect(page.locator(".error-message")).toHaveText(/not a photo we can use/);
});

test("AC2/AC3: a rejected file does not count as chosen — submit stays disabled", async ({
  page,
}) => {
  const submit = page.getByRole("button", { name: "Stage this room" });

  await page.locator("#photo-input").setInputFiles(NOT_A_PHOTO);
  await expect(page.locator(".error-message")).toBeVisible();
  // The room type and style alone must not enable the submit button while the
  // chosen file was rejected.
  await page.locator('input[name="roomType"][value="living-room"]').check();
  await page.locator('input[name="style"][value="nairobi-modern"]').check();
  await expect(submit).toBeDisabled();

  // Picking a valid photo with the same choices enables it.
  await page.locator("#photo-input").setInputFiles(FIXTURE);
  await expect(submit).toBeEnabled();
});

test("AC3 (page side): a photo over 8 MB shows a plain error before upload", async ({ page }) => {
  // Just over the limit: 8 MB plus the JPEG magic bytes.
  const tooLarge = Buffer.alloc(8 * 1024 * 1024 + 1, 7);
  tooLarge[0] = 0xff;
  tooLarge[1] = 0xd8;
  tooLarge[2] = 0xff;
  await page.locator("#photo-input").setInputFiles({
    name: "big-photo.jpg",
    mimeType: "image/jpeg",
    buffer: tooLarge,
  });
  await expect(page.locator(".error-message")).toHaveText(/too large/);
});
