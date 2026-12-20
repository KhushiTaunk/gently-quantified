// Sora captions: white text on 75% black, quiet so the visuals keep the attention. Reads timeline3.json.
import { launch } from './cdp.mjs';
import { writeFileSync, mkdirSync, readFileSync } from 'node:fs';
const TL = JSON.parse(readFileSync('timeline3.json')); mkdirSync('captions3', { recursive: true });
const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;');
const items = [...TL.captions.map((c, i) => ({ id: 'c' + i, text: c.text, cls: 'cap', png: c.png })), { id: 'p2', text: 'Part 2', cls: 'pill', png: 'overlays/part2-sora.png' }];
const html = `<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Sora:wght@500;600&display=swap">
<style>html,body{margin:0;background:transparent}body{padding:30px;display:flex;flex-direction:column;gap:30px;align-items:flex-start}
.cap{font:500 36px/1.3 "Sora",sans-serif;color:#fff;background:rgba(0,0,0,.75);border-radius:8px;padding:11px 22px 13px;max-width:900px;text-align:center;letter-spacing:-.1px;text-wrap:balance}
.pill{font:600 40px/1 "Sora",sans-serif;color:#fff;background:#E07A12;border-radius:999px;padding:16px 32px 18px;white-space:nowrap}</style></head><body>
${items.map(c => `<div class="${c.cls}" id="${c.id}">${esc(c.text)}</div>`).join('\n')}</body></html>`;
writeFileSync('captions3/captions.html', html);
const c = await launch({ width: 1200, height: 900, port: 9383 });
await c.send('Page.enable'); await c.send('Runtime.enable');
await c.send('Emulation.setDeviceMetricsOverride', { width: 1200, height: 900, deviceScaleFactor: 1, mobile: false });
const loaded = c.once('Page.loadEventFired'); await c.send('Page.navigate', { url: 'file://' + process.cwd() + '/captions3/captions.html' }); await loaded;
await c.ev('document.fonts.ready.then(()=>1)', true); await new Promise(r => setTimeout(r, 1500));
console.log('font ok', await c.ev(`document.fonts.check('500 36px Sora')`));
await c.send('Emulation.setDefaultBackgroundColorOverride', { color: { r: 0, g: 0, b: 0, a: 0 } });
let maxW = 0;
for (const it of items) { const b = await c.ev(`(()=>{const r=document.getElementById('${it.id}').getBoundingClientRect();return [r.left+scrollX,r.top+scrollY,r.width,r.height]})()`); maxW = Math.max(maxW, b[2]);
  const s = await c.send('Page.captureScreenshot', { format: 'png', captureBeyondViewport: true, clip: { x: b[0], y: b[1], width: b[2], height: b[3], scale: 1 } });
  writeFileSync(it.png, Buffer.from(s.data, 'base64')); }
console.log('widest', maxW, 'count', items.length); c.close();
