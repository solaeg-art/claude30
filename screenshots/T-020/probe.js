const { chromium } = require('playwright');
(async () => {
  const base = process.argv[2];
  const b = await chromium.launch();
  const css = `@media (max-width:420px){ .brand{font-size:.8rem !important} .lp-top nav{gap:.5rem !important} .lp-top nav a{font-size:.8rem !important} }`;
  for (const w of [320, 360, 420]) {
    for (const fit of [false, true]) {
      const p = await b.newPage({ viewport: { width: w, height: 800 } });
      await p.goto(base + '/');
      if (fit) await p.addStyleTag({ content: css });
      const r = await p.evaluate(() => {
        const q = s => { const e = document.querySelector(s); return e ? Math.round(e.getBoundingClientRect().width) : null; };
        const small = document.querySelector('.brand small');
        return { scroll: document.documentElement.scrollWidth, brand: q('.brand'), nav: q('.lp-top nav'),
                 smallShown: small ? getComputedStyle(small).display : 'none-el' };
      });
      console.log(w, fit ? 'fit' : 'now', JSON.stringify(r));
      if (fit && w === 320) await p.screenshot({ path: 'probe-320-fit.png' });
      await p.close();
    }
  }
  await b.close();
})();
