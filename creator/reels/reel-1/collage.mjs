// Opening clothesline: nine visuals pegged on three strings, drawn in and dropped row by row. usage: node collage.mjs <outDir> <frames>
import { launch } from './cdp.mjs';
import { writeFileSync, mkdirSync } from 'node:fs';
const OUT = process.argv[2], N = +process.argv[3], FPS = 30; mkdirSync(OUT, { recursive: true });
const cards = [['04-flowers.png', -2.2], ['15-suns.png', 1.6], ['13-jenga.png', -1.2], ['05-radial-clock.png', 1.4], ['16-work-gave-back.png', -1.8], ['11-dna.png', 2.0], ['12-kites.png', -1.4], ['08-faces.png', 1.8], ['hex.jpg', -2.0]];
const ROWS = [40, 304, 568], COLS = [214, 540, 866], CW = 222;
const peg = `<svg class="peg" viewBox="0 0 30 64" width="26" height="56"><g filter="url(#wob)" stroke="#6E4A2A" stroke-width="2" stroke-linejoin="round">
 <rect x="4" y="2" width="10" height="60" rx="3" fill="#C99561"/><rect x="16" y="2" width="10" height="60" rx="3" fill="#B98552"/>
 <path d="M7 10 v14 M19 12 v12 M8 40 v14 M20 42 v12" stroke="#A8784A" stroke-width="1.3"/></g><circle cx="15" cy="30" r="5" fill="none" stroke="#8C8C8C" stroke-width="2.4"/></svg>`;
let html = `<!doctype html><html><head><meta charset="utf-8"><style>html,body{margin:0;width:1080px;height:840px;background:#fff;overflow:hidden}
.row{position:absolute;left:0;width:1080px;height:40px}.row svg.str{position:absolute;left:0;top:0;overflow:visible}
.str path{fill:none;stroke:#D9503F;stroke-width:3.2;stroke-linecap:round;stroke-dasharray:1200;stroke-dashoffset:1200;animation:draw .7s ease-out forwards}
.card{position:absolute;width:${CW}px;height:${CW}px;background:#fff;box-shadow:0 2px 3px rgba(42,38,34,.14),0 8px 18px rgba(42,38,34,.14);transform-origin:50% -10px;opacity:0;
 animation:drop .55s cubic-bezier(.2,.9,.3,1.25) forwards, sway 3.2s ease-in-out infinite alternate}
.card img{position:absolute;inset:10px;width:${CW - 20}px;height:${CW - 20}px;object-fit:contain}
.card .peg{position:absolute;left:${CW / 2 - 13}px;top:-30px}
@keyframes draw{to{stroke-dashoffset:0}}
@keyframes drop{0%{opacity:0;translate:0 -46px}35%{opacity:1}100%{opacity:1;translate:0 0}}
@keyframes sway{from{rotate:calc(var(--r) - .6deg)}to{rotate:calc(var(--r) + .6deg)}}
</style></head><body><svg width="0" height="0" style="position:absolute"><filter id="wob"><feTurbulence type="fractalNoise" baseFrequency=".06" numOctaves="2" seed="3"/><feDisplacementMap in="SourceGraphic" scale="2.2"/></filter></svg>`;
ROWS.forEach((y, r) => { const d = r * 0.42;
  html += `<div class="row" style="top:${y}px"><svg class="str" width="1080" height="40"><path style="animation-delay:${d}s" d="M-10 8 C 200 ${20 + r}, 380 ${22 - r}, 540 ${19 + r} S 900 ${21 - r} 1090 7"/></svg></div>`;
  COLS.forEach((x, c) => { const [img, rot] = cards[r * 3 + c], dl = d + 0.28 + c * 0.11;
    html += `<div class="card" style="left:${x - CW / 2}px;top:${y + 26}px;--r:${rot}deg;rotate:${rot}deg;animation-delay:${dl}s, ${dl + 0.55}s"><img src="${img}">${peg}</div>`; }); });
html += `</body></html>`;
writeFileSync('collage/index.html', html);
const c = await launch({ width: 1080, height: 840, port: 9395 });
await c.send('Page.enable'); await c.send('Runtime.enable');
await c.send('Emulation.setDeviceMetricsOverride', { width: 1080, height: 840, deviceScaleFactor: 1, mobile: false });
await c.send('Emulation.setVirtualTimePolicy', { policy: 'pause' });
const loaded = c.once('Page.loadEventFired'); await c.send('Page.navigate', { url: 'file://' + process.cwd() + '/collage/index.html' });
const adv = async ms => { const d = c.once('Emulation.virtualTimeBudgetExpired'); await c.send('Emulation.setVirtualTimePolicy', { policy: 'advance', budget: ms }); await d; };
await adv(50); await loaded; await c.ev(`Promise.all([...document.images].map(i=>i.decode()))`, true).catch(() => 0);
await c.ev(`document.getAnimations().forEach(a=>{a.currentTime=0});1`);
for (let n = 0; n < N; n++) { await c.ev(`document.getAnimations().forEach(a=>{a.pause();a.currentTime=${(n * 1000 / FPS).toFixed(2)}});1`);
  const s = await c.send('Page.captureScreenshot', { format: 'jpeg', quality: 93 }); writeFileSync(`${OUT}/f${String(n).padStart(4, '0')}.jpg`, Buffer.from(s.data, 'base64')); }
c.close(); console.log('done', N);
