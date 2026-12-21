// Screenshots of the planner on a local demo server, made-up answers only.
// Usage: node scripts/preview/shoot.js <base-url> <out-dir> <label>
// Fills the planner form with a few made-up farms and saves full-page
// screenshots of the form and each result, in English and Swahili.
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const [base = 'http://127.0.0.1:8000', outDir = 'preview', label = 'preview'] = process.argv.slice(2);

// Made-up farms. Field names come from the form itself; unknown names are skipped.
const FARMS = [
  { name: 'fits-300-layers', answers: { unit: 'metres', length: '40', width: '25', budget: '2000000', county: 'Nakuru', types: ['layers'], layers: '300', flock_start_layers: 'day_old_chicks' } },
  { name: 'land-short', answers: { unit: 'metres', length: '20', width: '10', budget: '2000000', county: 'Nakuru', types: ['layers'], layers: '300', flock_start_layers: 'day_old_chicks' } },
  { name: 'far-too-small', answers: { unit: 'metres', length: '12', width: '8', budget: '2000000', county: 'Nakuru', types: ['layers'], layers: '300', flock_start_layers: 'day_old_chicks' } },
  { name: 'money-short', answers: { unit: 'metres', length: '40', width: '25', budget: '15000', county: 'Nakuru', types: ['layers'], layers: '200', flock_start_layers: 'day_old_chicks' } },
  { name: 'land-and-money-short', answers: { unit: 'metres', length: '12', width: '8', budget: '15000', county: 'Nakuru', types: ['layers'], layers: '300', flock_start_layers: 'day_old_chicks' } },
  { name: 'mix-layers-kienyeji', answers: { unit: 'metres', length: '50', width: '30', budget: '3000000', county: 'Nakuru', types: ['layers', 'kienyeji'], layers: '200', kienyeji: '100', flock_start_layers: 'day_old_chicks', flock_start_kienyeji: 'day_old_chicks' } },
  { name: 'refused-empty', answers: {} },
];

async function fillForm(page, answers) {
  // Pick the first option for every choice we do not set, so the form is complete.
  const selects = await page.$$('form select');
  for (const s of selects) {
    const name = await s.getAttribute('name');
    const opts = await s.$$eval('option', os => os.map(o => o.value).filter(v => v));
    if (!opts.length) continue;
    let want = opts[0];
    for (const [k, v] of Object.entries(answers)) {
      if (name === k && typeof v === 'string' && opts.includes(v)) want = v;
      if (name === k && typeof v === 'string' && !opts.includes(v)) {
        const near = opts.find(o => o.includes(v) || v.includes(o));
        if (near) want = near;
      }
    }
    if (Object.keys(answers).length) await s.selectOption(want);
  }
  // Radio groups: choose the matching value or the first.
  const radios = await page.$$eval('form input[type=radio]', rs => [...new Set(rs.map(r => r.name))]);
  for (const name of radios) {
    if (!Object.keys(answers).length) break;
    const values = await page.$$eval(`form input[type=radio][name="${name}"]`, rs => rs.map(r => r.value));
    let want = values[0];
    for (const [k, v] of Object.entries(answers)) if (name === k && values.includes(v)) want = v;
    await page.check(`form input[type=radio][name="${name}"][value="${want}"]`);
  }
  // Checkboxes for bird types.
  if (answers.types) {
    for (const t of answers.types) {
      const box = await page.$(`form input[type=checkbox][name="type_${t}"]`);
      if (box) await box.check();
    }
  }
  // Number and text inputs.
  const inputs = await page.$$('form input[type=number], form input[type=text], form input:not([type])');
  for (const i of inputs) {
    const name = (await i.getAttribute('name')) || '';
    for (const [k, v] of Object.entries(answers)) {
      if (typeof v === 'string' && name === k) await i.fill(v);
    }
  }
}

(async () => {
  fs.mkdirSync(outDir, { recursive: true });
  const browser = await chromium.launch();
  const ctx = await browser.newContext({ viewport: { width: 800, height: 1200 }, deviceScaleFactor: 2 });
  const page = await ctx.newPage();
  const shots = [];
  for (const lang of ['en', 'sw']) {
    await page.goto(`${base}/planner/${lang}/`);
    const formShot = path.join(outDir, `${label}-${lang}-0-form.png`);
    await page.screenshot({ path: formShot, fullPage: true });
    shots.push(formShot);
    let n = 1;
    for (const farm of FARMS) {
      await page.goto(`${base}/planner/${lang}/`);
      await fillForm(page, farm.answers);
      await Promise.all([
        page.waitForLoadState('load'),
        page.click('form button[type=submit], form input[type=submit]'),
      ]);
      await page.waitForLoadState('networkidle').catch(() => {});
      const f = path.join(outDir, `${label}-${lang}-${n}-${farm.name}.png`);
      await page.screenshot({ path: f, fullPage: true });
      shots.push(f);
      n += 1;
    }
  }
  await browser.close();
  console.log(shots.join('\n'));
})().catch(e => { console.error(e); process.exit(1); });
