// Reel covers, 1080x1920. The middle 1080x1440 (y 240..1680) is what the profile grid shows, so everything important sits there.
// usage: node cover.mjs 1|2
import { launch } from './cdp.mjs';
import { writeFileSync } from 'node:fs';
const P = process.argv[2], D = 'file://' + process.cwd() + '/';
const visual = P === '1'
  ? `<div class="vis" style="background:#fff;top:0;height:840px"><img src="${D}collage.jpg" style="position:absolute;left:0;top:12px;width:1080px;height:840px"></div>`
  : `<div class="vis" style="background:#fff;height:600px"><img src="${D}ride.jpg" style="position:absolute;left:0;top:96px;width:1080px"></div>`;
const her = P === '1' ? { f: 'her1.jpg', x: -400, y: 0, top: 840, h: 1080 } : { f: 'her2.jpg', x: -430, y: 0, top: 840, h: 1080 };
const html = `<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Sora:wght@700&display=swap">
<style>html,body{margin:0}body{width:1080px;height:1920px;position:relative;overflow:hidden;background:#fff;font-family:"Sora",sans-serif}
.top{position:absolute;left:0;top:0;width:1080px;height:240px;background:#fff}
.vis{position:absolute;left:0;top:240px;width:1080px;height:840px;overflow:hidden}
.her{position:absolute;left:0;top:1080px;width:1080px;height:840px;background:url("${D}${her.f}") ${her.x}px ${her.y}px/1920px 1080px no-repeat}
.her:before{content:"";position:absolute;inset:0 0 auto 0;height:220px;background:linear-gradient(rgba(0,0,0,.28),rgba(0,0,0,0))}
.t{position:absolute;left:52px;top:1120px;font-weight:700;font-size:76px;line-height:1;letter-spacing:.08em;color:#fff;text-shadow:0 2px 14px rgba(0,0,0,.35)}</style></head><body>
<div class="top"></div>${visual}<div class="her" style="top:${her.top}px;height:${her.h}px"></div><div class="t" style="top:${her.top + 40}px">PART ${P}</div></body></html>`;
writeFileSync(`cover${P}.html`, html);
const c = await launch({ width: 1080, height: 1920, port: 9461 });
await c.send('Page.enable'); await c.send('Runtime.enable');
await c.send('Emulation.setDeviceMetricsOverride', { width: 1080, height: 1920, deviceScaleFactor: 1, mobile: false });
const loaded = c.once('Page.loadEventFired'); await c.send('Page.navigate', { url: D + `cover${P}.html` }); await loaded;
await c.ev('document.fonts.ready.then(()=>1)', true); await new Promise(r => setTimeout(r, 1500));
const s = await c.send('Page.captureScreenshot', { format: 'jpeg', quality: 95 });
writeFileSync(`reel-${P}-cover.jpg`, Buffer.from(s.data, 'base64')); console.log(`reel-${P}-cover.jpg`); c.close(); process.exit(0);
