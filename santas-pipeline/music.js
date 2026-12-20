/* Santa's Pipeline: background music.
   Four songs to pick from the music button, each an original arrangement of a public-domain
   tune, played by a tiny synth (no audio files):
     Rockin' Jingle Bells  Jingle Bells as a 50s rock and roll shuffle: boogie bass, piano, claps
     Carol of the Bells    the Ukrainian bell carol on a music box and handbells
     Silent Night          a fireside jazz waltz: electric piano, upright bass, brushes, celesta
     Sleigh ride medley    the first band: Jingle Bells, Deck the Halls, We Wish You
   Every song is in G major or its relative E minor, the key every game sound is tuned to
   (see G.snap in core.js), so the toys and the band always play in one key.
   While a gift is being played the band slows down, goes soft and muffled and the drums
   drop out; when the gift closes the full band comes back. The game's sounds share the
   band's small room (G.room), so they sit in the same space. */
(function () {
  'use strict';
  var G = window.G;
  var LEVEL = 0.62, PLAYING_GIFT = 0.5, OPEN = 7000, MUFFLED = 1000, SLOW = 0.8;
  var SAVED = 'santas-pipeline-song', FIRST = 'rockin';

  var SEMI = { C: 0, 'C#': 1, Db: 1, D: 2, 'D#': 3, Eb: 3, E: 4, F: 5, 'F#': 6, Gb: 6, G: 7, 'G#': 8, Ab: 8, A: 9, Bb: 10, B: 11 };
  function midi(n) { var m = /^([A-G][#b]?)(\d)$/.exec(n); return (parseInt(m[2], 10) + 1) * 12 + SEMI[m[1]]; }
  function mhz(m) { return 440 * Math.pow(2, (m - 69) / 12); }
  function hz(n, shift) { return mhz(midi(n) + (shift || 0)); }
  function wrap(pc, lo) { return lo + ((pc - lo) % 12 + 12) % 12; }

  /* a chord from its name (Gmaj7, Em/D, C#m7b5): close voicing from G3 up, bass from E2 up */
  var QUAL = { '': [0, 4, 7], m: [0, 3, 7], 7: [0, 4, 7, 10], m7: [0, 3, 7, 10], maj7: [0, 4, 7, 11], 6: [0, 4, 7, 9],
    m6: [0, 3, 7, 9], m7b5: [0, 3, 6, 10], maj9: [4, 7, 11, 14] };
  function chord(sym) {
    var m = /^([A-G][#b]?)([^/]*)(?:\/([A-G][#b]?))?$/.exec(sym), root = SEMI[m[1]], iv = QUAL[m[2]];
    return {
      tones: iv.map(function (i) { return wrap(root + i, 55); }).sort(function (a, b) { return a - b; }),
      root: root, third: iv.indexOf(3) >= 0 ? 3 : 4, bass: wrap(m[3] ? SEMI[m[3]] : root, 40)
    };
  }
  function freqs(list, shift) { return list.map(function (m) { return mhz(m + (shift || 0)); }); }

  /* a tiny score: write in beats, get seconds. `swing` pushes the off-beat eighth late (2/3 = shuffle) */
  function Score(bpm, swing) { this.B = 60 / bpm; this.sw = swing || 0; this.ev = []; }
  Score.prototype.t = function (beat) {
    var whole = Math.floor(beat + 1e-6), fr = beat - whole;
    if (this.sw && Math.abs(fr - 0.5) < 1e-3) fr = this.sw;
    return (whole + fr) * this.B;
  };
  Score.prototype.add = function (beat, k, o) { o = o || {}; o.t = this.t(beat); o.k = k; this.ev.push(o); };
  /* a tune as note:beats (r = rest), played by instrument k, `shift` semitones up */
  Score.prototype.mel = function (at, tune, k, shift, v) {
    var pos = at, self = this;
    tune.trim().split(/\s+/).forEach(function (tok) {
      var p = tok.split(':'), d = parseFloat(p[1]);
      if (p[0] !== 'r') self.add(pos, k, { f: hz(p[0], shift), d: d * self.B, v: v });
      pos += d;
    });
    return pos - at;
  };
  Score.prototype.done = function (id, name, note, beats, gain) {
    this.ev.sort(function (a, b) { return a.t - b.t; });
    return { id: id, name: name, note: note, ev: this.ev, loop: beats * this.B, gain: gain };
  };

  /* ================= 1. Rockin' Jingle Bells: a 50s rock and roll shuffle ================= */
  var JB_VERSE = 'D4:1 B4:1 A4:1 G4:1 D4:3 D4:.5 D4:.5 D4:1 B4:1 A4:1 G4:1 E4:4 E4:1 C5:1 B4:1 A4:1 F#4:4 ' +
    'D5:1 D5:1 C5:1 A4:1 B4:4 D4:1 B4:1 A4:1 G4:1 D4:4 D4:1 B4:1 A4:1 G4:1 E4:3 E4:1 ' +
    'E4:1 C5:1 B4:1 A4:1 D5:1 D5:1 D5:1 D5:1 E5:1 D5:1 C5:1 A4:1 G4:3 D5:1';
  var JB_CHORUS = 'B4:1 B4:1 B4:2 B4:1 B4:1 B4:2 B4:1 D5:1 G4:1.5 A4:.5 B4:4 ' +
    'C5:1 C5:1 C5:1.5 C5:.5 C5:1 B4:1 B4:1 B4:.5 B4:.5 B4:1 A4:1 A4:1 B4:1 A4:2 D5:2 ' +
    'B4:1 B4:1 B4:2 B4:1 B4:1 B4:2 B4:1 D5:1 G4:1.5 A4:.5 B4:4 ' +
    'C5:1 C5:1 C5:1.5 C5:.5 C5:1 B4:1 B4:1 B4:.5 B4:.5 D5:1 D5:1 C5:1 A4:1 G4:4';
  function rockin() {
    var s = new Score(138, 2 / 3), n = 0;
    function bar(i, sym, big) {
      var c = chord(sym), at = i * 4, low = wrap(c.root, 36), fs = freqs(c.tones);
      [0, c.third, 7, 9].forEach(function (iv, b) { s.add(at + b, 'upright', { f: mhz(low + iv), v: 0.07, d: 0.42 }); });
      for (var e = 0; e < 8; e++) {
        s.add(at + e / 2, 'keys', { fs: fs, v: e === 2 || e === 6 ? 0.012 : e % 2 ? 0.0055 : 0.008, d: e % 2 ? 0.12 : 0.2 });
        s.add(at + e / 2, 'bells', { acc: e % 2 === 0 });
      }
      s.add(at, 'kick'); s.add(at + 2, 'kick', { soft: true }); s.add(at + 2.5, 'kick', { soft: true });
      s.add(at + 1, 'snare'); s.add(at + 3, 'snare');
      if (big) {
        s.add(at + 1, 'clap', { v: 0.024 }); s.add(at + 3, 'clap', { v: 0.024 });
        s.add(at, 'choir', { fs: freqs(c.tones, 12), v: 0.0018, d: 4 * s.B });
      }
    }
    /* intro: piano triplets and a bell tree, a snare fill into the verse */
    s.add(0, 'belltree', { v: 0.03 });
    ['G', 'D7'].forEach(function (sym) {
      var c = chord(sym), fs = freqs(c.tones, 12);
      for (var k = 0; k < 12; k++) s.add(n * 4 + k / 3, 'keys', { fs: fs, v: k % 3 ? 0.006 : 0.011, d: 0.15 });
      s.add(n * 4, 'upright', { f: mhz(wrap(c.root, 36)), v: 0.075, d: 1.2 });
      n++;
    });
    [3, 3 + 1 / 3, 3 + 2 / 3].forEach(function (b) { s.add(4 + b, 'snare'); });
    /* verse, then the chorus twice: the second time with claps and a choir */
    s.add(n * 4, 'belltree', { v: 0.022 });
    s.mel(n * 4, JB_VERSE, 'glock', 12, 0.048);
    'G G G C Am D D7 G G G G C Am D7 D7 G'.split(' ').forEach(function (sym, i) { bar(n + i, sym); });
    n += 16;
    [false, true].forEach(function (big) {
      s.add(n * 4, 'belltree', { v: 0.03 });
      s.mel(n * 4, JB_CHORUS, 'glock', 12, 0.05);
      if (big) s.mel(n * 4, JB_CHORUS, 'vibes', 0, 0.022);
      'G G G G C G A7 D7 G G G G C G D7 G'.split(' ').forEach(function (sym, i) { bar(n + i, sym, big); });
      n += 16;
    });
    /* ending: one last ringing G and a breath */
    s.add(n * 4, 'belltree', { v: 0.034 });
    s.add(n * 4, 'keys', { fs: freqs(chord('G6').tones, 12), v: 0.012, d: 2.2 });
    s.add(n * 4, 'glock', { f: hz('G6'), v: 0.045 });
    s.add(n * 4, 'upright', { f: mhz(43), v: 0.08, d: 1.8 });
    s.add(n * 4, 'kick');
    n += 2;
    return s.done('rockin', 'Rockin\' Jingle Bells', '50s rock and roll', n * 4, 0.66);
  }

  /* ================= 2. Carol of the Bells: music box and handbells, in E minor ================= */
  function carol() {
    var s = new Score(150), n = 0;
    var CYCLE = ['Em', 'Em/D', 'C#m7b5', 'Cmaj7'], LOW = [40, 38, 37, 36];
    var BELLS = 'G5:1 F#5:.5 G5:.5 E5:1', HIGH = 'B5:1 A5:.5 B5:.5 G5:1';
    var MERRY = 'B5:.5 B5:.5 A5:.5 A5:.5 G5:1 F#5:.5 F#5:.5 E5:.5 E5:.5 D5:1 E5:.5 E5:.5 F#5:.5 G5:.5 E5:1 B4:3 ' +
      'B5:.5 B5:.5 A5:.5 A5:.5 G5:1 A5:.5 A5:.5 G5:.5 G5:.5 F#5:1 G5:.5 G5:.5 F#5:.5 F#5:.5 E5:1 E5:3';
    function bar(o) {
      var k = n % 4, at = n * 3, c = chord(CYCLE[k]);
      if (o.box) s.mel(at, BELLS, 'musicbox', 0, o.box);
      if (o.low) s.mel(at, BELLS, 'celesta', -12, o.low);
      if (o.high) s.mel(at, HIGH, 'musicbox', 0, o.high);
      if (o.bass) s.add(at, 'pluck', { f: mhz(LOW[k]), v: o.bass, d: 1.1 });
      if (o.dong) s.add(at, 'handbell', { f: mhz(k % 2 ? 59 : 64), v: o.dong });
      if (o.choir) s.add(at, 'choir', { fs: freqs(c.tones), v: o.choir, d: 3 * s.B });
      if (o.bells) for (var b = 0; b < 3; b++) s.add(at + b, 'bells', { acc: b === 0 });
      if (o.kick) s.add(at, 'kick', { soft: true });
      n++;
    }
    var i;
    for (i = 0; i < 4; i++) bar({ box: 0.05 });
    for (i = 0; i < 4; i++) bar({ box: 0.05, bass: 0.07 });
    for (i = 0; i < 8; i++) bar({ box: 0.048, low: 0.028, bass: 0.07, dong: 0.028 });
    s.add(n * 3, 'belltree', { v: 0.026 });
    for (i = 0; i < 8; i++) bar({ box: 0.038, high: 0.03, bass: 0.07, dong: 0.026, choir: 0.0012, bells: 1, kick: 1 });
    s.add(n * 3, 'belltree', { v: 0.03 });
    s.mel(n * 3, MERRY, 'handbell', 0, 0.03);
    for (i = 0; i < 8; i++) bar({ box: 0.03, bass: 0.075, dong: 0.024, choir: 0.0014, bells: 1, kick: 1 });
    for (i = 0; i < 6; i++) bar({ box: 0.046 - i * 0.004, bass: 0.06, dong: 0.026 });
    bar({ box: 0.022, dong: 0.026 });
    s.add(n * 3, 'belltree', { v: 0.024 });
    s.add(n * 3, 'handbell', { f: mhz(52), v: 0.05 });
    s.add(n * 3, 'pluck', { f: mhz(40), v: 0.08, d: 2.4 });
    n++;
    return s.done('carol', 'Carol of the Bells', 'music box and bells', n * 3, 0.62);
  }

  /* ================= 3. Silent Night: a fireside jazz waltz ================= */
  var SN_TUNE = 'D5:1.5 E5:.5 D5:1 B4:3 D5:1.5 E5:.5 D5:1 B4:3 A5:2 A5:1 F#5:3 G5:2 G5:1 D5:3 ' +
    'E5:2 E5:1 G5:1.5 F#5:.5 E5:1 D5:1.5 E5:.5 D5:1 B4:3 E5:2 E5:1 G5:1.5 F#5:.5 E5:1 D5:1.5 E5:.5 D5:1 B4:3 ' +
    'A5:2 A5:1 C6:1.5 A5:.5 F#5:1 G5:3 B5:3 G5:1.5 D5:.5 B4:1 D5:1.5 C5:.5 A4:1 G4:3 r:3';
  var SN_HEAD = 'Gmaj7 G6 Gmaj7 G6 Am7 D7 Gmaj7 E7 Cmaj7 Am7 Gmaj7 E7 Cmaj7 Am7 Gmaj7 E7 Am7 D7 Gmaj7 Em7 G6 D7 G6 D7';
  function fireside() {
    var s = new Score(120, 2 / 3), n = 0;
    function bar(sym, next, o) {
      var c = chord(sym), at = n * 3, root = wrap(c.root, 40), five = root + 7 > 52 ? root - 5 : root + 7;
      var walk = next ? wrap(chord(next).root, 40) - 1 : root + 4, fs = freqs(c.tones);
      s.add(at, 'upright', { f: mhz(root), v: 0.08, d: 0.9 });
      s.add(at + 1, 'upright', { f: mhz(five), v: 0.062, d: 0.8 });
      s.add(at + 2, 'upright', { f: mhz(walk), v: 0.058, d: 0.7 });
      s.add(at, 'ep', { fs: fs, v: 0.0105, d: 1.1 });
      s.add(at + 1.5, 'ep', { fs: fs, v: 0.0075, d: 0.45 });
      s.add(at, 'swish', { v: 0.011, d: 3 * s.B });
      [[0, 0.011], [1, 0.007], [1.5, 0.005], [2, 0.008]].forEach(function (p) { s.add(at + p[0], 'ride', { v: p[1] }); });
      s.add(at, 'kick', { v: 0.03 });
      if (o && o.bells) for (var b = 0; b < 3; b++) s.add(at + b, 'bells', { acc: b === 0 });
      if (o && o.choir) s.add(at, 'choir', { fs: freqs(c.tones, 12), v: 0.0014, d: 3 * s.B });
      n++;
    }
    /* intro: a celesta twinkling over a turnaround */
    s.mel(0, 'B5:1 D6:1 F#6:1 G5:1 B5:1 D6:1 C6:1 E6:1 G6:1 F#6:1 E6:.5 D6:.5 r:1', 'celesta', 0, 0.026);
    var INTRO = ['Gmaj7', 'Em7', 'Am7', 'D7'], HEAD = SN_HEAD.split(' ');
    INTRO.forEach(function (sym, i) { bar(sym, INTRO[i + 1] || HEAD[0]); });
    /* the tune twice: the second time a vibraphone joins under it, with a choir and sleigh bells */
    [false, true].forEach(function (big) {
      s.mel(n * 3, SN_TUNE, 'celesta', 0, 0.05);
      if (big) s.mel(n * 3, SN_TUNE, 'vibes', -12, 0.026);
      HEAD.forEach(function (sym, i) { bar(sym, HEAD[i + 1] || (big ? 'Cm6' : HEAD[0]), big ? { bells: 1, choir: 1 } : null); });
    });
    /* ending: the cosy minor four, then home, with a bell tree */
    s.mel(n * 3, 'Eb5:1.5 D5:1.5 B5:3', 'celesta', 0, 0.045);
    bar('Cm6', 'Gmaj9');
    s.add(n * 3, 'belltree', { v: 0.026 });
    bar('Gmaj9', INTRO[0]);
    return s.done('fireside', 'Silent Night', 'fireside jazz', n * 3, 0.6);
  }

  /* ================= 4. Sleigh ride medley: the first band ================= */
  /* chord name: chord voicing and bass root (the fifth is added for the oom-pah) */
  var CH = {
    G: [['G3', 'B3', 'D4'], 'G2'], C: [['G3', 'C4', 'E4'], 'C3'], D: [['F#3', 'A3', 'D4'], 'D3'],
    D7: [['F#3', 'A3', 'C4'], 'D3'], A7: [['G3', 'C#4', 'E4'], 'A2'], B7: [['F#3', 'A3', 'D#4'], 'B2'],
    Em: [['G3', 'B3', 'E4'], 'E2']
  };
  var SONGS = [
    { bpm: 124, beats: 4, oct: 0, chords: 'G D7', mel: 'r:8' },
    { bpm: 124, beats: 4, oct: 12, chords: 'G G G G C G A7 D7 G G G G C G D7 G', mel: JB_CHORUS },
    { bpm: 120, beats: 4, oct: 0, chords: 'G G D7 G G G D7 G D7 G G D G G C G',
      mel: 'D5:1.5 C5:.5 B4:1 A4:1 G4:1 A4:1 B4:1 G4:1 A4:.5 B4:.5 C5:.5 A4:.5 B4:1.5 A4:.5 G4:1 F#4:1 G4:2 ' +
           'D5:1.5 C5:.5 B4:1 A4:1 G4:1 A4:1 B4:1 G4:1 A4:.5 B4:.5 C5:.5 A4:.5 B4:1.5 A4:.5 G4:1 F#4:1 G4:2 ' +
           'A4:1.5 B4:.5 C5:1 A4:1 B4:1.5 C5:.5 D5:1 A4:1 B4:.5 C5:.5 D5:1 E5:.5 F#5:.5 G5:1 F#5:1 E5:1 D5:2 ' +
           'D5:1.5 C5:.5 B4:1 A4:1 G4:1 A4:1 B4:1 G4:1 E5:.5 E5:.5 E5:.5 E5:.5 D5:1.5 C5:.5 B4:1 A4:1 G4:2' },
    { bpm: 152, beats: 3, oct: 12, chords: 'D G C A7 D B7 Em D7 G',
      mel: 'r:2 D4:1 G4:1 G4:.5 A4:.5 G4:.5 F#4:.5 E4:1 E4:1 E4:1 A4:1 A4:.5 B4:.5 A4:.5 G4:.5 F#4:1 D4:1 D4:1 ' +
           'B4:1 B4:.5 C5:.5 B4:.5 A4:.5 G4:1 E4:1 D4:.5 D4:.5 E4:1 A4:1 F#4:1 G4:3' }
  ];
  function medley() {
    var events = [], LOOP = 0;
    SONGS.forEach(function (s) {
      var B = 60 / s.bpm, chords = s.chords.split(' '), pos = 0;
      s.mel.split(' ').forEach(function (tok) {
        var p = tok.split(':'), d = parseFloat(p[1]);
        if (p[0] !== 'r') events.push({ t: LOOP + pos * B, k: 'lead', f: hz(p[0], s.oct), d: d * B, acc: pos % s.beats === 0 });
        pos += d;
      });
      chords.forEach(function (c, b) {
        var bt = LOOP + b * s.beats * B, fifth = hz(CH[c][1], 7), root = hz(CH[c][1]);
        events.push({ t: bt, k: 'pad', c: c, d: s.beats * B });
        events.push({ t: bt, k: 'bass', f: root });
        events.push({ t: bt, k: 'kick' });
        if (s.beats === 4) {
          events.push({ t: bt + 2 * B, k: 'bass', f: fifth });
          events.push({ t: bt + 2 * B, k: 'kick', soft: true });
          events.push({ t: bt + B, k: 'stab', c: c }, { t: bt + 3 * B, k: 'stab', c: c });
          events.push({ t: bt + B, k: 'snare' }, { t: bt + 3 * B, k: 'snare' });
        } else {
          events.push({ t: bt + B, k: 'stab', c: c }, { t: bt + 2 * B, k: 'stab', c: c, soft: true });
        }
        for (var e = 0; e < s.beats * 2; e++) events.push({ t: bt + e * B / 2, k: 'bells', acc: e % 2 === 0 });
      });
      LOOP += chords.length * s.beats * B;
    });
    events.sort(function (a, b) { return a.t - b.t; });
    return { id: 'medley', name: 'Sleigh ride medley', note: 'three carols', ev: events, loop: LOOP, gain: 1 };
  }

  var TRACKS = [rockin(), carol(), fireside(), medley()], BY = {};
  TRACKS.forEach(function (tr) { BY[tr.id] = tr; });
  var saved = null;
  try { saved = window.localStorage.getItem(SAVED); } catch (e) { /* no storage in this frame */ }
  var cur = BY[saved] || BY[FIRST];

  /* ---- the band ---- */
  var ctx = null, master, tone, bus, drums, send, noiseBuf, padTone, choirTone;
  function graph() {
    if (bus) return true;
    ctx = G.ctx && G.ctx();
    if (!ctx) return false;
    master = ctx.createGain(); master.gain.value = 0.0001; master.connect(ctx.destination);
    tone = ctx.createBiquadFilter(); tone.type = 'lowpass'; tone.frequency.value = OPEN; tone.Q.value = 0.5; tone.connect(master);
    bus = ctx.createGain(); bus.connect(tone);
    drums = ctx.createGain(); drums.connect(tone);
    padTone = ctx.createBiquadFilter(); padTone.type = 'lowpass'; padTone.frequency.value = 1400; padTone.connect(bus);
    var len = Math.floor(ctx.sampleRate * 1.6), imp = ctx.createBuffer(2, len, ctx.sampleRate);
    for (var ch = 0; ch < 2; ch++) { var d = imp.getChannelData(ch); for (var i = 0; i < len; i++) d[i] = (Math.random() * 2 - 1) * Math.pow(1 - i / len, 3.5); }
    var verb = ctx.createConvolver(); verb.buffer = imp;
    send = ctx.createGain(); send.gain.value = 0.16; send.connect(verb); verb.connect(tone);
    choirTone = ctx.createBiquadFilter(); choirTone.type = 'lowpass'; choirTone.frequency.value = 950; choirTone.Q.value = 0.7;
    choirTone.connect(bus); choirTone.connect(send);
    /* the same room for the game's sounds, straight to the speakers */
    var room = ctx.createConvolver(); room.buffer = imp;
    G.room = ctx.createGain(); G.room.gain.value = 0.1; G.room.connect(room); room.connect(ctx.destination);
    var n = ctx.sampleRate, nb = ctx.createBuffer(1, n, ctx.sampleRate), nd = nb.getChannelData(0);
    for (var j = 0; j < n; j++) nd[j] = Math.random() * 2 - 1;
    noiseBuf = nb;
    return true;
  }
  function voice(type, f, t, peak, attack, decay, dest, wet) {
    var o = ctx.createOscillator(), g = ctx.createGain();
    o.type = type; o.frequency.value = f;
    g.gain.setValueAtTime(0.0001, t);
    g.gain.linearRampToValueAtTime(peak, t + attack);
    g.gain.exponentialRampToValueAtTime(0.0001, t + decay);
    o.connect(g); g.connect(dest); if (wet) g.connect(send);
    o.start(t); o.stop(t + decay + 0.05);
    return o;
  }
  /* the medley's lead is the game's own bell: a sine, its octave and a little twelfth */
  function lead(f, t, d, acc) {
    var v = acc ? 0.072 : 0.058, dec = Math.min(1.3, Math.max(0.5, d * 0.9));
    voice('sine', f, t, v, 0.005, dec, bus, true);
    voice('sine', f * 2.01, t, v * 0.4, 0.004, dec * 0.6, bus, true);
    voice('triangle', f * 3.02, t, v * 0.16, 0.003, 0.2, bus, false);
  }
  function pad(name, t, d) {
    CH[name][0].forEach(function (n) {
      var g = ctx.createGain(), o = ctx.createOscillator(), end = t + d + 0.5;
      o.type = 'triangle'; o.frequency.value = hz(n);
      g.gain.setValueAtTime(0.0001, t);
      g.gain.linearRampToValueAtTime(0.007, t + 0.25);
      g.gain.setValueAtTime(0.007, t + d);
      g.gain.exponentialRampToValueAtTime(0.0001, end);
      o.connect(g); g.connect(padTone); o.start(t); o.stop(end + 0.05);
    });
  }
  function stab(name, t, soft) {
    CH[name][0].forEach(function (n) { voice('triangle', hz(n, 12), t, soft ? 0.011 : 0.015, 0.004, 0.16, bus, false); });
  }
  function bass(f, t) { voice('triangle', f, t, 0.085, 0.006, 0.34, bus, false); }
  function kick(t, soft, v) {
    var g = ctx.createGain(), o = ctx.createOscillator();
    o.type = 'sine'; o.frequency.setValueAtTime(120, t); o.frequency.exponentialRampToValueAtTime(48, t + 0.12);
    g.gain.setValueAtTime(0.0001, t); g.gain.linearRampToValueAtTime(v || (soft ? 0.05 : 0.075), t + 0.004); g.gain.exponentialRampToValueAtTime(0.0001, t + 0.2);
    o.connect(g); g.connect(drums); o.start(t); o.stop(t + 0.25);
  }
  function hiss(t, dur, vol, type, freq) {
    var s = ctx.createBufferSource(), f = ctx.createBiquadFilter(), g = ctx.createGain();
    s.buffer = noiseBuf; f.type = type; f.frequency.value = freq; f.Q.value = 0.7;
    g.gain.setValueAtTime(0.0001, t); g.gain.linearRampToValueAtTime(vol, t + 0.003); g.gain.exponentialRampToValueAtTime(0.0001, t + dur);
    s.connect(f); f.connect(g); g.connect(drums);
    s.start(t, Math.random() * 0.8, dur + 0.05);
  }
  /* brushes: a slow swish of noise that rises and falls through the bar */
  function swish(t, d, v) {
    var s = ctx.createBufferSource(), f = ctx.createBiquadFilter(), g = ctx.createGain();
    s.buffer = noiseBuf; s.loop = true; f.type = 'bandpass'; f.frequency.value = 2400; f.Q.value = 0.6;
    g.gain.setValueAtTime(0.0001, t); g.gain.linearRampToValueAtTime(v, t + d * 0.45); g.gain.linearRampToValueAtTime(0.0001, t + d);
    s.connect(f); f.connect(g); g.connect(drums); s.start(t, Math.random() * 0.5); s.stop(t + d + 0.05);
  }
  function clap(t, v) { for (var i = 0; i < 3; i++) hiss(t + i * 0.011, i === 2 ? 0.12 : 0.02, v, 'bandpass', 1400); }
  /* bells and keys */
  function glock(f, t, v) {
    voice('sine', f, t, v, 0.002, 1.4, bus, true);
    voice('sine', f * 2.76, t, v * 0.2, 0.002, 0.3, bus, true);
    voice('sine', f * 5.4, t, v * 0.06, 0.001, 0.09, bus, false);
  }
  function musicbox(f, t, v) {
    voice('sine', f, t, v, 0.001, 1.1, bus, true);
    voice('sine', f * 2, t, v * 0.26, 0.001, 0.45, bus, true);
    voice('sine', f * 4.2, t, v * 0.07, 0.001, 0.08, bus, false);
  }
  /* handbells ring a twelfth above their note, and ring long */
  function handbell(f, t, v) {
    voice('sine', f, t, v, 0.003, 2.4, bus, true);
    voice('sine', f * 3, t, v * 0.28, 0.002, 1.1, bus, true);
    voice('sine', f * 4.9, t, v * 0.05, 0.001, 0.25, bus, false);
  }
  function celesta(f, t, v, d) {
    var dec = Math.min(1.6, Math.max(0.7, d * 1.1));
    voice('sine', f, t, v, 0.003, dec, bus, true);
    voice('sine', f * 2, t, v * 0.22, 0.002, dec * 0.5, bus, true);
    voice('sine', f * 4, t, v * 0.05, 0.001, 0.12, bus, false);
  }
  /* vibraphone: a soft mallet with a slow wobble */
  function vibes(f, t, v, d) {
    var dec = Math.max(0.9, d * 1.2), o = ctx.createOscillator(), g = ctx.createGain(), trem = ctx.createGain(), lfo = ctx.createOscillator(), depth = ctx.createGain();
    o.type = 'sine'; o.frequency.value = f; lfo.frequency.value = 5.2; depth.gain.value = 0.25; trem.gain.value = 0.75;
    g.gain.setValueAtTime(0.0001, t); g.gain.linearRampToValueAtTime(v, t + 0.01); g.gain.exponentialRampToValueAtTime(0.0001, t + dec);
    lfo.connect(depth); depth.connect(trem.gain);
    o.connect(g); g.connect(trem); trem.connect(bus); trem.connect(send);
    o.start(t); lfo.start(t); o.stop(t + dec + 0.05); lfo.stop(t + dec + 0.05);
  }
  function keys(fs, t, v, d) { fs.forEach(function (f) { voice('triangle', f, t, v, 0.003, d, bus, false); }); }
  /* electric piano: a round body and a small bell on the attack */
  function ep(fs, t, v, d) {
    fs.forEach(function (f) {
      voice('sine', f, t, v, 0.006, d + 0.5, bus, true);
      voice('sine', f * 2, t, v * 0.18, 0.002, 0.25, bus, false);
      voice('sine', f * 7.02, t, v * 0.03, 0.001, 0.05, bus, false);
    });
  }
  function upright(f, t, v, d) {
    voice('triangle', f, t, v, 0.008, d, bus, false);
    voice('sine', f, t, v * 0.6, 0.01, d * 1.2, bus, false);
  }
  /* a soft "ooh": two slightly detuned saws per note through a dark filter */
  function choir(fs, t, v, d) {
    var end = t + Math.max(0.6, d) + 0.6;
    fs.forEach(function (f) {
      [-7, 7].forEach(function (cents) {
        var o = ctx.createOscillator(), g = ctx.createGain();
        o.type = 'sawtooth'; o.frequency.value = f; o.detune.value = cents;
        g.gain.setValueAtTime(0.0001, t); g.gain.linearRampToValueAtTime(v, t + 0.45); g.gain.setValueAtTime(v, end - 0.6);
        g.gain.exponentialRampToValueAtTime(0.0001, end);
        o.connect(g); g.connect(choirTone); o.start(t); o.stop(end + 0.05);
      });
    });
  }
  /* a bell tree: a quick shimmer down through the high notes of G major */
  var TREE = [2637, 2349, 1976, 1760, 1568, 1319, 1175, 988, 784];
  function belltree(t, v) {
    TREE.forEach(function (f, i) {
      var at = t + i * 0.045;
      voice('sine', f, at, v * (1 - i * 0.06), 0.001, 0.5, bus, true);
      voice('sine', f * 2.76, at, v * 0.12, 0.001, 0.08, bus, false);
    });
  }
  function play(ev, t) {
    var d = (ev.d || 0) / rate;
    try {
      switch (ev.k) {
        case 'lead': lead(ev.f, t, ev.d, ev.acc); break;
        case 'pad': pad(ev.c, t, d); break;
        case 'stab': stab(ev.c, t, ev.soft); break;
        case 'bass': bass(ev.f, t); break;
        case 'kick': kick(t, ev.soft, ev.v); break;
        case 'snare': hiss(t, 0.11, 0.022, 'bandpass', 2300); break;
        case 'bells': hiss(t, 0.05, ev.acc ? 0.02 : 0.012, 'highpass', 7600); break;
        case 'ride': hiss(t, 0.22, ev.v, 'highpass', 6500); break;
        case 'swish': swish(t, d, ev.v); break;
        case 'clap': clap(t, ev.v); break;
        case 'glock': glock(ev.f, t, ev.v); break;
        case 'musicbox': musicbox(ev.f, t, ev.v); break;
        case 'handbell': handbell(ev.f, t, ev.v); break;
        case 'celesta': celesta(ev.f, t, ev.v, d); break;
        case 'vibes': vibes(ev.f, t, ev.v, d); break;
        case 'keys': keys(ev.fs, t, ev.v, d); break;
        case 'ep': ep(ev.fs, t, ev.v, d); break;
        case 'upright': upright(ev.f, t, ev.v, d); break;
        case 'pluck': voice('triangle', ev.f, t, ev.v, 0.004, d, bus, false); break;
        case 'choir': choir(ev.fs, t, ev.v, d); break;
        case 'belltree': belltree(t, ev.v); break;
      }
    } catch (e) { /* skip a note rather than stop the song */ }
  }

  /* ---- the scheduler: looks 0.3 s ahead and books notes on the audio clock.
     Song time runs at `rate` from an anchor (a0 on the audio clock = l0 in song time),
     so the tempo can ease down while a gift is open and back up after. ---- */
  var playing = false, timer = null, idx = 0, loops = 0, inGift = false;
  var a0 = 0, l0 = 0, rate = 1, horizon = 0;
  function tick() {
    if (!playing || !ctx) return;
    var now = ctx.currentTime, ahead = now + 0.3, ev = cur.ev;
    for (var guard = 0; guard < 600; guard++) {
      if (idx >= ev.length) { idx = 0; loops++; }
      var e = ev[idx], t = a0 + (loops * cur.loop + e.t - l0) / rate;
      if (t > ahead) break;
      if (t >= now - 0.03) play(e, t);
      idx++;
    }
    horizon = ahead;
  }
  /* change speed from the point already booked, so no note is moved or doubled */
  function setRate(r) {
    if (!ctx || r === rate) return;
    var h = Math.max(horizon, ctx.currentTime);
    l0 = l0 + (h - a0) * rate; a0 = h; rate = r;
  }
  function glide(param, v, s) {
    var now = ctx.currentTime;
    param.cancelScheduledValues(now);
    param.setValueAtTime(Math.max(0.0001, param.value), now);
    param.exponentialRampToValueAtTime(Math.max(0.0001, v), now + s);
  }
  function level() { return LEVEL * cur.gain * (inGift ? PLAYING_GIFT : 1); }
  function mix(s) {
    if (!master) return;
    glide(master.gain, playing ? level() : 0.0001, s);
    glide(tone.frequency, inGift ? MUFFLED : OPEN, s);
    glide(drums.gain, inGift ? 0.0001 : 1, s);
  }

  G.music = {
    songs: TRACKS.map(function (tr) { return { id: tr.id, name: tr.name, note: tr.note }; }),
    current: function () { return cur.id; },
    /* switch songs: the band dips, the new song starts from its top */
    use: function (id) {
      if (!BY[id] || BY[id] === cur) return;
      cur = BY[id]; idx = 0; loops = 0;
      try { window.localStorage.setItem(SAVED, id); } catch (e) { /* no storage in this frame */ }
      if (!playing || !ctx) return;
      var now = ctx.currentTime, start = Math.max(horizon, now) + 0.12, g = master.gain;
      a0 = start; l0 = 0; horizon = start;
      g.cancelScheduledValues(now);
      g.setValueAtTime(Math.max(0.0001, g.value), now);
      g.exponentialRampToValueAtTime(0.0001, now + 0.25);
      g.setValueAtTime(0.0001, start);
      g.exponentialRampToValueAtTime(level(), start + 0.6);
    },
    start: function () {
      if (playing || G.muted || !graph()) return;
      if (ctx.state === 'suspended') { try { ctx.resume(); } catch (e) { /* stays quiet */ } }
      playing = true;
      rate = inGift ? SLOW : 1;
      if (idx >= cur.ev.length) idx = 0;
      a0 = ctx.currentTime + 0.1; l0 = loops * cur.loop + (cur.ev[idx] ? cur.ev[idx].t : 0); horizon = a0;
      mix(1.5);
      tick();
      timer = setInterval(tick, 60);
    },
    stop: function () {
      if (!playing) return;
      playing = false;
      clearInterval(timer);
      mix(0.3);
    },
    /* true while a gift is being played: slower, soft, muffled, no drums */
    duck: function (on) {
      inGift = !!on;
      if (!playing) return;
      setRate(on ? SLOW : 1);
      mix(on ? 0.5 : 0.8);
    },
    playing: function () { return playing; },
    node: function () { return master; }
  };

  /* pause with the tab, pick up where it left off */
  document.addEventListener('visibilitychange', function () {
    if (!ctx) return;
    try { if (document.hidden) ctx.suspend(); else if (!G.muted) ctx.resume(); } catch (e) { /* ignore */ }
  });
})();
