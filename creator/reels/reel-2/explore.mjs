// usage: node explore.mjs <W> <H> <outDir>
import { launch } from './cdp.mjs';
import { writeFileSync, mkdirSync } from 'node:fs';
const W = +process.argv[2], H = +process.argv[3], OUT = process.argv[4]; mkdirSync(OUT, { recursive: true });
const c = await launch({ width: W, height: H, port: 9421 });
await c.send('Page.enable'); await c.send('Runtime.enable');
await c.send('Emulation.setDeviceMetricsOverride', { width: W, height: H, deviceScaleFactor: 1, mobile: false });
const loaded = c.once('Page.loadEventFired');
await c.send('Page.navigate', { url: 'http://127.0.0.1:8791/index.html' }); await loaded;
await c.ev('document.fonts.ready.then(()=>1)', true);
await new Promise(r => setTimeout(r, 4000));
const M = await c.ev(`(()=>{const T=s=>{const e=document.querySelector(s);const r=e.getBoundingClientRect();return {top:Math.round(r.top+scrollY),h:Math.round(r.height)}};
 return {ih:innerHeight,doc:document.documentElement.scrollHeight,hero:T('#hero'),c1:T('#c1'),c1h:T('#c1 h2'),c2:T('#c2'),c3:T('#c3'),c4:T('#c4'),c4h:T('#c4 h2'),c4b:T('#c4b'),c5:T('#c5'),c6:T('#c6'),next:T('#next'),rail:getComputedStyle(document.querySelector('.rail')||document.body).display}})()`);
console.log(JSON.stringify(M));
const S = { hero0: 0, hero2: M.hero.top + .178 * (M.hero.h - M.ih), hero5: M.hero.top + .5 * (M.hero.h - M.ih), hero8: M.hero.top + .86 * (M.hero.h - M.ih), hero9: M.hero.top + .918 * (M.hero.h - M.ih),
  c1: M.c1h.top - 190, c2a: M.c2.top, c2f: M.c2.top + 5 / 13 * (M.c2.h - M.ih), c3a: M.c3.top + .2 * (M.c3.h - M.ih), c3c: M.c3.top + .9 * (M.c3.h - M.ih), c4: M.c4h.top - 70, c4b: M.c4b.top + .5 * (M.c4b.h - M.ih), c5: M.c5.top + .5 * (M.c5.h - M.ih), c6: M.next.top - 150 };
for (const [k, y] of Object.entries(S)) { await c.ev(`scrollTo(0,${Math.round(y)});dispatchEvent(new Event('scroll'));1`); await new Promise(r => setTimeout(r, 1300));
  const s = await c.send('Page.captureScreenshot', { format: 'jpeg', quality: 88 }); writeFileSync(`${OUT}/${k}.jpg`, Buffer.from(s.data, 'base64')); }
c.close(); process.exit(0);
