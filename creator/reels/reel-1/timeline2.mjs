// Revision 2 timeline: no captions, a taller panel for me, full-screen me when there is nothing to show.
// Shot list written in SOURCE seconds of voice.mp4; converted to reel seconds.
import { writeFileSync } from 'node:fs';
const T0 = 3.85, END = 76.6, r = t => +(t - T0).toFixed(4), PANEL = 600, STOP = process.env.STOP || 'stop2';
const L = [];
const seq = (a, b, dir, extra = {}) => L.push({ type: 'seq', t0: r(a), t1: r(b), dir, start: 0, ...extra });
const still = (a, b, path) => L.push({ type: 'photo', t0: r(a), t1: r(b), path, z0: 1, z1: 1 });
const CK = [330, 150, 1500, 833];
const ck = (a, b, s0, s1) => L.push({ type: 'video', t0: r(a), t1: r(b), path: 'src/IMG_7761.MOV', s0, s1, rot: 'ccw', crop: CK, id: 'ck', gainAt: 6.0, target: 246, sat: 1.06, con: 1.07, bright: 0.015, soft: 7 });
// A. hook: October roller coaster, drawn in as on the site
seq(3.85, 10.95, 'frames2/ride', { last: 212, mode: 'crop' });
// B. "Now let me tell you how it all started": just me. The checklist slides back in on "to-do list".
ck(13.85, 26.05, 0.0, 11.0);   // one full pass: closed, opened, pages flipped, closed on "boring"
ck(26.05, 27.32, 11.0, 11.8);
// C. the drawn notebook as stop motion: camera still, only the pages change
const P = [[27.32, 1], [28.58, 2], [30.47, 3], [31.95, 4], [34.40, 5], [35.33, 6], [36.83, 7], [38.75, 8], [40.77, 9], [43.57, 10], [44.75, 11], [46.14, 12], [48.50, 13]];
P.forEach((p, i) => still(p[0], i + 1 < P.length ? P[i + 1][0] : 52.55, `${STOP}/p${String(p[1]).padStart(2, '0')}.jpg`));
// D. from counting to measuring: the sun on the site
seq(52.55, 61.73, 'frames2/sun', { last: 275, mode: 'contain' });
// E. the last three pages
still(61.73, 63.95, `${STOP}/p14.jpg`); still(63.95, 66.10, `${STOP}/p15.jpg`); still(66.10, 70.10, `${STOP}/p16.jpg`);
// F. part 2: the girl, the scale, the weave
seq(70.10, END, 'frames2/hero', { last: 194, mode: 'contain' });
// seam: 600 = split, 0 = full me
const seamKeys = [[0, PANEL], [r(10.95), PANEL], [r(11.45), 0], [r(13.45), 0], [r(13.95), PANEL], [r(END), PANEL]];
const overlays = [{ png: 'overlays/part2.png', x: 48, y: 40, t0: r(70.35), t1: r(END) }];
writeFileSync('timeline2.json', JSON.stringify({ t0: T0, dur: +(END - T0).toFixed(3), panel: PANEL, herCX: 935, seamKeys, voice: 'src/voice.mp4', layers: L, overlays }, null, 1));
console.log('layers', L.length, 'dur', (END - T0).toFixed(2));
