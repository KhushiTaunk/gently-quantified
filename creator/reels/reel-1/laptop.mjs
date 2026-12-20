// Captures the desktop GQ hero (1440x900, scroll 0) while a cursor taps the floating squares onto the scale.
// usage: node laptop.mjs <outDir> [N=168]   frame n = n/30 s; taps start at TAP0 s
import { launch } from './cdp.mjs';
import { writeFileSync, mkdirSync } from 'node:fs';
const OUT = process.argv[2], N = +(process.argv[3] || 168), FPS = 30, W = 1440, H = 900, DSF = 1;
const TAP0 = +(process.env.TAP0 || 2.05), GAP = +(process.env.GAP || 0.42), ORDER = [3, 0, 5, 2, 7, 1, 4, 6];
mkdirSync(OUT, { recursive: true });
const c = await launch({ width: W, height: H, port: 9415 });
await c.send('Page.enable'); await c.send('Runtime.enable');
await c.send('Emulation.setDeviceMetricsOverride', { width: W, height: H, deviceScaleFactor: DSF, mobile: false });
const loaded = c.once('Page.loadEventFired');
await c.send('Page.navigate', { url: 'http://127.0.0.1:8791/index.html' }); await loaded;
await c.ev('document.fonts.ready.then(()=>1)', true);
await new Promise(r => setTimeout(r, 3500));
await c.ev(`(()=>{scrollTo(0,0);const d=document.createElement('div');d.id='gqcur';
 d.innerHTML='<svg width="30" height="40" viewBox="0 0 30 40"><path d="M3 2 L3 31 L10 24.5 L15 36 L20.5 33.6 L15.6 22.4 L25 22.4 Z" fill="#1d1b19" stroke="#fff" stroke-width="2.2" stroke-linejoin="round"/></svg>';
 d.style.cssText='position:fixed;left:0;top:0;z-index:99999;pointer-events:none;transform-origin:3px 2px;filter:drop-shadow(0 2px 3px rgba(0,0,0,.35));opacity:0';
 document.body.appendChild(d);
 window.__cur=(x,y,s,o)=>{d.style.transform='translate('+(x-3)+'px,'+(y-2)+'px) scale('+s+')';d.style.opacity=o};
 window.__toys=()=>[...document.querySelectorAll('#htoys .toy')].map(e=>{const r=e.querySelector('rect:nth-of-type(3)')||e;const b=e.querySelector('.tbob').getBoundingClientRect();return [b.left+b.width/2,b.top+b.height/2-4]});
 window.__tap=i=>{const e=document.querySelectorAll('#htoys .toy')[i];e.dispatchEvent(new MouseEvent('click',{bubbles:true}));return 1};
 return 1})()`);
await c.send('Emulation.setVirtualTimePolicy', { policy: 'pause' });
const guard = (pr, what) => Promise.race([pr, new Promise((_, rej) => setTimeout(() => rej(new Error('stalled: ' + what)), 20000))]);
const advance = async ms => { const done = c.once('Emulation.virtualTimeBudgetExpired'); await guard(c.send('Emulation.setVirtualTimePolicy', { policy: 'advance', budget: ms }), 'advance'); await guard(done, 'budget'); };
process.on('unhandledRejection', e => { console.log('FAIL', e.message); c.close(); process.exit(3); });
await advance(600);
const ease = u => { u = Math.max(0, Math.min(1, u)); return u * u * (3 - 2 * u); };
let P = await c.ev('__toys()'); const start = [W * 0.86, H * 0.80];
// cursor waypoints: arrive at toy k at time TAP0 + k*GAP; leave to rest after the last
const tapT = ORDER.map((_, k) => TAP0 + k * GAP), tapped = new Set();
const pos = t => {
  if (t < TAP0 - 0.6) return [...start, 1, ease((t - (TAP0 - 1.1)) / 0.3)];
  let a = start, ta = TAP0 - 0.6, b, tb;
  for (let k = 0; k < ORDER.length; k++) { if (t <= tapT[k]) { b = P[ORDER[k]]; tb = tapT[k]; if (k) { a = P[ORDER[k - 1]]; ta = tapT[k - 1] + 0.08; } break; } }
  if (!b) { a = P[ORDER.at(-1)]; ta = tapT.at(-1) + 0.1; b = [W * 0.93, H * 0.66]; tb = ta + 0.6; }
  const u = ease((t - ta) / (tb - ta)), x = a[0] + (b[0] - a[0]) * u, y = a[1] + (b[1] - a[1]) * u;
  const press = Math.min(...tapT.map(tt => Math.abs(t - tt))) < 0.06 ? 0.84 : 1;
  return [x, y, press, 1];
};
for (let n = 0; n < N; n++) {
  const t = n / FPS;
  for (let k = 0; k < ORDER.length; k++) if (!tapped.has(k) && t >= tapT[k]) { tapped.add(k); await c.ev(`__tap(${ORDER[k]})`); }
  if (!tapped.size) P = await c.ev('__toys()'); // follow the bobbing until the first tap
  const [x, y, s, o] = pos(t); await c.ev(`__cur(${x.toFixed(1)},${y.toFixed(1)},${s},${o.toFixed(3)});1`);
  await advance(1000 / FPS);
  const sh = await guard(c.send('Page.captureScreenshot', { format: 'jpeg', quality: 92 }), 'shot');
  writeFileSync(`${OUT}/f${String(n).padStart(4, '0')}.jpg`, Buffer.from(sh.data, 'base64'));
}
console.log('laptop done', N); c.close(); process.exit(0);
