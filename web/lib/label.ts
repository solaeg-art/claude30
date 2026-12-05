// Burns the required "Virtually staged" label into the image pixels:
// white text on a dark strip, bottom-left. A saved or shared image therefore
// always carries the label — it is not just an overlay on the page.

import sharp from "sharp";

export const LABEL_TEXT = "Virtually staged";

export async function addStagedLabel(image: Buffer): Promise<Buffer> {
  const meta = await sharp(image).metadata();
  const width = meta.width ?? 0;
  const height = meta.height ?? 0;
  if (width <= 0 || height <= 0) {
    throw new Error("Could not read the staged image to add the label.");
  }

  // Size the strip relative to the image so it stays readable on any size.
  const stripHeight = Math.max(28, Math.round(height * 0.06));
  const fontSize = Math.round(stripHeight * 0.58);
  const padX = Math.round(stripHeight * 0.45);
  const margin = Math.round(stripHeight * 0.3);

  // The strip is sized from an estimated text width, and the <text> element
  // carries textLength so the label is squeezed to fit the strip even if the
  // system substitutes a wider font (an SVG <rect> does not clip its
  // siblings, so the text must be constrained directly).
  const textWidth = Math.round(LABEL_TEXT.length * fontSize * 0.52);
  const stripWidth = textWidth + padX * 2;
  const stripX = margin;
  const stripY = height - stripHeight - margin;
  const textBaseline = stripY + stripHeight / 2 + fontSize * 0.34;

  const overlay = `<svg xmlns="http://www.w3.org/2000/svg" width="${width}" height="${height}">
  <rect x="${stripX}" y="${stripY}" width="${stripWidth}" height="${stripHeight}" rx="4" fill="#000000" fill-opacity="0.72"/>
  <text x="${stripX + padX}" y="${textBaseline}" font-family="DejaVu Sans, sans-serif" font-size="${fontSize}" font-weight="bold" fill="#ffffff" textLength="${textWidth}" lengthAdjust="spacingAndGlyphs">${LABEL_TEXT}</text>
</svg>`;

  return sharp(image)
    .composite([{ input: Buffer.from(overlay), top: 0, left: 0 }])
    .jpeg({ quality: 88 })
    .toBuffer();
}
