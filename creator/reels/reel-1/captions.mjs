// Renders each caption as a transparent PNG pill in the site's own fonts.
import { launch } from './cdp.mjs';
import { writeFileSync, mkdirSync, readFileSync } from 'node:fs';
const TL = JSON.parse(readFileSync('timeline.json')); mkdirSync('captions', { recursive: true });
const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;');
const html = `<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DynaPuff:wght@500;600&family=Sora:wght@600&display=swap">
<style>html,body{margin:0;background:transparent}body{padding:40px;display:flex;flex-direction:column;gap:40px;align-items:flex-start}
.pill{font:500 54px/1.15 "DynaPuff","Sora",sans-serif;color:#2A2622;background:#fff;border-radius:999px;padding:17px 38px 20px;white-space:nowrap;box-shadow:0 8px 26px rgba(20,12,4,.30),0 1px 3px rgba(20,12,4,.25);letter-spacing:.2px}
.pill b{font-weight:500;color:#E07A12}</style></head><body>
${TL.captions.map((c, i) => `<div class="pill" id="c${i}">${esc(c.text).replace(/\*([^*]+)\*/g, '<b>$1</b>')}</div>`).join('\n')}
</body></html>`;
writeFileSync('captions/captions.html', html);
const c = await launch({ width: 1400, height: 900, port: 9381 });
await c.send('Page.enable'); await c.send('Runtime.enable');
await c.send('Emulation.setDeviceMetricsOverride', { width: 1400, height: 900, deviceScaleFactor: 1, mobile: false });
const loaded = c.once('Page.loadEventFired');
await c.send('Page.navigate', { url: 'file://' + process.cwd() + '/captions/captions.html' }); await loaded;
await c.ev('document.fonts.ready.then(()=>1)', true); await new Promise(r => setTimeout(r, 1500));
console.log('font ok', await c.ev(`document.fonts.check('500 54px DynaPuff')`));
await c.send('Emulation.setDefaultBackgroundColorOverride', { color: { r: 0, g: 0, b: 0, a: 0 } });
let maxW = 0;
for (let i = 0; i < TL.captions.length; i++) {
  const b = await c.ev(`(()=>{const r=document.getElementById('c${i}').getBoundingClientRect();return [r.left+scrollX,r.top+scrollY,r.width,r.height]})()`); maxW = Math.max(maxW, b[2]);
  const m = 36, s = await c.send('Page.captureScreenshot', { format: 'png', captureBeyondViewport: true, clip: { x: b[0] - m, y: b[1] - m, width: b[2] + 2 * m, height: b[3] + 2 * m, scale: 1 } });
  writeFileSync(TL.captions[i].png, Buffer.from(s.data, 'base64')); }
console.log('widest pill', maxW); c.close();
