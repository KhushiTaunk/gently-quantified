// Captures the Gently Quantified site as 1080x700 frames for the top panel. usage: node site3.mjs ride|sun|hero <outDir> [step=1] [from=0]
import { launch } from './cdp.mjs';
import { writeFileSync, mkdirSync } from 'node:fs';
const MODE = process.argv[2], OUT = process.argv[3], STEP = +(process.argv[4] || 1), FROM = +(process.argv[5] || 0), FPS = 30, OW = 1080, OH = +(process.env.OH || 840);
const CFG = { ride: { W: 1100, H: 1000, mobile: false, N: 104 }, sun: { W: 700, H: 760, mobile: true, N: 276 }, hero: { W: 816, H: 900, mobile: true, N: 195 } }[MODE];
const { W, H } = CFG; mkdirSync(OUT, { recursive: true });
const c = await launch({ width: W, height: H, port: { ride: 9411, sun: 9412, hero: 9413 }[MODE] });
await c.send('Page.enable'); await c.send('Runtime.enable');
const DSF = MODE === 'ride' ? 2 : MODE === 'sun' ? 1.65 : 1.4;
await c.send('Emulation.setDeviceMetricsOverride', { width: W, height: H, deviceScaleFactor: DSF, mobile: CFG.mobile });
const loaded = c.once('Page.loadEventFired');
await c.send('Page.navigate', { url: 'http://127.0.0.1:8791/index.html' }); await loaded;
await c.ev('document.fonts.ready.then(()=>1)', true);
await new Promise(r => setTimeout(r, 4000));
await c.ev(`(()=>{const s=document.createElement('style');s.textContent='html{scroll-behavior:auto!important}.prog,.rail{display:none!important}'+
 '#c5 .ride-head,#c5 .ridefoot{visibility:hidden!important}'+
 '#gqtouch{position:fixed;left:0;top:0;z-index:99999;pointer-events:none;width:34px;height:34px;margin:-17px 0 0 -17px;border-radius:50%;background:rgba(42,38,34,.20);border:2px solid rgba(42,38,34,.55);opacity:0}#gqtouch.on{opacity:1}';
 document.head.appendChild(s);const d=document.createElement('div');d.id='gqtouch';document.body.appendChild(d);
 window.__touch=(x,y,on)=>{d.style.transform='translate('+x+'px,'+y+'px)';d.classList.toggle('on',!!on)};
 window.__ray=(i,v)=>{const e=document.getElementById('ray'+i);e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}));const r=e.getBoundingClientRect();return [r.left+8+(r.width-16)*v/100,r.top+r.height/2]};
 window.__box=s=>{const r=document.querySelector(s).getBoundingClientRect();return [r.left,r.top,r.width,r.height]};
 if(${JSON.stringify(MODE)}==='ride'){document.getElementById('ride').setAttribute('viewBox','0 0 1180 442');const k=document.getElementById('ridecap');if(k)k.style.visibility='hidden'}
 if(${JSON.stringify(MODE)}==='hero'){const t=document.createElement('style');t.textContent='#hhi,#stage .tnote{display:none!important}.hero .step{visibility:hidden!important}';document.head.appendChild(t);document.getElementById('stage').setAttribute('viewBox',${JSON.stringify(process.env.VB||'0 -70 600 730')})}
 scrollTo(0,0);return 1})()`);
const M = await c.ev(`(()=>{const T=s=>{const e=document.querySelector(s);const r=e.getBoundingClientRect();return {top:r.top+scrollY,h:r.height}};return {ih:innerHeight,c5:T('#c5'),hero:T('#hero'),sun:T('#sun'),sliders:T('#sliders')}})()`);
const ease = u => { u = Math.max(0, Math.min(1, u)); return u * u * u * (u * (6 * u - 15) + 10); };
await c.send('Emulation.setVirtualTimePolicy', { policy: 'pause' });
const guard = (pr, what) => Promise.race([pr, new Promise((_, rej) => setTimeout(() => rej(new Error('stalled: ' + what)), 20000))]);
const advance = async ms => { const done = c.once('Emulation.virtualTimeBudgetExpired'); await guard(c.send('Emulation.setVirtualTimePolicy', { policy: 'advance', budget: ms }), 'advance'); await guard(done, 'budget'); };
process.on('unhandledRejection', e => { console.log('FAIL', e.message); c.close(); process.exit(3); });
const scroll = y => c.ev(`scrollTo(0,${(Math.round(y * DSF) / DSF).toFixed(2)});dispatchEvent(new Event('scroll'));1`);
// clip: a 1080x700-shaped window centred on (cx,cy) in viewport coords, w css wide
const shot = async (n, cx, cy, w) => { const h = w * OH / OW, sy = await c.ev('scrollY');
  const s = await guard(c.send('Page.captureScreenshot', { format: 'jpeg', quality: 93, clip: { x: cx - w / 2, y: sy + cy - h / 2, width: w, height: h, scale: OW / w / DSF } }), 'shot ' + n);
  writeFileSync(`${OUT}/f${String(n).padStart(4, '0')}.jpg`, Buffer.from(s.data, 'base64')); };
