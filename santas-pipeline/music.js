/* Santa's Pipeline: background music.
   A bouncy sleigh-ride medley of public-domain carols (Jingle Bells, Deck the Halls,
   We Wish You a Merry Christmas), all in G major, played by a tiny synth.
   The lead is the same bell the game uses for its sounds, and every game sound is tuned
   to G major (see G.snap in core.js), so the toys and the band play in one key.
   While a gift is being played the band slows down, goes soft and muffled and the drums
   drop out; when the gift closes the full band comes back. The game's sounds share the
   band's small room (G.room), so they sit in the same space. No audio files. */
(function () {
  'use strict';
  var G = window.G;
  var LEVEL = 0.62, PLAYING_GIFT = 0.5, OPEN = 7000, MUFFLED = 1000, SLOW = 0.8;

  var SEMI = { C: 0, 'C#': 1, D: 2, 'D#': 3, Eb: 3, E: 4, F: 5, 'F#': 6, G: 7, 'G#': 8, A: 9, Bb: 10, B: 11 };
  function hz(n, shift) {
    var m = /^([A-G][#b]?)(\d)$/.exec(n);
    var midi = (parseInt(m[2], 10) + 1) * 12 + SEMI[m[1]] + (shift || 0);
    return 440 * Math.pow(2, (midi - 69) / 12);
  }

  /* chord name: chord voicing and bass root (the fifth is added for the oom-pah) */
  var CH = {
    G: [['G3', 'B3', 'D4'], 'G2'], C: [['G3', 'C4', 'E4'], 'C3'], D: [['F#3', 'A3', 'D4'], 'D3'],
    D7: [['F#3', 'A3', 'C4'], 'D3'], A7: [['G3', 'C#4', 'E4'], 'A2'], B7: [['F#3', 'A3', 'D#4'], 'B2'],
    Em: [['G3', 'B3', 'E4'], 'E2']
  };

  /* the medley: melody as note:beats, one chord per bar */
  var SONGS = [
    { bpm: 124, beats: 4, oct: 0, chords: 'G D7', mel: 'r:8' },
    { bpm: 124, beats: 4, oct: 12, chords: 'G G G G C G A7 D7 G G G G C G D7 G',
      mel: 'B4:1 B4:1 B4:2 B4:1 B4:1 B4:2 B4:1 D5:1 G4:1.5 A4:.5 B4:4 ' +
           'C5:1 C5:1 C5:1.5 C5:.5 C5:1 B4:1 B4:1 B4:.5 B4:.5 B4:1 A4:1 A4:1 B4:1 A4:2 D5:2 ' +
           'B4:1 B4:1 B4:2 B4:1 B4:1 B4:2 B4:1 D5:1 G4:1.5 A4:.5 B4:4 ' +
           'C5:1 C5:1 C5:1.5 C5:.5 C5:1 B4:1 B4:1 B4:.5 B4:.5 D5:1 D5:1 C5:1 A4:1 G4:4' },
    { bpm: 120, beats: 4, oct: 0, chords: 'G G D7 G G G D7 G D7 G G D G G C G',
      mel: 'D5:1.5 C5:.5 B4:1 A4:1 G4:1 A4:1 B4:1 G4:1 A4:.5 B4:.5 C5:.5 A4:.5 B4:1.5 A4:.5 G4:1 F#4:1 G4:2 ' +
           'D5:1.5 C5:.5 B4:1 A4:1 G4:1 A4:1 B4:1 G4:1 A4:.5 B4:.5 C5:.5 A4:.5 B4:1.5 A4:.5 G4:1 F#4:1 G4:2 ' +
           'A4:1.5 B4:.5 C5:1 A4:1 B4:1.5 C5:.5 D5:1 A4:1 B4:.5 C5:.5 D5:1 E5:.5 F#5:.5 G5:1 F#5:1 E5:1 D5:2 ' +
           'D5:1.5 C5:.5 B4:1 A4:1 G4:1 A4:1 B4:1 G4:1 E5:.5 E5:.5 E5:.5 E5:.5 D5:1.5 C5:.5 B4:1 A4:1 G4:2' },
    { bpm: 152, beats: 3, oct: 12, chords: 'D G C A7 D B7 Em D7 G',
      mel: 'r:2 D4:1 G4:1 G4:.5 A4:.5 G4:.5 F#4:.5 E4:1 E4:1 E4:1 A4:1 A4:.5 B4:.5 A4:.5 G4:.5 F#4:1 D4:1 D4:1 ' +
           'B4:1 B4:.5 C5:.5 B4:.5 A4:.5 G4:1 E4:1 D4:.5 D4:.5 E4:1 A4:1 F#4:1 G4:3' }
  ];

  /* one timeline of events, in seconds from the start of the loop */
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

  /* ---- the band ---- */
  var ctx = null, master, tone, bus, drums, send, noiseBuf, padTone;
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
  /* the lead is the game's own bell: a sine, its octave and a little twelfth */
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
  function kick(t, soft) {
    var g = ctx.createGain(), o = ctx.createOscillator();
    o.type = 'sine'; o.frequency.setValueAtTime(120, t); o.frequency.exponentialRampToValueAtTime(48, t + 0.12);
    g.gain.setValueAtTime(0.0001, t); g.gain.linearRampToValueAtTime(soft ? 0.05 : 0.075, t + 0.004); g.gain.exponentialRampToValueAtTime(0.0001, t + 0.2);
    o.connect(g); g.connect(drums); o.start(t); o.stop(t + 0.25);
  }
  function hiss(t, dur, vol, type, freq) {
    var s = ctx.createBufferSource(), f = ctx.createBiquadFilter(), g = ctx.createGain();
    s.buffer = noiseBuf; f.type = type; f.frequency.value = freq; f.Q.value = 0.7;
    g.gain.setValueAtTime(0.0001, t); g.gain.linearRampToValueAtTime(vol, t + 0.003); g.gain.exponentialRampToValueAtTime(0.0001, t + dur);
    s.connect(f); f.connect(g); g.connect(drums);
    s.start(t, Math.random() * 0.8, dur + 0.05);
  }
  function play(ev, t) {
    try {
      if (ev.k === 'lead') lead(ev.f, t, ev.d, ev.acc);
      else if (ev.k === 'pad') pad(ev.c, t, ev.d / rate);
      else if (ev.k === 'stab') stab(ev.c, t, ev.soft);
      else if (ev.k === 'bass') bass(ev.f, t);
      else if (ev.k === 'kick') kick(t, ev.soft);
      else if (ev.k === 'snare') hiss(t, 0.11, 0.022, 'bandpass', 2300);
      else if (ev.k === 'bells') hiss(t, 0.05, ev.acc ? 0.02 : 0.012, 'highpass', 7600);
    } catch (e) { /* skip a note rather than stop the song */ }
  }

  /* ---- the scheduler: looks 0.3 s ahead and books notes on the audio clock.
     Song time runs at `rate` from an anchor (a0 on the audio clock = l0 in song time),
     so the tempo can ease down while a gift is open and back up after. ---- */
  var playing = false, timer = null, idx = 0, loops = 0, inGift = false;
  var a0 = 0, l0 = 0, rate = 1, horizon = 0;
  function tick() {
    if (!playing || !ctx) return;
    var now = ctx.currentTime, ahead = now + 0.3;
    for (var guard = 0; guard < 400; guard++) {
      if (idx >= events.length) { idx = 0; loops++; }
      var ev = events[idx], t = a0 + (loops * LOOP + ev.t - l0) / rate;
      if (t > ahead) break;
      if (t >= now - 0.03) play(ev, t);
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
  function mix(s) {
    if (!master) return;
    glide(master.gain, playing ? LEVEL * (inGift ? PLAYING_GIFT : 1) : 0.0001, s);
    glide(tone.frequency, inGift ? MUFFLED : OPEN, s);
    glide(drums.gain, inGift ? 0.0001 : 1, s);
  }

  G.music = {
    start: function () {
      if (playing || G.muted || !graph()) return;
      if (ctx.state === 'suspended') { try { ctx.resume(); } catch (e) { /* stays quiet */ } }
      playing = true;
      rate = inGift ? SLOW : 1;
      a0 = ctx.currentTime + 0.1; l0 = loops * LOOP + (events[idx] ? events[idx].t : 0); horizon = a0;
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
