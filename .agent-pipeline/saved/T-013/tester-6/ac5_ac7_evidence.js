// Pass 8: read-only AC5/AC7 git evidence from the public clone in /tmp/opencode.
// No hosted request. Writes a durable text report under tester-6.
const { spawnSync } = require("child_process");
const fs = require("fs");

const REPO = "/tmp/opencode/kenya-poultry-ac7";
const BASE = "3d70a84c1dfb80278ca5a67ac576834a3b9ff460";
const SPIKE = "ca0a38f69f8d66b1793931d96c695b6d94a0450e";
const OUT = "/home/user/claude30/.agent-pipeline/logs/T-013/tester-6/ac5_ac7_git_evidence.txt";

function git(args) {
  const r = spawnSync("git", ["-C", REPO, ...args], { encoding: "utf8" });
  return {
    cmd: "git -C " + REPO + " " + args.join(" "),
    out: (r.stdout || "").trimEnd(),
    err: (r.stderr || "").trimEnd(),
    status: r.status,
  };
}

const commands = [
  ["rev-parse", "origin/main"],
  ["rev-parse", BASE],
  ["diff", "--name-status", BASE, SPIKE],
  ["ls-tree", "-r", "--name-only", "origin/main", "--", "spike004",
   "tests/test_spike004_waiting.py", "tests/test_spike004_start_config.py"],
  ["diff", "--name-status", BASE, SPIKE, "--", "requirements.txt"],
  ["show", SPIKE + ":spike004/waiting.py"],
  ["show", SPIKE + ":spike004/worker.py"],
  ["show", SPIKE + ":spike004/gunicorn_spike.py"],
];

const chunks = ["# T-013 pass 8 read-only AC5/AC7 git evidence", ""];
for (const args of commands) {
  const r = git(args);
  if (args[0] === "show") {
    const imports = r.out.split("\n").filter((l) => /^\s*(import|from)\s/.test(l));
    chunks.push("$ " + r.cmd);
    chunks.push("imports: " + (imports.join(" | ") || "(none)"));
    chunks.push("exit: " + r.status);
    chunks.push("");
  } else {
    chunks.push("$ " + r.cmd);
    chunks.push(r.out || (r.err ? r.err : "(empty)"));
    chunks.push("exit: " + r.status);
    chunks.push("");
  }
}
fs.writeFileSync(OUT, chunks.join("\n"));
console.log("wrote " + OUT);
