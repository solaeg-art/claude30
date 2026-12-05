import { readdirSync, readFileSync, statSync } from "node:fs";
import path from "node:path";
import { spawn } from "node:child_process";
import { test, expect } from "@playwright/test";
import { MESSAGES } from "../web/lib/stage-options";

// AC6 automated checks: a staging request must write nothing to disk outside
// the build output, and the server's stdout/stderr must contain no image data
// or provider response body.

const webDir = path.resolve(__dirname, "../web");

/** Lists every file under webDir except the build output and installed packages. */
function snapshotFiles(): Map<string, { size: number; mtimeMs: number }> {
  const snapshot = new Map<string, { size: number; mtimeMs: number }>();
  const relPaths = readdirSync(webDir, { recursive: true });
  for (const rel of relPaths) {
    if (rel === "node_modules" || rel === ".next") continue;
    if (rel.startsWith(`node_modules${path.sep}`) || rel.startsWith(`.next${path.sep}`)) continue;
    const stats = statSync(path.join(webDir, rel));
    if (!stats.isFile()) continue;
    snapshot.set(rel, { size: stats.size, mtimeMs: stats.mtimeMs });
  }
  return snapshot;
}

const readFixture = () => readFileSync(path.resolve(__dirname, "fixtures", "room.jpg"));

test("AC6: a staging request writes nothing to disk outside the build output", async ({
  request,
}) => {
  const before = snapshotFiles();

  const response = await request.post("/api/stage", {
    multipart: {
      photo: { name: "room.jpg", mimeType: "image/jpeg", buffer: readFixture() },
      roomType: "kitchen",
      style: "cozy-warm",
    },
  });
  expect(response.status()).toBe(200); // the request went all the way through the mock

  expect(snapshotFiles()).toEqual(before);
});

test("AC6: server output (stdout/stderr) carries no image data or provider body", async () => {
  test.slow(); // starting a server takes a few seconds

  const roomJpeg = readFixture();

  // Start a dedicated production server whose output we can capture.
  const server = spawn(
    process.execPath,
    [
      path.join(webDir, "node_modules", "next", "dist", "bin", "next"),
      "start",
      "--port",
      "3232",
      "--hostname",
      "127.0.0.1",
    ],
    {
      cwd: webDir,
      env: { ...process.env, NEXT_TELEMETRY_DISABLED: "1", STAGE_PROVIDER: "mock" },
      stdio: ["ignore", "pipe", "pipe"],
    }
  );
  let output = "";
  server.stdout.on("data", (chunk: Buffer) => (output += chunk.toString("utf8")));
  server.stderr.on("data", (chunk: Buffer) => (output += chunk.toString("utf8")));
  server.on("error", (error) => (output += `SPAWN ERROR: ${error.message}`));

  try {
    // Wait until the server answers.
    const deadline = Date.now() + 30_000;
    let up = false;
    while (Date.now() < deadline && !up) {
      try {
        const probe = await fetch("http://127.0.0.1:3232/");
        up = probe.ok;
      } catch {
        await new Promise((resolve) => setTimeout(resolve, 250));
      }
    }
    expect(up, "spawned server must come up").toBe(true);

    // One valid request (goes all the way through the mock provider)...
    const form = new FormData();
    form.append("photo", new Blob([roomJpeg], { type: "image/jpeg" }), "room.jpg");
    form.append("roomType", "bedroom");
    form.append("style", "cozy-warm");
    const ok = await fetch("http://127.0.0.1:3232/api/stage", { method: "POST", body: form });
    expect(ok.status).toBe(200);
    const staged = Buffer.from(await ok.arrayBuffer());
    expect(staged.length).toBeGreaterThan(1000);

    // ...and one rejected request (over the 8 MB limit).
    const tooLarge = Buffer.alloc(8 * 1024 * 1024 + 1, 1);
    tooLarge[0] = 0xff;
    tooLarge[1] = 0xd8;
    tooLarge[2] = 0xff;
    const bad = new FormData();
    bad.append("photo", new Blob([tooLarge], { type: "image/jpeg" }), "big.jpg");
    bad.append("roomType", "bedroom");
    bad.append("style", "cozy-warm");
    const rejected = await fetch("http://127.0.0.1:3232/api/stage", {
      method: "POST",
      body: bad,
    });
    expect(rejected.status).toBe(413);
    expect((await rejected.json()).error).toBe(MESSAGES.tooLarge);

    await new Promise((resolve) => setTimeout(resolve, 300)); // let any async write flush

    // The captured output must not contain the upload or the staged image in
    // any obvious encoding, and must stay small (startup lines only).
    expect(output.length).toBeLessThan(20_000);
    expect(output).not.toContain("data:image");
    expect(output).not.toContain("base64");
    expect(output).not.toContain("FFD8FF");
    expect(output).not.toContain("ffd8ff");
    expect(output).not.toContain(roomJpeg.toString("base64"));
    expect(output).not.toContain(staged.toString("base64"));
    // The provider response body (the stub's error) must not be logged either.
    expect(output).not.toContain("AI service is not set up yet");
  } finally {
    server.kill("SIGTERM");
  }
});
