// Part 2: the Gently Quantified site, scrolled and used in time with the narration (keys are SOURCE seconds of src/voice.mp4).
// usage: node cap.mjs <outDir> [step=1] [fromFrame=0] [toFrame=last]     frame n <-> t = T0 + n/30
import { launch } from './cdp.mjs';
import { writeFileSync, mkdirSync } from 'node:fs';
const T0 = 4.3, TEND = 70.6, FPS = 30, W = 1320, H = 825, SW = 976, DSF = 2 * SW / W;
const OUT = process.argv[2] || 'frames/site', STEP = +(process.argv[3] || 1), F0 = +(process.argv[4] || 0), NALL = Math.round((TEND - T0) * FPS), F1 = process.argv[5] ? +process.argv[5] : NALL;
mkdirSync(OUT, { recursive: true });
const c = await launch({ width: W, height: H, port: +(process.env.PORT || 9431) });
await c.send('Page.enable'); await c.send('Runtime.enable');
await c.send('Emulation.setDeviceMetricsOverride', { width: W, height: H, deviceScaleFactor: DSF, mobile: false });
const loaded = c.once('Page.loadEventFired');
await c.send('Page.navigate', { url: 'http://127.0.0.1:8791/index.html' }); await loaded;
await c.ev('document.fonts.ready.then(()=>1)', true);
await c.ev(`(async()=>{document.querySelectorAll('img').forEach(i=>{i.loading='eager'});await Promise.all([...document.images].filter(i=>i.getAttribute('src')).map(i=>i.decode().catch(()=>0)));return 1})()`, true);
await new Promise(r => setTimeout(r, 5000));
await c.ev(`(()=>{const s=document.createElement('style');s.textContent='html{scroll-behavior:auto!important}'+
 '#gqcur{position:fixed;left:0;top:0;z-index:99999;pointer-events:none;width:34px;height:34px;margin:-3px 0 0 -5px;opacity:0;transition:opacity .2s;filter:drop-shadow(0 2px 3px rgba(0,0,0,.3))}#gqcur.on{opacity:1}'+
 '#gqrip{position:fixed;left:0;top:0;z-index:99998;pointer-events:none;width:46px;height:46px;margin:-23px 0 0 -23px;border:3px solid #D9503F;border-radius:50%;opacity:0}'+
 '#gqrip.go{animation:gqrip .5s ease-out}@keyframes gqrip{0%{opacity:.95;transform:translate(var(--x),var(--y)) scale(.25)}100%{opacity:0;transform:translate(var(--x),var(--y)) scale(1.15)}}';document.head.appendChild(s);
 const cu=document.createElement('div');cu.id='gqcur';cu.innerHTML='<svg viewBox="0 0 30 30" width="34" height="34"><path d="M5 3 L5 23 L10.5 18.2 L14 26 L17.6 24.4 L14.2 16.8 L21.5 16.4 Z" fill="#1d1b19" stroke="#fff" stroke-width="2" stroke-linejoin="round"/></svg>';
 const ri=document.createElement('div');ri.id='gqrip';document.body.appendChild(ri);document.body.appendChild(cu);
 function host(){const h=document.querySelector('dialog[open]')||document.body;if(cu.parentNode!==h){h.appendChild(ri);h.appendChild(cu)}}
 window.__cur=(x,y,on)=>{host();cu.style.transform='translate('+x+'px,'+y+'px)';cu.classList.toggle('on',!!on)};
 window.__rip=(x,y)=>{host();ri.style.setProperty('--x',x+'px');ri.style.setProperty('--y',y+'px');ri.classList.remove('go');void ri.offsetWidth;ri.classList.add('go')};
 window.__ctr=(e)=>{if(!e)return null;const r=e.getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]};
 window.__box=s=>{const r=document.querySelector(s).getBoundingClientRect();return [r.left,r.top,r.width,r.height]};
 scrollTo(0,0);return 1})()`);
