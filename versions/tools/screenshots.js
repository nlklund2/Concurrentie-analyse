// gebruik: node shot.js v1 [--dump]
const { chromium } = require('playwright');
const path = require('path');
const v = process.argv[2], dump = process.argv.includes('--dump');
const dir = path.join(__dirname, '..', v);
const url = 'file://' + path.join(dir, 'index.html');
(async () => {
  const b = await chromium.launch();
  for (const [name, vp, scheme, dsf] of [['desktop', {width:1440,height:900}, 'light', 1], ['mobiel', {width:390,height:844}, 'light', 1], ['desktop-donker', {width:1440,height:900}, 'dark', 1]]) {
    const ctx = await b.newContext({ viewport: vp, colorScheme: scheme, deviceScaleFactor: dsf });
    const p = await ctx.newPage();
    const errs = [];
    p.on('console', m => { if (['error','warning'].includes(m.type())) errs.push(m.type()+': '+m.text()); });
    p.on('pageerror', e => errs.push('pageerror: ' + e.message));
    p.on('requestfailed', r => errs.push('reqfailed: ' + r.url()));
    const t0 = Date.now();
    await p.goto(url); await p.waitForSelector('#acties article, #acties .empty');
    const ms = Date.now() - t0;
    const hs = await p.evaluate(() => document.documentElement.scrollWidth > innerWidth);
    const kpiBottom = await p.evaluate(() => Math.round(document.querySelector('#acties').getBoundingClientRect().bottom));
    console.log(name, 'load', ms+'ms', 'errors', errs.length, errs.slice(0,5), 'hscroll', hs, 'actiesBottom', kpiBottom);
    await p.screenshot({ path: path.join(dir, `screenshot-${name}.png`), fullPage: true });
    await p.screenshot({ path: path.join(require('os').tmpdir(), `${v}-${name}-fold.png`) });
    if (dump && name === 'desktop') {
      console.log(await p.evaluate(() => ['verdict-h','feiten','acties','waarom','kpis','kpi-src','sig-h','sig-tbl','heat-h','lad-h','tr1-h','tr2-h','eta-h','expl-h','vt-h'].map(i => i+': '+(document.getElementById(i)||{innerText:'(n.v.t.)'}).innerText.replace(/\n+/g,' | ')).join('\n\n')));
    }
    await ctx.close();
  }
  await b.close();
})();
