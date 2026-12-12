const { chromium } = require('playwright');
const BASE = 'http://127.0.0.1:8000';
const OUT = '/home/user/claude30/docs/previews/colours/';

const common = `
body{font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
main{padding:0 1rem 2rem}
h1{font-size:1.45rem;margin:1rem 0 0.6rem}
input,select{border-radius:8px;border:1px solid var(--line);background:#fff;font-size:1rem}
input:focus,select:focus{outline:3px solid var(--soft);border-color:var(--brand)}
.bird{border-radius:12px}
button{border:0;border-radius:10px;font-size:1.05rem;font-weight:bold;cursor:pointer}
.note,p.note,.reason{border-radius:10px}
.top{border-radius:12px}
.flag{border-radius:6px}
`;
const A = `:root{--bg:#f4f6f2;--surface:#fff;--brand:#2e7d4f;--soft:#e3f1e8;--line:#cfd8cf;--ink:#18211b;--muted:#5c6860;--warn:#9a5b0b;--warn-soft:#fbefdc;--bad:#a8322a;--bad-soft:#fbe6e3}
body{background:var(--bg);color:var(--ink)}
main{background:var(--surface);box-shadow:0 1px 2px rgba(20,40,25,.06),0 2px 8px rgba(20,40,25,.05);border-radius:0 0 14px 14px}
h1{color:var(--brand)} h2{color:var(--brand);border-bottom:2px solid var(--soft);padding-bottom:0.2rem}
a,a.lang{color:var(--brand)}
.bird{background:var(--soft);border:1px solid #b9dcc5}
.hint,.small{color:var(--muted)}
button{background:var(--brand);color:#fff}
.note,p.note,.reason{background:var(--warn-soft);border:1px solid #e6c58f}
.top{background:var(--bad-soft);border:2px solid var(--bad)}
.flag{background:var(--warn-soft);border:1px solid var(--warn)}
` + common;
const B = `:root{--bg:#fbf6ec;--surface:#fffdf8;--brand:#3d6b2f;--soft:#eef4e0;--line:#d9cdb4;--ink:#2b2418;--muted:#6e6150;--sun:#e0a526;--sun-soft:#fdf1d3;--earth:#8a5a2a;--bad:#a8322a;--bad-soft:#fbe6e3}
body{background:var(--bg);color:var(--ink)}
main{background:var(--surface);border-top:6px solid var(--sun);box-shadow:0 2px 10px rgba(80,60,20,.08);border-radius:0 0 14px 14px}
h1{color:var(--brand)} h2{color:var(--earth);border-bottom:2px solid var(--sun-soft);padding-bottom:0.2rem}
a,a.lang{color:var(--brand)}
.bird{background:var(--soft);border:1px solid #c9d9a8}
.hint,.small{color:var(--muted)}
button{background:var(--sun);color:#2b2418}
.note,p.note,.reason{background:var(--sun-soft);border:1px solid #ecc874}
.top{background:var(--bad-soft);border:2px solid var(--bad)}
.flag{background:var(--sun-soft);border:1px solid var(--earth)}
` + common;

(async () => {
  const fs = require('fs'); fs.mkdirSync(OUT, { recursive: true });
  const browser = await chromium.launch();
  for (const [name, css] of [['A-site-green', A], ['B-warm-farm', B]]) {
    const ctx = await browser.newContext({ viewport: { width: 400, height: 860 }, deviceScaleFactor: 2 });
    const page = await ctx.newPage();
    await page.goto(BASE + '/planner/en/');
    await page.addStyleTag({ content: css });
    await page.screenshot({ path: OUT + name + '-form.png' });
    // money-short plan (shows the top box and notes)
    await page.selectOption('#id_unit', 'metres');
    await page.fill('#id_length', '15'); await page.fill('#id_width', '10'); await page.fill('#id_budget', '20000');
    await page.selectOption('#id_county', 'Nakuru');
    await page.check('#id_type_layers'); await page.fill('#id_layers', '100');
    await page.selectOption('#id_flock_start_layers', 'ready_to_lay');
    await page.selectOption('#id_water_source', 'borehole'); await page.selectOption('#id_power', 'solar');
    await page.selectOption('#id_warmth', 'warm'); await page.selectOption('#id_ground', 'flat_dry');
    await page.selectOption('#id_experience', 'first_time');
    await Promise.all([page.waitForNavigation({ timeout: 200000 }), page.click('button')]);
    await page.addStyleTag({ content: css });
    await page.screenshot({ path: OUT + name + '-plan.png' });
    await ctx.close();
  }
  await browser.close();
  console.log('done');
})();