const M = await c.ev(`(()=>{const T=s=>{const e=document.querySelector(s);const r=e.getBoundingClientRect();return {top:r.top+scrollY,h:r.height}};
 return {ih:innerHeight,doc:document.documentElement.scrollHeight,hero:T('#hero'),c1h:T('#c1 h2'),c2:T('#c2'),c3:T('#c3'),c4h:T('#c4 h2'),c4b:T('#c4b'),c5:T('#c5'),next:T('#next')}})()`);
const maxY = M.doc - M.ih;
const Y = s => { let y;
  if ('hero' in s) y = M.hero.top + s.hero * (M.hero.h - M.ih);
  else if ('c1' in s) y = M.c1h.top - s.c1;
  else if ('c2' in s) y = M.c2.top + s.c2 / 13 * (M.c2.h - M.ih);
  else if ('c3' in s) y = M.c3.top + s.c3 * (M.c3.h - M.ih);
  else if ('c4' in s) y = M.c4h.top - s.c4;
  else if ('c4b' in s) y = M.c4b.top + s.c4b / 2 * (M.c4b.h - M.ih);
  else if ('q' in s) y = M.c5.top + (0.03 + 0.92 * s.q) * (M.c5.h - M.ih);
  else if ('c6' in s) y = M.next.top - s.c6;
  return Math.round(Math.max(0, Math.min(maxY, y)) * DSF) / DSF; };
