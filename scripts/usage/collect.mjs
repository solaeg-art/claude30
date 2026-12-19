#!/usr/bin/env node
// Gather every saved session usage file from all branches on GitHub (and the
// working folder), keep the newest copy of each session, and write one
// combined file: usage/combined.json. The dashboard is built from it.
//
// Usage: node scripts/usage/collect.mjs [--no-fetch]
import { execFileSync } from "node:child_process";
import { readdirSync, readFileSync, writeFileSync, existsSync } from "node:fs";
import { join } from "node:path";

const git = (...args) => execFileSync("git", args, { encoding: "utf8", maxBuffer: 64 << 20 });
const root = git("rev-parse", "--show-toplevel").trim();
process.chdir(root);

if (!process.argv.includes("--no-fetch")) {
  try { git("fetch", "-q", "origin", "+refs/heads/*:refs/remotes/origin/*"); }
  catch { console.error("collect: fetch failed; using what is already here"); }
}

const sessions = new Map(); // session id -> record
const add = (rec, where) => {
  if (!rec || !rec.session || !Array.isArray(rec.daily)) return;
  const old = sessions.get(rec.session);
  if (!old || (rec.savedAt || "") > (old.savedAt || "")) sessions.set(rec.session, { ...rec, foundOn: where });
};

const refs = git("for-each-ref", "--format=%(refname)", "refs/remotes/origin").split("\n").filter(r => r && !r.endsWith("/HEAD"));
for (const ref of refs) {
  let names = [];
  try { names = git("ls-tree", "--name-only", ref, "usage/sessions/").split("\n").filter(n => n.endsWith(".json")); }
  catch { continue; }
  for (const n of names) {
    try { add(JSON.parse(git("show", `${ref}:${n}`)), ref.replace("refs/remotes/", "")); } catch {}
  }
}
const local = join(root, "usage/sessions");
if (existsSync(local)) {
  for (const n of readdirSync(local).filter(n => n.endsWith(".json"))) {
    try { add(JSON.parse(readFileSync(join(local, n), "utf8")), "working folder"); } catch {}
  }
}

// Combine: per day, per model.
const days = new Map();
for (const s of sessions.values()) {
  for (const d of s.daily) {
    const day = days.get(d.period) || { date: d.period, cost: 0, tokens: 0, input: 0, output: 0, cacheWrite: 0, cacheRead: 0, sessions: new Set(), models: {} };
    day.sessions.add(s.session);
    for (const m of d.modelBreakdowns || []) {
      const tok = (m.inputTokens || 0) + (m.outputTokens || 0) + (m.cacheCreationTokens || 0) + (m.cacheReadTokens || 0);
      day.cost += m.cost || 0;
      day.tokens += tok;
      day.input += m.inputTokens || 0;
      day.output += m.outputTokens || 0;
      day.cacheWrite += m.cacheCreationTokens || 0;
      day.cacheRead += m.cacheReadTokens || 0;
      const mm = day.models[m.modelName] || { cost: 0, tokens: 0 };
      mm.cost += m.cost || 0; mm.tokens += tok;
      day.models[m.modelName] = mm;
    }
    days.set(d.period, day);
  }
}
const daily = [...days.values()].sort((a, b) => a.date.localeCompare(b.date)).map(d => ({ ...d, sessions: d.sessions.size }));
const sessionList = [...sessions.values()].map(s => {
  const dates = s.daily.map(d => d.period).sort();
  const cost = s.daily.reduce((a, d) => a + (d.totalCost || 0), 0);
  const tokens = s.daily.reduce((a, d) => a + (d.totalTokens || 0), 0);
  const models = [...new Set(s.daily.flatMap(d => d.modelsUsed || []))];
  return { session: s.session, branch: s.branch, firstDay: dates[0], lastDay: dates[dates.length - 1], cost, tokens, models, savedAt: s.savedAt };
}).sort((a, b) => (b.lastDay || "").localeCompare(a.lastDay || ""));

const out = { generatedAt: new Date().toISOString(), branchesScanned: refs.length, daily, sessions: sessionList };
writeFileSync(join(root, "usage/combined.json"), JSON.stringify(out, null, 2) + "\n");
// Flat tables for the dashboard.
const csv = (cols, rows) => [cols.join(","), ...rows.map(r => cols.map(c => {
  const v = r[c] ?? ""; const s = String(v);
  return /[",\n]/.test(s) ? `"${s.replace(/"/g, '""')}"` : s;
}).join(","))].join("\n") + "\n";
const r6 = n => Math.round(n * 1e6) / 1e6;
writeFileSync(join(root, "usage/daily.csv"), csv(
  ["date", "cost_usd", "tokens", "input_tokens", "output_tokens", "cache_write_tokens", "cache_read_tokens", "sessions"],
  daily.map(d => ({ date: d.date, cost_usd: r6(d.cost), tokens: d.tokens, input_tokens: d.input, output_tokens: d.output,
    cache_write_tokens: d.cacheWrite, cache_read_tokens: d.cacheRead, sessions: d.sessions }))));
writeFileSync(join(root, "usage/models.csv"), csv(["date", "model", "cost_usd", "tokens"],
  daily.flatMap(d => Object.entries(d.models).map(([model, m]) => ({ date: d.date, model, cost_usd: r6(m.cost), tokens: m.tokens })))));
writeFileSync(join(root, "usage/sessions.csv"), csv(["session", "first_day", "last_day", "branch", "models", "cost_usd", "tokens"],
  sessionList.map(s => ({ session: s.session, first_day: s.firstDay, last_day: s.lastDay, branch: s.branch,
    models: s.models.join(" "), cost_usd: r6(s.cost), tokens: s.tokens }))));

console.log(`collect: ${sessionList.length} session(s), ${daily.length} day(s) -> usage/combined.json`);