if (MODE === 'ride') {
  const span = M.c5.h - M.ih, Y = q => M.c5.top + (0.03 + 0.92 * q) * span, RT = +(process.env.RT || 2.9), cart = [];
  await scroll(Y(0)); await advance(1500);
  for (let n = 0; n < CFG.N; n++) { const t = n / FPS, Q0 = +(process.env.Q0 || 0.03), q = Q0 + (1 - Q0) * (u => u < 1 ? 1 - Math.pow(1 - u, 1.3) : 1)(Math.min(1, t / RT));
    await scroll(Y(q)); await advance(1000 / FPS);
    const b = await c.ev(`__box('#ride')`); const DW = (1180 - 44 - 30) / 31; cart.push((44 + 30.7 * q * DW + DW / 2) / 1180);
    if (n % STEP === 0 && n >= FROM) { const sy = await c.ev('scrollY');
      const s = await guard(c.send('Page.captureScreenshot', { format: 'jpeg', quality: 93, clip: { x: b[0], y: sy + b[1], width: b[2], height: b[3], scale: 1 } }), 'shot ' + n);
      writeFileSync(`${OUT}/f${String(n).padStart(4, '0')}.jpg`, Buffer.from(s.data, 'base64')); } }
  if (FROM === 0) writeFileSync(`${OUT}/cart.json`, JSON.stringify(cart));
} else if (MODE === 'sun') {
  const S = 52.55, cy0 = (M.sun.top + M.sliders.top + M.sliders.h) / 2, START = 18;
  const RAISE = [[57.20, 0, 95], [58.44, 4, 90], [59.27, 2, 100], [60.15, 3, 92], [60.68, 1, 96]].map(k => ({ t: k[0] - S - 0.10, i: k[1], v: k[2], d: 0.55 }));
  for (let i = 0; i < 5; i++) await c.ev(`__ray(${i},${START});1`);
  await scroll(cy0 - M.ih / 2); await advance(1200);
  for (let n = Math.max(0, FROM - 45); n < CFG.N; n++) { const t = n / FPS; let touch = null;
    for (const k of RAISE) { if (t < k.t - 0.25) continue; const u = ease((t - k.t) / k.d), v = START + (k.v - START) * u; const p = await c.ev(`__ray(${k.i},${v.toFixed(2)})`); if (t <= k.t + k.d + 0.12) touch = p; }
    await c.ev(touch ? `__touch(${touch[0]},${touch[1]},1);1` : `__touch(0,0,0);1`);
    await advance(1000 / FPS);
    if (n % STEP === 0 && n >= FROM) { const s = await c.ev(`__box('#sun')`), l = await c.ev(`__box('#sliders')`); await shot(n, W / 2, (s[1] + l[1] + l[3]) / 2, 664); } }
} else {
  const span = M.hero.h - M.ih, KF = [[0, 0], [0.75, 0], [1.85, 0.585], [4.55, 0.925], [5.25, 1.0], [6.6, 1.0]];
  const P = t => { for (let i = 1; i < KF.length; i++) if (t <= KF[i][0]) { const a = KF[i - 1], b = KF[i], u = (t - a[0]) / (b[0] - a[0]); return a[1] + (b[1] - a[1]) * (i === 3 ? u : ease(u)); } return 1; };
  await scroll(0); await advance(2500);
  for (let n = 0; n < CFG.N; n++) { const t = n / FPS; await scroll(M.hero.top + P(t) * span); await advance(1000 / FPS);
    if (n % STEP === 0 && n >= FROM) { const b = await c.ev(`__box('#stage')`); await shot(n, b[0] + b[2] / 2, b[1] + b[3] / 2, Math.min(W, b[3] * OW / OH)); } }
}
c.close(); console.log('done', MODE);
