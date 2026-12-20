// Captures the Gently Quantified site for the top panel. usage: node site.mjs sun|hero <outDir> [step=1]
import { launch } from './cdp.mjs';
import { writeFileSync, mkdirSync } from 'node:fs';
const MODE = process.argv[2], OUT = process.argv[3], STEP = +(process.argv[4] || 1), FROM = +(process.argv[5] || 0), FPS = 30;
const W = 664, H = 640, DSF = 1080 / 664;
mkdirSync(OUT, { recursive: true });
const c = await launch({ width: W, height: H, port: MODE === 'sun' ? 9391 : 9392 });
await c.send('Page.enable'); await c.send('Runtime.enable');
await c.send('Emulation.setDeviceMetricsOverride', { width: W, height: H, deviceScaleFactor: DSF, mobile: true });
const loaded = c.once('Page.loadEventFired');
await c.send('Page.navigate', { url: 'http://127.0.0.1:8791/index.html' }); await loaded;
await c.ev('document.fonts.ready.then(()=>1)', true);
await c.ev(`(async()=>{document.querySelectorAll('img').forEach(i=>{i.loading='eager'});await Promise.all([...document.images].filter(i=>i.getAttribute('src')).map(i=>i.decode().catch(()=>0)));return 1})()`, true);
await new Promise(r => setTimeout(r, 5000));
await c.ev(`(()=>{const s=document.createElement('style');s.textContent='html{scroll-behavior:auto!important}.prog{display:none!important}'+
 '#gqtouch{position:fixed;left:0;top:0;z-index:99999;pointer-events:none;width:34px;height:34px;margin:-17px 0 0 -17px;border-radius:50%;background:rgba(42,38,34,.20);border:2px solid rgba(42,38,34,.55);opacity:0;transition:opacity .12s}#gqtouch.on{opacity:1}';
 document.head.appendChild(s);const d=document.createElement('div');d.id='gqtouch';document.body.appendChild(d);
 window.__touch=(x,y,on)=>{d.style.transform='translate('+x+'px,'+y+'px)';d.classList.toggle('on',!!on)};
 window.__ray=(i,v)=>{const e=document.getElementById('ray'+i);e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}));const r=e.getBoundingClientRect();return [r.left+8+(r.width-16)*v/100,r.top+r.height/2]};
 scrollTo(0,0);return 1})()`);
const M = await c.ev(`(()=>{const T=s=>{const e=document.querySelector(s);if(!e)return null;const r=e.getBoundingClientRect();return {top:r.top+scrollY,h:r.height}};
 return {ih:innerHeight,doc:document.documentElement.scrollHeight,hero:T('#hero'),c4h:T('#c4 h2'),sun:T('#sun'),read:T('#sunread'),ray0:T('#ray0')}})()`);
console.log(JSON.stringify(M));
const ease = u => { u = Math.max(0, Math.min(1, u)); return u * u * u * (u * (6 * u - 15) + 10); };
const snap = y => Math.round(y * DSF) / DSF;
await c.send('Emulation.setVirtualTimePolicy', { policy: 'pause' });
const guard = (pr, what) => Promise.race([pr, new Promise((_, rej) => setTimeout(() => rej(new Error('stalled: ' + what)), 20000))]);
const advance = async ms => { const done = c.once('Emulation.virtualTimeBudgetExpired'); await guard(c.send('Emulation.setVirtualTimePolicy', { policy: 'advance', budget: ms }), 'advance'); await guard(done, 'budget'); };
process.on('unhandledRejection', e => { console.log('FAIL', e.message); c.close(); process.exit(3); });
const shot = async (n, cam) => { const o = { format: 'jpeg', quality: 93 }; if (cam && cam.z > 1.001) { const sy = await c.ev('scrollY'), w = W / cam.z, h = H / cam.z; const x = Math.max(0, Math.min(W - w, cam.cx - w / 2)), y = Math.max(0, Math.min(H - h, cam.cy - h / 2)); o.clip = { x, y: sy + y, width: w, height: h, scale: cam.z * 1 }; }
  const s = await guard(c.send('Page.captureScreenshot', o), 'shot ' + n); writeFileSync(`${OUT}/f${String(n).padStart(4, '0')}.jpg`, Buffer.from(s.data, 'base64')); };
const scroll = y => c.ev(`scrollTo(0,${snap(y).toFixed(2)});dispatchEvent(new Event('scroll'));1`);
if (MODE === 'sun') {
  // reel-local seconds; the segment starts at source 52.55
  const S = 52.55, yA = M.c4h.top - 54, yB = M.read.top - 8, N = 276;
  const START = 18, RAISE = [[57.20, 0, 95], [58.44, 4, 90], [59.27, 2, 100], [60.15, 3, 92], [60.68, 1, 96]].map(k => ({ t: k[0] - S - 0.10, i: k[1], v: k[2], d: 0.55 }));
  for (let i = 0; i < 5; i++) await c.ev(`__ray(${i},${START});1`);
  await scroll(yA); await advance(1200);
  for (let n = Math.max(0, FROM - 45); n < N; n++) { const t = n / FPS;
    await scroll(yA + (yB - yA) * ease((t - 2.55) / 1.35));
    let touch = null;
    for (const k of RAISE) { if (t < k.t - 0.25) continue; const u = ease((t - k.t) / k.d), v = START + (k.v - START) * u; const p = await c.ev(`__ray(${k.i},${v.toFixed(2)})`); if (t <= k.t + k.d + 0.12) touch = p; }
    await c.ev(touch ? `__touch(${touch[0]},${touch[1]},1);1` : `__touch(0,0,0);1`);
    await advance(1000 / FPS); if (n % STEP === 0 && n >= FROM) await shot(n, { z: 1 + 0.14 * ease((t - 2.55) / 1.35), cx: 0, cy: 0 }); }
} else {
  const N = 195, span = M.hero.h - M.ih, KF = [[0, 0], [0.75, 0], [1.85, 0.585], [4.55, 0.925], [5.25, 1.0], [6.6, 1.0]];
  const P = t => { for (let i = 1; i < KF.length; i++) if (t <= KF[i][0]) { const a = KF[i - 1], b = KF[i]; const u = (t - a[0]) / (b[0] - a[0]); return a[1] + (b[1] - a[1]) * (i === 2 ? ease(u) : i === 3 ? u : ease(u)); } return 1; };
  await scroll(0); await advance(2500);
  for (let n = 0; n < N; n++) { const t = n / FPS; await scroll(M.hero.top + P(t) * span); await advance(1000 / FPS); const zz = ease((t - 1.75) / 0.6) * (1 - ease((t - 4.25) / 0.7)); if (n % STEP === 0 && n >= FROM) await shot(n, { z: 1 + 0.62 * zz, cx: 333, cy: 400 }); }
}
c.close(); console.log('done', MODE);
