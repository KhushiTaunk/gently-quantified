// Revision 4: ride from halfway, flat backdrop with crayon edges, outline hands, notebook spread with faded left page + inset,
// checklist cut at "building better habits", full-screen me at "boxes got boring" and "Watch part 2", Part 2 = GQ hero in a laptop.
import { writeFileSync } from 'node:fs';
const T0 = 3.85, END = 76.6, r = t => +(t - T0).toFixed(4), PANEL = 840, LOW = 1590;
const L = [];
const seq = (a, b, dir, extra = {}) => L.push({ type: 'seq', t0: r(a), t1: r(b), dir, start: 0, ...extra });
const still = (a, b, path) => L.push({ type: 'photo', t0: r(a), t1: r(b), path, z0: 1, z1: 1 });
// A. hook: clothesline, then the October ride starting halfway through the month
seq(3.85, 7.52, 'frames3/collage', { last: 111, start: 8 });
seq(7.52, 10.95, 'frames4/ride', { last: 103, mode: 'camera', rt: 2.9, q0: 0.5, qp: 1.3, zin: 1.9, zoomOut0: 2.35, zoomOut1: 3.15 });
// B. full me, then the checklist (outline hands) until "building better habits", then full me again
seq(13.85, 24.88, 'frames5/ck', { s0: 0.0, s1: 9.94, last: 292 });
// C. notebook spreads (split comes back at "I started playing with this data")
const P = [[26.95, 1], [28.58, 2], [30.47, 3], [31.95, 4], [34.40, 5], [35.33, 6], [36.83, 7], [38.75, 8], [40.77, 9], [43.57, 10], [44.75, 11], [46.14, 12], [48.50, 13]];
P.forEach((p, i) => still(p[0], i + 1 < P.length ? P[i + 1][0] : 52.55, `panels5/p${String(p[1]).padStart(2, '0')}.jpg`));
// D. the sun on the site
seq(52.55, 61.73, 'frames2/sun', { last: 275, mode: 'contain' });
// E. the last three pages
still(61.73, 63.95, 'panels5/p14.jpg'); still(63.95, 66.10, 'panels5/p15.jpg'); still(66.10, 70.30, 'panels5/p16.jpg');
// F. full me at "Watch part 2", then the laptop slides back in: squares tapped onto the tray during "vibe coded data story"
seq(71.0, END, 'frames5/lapP', { last: 167 });
const seamKeys = [[0, PANEL], [r(10.95), PANEL], [r(11.45), 0], [r(13.45), 0], [r(13.95), PANEL],
  [r(24.38), PANEL], [r(24.88), 0], [r(26.95), 0], [r(27.45), PANEL],
  [r(69.80), PANEL], [r(70.30), 0], [r(71.06), 0], [r(72.06), PANEL], [r(END), PANEL]];
const overlays = [{ png: 'overlays/part2-caps.png', x: 78, y: 56, t0: r(71.06), t1: r(END) }];
// captions: same words as v3 (reuse captions3 PNGs); height follows the seam, LOW while I am full screen
const C = [
 [3.97, 'Hey guys, I use data'], [5.87, 'to tell the story of my life,'], [7.52, 'and this roller coaster'], [8.71, 'shows how my October month went.'], [10.80, null],
 [11.22, 'Now let me tell you how it all started:'], [13.48, 'with a very simple to-do list.'], [15.30, null],
 [15.47, 'New city, new job,'], [16.91, 'and every night I wrote tomorrow'], [18.86, 'as a list of checkboxes'], [20.24, 'with a very simple intention'], [21.80, 'of staying consistent'], [22.91, 'and building better habits.'], [24.38, null],
 [24.45, 'But honestly, boxes got boring,'], [26.90, null], [27.32, 'and I started playing with this data'], [29.19, 'and actually drawing my weeks metaphorically.'], [31.88, null],
 [31.95, 'A Garden of Attempts: Some Petals, Some Pauses'], [34.40, 'Clocks of Stolen Time'], [35.33, 'Where Each Bead Tells a Story'], [36.83, 'The Rhythm of My Week'], [38.75, 'Faces of My Week'],
 [40.77, 'The Chemistry of My Week'], [43.57, 'Not DNA of Genes, but DNA of Days'], [44.75, 'A Sky Full of Attempts'], [46.14, 'Jenga of My Week: Stacking Balance, Block by Block'], [48.50, 'The March Hive'], [51.30, null],
 [51.42, 'And then slowly,'], [52.55, 'I moved on from counting tasks'], [54.38, 'to actually measuring'], [55.64, 'how my work life felt through'], [57.20, 'motivation, productivity,'], [59.27, 'consistency, focus and confidence,'], [61.60, null],
 [61.73, 'Seven Little Suns'], [63.95, 'What the Week Gave Back'], [66.10, 'When the Waves Found Their Rhythm'], [69.95, null],
 [70.10, 'Watch part 2'], [71.06, 'to see how I weave all this together'], [73.01, 'and converted it into a vibe coded data story.'], [76.05, null] ];
const captions = []; let k = 0;
C.forEach((c, i) => { if (c[1] === null) return; const end = C[i + 1] ? C[i + 1][0] : END; captions.push({ t0: r(c[0]), t1: r(end), text: c[1], png: `captions3/c${String(k++).padStart(3, '0')}.png` }); });
writeFileSync('timeline6.json', JSON.stringify({ t0: T0, dur: +(END - T0).toFixed(3), panel: PANEL, low: LOW, herCX: 935, seamKeys, voice: 'src/voice.mp4', layers: L, overlays, captions }, null, 1));
console.log('layers', L.length, 'captions', captions.length);
