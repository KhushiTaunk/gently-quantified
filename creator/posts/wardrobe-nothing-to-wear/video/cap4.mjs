// Slide 4 as frames: node cap4.mjs [fps=30]   -> frames/f0000.jpg ... (one loop of slide4.html)
import { launch } from '../../../video/reel-2/cdp.mjs';
import { writeFileSync, mkdirSync } from 'node:fs';
import { dirname } from 'node:path'; import { fileURLToPath } from 'node:url';
const HERE = dirname(fileURLToPath(import.meta.url)), FPS = +(process.argv[2] || 30), OUT = HERE + '/frames'; mkdirSync(OUT, { recursive: true });
const c = await launch({ width: 1080, height: 1350, port: 9447 });
await c.send('Page.enable'); await c.send('Runtime.enable');
await c.send('Emulation.setDeviceMetricsOverride', { width: 1080, height: 1350, deviceScaleFactor: 1, mobile: false });
const loaded = c.once('Page.loadEventFired'); await c.send('Page.navigate', { url: 'file://' + HERE + '/slide4.html' }); await loaded;
await c.ev(`Promise.all([document.fonts.load("600 60px DynaPuff"),document.fonts.load("600 40px Sora"),document.fonts.load("500 27px 'Shantell Sans'"),document.fonts.ready]).then(()=>1)`, true);
await new Promise(r => setTimeout(r, 1200));
console.log('fonts', await c.ev(`[document.fonts.check("600 60px DynaPuff"),document.fonts.check("600 40px Sora"),document.fonts.check("500 27px 'Shantell Sans'")].join()`));
const DUR = await c.ev('DUR'), N = Math.round(DUR * FPS);
for (let n = 0; n < N; n++) { await c.ev(`render(${(n / FPS).toFixed(4)});1`);
  const s = await c.send('Page.captureScreenshot', { format: 'jpeg', quality: 95 }); writeFileSync(`${OUT}/f${String(n).padStart(4, '0')}.jpg`, Buffer.from(s.data, 'base64')); }
console.log('frames', N); c.close(); process.exit(0);