const D = d => (d - 0.5) / 31;   // day of October -> ride progress
// ---- scroll, keyed to her words. 'L' = linear into this key, otherwise ease in and out.
const KFsrc = [
 // "This is part 2 of my data story, vibe coded, / where I show you how I weigh my days through tasks / and weave stories out of this data."
 [4.3,{hero:0}],[5.3,{hero:0}],[6.9,{hero:.085}],[7.7,{hero:.10},'L'],[8.7,{hero:.178},'L'],[9.1,{hero:.235},'L'],[9.6,{hero:.35},'L'],[10.0,{hero:.40},'L'],[10.45,{hero:.50},'L'],[10.75,{hero:.582},'L'],
 [11.0,{hero:.61},'L'],[11.4,{hero:.665},'L'],[12.3,{hero:.86},'L'],[12.5,{hero:.878},'L'],[13.0,{hero:.918},'L'],
 // "Part 1 talked about how it all started / with Atomic Habits and a simple checklist,"
 [13.25,{hero:.918}],[14.35,{c1:235}],[16.15,{c1:235}],[16.6,{c1:150}],[17.6,{c1:150}],
 // "converting that checklist into creative visualisation, and all those stories that I showed lived in my notebook."
 [18.7,{c2:0}],[19.0,{c2:0}],[22.15,{c2:6},'L'],[23.55,{c2:6}],
 // "I vibe coded an entire digital home for them, which you can click and explore."
 [26.3,{c2:12},'L'],[28.3,{c2:12}],
 // "Then one morning I noticed that the boxes were ticking themselves. The routine moved off into me, and I did not need counting anymore."
 [29.15,{c3:.03}],[30.7,{c3:.07},'L'],[32.6,{c3:.33},'L'],[33.3,{c3:.42},'L'],[36.9,{c3:.64},'L'],
 // "The habits went quiet and the work got loud, and productivity needed a much bigger meaning,"
 [37.6,{c3:.72},'L'],[43.2,{c3:.97},'L'],[43.3,{c3:.975},'L'],
 // "and I started measuring how I worked, and my visuals also transitioned, where I went deeper, trying to understand what shaped my week."
 [44.25,{c4:150}],[47.3,{c4:150}],[48.2,{c4b:0}],[49.45,{c4b:0}],[50.15,{c4b:1}],[51.0,{c4b:1}],[51.7,{c4b:2}],[52.5,{c4b:2}],
 // "Eventually, I wanted to capture more than a month. October was a whole ride: ups, downs, loops, unexpected turns, a few tunnels, nights of Navratri, my birthday month and a very heavy work month."
 [53.6,{q:0}],[54.2,{q:0}],[55.9,{q:D(3)},'L'],[57.5,{q:D(5.5)},'L'],[58.3,{q:D(8)},'L'],[58.96,{q:D(10)},'L'],[60.3,{q:D(13)},'L'],[61.55,{q:D(16)},'L'],[62.9,{q:D(19)},'L'],[64.0,{q:D(25)},'L'],[65.4,{q:1},'L'],[66.5,{q:1}],
 // "November is still in progress and even more fun,"
 [67.5,{c6:190}],[71,{c6:190}]
];
const KF = KFsrc.map(k => ({ t: k[0], y: Y(k[1]), q: k[1].q, lin: k[2] === 'L' }));
const ease = u => { u = Math.max(0, Math.min(1, u)); return u * u * u * (u * (6 * u - 15) + 10); };
const interp = (t, key) => { if (t <= KF[0].t) return KF[0][key]; for (let i = 1; i < KF.length; i++) if (t <= KF[i].t) { const a = KF[i - 1], b = KF[i], u = (t - a.t) / (b.t - a.t); return a[key] + (b[key] - a[key]) * (b.lin ? u : ease(u)); } return KF[KF.length - 1][key]; };
const scrollAt = t => Math.round(interp(t, 'y') * DSF) / DSF;
const rideQ = t => { const ks = KF.filter(k => k.q != null); if (t <= ks[0].t) return 0; for (let i = 1; i < ks.length; i++) if (t <= ks[i].t) { const a = ks[i - 1], b = ks[i], u = (t - a.t) / (b.t - a.t); return a.q + (b.q - a.q) * (b.lin ? u : ease(u)); } return 1; };
// ---- cursor: show / move / click (synthetic click on the element under it) / hide
const sel = s => `__ctr(document.querySelector(${JSON.stringify(s)}))`, mark = id => sel(`[aria-describedby="${id}"] mark`), card = sec => sel(`${sec} .pc.focus .art`), td = i => `__ctr(document.querySelectorAll('#todo .td svg')[${i}])`;
const tv = (i, v) => `(()=>{const e=document.getElementById('ray${i}'),r=e.getBoundingClientRect();return [r.left+8+(r.width-16)*${v}/100,r.top+r.height/2]})()`;
const thumb = i => `(()=>{const e=document.getElementById('ray${i}'),r=e.getBoundingClientRect();return [r.left+8+(r.width-16)*e.value/100,r.top+r.height/2]})()`;
const SETV = [];
const DRAG = (i, t, v) => { SETV.push({ t0: t, t1: t + .5, i, v }); return [{ t0: t - .32, t1: t - .04, to: thumb(i) }, { t0: t, t1: t + .5, to: tv(i, v) }]; };
const CUR = [
 // Atomic Habits peek, then tick one box and untick another
 {t:14.2,show:[900,700]},{t0:14.3,t1:15.1,to:mark('pk-book')},{t:15.15,js:`document.querySelector('[aria-describedby="pk-book"]').classList.add('open')`},
 {t:16.2,js:`document.querySelector('[aria-describedby="pk-book"]').classList.remove('open')`},{t0:16.25,t1:16.75,to:td(3)},{t:16.82,click:`document.querySelectorAll('#todo .td')[3]`},
 {t0:16.9,t1:17.22,to:td(4)},{t:17.28,click:`document.querySelectorAll('#todo .td')[4]`},{t0:17.4,t1:17.9,to:[1180,640]},{t:17.95,hide:1},
 // hover a page: the real notebook shows through
 {t:21.9,show:[980,700]},{t0:21.95,t1:22.35,to:card('#c2')},{t:22.35,js:`(window.__hov=document.querySelector('#c2 .pc.focus .art')).classList.add('on')`},{t:23.4,js:`window.__hov&&window.__hov.classList.remove('on')`},{t0:23.45,t1:23.8,to:[1100,720]},{t:23.85,hide:1},
 // click a page: the reading card opens, then closes
 {t:26.2,show:[1050,720]},{t0:26.3,t1:26.8,to:card('#c2')},{t:26.9,click:`document.querySelector('#c2 .pc.focus .art')`},{t0:27.5,t1:27.95,to:sel('#close')},{t:28.05,click:`document.getElementById('close')`},{t0:28.1,t1:28.5,to:[1180,700]},{t:28.55,hide:1},
 // drag the rays of the sun
 {t:44.1,show:[1050,650]},...DRAG(0,44.6,30),...DRAG(1,45.3,95),...DRAG(3,46.0,96),...DRAG(4,46.7,38),{t0:47.25,t1:47.6,to:[1200,700]},{t:47.65,hide:1}
];
// ---- camera inside the laptop screen: [t, zoom, centre x, centre y] (fractions of the viewport), eased between keys
const CAMk = [[4.3,1,.5,.5],[5.2,1,.5,.5],[6.6,1.25,.5,.53],[10.4,1.25,.5,.53],[11.2,1.12,.53,.48],[13.3,1.12,.53,.48],
 [14.4,1.5,.37,.36],[16.15,1.5,.37,.36],[16.65,1.2,.53,.52],[17.6,1.2,.53,.52],
 [18.7,1.18,.52,.47],[19.3,1.18,.52,.47],[20.3,1.4,.5,.57],[26.4,1.4,.5,.57],[26.95,1.08,.5,.5],[28.15,1.08,.5,.5],[29.1,1.25,.5,.5],[43.3,1.25,.5,.5],
 [44.25,1.18,.53,.45],[47.3,1.18,.53,.45],[48.2,1.18,.52,.47],[48.6,1.18,.52,.47],[49.4,1.4,.5,.57],[52.5,1.4,.5,.57],
 [53.6,1.18,.5,.44],[55.0,1.18,.5,.44],[56.2,1.6,-1,.505],[64.3,1.6,-1,.505],[65.5,1.0,.5,.5],[66.5,1.0,.5,.5],[67.5,1.25,.5,.45],[71,1.25,.5,.45]];
