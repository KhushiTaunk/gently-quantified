/* Santa's Pipeline: shared helpers (randomness, tweening, particles, sound) */
(function () {
  'use strict';
  var G = (window.G = {});

  /* ---- Randomness. Each visit draws its own seed, so every sky is different. ---- */
  var box = new Uint32Array(1);
  try { window.crypto.getRandomValues(box); } catch (e) { box[0] = Math.floor(Math.random() * 4294967295); }
  G.seed = box[0] >>> 0;
  G.skyNo = (G.seed % 9000) + 1000;
  var a = G.seed;
  G.rnd = function () {
    a |= 0; a = (a + 0x6d2b79f5) | 0;
    var t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
  G.rand = function (lo, hi) { return lo + (hi - lo) * G.rnd(); };
  G.irand = function (lo, hi) { return Math.floor(G.rand(lo, hi + 1)); };
  G.pick = function (arr) { return arr[Math.floor(G.rnd() * arr.length)]; };
  G.shuffle = function (arr) {
    var b = arr.slice();
    for (var i = b.length - 1; i > 0; i--) { var j = Math.floor(G.rnd() * (i + 1)); var t = b[i]; b[i] = b[j]; b[j] = t; }
    return b;
  };
  /* a deck deals every card once before it repeats */
  G.deck = function (arr) { var pile = []; return function () { if (!pile.length) pile = G.shuffle(arr); return pile.pop(); }; };

  G.clamp = function (v, lo, hi) { return Math.max(lo, Math.min(hi, v)); };

  /* ---- DOM ---- */
  var NS = 'http://www.w3.org/2000/svg';
  G.svg = function (tag, attrs, parent) {
    var e = document.createElementNS(NS, tag);
    if (attrs) for (var k in attrs) e.setAttribute(k, attrs[k]);
    if (parent) parent.appendChild(e);
    return e;
  };
  G.h = function (tag, cls, parent, text) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text != null) e.textContent = text;
    if (parent) parent.appendChild(e);
    return e;
  };
  /* one doodle line; fill goes in as a style because the .ln class sets fill:none */
  G.ln = function (parent, d, fill, extra) {
    var at = { d: d, 'class': 'ln' }, st = '';
    if (fill) st += 'fill:' + fill + ';';
    if (extra) st += extra;
    if (st) at.style = st;
    return G.svg('path', at, parent);
  };
  G.starPath = function (cx, cy, R, r) {
    var d = '';
    for (var i = 0; i < 10; i++) {
      var an = -Math.PI / 2 + i * Math.PI / 5, rad = i % 2 ? r : R;
      d += (i ? 'L' : 'M') + (cx + rad * Math.cos(an)).toFixed(1) + ',' + (cy + rad * Math.sin(an)).toFixed(1) + ' ';
    }
    return d + 'Z';
  };

  /* one bow, drawn the same way everywhere: two tails, two loops, a knot */
  G.BOW = ['M56,40 L38,70 L52,63 L60,44 Z', 'M64,40 L82,70 L68,63 L60,44 Z', 'M60,36 C44,8 8,10 12,32 C15,48 44,46 60,36 Z', 'M60,36 C76,8 112,10 108,32 C105,48 76,46 60,36 Z'];
  G.bow = function (parent, x, y, sc, fill) {
    var g = G.svg('g', { transform: 'translate(' + x + ',' + y + ') scale(' + sc + ') translate(-60,-36)' }, parent);
    G.BOW.forEach(function (d) { G.ln(g, d, fill); });
    G.svg('circle', { cx: 60, cy: 36, r: 7, 'class': 'ln', style: 'fill:' + fill }, g);
    return g;
  };

  G.reduced = !!(window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches);

  /* ---- Time ---- */
  G.ease = {
    out: function (t) { return 1 - Math.pow(1 - t, 3); },
    inOut: function (t) { return t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2; },
    back: function (t) { var c1 = 1.70158, c3 = c1 + 1; return 1 + c3 * Math.pow(t - 1, 3) + c1 * Math.pow(t - 1, 2); },
    bounce: function (t) {
      var n = 7.5625, d = 2.75;
      if (t < 1 / d) return n * t * t;
      if (t < 2 / d) { t -= 1.5 / d; return n * t * t + 0.75; }
      if (t < 2.5 / d) { t -= 2.25 / d; return n * t * t + 0.9375; }
      t -= 2.625 / d; return n * t * t + 0.984375;
    }
  };
  G.tween = function (ms, fn, ease) {
    return new Promise(function (res) {
      var t0 = performance.now();
      function step(now) {
        var t = ms <= 0 ? 1 : Math.min(1, (now - t0) / ms);
        fn((ease || G.ease.out)(t), t);
        if (t < 1) requestAnimationFrame(step); else res();
      }
      step(t0);
    });
  };
  G.wait = function (ms) { return new Promise(function (r) { setTimeout(r, ms); }); };
  /* draw a path on, like a pen */
  G.draw = function (path, ms, delay) {
    var len = path.getTotalLength();
    path.style.strokeDasharray = len;
    path.style.strokeDashoffset = len;
    return G.wait(delay || 0).then(function () {
      return G.tween(ms, function (k) { path.style.strokeDashoffset = (len * (1 - k)).toFixed(1); }, G.ease.inOut);
    });
  };

  var loops = [], last = performance.now();
  G.onFrame = function (fn) {
    loops.push(fn);
    return function () { var i = loops.indexOf(fn); if (i >= 0) loops.splice(i, 1); };
  };
  function frame(now) {
    var dt = Math.min(0.05, (now - last) / 1000); last = now;
    var list = loops.slice();
    for (var i = 0; i < list.length; i++) {
      try { list[i](dt, now / 1000); } catch (e) { if (window.console) console.error(e); }
    }
    requestAnimationFrame(frame);
  }
  requestAnimationFrame(frame);

  /* the hand-drawn line "boils" a little, like cel animation */
  if (!G.reduced) {
    var sd = 1;
    setInterval(function () {
      var n = document.getElementById('boilNoise');
      if (n) { sd = sd % 3 + 1; n.setAttribute('seed', sd); }
    }, 190);
  }

  /* ---- Particles on a full-screen canvas ---- */
  G.Fx = function (canvas) {
    var self = this;
    this.c = canvas; this.x = canvas.getContext('2d'); this.ps = []; this.d = 1;
    this.resize = function () {
      var d = Math.min(2, window.devicePixelRatio || 1);
      canvas.width = Math.round(window.innerWidth * d);
      canvas.height = Math.round(window.innerHeight * d);
      self.d = d;
    };
    this.resize();
    window.addEventListener('resize', this.resize);
  };
  G.Fx.prototype.add = function (p) { if (this.ps.length < 900) this.ps.push(p); };
  G.Fx.prototype.step = function (dt, clear) {
    var x = this.x, d = this.d, ps = this.ps;
    if (clear !== false) { x.setTransform(1, 0, 0, 1, 0, 0); x.clearRect(0, 0, this.c.width, this.c.height); }
    x.setTransform(d, 0, 0, d, 0, 0);
    for (var i = ps.length - 1; i >= 0; i--) {
      var p = ps[i];
      p.life -= dt;
      if (p.life <= 0) { ps.splice(i, 1); continue; }
      if (p.g) p.vy += p.g * dt;
      if (p.drag) { var k = Math.exp(-p.drag * dt); p.vx *= k; p.vy *= k; }
      p.x += p.vx * dt; p.y += p.vy * dt;
      if (p.vr) p.rot = (p.rot || 0) + p.vr * dt;
      x.globalAlpha = Math.min(1, p.life / (p.fade || 0.4)) * (p.a || 1);
      x.fillStyle = p.color;
      if (p.shape === 'rect') {
        x.save(); x.translate(p.x, p.y); x.rotate(p.rot || 0);
        x.fillRect(-p.size / 2, -p.size / 4, p.size, p.size / 2);
        x.restore();
      } else if (p.shape === 'star') {
        G.star4(x, p.x, p.y, p.size, p.color);
      } else {
        x.beginPath(); x.arc(p.x, p.y, p.size / 2, 0, 6.283); x.fill();
      }
    }
    x.globalAlpha = 1;
  };
  G.star4 = function (x, cx, cy, r, col) {
    x.fillStyle = col;
    x.beginPath();
    x.moveTo(cx, cy - r);
    x.quadraticCurveTo(cx, cy, cx + r, cy);
    x.quadraticCurveTo(cx, cy, cx, cy + r);
    x.quadraticCurveTo(cx, cy, cx - r, cy);
    x.quadraticCurveTo(cx, cy, cx, cy - r);
    x.fill();
  };

  /* ---- Sound: tiny synth, no files. Starts on the first tap. ---- */
  var ac = null, unlocked = false;
  G.muted = false;
  G.unlock = function () {
    if (unlocked) return;
    unlocked = true;
    try { var AC = window.AudioContext || window.webkitAudioContext; if (AC) ac = new AC(); } catch (e) { ac = null; }
  };
  window.addEventListener('pointerdown', G.unlock, true);
  window.addEventListener('keydown', G.unlock, true);
  /* phones only let audio start inside a finished tap, so wake the clock on every tap end too */
  function wake() { if (ac && ac.state === 'suspended' && !G.muted && !document.hidden) { try { ac.resume(); } catch (e) { /* stays silent */ } } }
  window.addEventListener('touchend', wake, true);
  window.addEventListener('click', wake, true);
  /* a long press on a toy is a press, not a request for the copy menu */
  window.addEventListener('contextmenu', function (e) { if (e.target.closest && e.target.closest('.stage, .gift, #sleigh, #invite')) e.preventDefault(); });
  function live() {
    if (G.muted || !ac) return null;
    if (ac.state === 'suspended') { try { ac.resume(); } catch (e) { /* stays silent */ } }
    return ac;
  }
  /* the shared audio clock, for the background music; null while muted or before the first tap */
  G.ctx = function () { return live(); };
  /* every game sound is tuned to the music: G major pentatonic (G A B D E), so a toy
     can never play a note that clashes with the carol underneath */
  var PENTA = { 7: 1, 9: 1, 11: 1, 2: 1, 4: 1 };
  G.snap = function (f) {
    var m = Math.round(69 + 12 * Math.log(f / 440) / Math.LN2), best = m;
    for (var k = 0; k <= 2; k++) {
      if (PENTA[((m - k) % 12 + 12) % 12]) { best = m - k; break; }
      if (PENTA[((m + k) % 12 + 12) % 12]) { best = m + k; break; }
    }
    return 440 * Math.pow(2, (best - 69) / 12);
  };
  function raw(freq, dur, type, vol, when) {
    var c = live(); if (!c) return;
    try {
      var o = c.createOscillator(), g = c.createGain(), t = c.currentTime + (when || 0);
      dur = dur || 0.15;
      o.type = type || 'sine'; o.frequency.value = freq;
      g.gain.setValueAtTime(0.0001, t);
      g.gain.linearRampToValueAtTime(vol || 0.08, t + 0.012);
      g.gain.exponentialRampToValueAtTime(0.0001, t + dur);
      o.connect(g); g.connect(c.destination);
      if (G.room) g.connect(G.room);
      o.start(t); o.stop(t + dur + 0.03);
    } catch (e) { /* no sound */ }
  }
  G.tone = function (freq, dur, type, vol, when) { raw(G.snap(freq), dur, type, vol, when); };
  /* the same bell plays the melody of the background music */
  G.bell = function (f, when) {
    f = G.snap(f);
    raw(f, 0.55, 'sine', 0.07, when);
    raw(f * 2.01, 0.35, 'sine', 0.028, when);
    raw(f * 3.02, 0.2, 'triangle', 0.012, when);
  };
  G.noise = function (dur, vol, freq) {
    var c = live(); if (!c) return;
    try {
      var n = Math.floor(c.sampleRate * dur), buf = c.createBuffer(1, n, c.sampleRate), d = buf.getChannelData(0);
      for (var i = 0; i < n; i++) d[i] = (Math.random() * 2 - 1) * Math.pow(1 - i / n, 2);
      var s = c.createBufferSource(), f = c.createBiquadFilter(), g = c.createGain();
      s.buffer = buf; f.type = 'bandpass'; f.frequency.value = freq || 1200; g.gain.value = vol || 0.08;
      s.connect(f); f.connect(g); g.connect(c.destination);
      s.start();
    } catch (e) { /* no sound */ }
  };
  G.pop = function () { G.tone(520 + Math.random() * 200, 0.09, 'triangle', 0.09); };
  /* the first bars of Jingle Bells (1857, public domain), in G and at the music's tempo */
  G.jingle = function () {
    var B = 987.77, D = 1174.66, Gn = 783.99, A = 880, q = 0.242;
    var seq = [[B, 0], [B, q], [B, 2 * q], [B, 4 * q], [B, 5 * q], [B, 6 * q], [B, 8 * q], [D, 9 * q], [Gn, 10 * q], [A, 11.5 * q], [B, 12 * q]];
    for (var i = 0; i < seq.length; i++) G.bell(seq[i][0], seq[i][1]);
  };
})();
