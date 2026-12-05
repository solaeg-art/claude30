import { execSync } from "node:child_process";
import path from "node:path";

// Builds the web app once before any test server starts, so both servers
// (mock provider and real-provider stub) serve the same fresh build.
export default function globalSetup(): void {
  const webDir = path.resolve(__dirname, "../web");
  execSync("npm run build", {
    cwd: webDir,
    stdio: "inherit",
    env: { ...process.env, NEXT_TELEMETRY_DISABLED: "1" },
  });
}
