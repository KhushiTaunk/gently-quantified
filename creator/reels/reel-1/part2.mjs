// Renders the "Part 2" label as a transparent PNG.
import { launch } from './cdp.mjs';
import { writeFileSync } from 'node:fs';
const html = `<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DynaPuff:wght@600&display=swap">
<style>html,body{margin:0;background:transparent}body{padding:40px}
.pill{display:inline-block;font:600 46px/1 "DynaPuff",sans-serif;color:#fff;background:#E07A12;border-radius:999px;padding:16px 34px 19px;white-space:nowrap;letter-spacing:.3px}</style></head>
<body><div class="pill" id="p">Part 2</div></body></html>`;
writeFileSync('overlays/part2.html', html);
const c = await launch({ width: 600, height: 300, port: 9382 });
await c.send('Page.enable'); await c.send('Runtime.enable');
await c.send('Emulation.setDeviceMetricsOverride', { width: 600, height: 300, deviceScaleFactor: 1, mobile: false });
const loaded = c.once('Page.loadEventFired'); await c.send('Page.navigate', { url: 'file://' + process.cwd() + '/overlays/part2.html' }); await loaded;
await c.ev('document.fonts.ready.then(()=>1)', true); await new Promise(r => setTimeout(r, 1500));
console.log('font ok', await c.ev(`document.fonts.check('600 46px DynaPuff')`));
await c.send('Emulation.setDefaultBackgroundColorOverride', { color: { r: 0, g: 0, b: 0, a: 0 } });
const b = await c.ev(`(()=>{const r=document.getElementById('p').getBoundingClientRect();return [r.left,r.top,r.width,r.height]})()`);
const s = await c.send('Page.captureScreenshot', { format: 'png', clip: { x: b[0], y: b[1], width: b[2], height: b[3], scale: 1 } });
writeFileSync('overlays/part2.png', Buffer.from(s.data, 'base64')); console.log('size', b[2], b[3]); c.close();
