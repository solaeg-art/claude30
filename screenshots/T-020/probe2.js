const { chromium, firefox } = require('playwright');
(async () => {
  const base = process.argv[2];
  for (const [n, t] of [['chromium', chromium], ['firefox', firefox]]) {
    const b = await t.launch(); const out = [];
    for (const w of [320,360,420,421,428,430,440,450,460,471,472,479,480,600]) {
      const p = await b.newPage({ viewport: { width: w, height: 800 } });
      await p.goto(base + '/');
      const r = await p.evaluate(() => { const s = document.querySelector('.lp-top .btn').getBoundingClientRect(); return [document.documentElement.scrollWidth, Math.round(s.right)]; });
      out.push(`${w}:${r[0]}/${r[1]}`);
      if (n === 'chromium' && w === 430) await p.screenshot({ path: '/tmp/claude-0/s/258303653202/scratchpad/front-430-fit.png' });
      await p.close();
    }
    console.log(n, out.join(' ')); await b.close();
  }
})();
