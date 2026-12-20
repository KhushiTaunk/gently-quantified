// Captures the original October roller coaster for the hook. usage: node ride.mjs <outDir> [step=1] [n=212]
import { launch } from './cdp.mjs';
import { writeFileSync, mkdirSync } from 'node:fs';
import { resolve } from 'node:path';
const OUT = process.argv[2] || 'frames/ride', STEP = +(process.argv[3] || 1), N = +(process.argv[4] || 212), PW = 1080, PH = 1040, FPS = 30;
mkdirSync(OUT, { recursive: true });
const W = 1200, H = 1500;
const c = await launch({ width: W, height: H, port: 9371 });
await c.send('Page.enable'); await c.send('Runtime.enable');
await c.send('Emulation.setDeviceMetricsOverride', { width: W, height: H, deviceScaleFactor: 1, mobile: false });
const loaded = c.once('Page.loadEventFired');
await c.send('Page.navigate', { url: 'file://' + resolve('../../october-ride/index.html') }); await loaded;
await c.ev('document.fonts.ready.then(()=>1)', true);
await new Promise(r => setTimeout(r, 2500));
const G = await c.ev(`(()=>{const s=document.createElement('style');s.textContent='.reveal{display:none!important}#gist{display:none!important}html{scroll-behavior:auto!important}'+(${JSON.stringify(process.env.RIDE_CSS || '')});document.head.appendChild(s);
 const svg=document.getElementById('ride'),tIn=document.getElementById('t');
 window.__car=[...svg.querySelectorAll('g')].find(g=>/translate\\(0,-17\\)/.test(g.getAttribute('transform')||''));
 window.__needle=[...svg.querySelectorAll('line')].find(l=>l.getAttribute('stroke-dasharray')==='3 4');
 window.__set=t=>{tIn.value=t;tIn.dispatchEvent(new Event('input',{bubbles:true}))};
 const xs=[],ys=[],nx=[];for(let i=0;i<=6198;i++){const t=1+i*0.005;__set(t);const m=/translate\\(([-\\d.]+),([-\\d.]+)\\)/.exec(__car.getAttribute('transform'));xs.push(+m[1]);ys.push(+m[2]);nx.push(+__needle.getAttribute('x1'))}
 __set(1);scrollTo(0,0);
 const R=e=>{const r=e.getBoundingClientRect();return {x:r.left+scrollX,y:r.top+scrollY,w:r.width,h:r.height}};
 return {xs,ys,nx,svg:R(svg),stage:R(document.querySelector('.stage')),h1:R(document.querySelector('h1')),vb:svg.getAttribute('viewBox'),doc:document.documentElement.scrollHeight,
   kids:[...document.querySelector('.wrap').children].map(e=>e.tagName+'.'+e.className+' '+Math.round(R(e).y)+' '+Math.round(R(e).h))}})()`);
console.log(JSON.stringify({ svg: G.svg, stage: G.stage, h1: G.h1, vb: G.vb, doc: G.doc, kids: G.kids }));
// constant speed along the track
const cum = [0]; for (let i = 1; i < G.xs.length; i++) cum.push(cum[i - 1] + Math.hypot(G.xs[i] - G.xs[i - 1], G.ys[i] - G.ys[i - 1]));
const L = cum[cum.length - 1];
const idxAt = s => { let lo = 0, hi = cum.length - 1; while (lo < hi) { const m = (lo + hi) >> 1; if (cum[m] < s) lo = m + 1; else hi = m; } return lo; };
const k = G.svg.w / 1180, ease = u => u < 0 ? 0 : u > 1 ? 1 : u * u * u * (u * (6 * u - 15) + 10);
const RIDE_END = 6.75, Z0 = +(process.env.Z0 || 3.55), Z1 = +(process.env.Z1 || 4.75);
// close-up window and wide window, in page CSS px
const cw = 0.40 * G.svg.w, ch = cw * PH / PW, cy = G.svg.y + (+(process.env.CY || 228)) * k;
const ww = G.stage.w + 40, wh = ww * PH / PW, wx = G.stage.x - 20 + ww / 2, wy = (G.h1.y - 26) + wh / 2;
for (let f = 0; f < N; f += STEP) { const time = f / FPS;
  const s = Math.min(1, (time + 0.35) / (RIDE_END + 0.35)) * L, i = idxAt(s), t = 1 + i * 0.005;
  await c.ev(`__set(${t});1`);
  const nxCss = G.svg.x + G.nx[i] * k, z = ease((time - Z0) / (Z1 - Z0));
  let ccx = nxCss + cw * 0.12; ccx = Math.max(G.svg.x + cw / 2 - 8, Math.min(G.svg.x + G.svg.w - cw / 2 + 8, ccx));
  const w = Math.exp(Math.log(cw) * (1 - z) + Math.log(ww) * z), h = w * PH / PW, x = ccx * (1 - z) + wx * z - w / 2, y = (cy * (1 - z) + wy * z) - h / 2;
  const shot = await c.send('Page.captureScreenshot', { format: 'jpeg', quality: 93, captureBeyondViewport: true, clip: { x, y, width: w, height: h, scale: PW / w } });
  writeFileSync(`${OUT}/f${String(f).padStart(4, '0')}.jpg`, Buffer.from(shot.data, 'base64')); }
c.close(); console.log('done', N);
