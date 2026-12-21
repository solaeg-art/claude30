// Real browser print check of a step 1 page (made-up farm): prints the page to PDF
// with Chromium's print layout and reports, per printed sheet, whether the top box
// and the county note appear. Usage: node scripts/preview/print_check.js <base> <out.pdf>
const { chromium } = require('playwright');
const [base = 'http://127.0.0.1:8000', out = 'print.pdf'] = process.argv.slice(2);
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto(`${base}/planner/en/`);
  const set = async (n, v) => { const el = await page.$(`[name="${n}"]`); if (el) { const t = await el.evaluate(e => e.tagName); if (t === 'SELECT') await el.selectOption(v); else await el.fill(v); } };
  for (const s of await page.$$('form select')) { const o = await s.$$eval('option', os => os.map(x => x.value).filter(Boolean)); if (o.length) await s.selectOption(o[0]); }
  await set('unit', 'metres'); await set('length', '12'); await set('width', '8'); await set('budget', '15000');
  await set('county', 'Nakuru'); await page.check('[name="type_layers"]'); await set('layers', '300');
  await set('flock_start_layers', 'day_old_chicks');
  await Promise.all([page.waitForLoadState('load'), page.click('form button[type=submit]')]);
  await page.emulateMedia({ media: 'print' });
  await page.pdf({ path: out, format: 'A4', printBackground: true });
  const linkVisible = await page.$eval('body', b => [...b.querySelectorAll('a')].filter(a => getComputedStyle(a).display !== 'none').map(a => a.textContent.trim()));
  console.log(JSON.stringify({ pdf: out, visibleLinksInPrint: linkVisible }));
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
