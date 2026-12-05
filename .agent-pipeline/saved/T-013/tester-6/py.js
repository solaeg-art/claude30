// Launcher used by tester pass 6 because this container has no
// /home/user/.venvs/nakuru virtualenv (the tester scripts need only stdlib).
// It runs the system python3 with the same environment, so the scripts still
// read SPIKE004_SECRET / NAKURU_TEST_PHONES_PASSWORD by name only and use the
// container's proxy settings. Nothing is printed beyond the child's output.
const { spawnSync } = require("child_process");

const args = process.argv.slice(2);
if (args.length === 0) {
  console.error("usage: node py.js <python-script-or-args...>");
  process.exit(2);
}
const result = spawnSync("/usr/bin/python3", args, {
  stdio: "inherit",
  env: process.env,
});
if (result.error) {
  console.error(String(result.error));
  process.exit(1);
}
process.exit(result.status === null ? 1 : result.status);
