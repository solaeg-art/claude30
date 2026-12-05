// The one server-side module for the AI staging call.
// Everything that talks to an image AI provider goes through here so the
// provider can be swapped later by changing this file only.

import { roomTypeLabel, styleLabel } from "./stage-options";

export type StageInput = {
  /** The uploaded photo, already validated by the route. */
  image: Buffer;
  mimeType: string;
  roomType: string;
  style: string;
};

/**
 * Prompt for the image-editing provider. It asks to keep the structure of the
 * room unchanged and to add furniture and decor only.
 *
 * Note: this is a request to the provider, not a guarantee. Whether the result
 * really keeps walls, windows and floors unchanged can only be checked with a
 * real provider later (owner's quality test).
 */
export function buildStagingPrompt(roomType: string, style: string): string {
  const room = roomTypeLabel(roomType);
  const styleName = styleLabel(style);
  return (
    `Stage this photo of an empty ${room.toLowerCase()} in a ${styleName} style. ` +
    "Add furniture, decor and plants only. " +
    "Keep the walls, windows, floors, views and any existing damage exactly as they are. " +
    "Do not repaint, repair, rebuild or remove anything in the room."
  );
}

/**
 * Runs the staging request through the configured provider. The prompt is
 * always built here from the chosen room type and style and handed to the
 * provider call, so the real provider cannot be wired later without it.
 *
 * STAGE_PROVIDER=mock  -> returns a fixed sample image, no network call.
 * anything else        -> real provider path (stub, see below).
 */
export async function stageImage(input: StageInput): Promise<Buffer> {
  const prompt = buildStagingPrompt(input.roomType, input.style);
  if (process.env.STAGE_PROVIDER === "mock") {
    return mockStage(input, prompt);
  }
  return realProviderStage(input, prompt);
}

// ---------------------------------------------------------------------------
// Mock provider (tests and local development without a key)
// ---------------------------------------------------------------------------

let mockImageCache: Buffer | null = null;

/**
 * The mock ignores the prompt and the uploaded image: it always returns the
 * same fixed sample. It receives the prompt anyway so its signature matches
 * the real provider function, and it makes no network call.
 */
async function mockStage(_input: StageInput, _prompt: string): Promise<Buffer> {
  if (!mockImageCache) {
    mockImageCache = await buildMockStagedImage();
  }
  return mockImageCache;
}

/**
 * Builds a fixed sample image in memory once: a simple drawn room scene that
 * stands in for a real AI-staged photo. Nothing is written to disk and no
 * network call is made.
 */
async function buildMockStagedImage(): Promise<Buffer> {
  const width = 900;
  const height = 600;
  const svg = [
    `<svg xmlns="http://www.w3.org/2000/svg" width="${width}" height="${height}">`,
    // Wall
    `<rect width="${width}" height="${height}" fill="#e8e2d6"/>`,
    // Floor
    `<rect y="440" width="${width}" height="160" fill="#b98d5f"/>`,
    `<g fill="#a97e53">`,
    ...Array.from({ length: 9 }, (_, i) => `<rect x="${i * 100 + 20}" y="440" width="4" height="160"/>`),
    `</g>`,
    // Window with a view
    `<rect x="80" y="70" width="220" height="180" fill="#9ec7e8" stroke="#ffffff" stroke-width="10"/>`,
    `<line x1="190" y1="70" x2="190" y2="250" stroke="#ffffff" stroke-width="8"/>`,
    // Rug
    `<ellipse cx="450" cy="520" rx="260" ry="55" fill="#d8cbb4"/>`,
    // Sofa
    `<rect x="330" y="330" width="260" height="110" rx="14" fill="#4f6d7a"/>`,
    `<rect x="330" y="300" width="260" height="60" rx="14" fill="#5b7d8c"/>`,
    // Coffee table
    `<rect x="380" y="450" width="160" height="16" rx="6" fill="#7a5a3a"/>`,
    // Plant
    `<rect x="760" y="420" width="34" height="40" fill="#8a6a44"/>`,
    `<circle cx="777" cy="390" r="34" fill="#5a7d4a"/>`,
    `<circle cx="755" cy="405" r="22" fill="#6a8f56"/>`,
    `</svg>`,
  ].join("");
  const { default: sharp } = await import("sharp");
  return sharp(Buffer.from(svg)).jpeg({ quality: 85 }).toBuffer();
}

// ---------------------------------------------------------------------------
// Real provider — stub only. Not built in this task.
// ---------------------------------------------------------------------------

/**
 * The real provider will be FLUX Kontext via fal.ai (owner-approved), called
 * with plain `fetch` in a later task once the API key is available. The prompt
 * is already built by `stageImage` and arrives here ready to send. Until the
 * real call lands, this stub always fails with a plain-English message.
 *
 * Never log the image data, the API key or the provider response body here.
 */
async function realProviderStage(_input: StageInput, _prompt: string): Promise<Buffer> {
  throw new Error("AI service is not set up yet");
}