let rideBox = null;
async function camAt(t) { let a = CAMk[0], b = CAMk[0]; for (let i = 1; i < CAMk.length; i++) { if (t <= CAMk[i][0]) { a = CAMk[i - 1]; b = CAMk[i]; break; } a = b = CAMk[i]; }
  const u = a === b ? 0 : ease((t - a[0]) / (b[0] - a[0]));
  let cartX = .5; if (a[2] < 0 || b[2] < 0) { if (!rideBox) rideBox = await c.ev(`__box('#ride')`); const DW = (1180 - 44 - 30) / 31, f = (44 + 30.7 * rideQ(t) * DW + DW / 2) / 1180; cartX = (rideBox[0] + f * rideBox[2]) / W; }
  const ax = a[2] < 0 ? cartX : a[2], bx = b[2] < 0 ? cartX : b[2];
  const z = a[1] + (b[1] - a[1]) * u, fx = ax + (bx - ax) * u, fy = a[3] + (b[3] - a[3]) * u, cw = W / z, ch = H / z;
  const x = Math.max(0, Math.min(W - cw, fx * W - cw / 2)), y = Math.max(0, Math.min(H - ch, fy * H - ch / 2));
  return { x, y, width: cw, height: ch, scale: z }; }
const cur = { x: 900, y: 700, on: false, mv: null }; let ci = 0;
async function cursorTo(t) {
  const place = tt => { if (cur.mv) { const m = cur.mv, u = Math.max(0, Math.min(1, (tt - m.t0) / (m.t1 - m.t0))), k = ease(u); cur.x = m.x0 + (m.x1 - m.x0) * k; cur.y = m.y0 + (m.y1 - m.y0) * k; if (u >= 1) cur.mv = null; } };
  while (ci < CUR.length && (CUR[ci].t ?? CUR[ci].t0) <= t) { const e = CUR[ci++]; place(e.t ?? e.t0);
    if (e.show) { cur.x = e.show[0]; cur.y = e.show[1]; cur.on = true; }
    else if (e.hide) cur.on = false;
    else if (e.js) await c.ev(`(()=>{${e.js};return 1})()`);
    else if (e.to) { const tg = typeof e.to === 'string' ? await c.ev(e.to) : e.to; if (!tg) { console.log('no target at', e.t0, e.to); continue; } cur.mv = { t0: e.t0, t1: e.t1, x0: cur.x, y0: cur.y, x1: tg[0], y1: tg[1] }; }
    else if (e.click) { const ok = await c.ev(`(()=>{const e=${e.click};if(!e)return 0;e.click();return 1})()`); if (!ok) console.log('no click target at', e.t); await c.ev(`__rip(${cur.x},${cur.y})`); } }
  place(t);
}
await c.send('Emulation.setVirtualTimePolicy', { policy: 'pause' });
const guard = (pr, what) => Promise.race([pr, new Promise((_, rej) => setTimeout(() => rej(new Error('stalled: ' + what)), 20000))]);
const advance = async ms => { const done = c.once('Emulation.virtualTimeBudgetExpired'); await guard(c.send('Emulation.setVirtualTimePolicy', { policy: 'advance', budget: ms }), 'advance'); await guard(done, 'budget'); };
process.on('unhandledRejection', e => { console.log('FAIL', e.message); c.close(); process.exit(3); });
const started = Date.now(); let shots = 0; const tOf = n => T0 + n / FPS;
// starting mid-way (tests): replay the scroll quickly so the page state is right
for (let n = 0; n < F0; n += 15) { await c.ev(`scrollTo(0,${scrollAt(tOf(n)).toFixed(2)});dispatchEvent(new Event('scroll'));1`); await advance(500); }
ci = CUR.findIndex(e => (e.t ?? e.t0) >= tOf(F0)); if (ci < 0) ci = CUR.length;
let tPrev = tOf(F0) - 1 / FPS;
for (let n = F0; n <= Math.min(F1, NALL); n += STEP) { const t = tOf(n);
  await c.ev(`scrollTo(0,${scrollAt(t).toFixed(2)});dispatchEvent(new Event('scroll'));1`);
  await cursorTo(t);
  for (const S of SETV) if (t >= S.t0 && t <= S.t1 + .07) { if (S.v0 == null) S.v0 = await c.ev(`+document.getElementById('ray${S.i}').value`); const u = ease((t - S.t0) / (S.t1 - S.t0)); await c.ev(`(()=>{const e=document.getElementById('ray${S.i}');e.value=${(S.v0 + (S.v - S.v0) * u).toFixed(2)};e.dispatchEvent(new Event('input',{bubbles:true}));return 1})()`); }
  await c.ev(`__cur(${cur.x.toFixed(1)},${cur.y.toFixed(1)},${cur.on ? 1 : 0});1`);
  await advance(Math.max(1, (t - tPrev) * 1000)); tPrev = t;
  const k = await camAt(t), sy = await c.ev('scrollY'); const clip = { x: k.x, y: sy + k.y, width: k.width, height: k.height, scale: k.scale };
  const shotP = c.send('Page.captureScreenshot', { format: 'jpeg', quality: 93, clip });
  const wait = ms => new Promise(r => setTimeout(() => r(null), ms));
  let s = await Promise.race([shotP, wait(3000)]), nudges = 0;
  while (!s) { if (++nudges > 8) throw new Error('stalled: shot'); await advance(1); s = await Promise.race([shotP, wait(3000)]); }
  writeFileSync(`${OUT}/f${String(n).padStart(5, '0')}.jpg`, Buffer.from(s.data, 'base64')); shots++;
  if (shots % 200 === 0) console.log('frame', n, 'of', NALL, 't', t.toFixed(1), 'elapsed s', ((Date.now() - started) / 1000).toFixed(0));
}
console.log('done', shots, 'frames in', ((Date.now() - started) / 1000).toFixed(0), 's'); c.close(); process.exit(0);
