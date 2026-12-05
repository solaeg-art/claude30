// Single source of truth for the room types and styles.
// The page (web/app/page.tsx) and the server route (web/app/api/stage/route.ts)
// both import from here so the two can never drift apart.

export type Option = {
  id: string;
  label: string;
};

export const ROOM_TYPES: Option[] = [
  { id: "living-room", label: "Living room" },
  { id: "bedroom", label: "Bedroom" },
  { id: "kitchen", label: "Kitchen" },
  { id: "dining", label: "Dining" },
];

export const STYLES: Option[] = [
  { id: "nairobi-modern", label: "Nairobi modern" },
  { id: "modern-minimal", label: "Modern minimal" },
  { id: "cozy-warm", label: "Cozy warm" },
  { id: "classic", label: "Classic" },
];

export function roomTypeLabel(id: string): string {
  return ROOM_TYPES.find((option) => option.id === id)?.label ?? id;
}

export function styleLabel(id: string): string {
  return STYLES.find((option) => option.id === id)?.label ?? id;
}

export function isKnownRoomType(id: string): boolean {
  return ROOM_TYPES.some((option) => option.id === id);
}

export function isKnownStyle(id: string): boolean {
  return STYLES.some((option) => option.id === id);
}

/** Upload limit confirmed by the owner: 8 MB. */
export const MAX_UPLOAD_BYTES = 8 * 1024 * 1024;

/** Photo formats the app accepts. */
export const ACCEPTED_MIME_TYPES = ["image/jpeg", "image/png", "image/webp"];

/** Plain-English wording shared by the page and the server route. */
export const MESSAGES = {
  missingPhoto: "Add a photo of the room first.",
  wrongType: "That file is not a photo we can use. Please choose a JPEG, PNG or WebP photo.",
  tooLarge: `That photo is too large (over 8 MB). Please choose a smaller photo.`,
  notAnImage: "That file does not look like a real photo. Please choose a JPEG, PNG or WebP photo.",
  missingRoomType: "Choose a room type.",
  missingStyle: "Choose a style.",
  unreadableUpload: "We could not read that upload. Please try again.",
  stagingFailed: "Sorry — staging failed this time. Please try again.",
  providerNotSetUp: "Sorry — the AI service is not set up yet. Please try again later.",
} as const;
