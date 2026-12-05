import { NextResponse } from "next/server";
import { stageImage } from "@/lib/ai-provider";
import { addStagedLabel } from "@/lib/label";
import {
  ACCEPTED_MIME_TYPES,
  MAX_UPLOAD_BYTES,
  MESSAGES,
  isKnownRoomType,
  isKnownStyle,
} from "@/lib/stage-options";

// The AI call and the image work need Node (sharp), not the Edge runtime.
export const runtime = "nodejs";

// Responses must never be cached: every request stages a fresh photo.
export const dynamic = "force-dynamic";

/**
 * POST /api/stage
 *
 * Accepts multipart form data with:
 *   photo     - JPEG, PNG or WebP file, at most 8 MB
 *   roomType  - one of the ids from web/lib/stage-options.ts
 *   style     - one of the ids from web/lib/stage-options.ts
 *
 * Returns the staged image (image/jpeg) with the "Virtually staged" label
 * burned into the pixels, or a JSON error with plain-English wording.
 *
 * Privacy: the photo and the result are processed in memory only. Nothing is
 * written to disk or a database, and no image data, API key or provider
 * response body is logged.
 */
export async function POST(request: Request): Promise<Response> {
  let form: FormData;
  try {
    form = await request.formData();
  } catch {
    return errorResponse(400, MESSAGES.unreadableUpload);
  }

  const file = form.get("photo");
  if (!(file instanceof File) || file.size === 0) {
    return errorResponse(400, MESSAGES.missingPhoto);
  }
  if (!ACCEPTED_MIME_TYPES.includes(file.type)) {
    return errorResponse(400, MESSAGES.wrongType);
  }
  if (file.size > MAX_UPLOAD_BYTES) {
    return errorResponse(413, MESSAGES.tooLarge);
  }

  // The declared type can lie, so also check the file's magic bytes before
  // sending anything to the provider.
  const bytes = Buffer.from(await file.arrayBuffer());
  if (!sniffSupportedImage(bytes)) {
    return errorResponse(400, MESSAGES.notAnImage);
  }

  const roomType = form.get("roomType");
  if (typeof roomType !== "string" || !isKnownRoomType(roomType)) {
    return errorResponse(400, MESSAGES.missingRoomType);
  }
  const style = form.get("style");
  if (typeof style !== "string" || !isKnownStyle(style)) {
    return errorResponse(400, MESSAGES.missingStyle);
  }

  try {
    const staged = await stageImage({ image: bytes, mimeType: file.type, roomType, style });
    const labeled = await addStagedLabel(staged);
    return new Response(new Uint8Array(labeled), {
      status: 200,
      headers: {
        "Content-Type": "image/jpeg",
        "Cache-Control": "no-store",
      },
    });
  } catch {
    // Do not log the error: it could contain image data or provider details.
    return errorResponse(503, MESSAGES.providerNotSetUp);
  }
}

function errorResponse(status: number, message: string): Response {
  return NextResponse.json({ error: message }, { status });
}

/** Checks the first bytes of the file against JPEG, PNG and WebP signatures. */
function sniffSupportedImage(bytes: Buffer): boolean {
  if (bytes.length < 12) return false;
  if (bytes[0] === 0xff && bytes[1] === 0xd8 && bytes[2] === 0xff) return true; // JPEG
  if (
    bytes[0] === 0x89 &&
    bytes[1] === 0x50 &&
    bytes[2] === 0x4e &&
    bytes[3] === 0x47 &&
    bytes[4] === 0x0d &&
    bytes[5] === 0x0a &&
    bytes[6] === 0x1a &&
    bytes[7] === 0x0a
  ) {
    return true; // PNG
  }
  return (
    bytes.toString("latin1", 0, 4) === "RIFF" && bytes.toString("latin1", 8, 12) === "WEBP"
  ); // WebP
}
