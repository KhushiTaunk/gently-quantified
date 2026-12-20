// Plain white caps label, no badge. usage: node label.mjs <text> <out.png> [px=46]
import { launch } from './cdp.mjs';
import { writeFileSync } from 'node:fs';
const [TEXT, OUT, PX] = [process.argv[2], process.argv[3], +(process.argv[4] || 46)];
const html = `<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Sora:wght@700&display=swap">
<style>html,body{margin:0;background:transparent}#t{display:inline-block;padding:4px 6px;font:700 ${PX}px/1 "Sora",sans-serif;letter-spacing:.08em;color:#fff;white-space:nowrap}</style></head><body><span id="t">${TEXT}</span></body></html>`;
writeFileSync('/tmp/label.html', html);
const c = await launch({ width: 1200, height: 400, port: 9451 });
await c.send('Page.enable'); await c.send('Runtime.enable');
const loaded = c.once('Page.loadEventFired'); await c.send('Page.navigate', { url: 'data:text/html;base64,' + Buffer.from(html).toString('base64') }); await loaded;
await c.ev('document.fonts.ready.then(()=>1)', true); await new Promise(r => setTimeout(r, 1200));
console.log('font ok', await c.ev(`document.fonts.check('700 ${PX}px Sora')`));
await c.send('Emulation.setDefaultBackgroundColorOverride', { color: { r: 0, g: 0, b: 0, a: 0 } });
const b = await c.ev(`(()=>{const r=document.getElementById('t').getBoundingClientRect();return [r.left,r.top,r.width,r.height]})()`);
const s = await c.send('Page.captureScreenshot', { format: 'png', clip: { x: b[0], y: b[1], width: b[2], height: b[3], scale: 1 } });
writeFileSync(OUT, Buffer.from(s.data, 'base64')); console.log(OUT, b.map(Math.round).join('x')); c.close(); process.exit(0);
