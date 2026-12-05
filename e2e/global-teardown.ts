import { readdirSync, readFileSync, readlinkSync, existsSync } from "node:fs";
import path from "node:path";

// `next start` runs the actual server in a child process ("next-server") that
// can outlive the wrapper process Playwright kills. A leftover server would
// hold the test port with a stale build, so the teardown reaps any
// next-server process whose working directory is the web app.
export default function globalTeardown(): void {
  const webDir = path.resolve(__dirname, "../web");
  const realWeb = existsSync(webDir) ? readlinkSafe(webDir) : null;

  // /proc is Linux-only; on other platforms there is nothing to reap here.
  if (!existsSync("/proc")) return;

  for (const entry of readdirSync("/proc")) {
    if (!/^\d+$/.test(entry)) continue;
    const cmdline = readCmdline(entry);
    if (!cmdline.includes("next-server")) continue;
    try {
      const cwd = readlinkSync(`/proc/${entry}/cwd`);
      if (cwd !== webDir && cwd !== realWeb) continue;
      process.kill(Number(entry), "SIGTERM");
    } catch {
      // Process already gone or not readable — nothing to reap.
    }
  }
}

function readCmdline(pid: string): string {
  try {
    return readFileSync(`/proc/${pid}/cmdline`, "utf8").replace(/\0/g, " ");
  } catch {
    return "";
  }
}

function readlinkSafe(dir: string): string | null {
  try {
    return readlinkSync(dir);
  } catch {
    return null;
  }
}
