// Builds timeline.json (reel seconds) from the shot list written in SOURCE seconds of voice.mp4.
import { writeFileSync } from 'node:fs';
const T0 = 3.85, END = 76.6, r = t => +(t - T0).toFixed(4);
const P = n => `photos/p${n}.jpg`, V = n => `src/IMG_${n}.MOV`;
const NB = [640, 0, 1122, 1080];           // data notebook flip crop (rotated px)
const CK = [565, 141, 950, 915];           // checklist clip 7761
const CK9 = [580, 0, 1122, 1080];          // checklist clip 7759 (closer)
const L = [];
const seq = (a, b, dir, extra = {}) => L.push({ type: 'seq', t0: r(a), t1: r(b), dir, start: 0, ...extra });
const photo = (a, b, n, extra = {}) => L.push({ type: 'photo', t0: r(a), t1: r(b), path: P(n), z0: 1.0, z1: 1.06, ...extra });
const video = (a, b, n, s0, s1, crop, extra = {}) => L.push({ type: 'video', t0: r(a), t1: r(b), path: V(n), s0, s1, rot: 'ccw', crop, id: 'v' + n, ...extra });
// A. hook: the original October roller coaster
seq(3.85, 10.95, 'frames/ride', { last: 213 });
// B. how it started: the checklist notebook, closed, then opened
video(10.95, 13.0, 7761, 0.85, 0.85, [540, 117, 1000, 963], { crop1: CK, gainAt: 5.8 });
video(13.0, 15.45, 7761, 0.85, 3.3, CK, { gainAt: 5.8 });
// C. new city, new job, a list of checkboxes
photo(15.45, 16.15, 54, { z0: 1.0, z1: 1.03 });
photo(16.15, 16.91, 55, { z0: 1.03, z1: 1.06 });
video(16.91, 20.24, 7759, 9.6, 14.3, CK9, { gainAt: 11.3 });
photo(20.24, 22.91, 56, { z0: 1.5, z1: 1.72, fx0: 0.36, fy0: 0.46, fx1: 0.34, fy1: 0.5 });
photo(22.91, 24.45, 57, { z0: 1.6, z1: 1.72, fx0: 0.72, fy0: 0.5, fx1: 0.74, fy1: 0.52 });
// D. boxes got boring: the checklist shuts, the drawn notebook opens
video(24.45, 27.32, 7761, 8.5, 11.4, CK, { gainAt: 5.8 });
video(27.32, 31.95, 7736, 0.45, 7.1, NB, { gainAt: 5.6 });
// E. one page per metaphor: a real page turn lands on the phrase, then the clean photo
const pages = [ // [phrase onset, flip settle time in IMG_7736, photo, zoom in/out]
  [31.95, null, 41, 1], [34.40, 9.40, 42, -1], [35.33, 15.42, 43, 1], [36.83, 18.38, 44, -1], [38.75, 20.45, 45, 1], [40.77, 22.87, 46, -1],
  [43.50, 25.17, 47, 1], [44.85, 27.47, 48, -1], [46.30, 30.80, 49, 1], [48.60, 33.05, 50, -1], [51.70, 34.90, 51, 1] ];
const FL = 0.40, FSRC = 0.80;
pages.forEach((p, i) => { const [T, F, n, dir] = p, next = i + 1 < pages.length ? pages[i + 1][0] - FL : 52.55;
  if (F !== null) video(T - FL, T, 7736, F - FSRC, F, NB, { gainAt: 5.6 });
  photo(T, next, n, dir > 0 ? { z0: 1.0, z1: 1.07 } : { z0: 1.07, z1: 1.0 }); });
