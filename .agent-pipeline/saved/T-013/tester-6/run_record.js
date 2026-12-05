// Runs a python command with the system python3, records UTC start/end and
// the exit code into a small meta JSON. Arguments never include secret values.
const { spawnSync } = require("child_process");
const fs = require("fs");

const out = process.argv[2];
const args = process.argv.slice(3);
if (!out || args.length === 0) {
  console.error("usage: node run_record.js <meta.json> <python args...>");
  process.exit(2);
}
const start = new Date().toISOString();
const result = spawnSync("/usr/bin/python3", args, {
  stdio: "inherit",
  env: process.env,
});
const end = new Date().toISOString();
const status = result.error ? 1 : (result.status === null ? 1 : result.status);
fs.writeFileSync(
  out,
  JSON.stringify({ argv: args, utc_start: start, utc_end: end, exit_code: status }, null, 2)
);
console.log(`[run_record] utc_start=${start} utc_end=${end} exit_code=${status}`);
process.exit(status);
