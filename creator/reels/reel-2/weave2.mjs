// Ending card: the laptop dims and a big WEAVE tells people what to comment. usage: node weave.mjs <backdrop.jpg> <outDir> [N=97]
import { launch } from './cdp.mjs';
import { writeFileSync, mkdirSync } from 'node:fs';
const BACK = process.argv[2], OUT = process.argv[3], N = +(process.argv[4] || 97), FPS = 30; mkdirSync(OUT, { recursive: true });
const html = `<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Sora:wght@500;600;800&display=swap">
<style>html,body{margin:0}body{width:1080px;height:920px;overflow:hidden;background:#1c1916 url("file://${process.cwd()}/${BACK}") 0 0/1080px 920px no-repeat;font-family:"Sora",sans-serif;position:relative}
.scrim{position:absolute;inset:0;background:rgba(28,25,22,.9);backdrop-filter:blur(22px);opacity:0;animation:fade .4s ease-out 0s forwards}
.col{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:0}
.say{font-weight:600;font-size:62px;color:#fff;letter-spacing:-.5px;opacity:0;transform:translateY(18px);animation:up .35s cubic-bezier(.2,.7,.2,1) .55s forwards}
.word{font-weight:800;font-size:236px;line-height:1.05;color:#E07A12;letter-spacing:-4px;opacity:0;transform:scale(.6);animation:pop .5s cubic-bezier(.2,.9,.25,1.25) .9s forwards;margin-top:6px}
.stitch{width:780px;height:44px;margin-top:-4px;clip-path:inset(0 100% 0 0);animation:draw .6s ease-out 1.2s forwards}
.link{font-weight:500;font-size:46px;color:rgba(255,255,255,.92);letter-spacing:-.3px;margin-top:34px;opacity:0;transform:translateY(14px);animation:up .35s cubic-bezier(.2,.7,.2,1) 1.45s forwards}
@keyframes fade{to{opacity:1}}@keyframes up{to{opacity:1;transform:none}}@keyframes pop{to{opacity:1;transform:scale(1)}}@keyframes draw{to{clip-path:inset(0 0 0 0)}}</style></head><body>
<div class="scrim"></div><div class="col"><div class="say">Comment</div><div class="word">WEAVE</div>
<svg class="stitch" viewBox="0 0 780 44"><path d="M6 24 C70 6 120 40 190 22 S310 6 380 24 S500 40 570 20 S700 8 774 22" fill="none" stroke="#D9503F" stroke-width="5" stroke-linecap="round" stroke-dasharray="16 13"/></svg>
<div class="link">and I'll send you the link</div></div></body></html>`;
writeFileSync(OUT + '/card.html', html);
const c = await launch({ width: 1080, height: 920, port: 9441 });
await c.send('Page.enable'); await c.send('Runtime.enable');
await c.send('Emulation.setDeviceMetricsOverride', { width: 1080, height: 920, deviceScaleFactor: 1, mobile: false });
const loaded = c.once('Page.loadEventFired'); await c.send('Page.navigate', { url: 'file://' + process.cwd() + '/' + OUT + '/card.html' }); await loaded;
await c.ev('document.fonts.ready.then(()=>1)', true); await new Promise(r => setTimeout(r, 1500));
console.log('font ok', await c.ev(`document.fonts.check('800 236px Sora')`));
await c.ev(`document.getAnimations().forEach(a=>a.pause());1`);
for (let n = 0; n < N; n++) { await c.ev(`document.getAnimations().forEach(a=>{a.currentTime=${(n / FPS * 1000).toFixed(1)}});1`);
  const s = await c.send('Page.captureScreenshot', { format: 'jpeg', quality: 94 }); writeFileSync(`${OUT}/f${String(n).padStart(4, '0')}.jpg`, Buffer.from(s.data, 'base64')); }
console.log('weave', N); c.close(); process.exit(0);