// F. from counting to measuring: the sun on the site, rays moved on each word
seq(52.55, 61.73, 'frames/sun', { last: 275 });
// G. the last three notebook pages
photo(61.73, 63.55, 51, { z0: 1.06, z1: 1.0 });
video(63.55, 63.95, 7736, 36.6, 37.4, NB, { gainAt: 5.6 });
photo(63.95, 65.70, 52, { z0: 1.0, z1: 1.06 });
video(65.70, 66.10, 7736, 38.2, 39.0, NB, { gainAt: 5.6 });
photo(66.10, 70.10, 53, { z0: 1.0, z1: 1.08 });
// H. part 2: the site itself
seq(70.10, END, 'frames/hero', { last: 194 });
// ---- captions: [start, text]; *word* = accent. Each runs until the next one or its own end mark.
const C = [
 [3.97, 'Hey guys,'], [5.00, 'I use *data*'], [5.87, 'to tell the story'], [6.73, 'of my life,'], [7.52, 'and this *roller coaster*'], [8.71, 'shows how my'], [9.61, '*October* month went.'], [10.95, null],
 [11.22, 'Now let me tell you'], [12.53, 'how it all started:'], [13.48, 'with a very simple'], [14.30, '*to-do list.*'], [15.30, null],
 [15.47, 'New city,'], [16.15, 'new job,'], [16.91, 'and every night'], [17.93, 'I wrote tomorrow'], [18.86, 'as a list of *checkboxes*'], [20.24, 'with a very simple intention'], [21.80, 'of staying *consistent*'], [22.91, 'and building *better habits.*'], [24.38, null],
 [24.45, 'But honestly,'], [26.05, 'boxes got *boring,*'], [27.32, 'and I started playing'], [28.58, 'with this *data*'], [29.19, 'and actually *drawing*'], [30.47, 'my weeks metaphorically.'], [31.88, null],
 [31.96, 'Sometimes it became'], [33.20, 'my *garden of attempts,*'], [34.36, 'a *radial clock,*'], [35.33, 'an *abacus* of my efforts,'], [36.83, 'some week had'], [37.76, 'its own *rhythm,*'], [38.75, 'or each day'], [39.25, 'with its own *face and mood,*'], [40.72, 'or its own *chemistry.*'], [42.40, null],
 [42.47, 'I also imagined'], [43.57, 'the *DNA* of my days,'], [44.75, 'or a *sky full of attempts,*'], [46.14, 'a week of'], [47.18, '*stacking balance,*'], [48.50, 'or an entire *beehive.*'], [50.10, null],
 [51.42, 'And then slowly,'], [52.55, 'I moved on'], [53.24, 'from *counting* tasks'], [54.38, 'to actually *measuring*'], [55.64, 'how my work life felt through'], [57.20, '*motivation,*'], [58.44, '*productivity,*'], [59.27, '*consistency,*'], [60.15, '*focus,*'], [60.68, 'and *confidence,*'],
 [61.73, 'just to see'], [62.53, 'how *brightly* I showed up,'], [63.95, 'or how *satisfied* I felt'], [65.29, 'with my work,'], [66.14, 'or to analyse'], [67.16, 'how I moved'], [67.93, 'from *confusion to clarity.*'], [69.90, null],
 [70.10, 'Watch *part 2*'], [71.06, 'to see how I *weave*'], [72.20, 'all this together'], [73.01, 'and converted it into'], [74.18, 'a *vibe coded*'], [74.99, '*data story.*'], [76.05, null] ];
const caps = []; let k = 0;
C.forEach((c, i) => { if (c[1] === null) return; const end = C[i + 1] ? C[i + 1][0] : END; caps.push({ t0: r(c[0]), t1: r(end), text: c[1], png: `captions/c${String(k++).padStart(3, '0')}.png` }); });
writeFileSync('timeline.json', JSON.stringify({ t0: T0, dur: +(END - T0).toFixed(3), seam: 1040, voice: 'src/voice.mp4', voiceCrop: [400, 40, 1080, 880], layers: L, captions: caps }, null, 1));
console.log('layers', L.length, 'captions', caps.length, 'dur', (END - T0).toFixed(2));
