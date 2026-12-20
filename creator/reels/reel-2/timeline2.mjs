// Part 2: the Gently Quantified site inside the laptop for the whole reel, timed to the narration; ends on a big WEAVE card.
// Times are SOURCE seconds of src/voice.mp4; converted to reel seconds.
import { writeFileSync } from 'node:fs';
const T0 = 4.3, END = 73.1, WEAVE = 69.87, r = t => +(t - T0).toFixed(4), PANEL = 920, LOW = 1590;
const L = [];
const seq = (a, b, dir, extra = {}) => L.push({ type: 'seq', t0: r(a), t1: r(b), dir, start: 0, ...extra });
seq(T0, WEAVE, 'frames/lapP2', { last: 1989 });
seq(WEAVE, END, 'frames/weave2', { last: 96 });
const seamKeys = [[0, PANEL], [r(END), PANEL]];
const C = [
 [4.56, 'This is part 2 of my data story, vibe coded,'], [7.47, 'where I show you how I weigh my days through tasks'], [10.47, 'and weave stories out of this data.'], [12.55, null],
 [12.96, 'Part 1 talked about how it all started'], [15.15, 'with Atomic Habits and a simple checklist,'], [17.49, 'converting that checklist'], [18.69, 'into creative visualisation,'],
 [20.40, 'and all those stories that I showed'], [22.26, 'lived in my notebook.'], [23.35, null],
 [23.64, 'I vibe coded an entire digital home for them,'], [26.58, 'which you can click and explore.'], [28.10, null],
 [28.56, 'Then one morning I noticed'], [30.76, 'that the boxes were ticking themselves.'], [32.70, 'The routine moved off into me,'], [34.60, 'and I actually did not need counting anymore.'], [37.15, null],
 [37.47, 'The habits went quiet'], [39.18, 'and the work got loud,'], [40.77, 'and productivity needed a much bigger meaning,'], [43.57, 'and I started measuring how I worked,'],
 [45.70, 'and my visuals also transitioned,'], [48.12, 'where I went deeper,'], [49.70, 'trying to understand what shaped my week.'], [52.25, null],
 [52.68, 'Eventually, I wanted to capture more than a month.'], [55.87, 'October was a whole ride:'], [57.86, 'ups, downs, loops,'], [59.54, 'unexpected turns, a few tunnels,'],
 [62.24, 'nights of Navratri, my birthday month'], [64.44, 'and a very heavy work month.'], [66.45, null],
 [66.90, 'November is still in progress'], [68.52, 'and even more fun,'], [69.87, 'so comment “weave”'], [71.25, "and I'll send you the link."], [72.75, null] ];
const captions = []; let k = 0;
C.forEach((c, i) => { if (c[1] === null) return; const end = C[i + 1] ? C[i + 1][0] : END; captions.push({ t0: r(c[0]), t1: r(end), text: c[1], png: `captions/c${String(k++).padStart(3, '0')}.png` }); });
writeFileSync('timeline2.json', JSON.stringify({ t0: T0, dur: +(END - T0).toFixed(3), panel: PANEL, low: LOW, herCX: 930, seamKeys, voice: 'src/voice.mp4', layers: L, overlays: [], captions }, null, 1));
console.log('layers', L.length, 'captions', captions.length, 'dur', (END - T0).toFixed(2));
