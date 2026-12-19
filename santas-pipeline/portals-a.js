/* Santa's Pipeline: the portal frame, plus fairy lights, wreath, snow globe and filter coffee */
(function () {
  'use strict';
  var G = window.G, S = G.svg, h = G.h;
  var P = (G.portals = {});
  var sess = 0, closeCurrent = null;

  /* ---------- the frame every gift opens into ---------- */
  G.openPortal = function (type, ox, oy, onClose) {
    var def = P[type], el = document.getElementById('portal');
    var my = ++sess, done = false, closing = false, cleanups = [];
    el.hidden = false;
    el.innerHTML = '';
    el.style.setProperty('--tint', def.tint);
    el.scrollTop = 0;

    var close = h('button', 'p-close', el, '×');
    close.type = 'button'; close.setAttribute('aria-label', 'Close this gift');
    var head = h('div', 'p-head', el);
    h('p', 'eyebrow', head, def.eyebrow || 'Santa left you');
    h('h2', 'p-title', head, def.title);
    var area = h('div', 'stage-area' + (def.free ? ' free' : ''), el);
    var stage = h('div', 'stage' + (def.free ? ' free' : ''), area);
    var foot = h('div', 'p-foot', el);
    var hint = h('button', 'hint', foot);
    hint.type = 'button';

    var ctx = {
      el: el, stage: stage, hintEl: hint,
      alive: function () { return my === sess; },
      svg: function () {
        var s = S('svg', { viewBox: '0 0 600 460', role: 'img', 'aria-label': def.title });
        stage.appendChild(s); return s;
      },
      /* a canvas that shares the 600 x 460 drawing space of the svg */
      canvas: function () {
        var c = document.createElement('canvas');
        c.width = 1200; c.height = 920; stage.appendChild(c);
        var x = c.getContext('2d'); x.scale(2, 2);
        return { c: c, x: x };
      },
      hint: function (text, fn) { hint.textContent = text; hint.onclick = fn || null; hint.hidden = false; },
      onCleanup: function (fn) { cleanups.push(fn); },
      pt: function (e) {
        var r = stage.getBoundingClientRect();
        return { x: (e.clientX - r.left) / r.width * 600, y: (e.clientY - r.top) / r.height * 460 };
      },
      toScreen: function (x, y) {
        var r = stage.getBoundingClientRect();
        return { x: r.left + x / 600 * r.width, y: r.top + y / 460 * r.height };
      },
      finish: function (res) {
        if (my !== sess || done) return;
        done = true;
        hint.hidden = true;
        var tag = h('div', 'tag', foot);
        if (res.kicker) h('p', 'kicker', tag, res.kicker);
        h('p', 'line', tag, res.line);
        if (res.note) h('p', 'note', tag, res.note);
        h('p', 'claim', tag, 'Screenshot to claim · expires 31 Jan');
        var b = h('button', 'btn', foot, 'Back to the sky');
        b.type = 'button'; b.onclick = shut;
        var r = tag.getBoundingClientRect();
        G.confetti(r.left + r.width / 2, r.top + 10, 46);
        G.bell(880); G.bell(1175, 0.12); G.bell(1568, 0.24);
        setTimeout(function () { if (my === sess) el.scrollTo({ top: el.scrollHeight, behavior: 'smooth' }); }, 80);
      }
    };

    function shut() {
      if (closing || my !== sess) return;
      closing = true; closeCurrent = null;
      cleanups.forEach(function (f) { try { f(); } catch (e) { /* keep closing */ } });
      var target = done && G.slotPos ? G.slotPos(type) : { x: window.innerWidth / 2, y: window.innerHeight * 0.62 };
      var R = Math.hypot(window.innerWidth, window.innerHeight);
      sess++;
      G.tween(G.reduced ? 0 : 520, function (k) {
        el.style.clipPath = 'circle(' + ((1 - k) * R).toFixed(1) + 'px at ' + target.x.toFixed(0) + 'px ' + target.y.toFixed(0) + 'px)';
      }, G.ease.inOut).then(function () {
        el.hidden = true; el.innerHTML = ''; el.style.clipPath = '';
        if (G.music) G.music.duck(false);
        onClose(done);
      });
    }
    close.onclick = shut;
    closeCurrent = shut;

    var R0 = Math.hypot(window.innerWidth, window.innerHeight);
    el.style.clipPath = 'circle(0px at ' + ox.toFixed(0) + 'px ' + oy.toFixed(0) + 'px)';
    G.tween(G.reduced ? 0 : 680, function (k) {
      el.style.clipPath = 'circle(' + (k * R0).toFixed(1) + 'px at ' + ox.toFixed(0) + 'px ' + oy.toFixed(0) + 'px)';
    }, G.ease.inOut).then(function () { if (my === sess) el.style.clipPath = ''; });

    if (G.music) G.music.duck(true);
    def.build(ctx);
  };
  window.addEventListener('keydown', function (e) { if (e.key === 'Escape' && closeCurrent) closeCurrent(); });

  /* ================= 1. Fairy lights: a string in series is a pipeline ================= */
  var lightsDeck = G.deck([
    { line: 'Bug fixed, so you log off at 6 pm today. Santa\'s orders.', note: 'He will sit on the laptop lid if he has to.' },
    { line: 'Your next late-night call has been moved to a better time: never.', note: 'Santa has already sent the decline.' },
    { line: 'One evening this week, log off while it is still light outside. Post a photo of the sunset as proof.', note: 'The team has never seen one.' },
    { line: 'You have earned a "brb" that lasts all afternoon.', note: 'Nobody may ask where you went.' }
  ]);
  P.lights = {
    title: 'A string of fairy lights', tint: '#17103a',
    build: function (c) {
      var s = c.svg(), g = S('g', { 'class': 'boil' }, s);
      G.ln(g, 'M70,414 C52,362 58,312 82,284 Q300,372 520,284 C584,254 584,178 520,150 Q300,240 82,150 C62,142 52,122 64,104', null, 'stroke-width:2.2;opacity:.8');
      G.ln(g, 'M58,414 h24 v20 h-24 Z', '#17103a');
      G.ln(g, 'M65,434 v9 M75,434 v9');
      function q(p0, p1, p2, t) {
        var u = 1 - t;
        return { x: u * u * p0[0] + 2 * u * t * p1[0] + t * t * p2[0], y: u * u * p0[1] + 2 * u * t * p1[1] + t * t * p2[1] };
      }
      var pts = [], i;
      for (i = 0; i < 5; i++) pts.push(q([82, 284], [300, 372], [520, 284], (i + 0.5) / 5));
      for (i = 0; i < 5; i++) pts.push(q([520, 150], [300, 240], [82, 150], (i + 0.5) / 5));
      var cols = ['#f3b146', '#e4573d', '#62b3d4', '#f29cb2', '#55b98a'];
      var dead = G.irand(0, 9), deadTilt = G.pick([-30, 28]), tries = 0, solved = false, bulbs = [];

      pts.forEach(function (p, idx) {
        var col = cols[idx % 5];
        var b = S('g', { 'class': 'bulb' + (idx === dead ? ' dead' : ''), transform: 'translate(' + p.x.toFixed(1) + ',' + p.y.toFixed(1) + ')', tabindex: 0, role: 'button', 'aria-label': 'Bulb ' + (idx + 1) }, g);
        var glow = S('circle', { cx: 0, cy: 26, r: 34, 'class': 'glow', style: 'fill:' + col }, b);
        var wob = S('g', { 'class': 'wob' }, b);
        var turn = S('g', { transform: 'rotate(' + (idx === dead ? deadTilt : G.rand(-5, 5)).toFixed(1) + ')' }, wob);
        S('rect', { x: -6, y: 0, width: 12, height: 9, rx: 2, 'class': 'ln', style: 'fill:#17103a;stroke-width:2.2' }, turn);
        var glass = S('path', { d: 'M-7,9 C-16,22 -12,40 0,43 C12,40 16,22 7,9 Z', 'class': 'ln glass' }, turn);
        S('circle', { cx: 0, cy: 24, r: 27, style: 'fill:transparent' }, b);
        var tick = S('path', { d: 'M-8,60 l5,6 l10,-12', 'class': 'ln tick', style: 'stroke:#55b98a;stroke-width:3' }, b);
        var rec = { g: b, turn: turn, glass: glass, glow: glow, tick: tick, col: col, tested: false };
        bulbs.push(rec);
        function act() {
          if (solved) return;
          if (idx === dead) { tries++; solve(); return; }
          if (!rec.tested) {
            rec.tested = true; tries++;
            tick.classList.add('show');
            G.tone(760, 0.06, 'sine', 0.06);
            if (tries >= 4) clue();
          }
        }
        b.addEventListener('click', act);
        b.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); act(); } });
      });

      function clue() {
        var d = bulbs[dead].g;
        d.classList.remove('clue'); void d.getBoundingClientRect(); d.classList.add('clue');
      }
      function solve() {
        solved = true;
        c.hint('There it is', null);
        var d = bulbs[dead];
        G.tone(300, 0.09, 'square', 0.05);
        G.tween(460, function (k) { d.turn.setAttribute('transform', 'rotate(' + (deadTilt * (1 - k)).toFixed(1) + ')'); }, G.ease.back)
          .then(function () {
            var scale = [392, 440, 494, 587, 659, 784, 880, 988, 1175, 1319];
            bulbs.forEach(function (b, j) {
              setTimeout(function () {
                if (!c.alive()) return;
                b.g.classList.add('on');
                b.glass.style.fill = b.col;
                b.tick.classList.remove('show');
                G.bell(scale[j]);
                var sp = c.toScreen(pts[j].x, pts[j].y + 26);
                G.sparkle(sp.x, sp.y, 6, b.col);
              }, j * 150);
            });
            return G.wait(10 * 150 + 600);
          })
          .then(function () {
            var cp = lightsDeck();
            c.finish({
              kicker: (tries === 1 ? 'Fixed on the first click!' : 'Fixed in ' + tries + ' clicks!') + ' Here is your reward',
              line: cp.line,
              note: cp.note
            });
          });
      }
      c.hint('One dead bulb took the whole string down. Find it and give it a twist.', clue);
    }
  };

  /* ================= 2. Wreath: it was a donut chart all along ================= */
  var WREATH = [
    { short: 'long lunches', line: 'Every lunch break in January comes with a free extra hour. Call it digestion.', note: 'Santa has done this for centuries.' },
    { short: 'extra holidays', line: 'One bonus holiday is hiding in your 2027. Pick any Monday you like.', note: 'Santa will break the news to your manager.' },
    { short: 'naps', line: 'A 3 pm nap is now part of your workday. Block it on your calendar as "Deep work".', note: 'Technically, it is very deep.' },
    { short: 'early log-offs', line: 'Fridays in January end at 4 pm. Close the laptop and walk away slowly.', note: 'Nobody argues with a wreath.' },
    { short: 'parties', line: 'You host the next team party. The theme, the playlist and the dress code are all yours.', note: 'Santa votes for pyjamas.' },
    { short: 'treats', line: 'Every win you post in 2027 earns you a treat from the team. Post loudly.', note: 'Santa is counting the wins.' },
    { short: 'trips', line: 'There is a trip in your 2027. The wreath has seen it. The wreath does not book tickets.', note: 'Start packing anyway.' },
    { short: 'chai breaks', line: 'Your chai breaks are 30 minutes long now. Officially.', note: 'Good chai cannot be rushed.' }
  ];
  P.wreath = {
    title: 'A wreath', tint: '#0d2526',
    build: function (c) {
      var s = c.svg(), cx = 300, cy = 232, R = 128, i;
      var items = G.shuffle(WREATH).slice(0, 4);
      var w = [G.rand(1, 3), G.rand(1, 3), G.rand(1, 3), G.rand(1, 3)], sum = w[0] + w[1] + w[2] + w[3];
      var pct = w.map(function (v) { return Math.max(10, Math.round(v / sum * 100)); });
      pct[0] += 100 - (pct[0] + pct[1] + pct[2] + pct[3]);
      var cols = G.shuffle(['#55b98a', '#f3b146', '#e4573d', '#62b3d4']);
      var acc = 0, slices = items.map(function (it, k) {
        var o = { it: it, pct: pct[k], a0: acc, a1: acc + pct[k] * 3.6, col: cols[k] };
        acc = o.a1; return o;
      });
      slices[3].a1 = 360;

      var rot = S('g', {}, s), ring = S('g', { 'class': 'boil' }, rot), leaves = [];
      var NL = 52;
      for (i = 0; i < NL; i++) {
        var ang = i / NL * 360, rr = R + (i % 2 ? 13 : -11) + G.rand(-4, 4), tilt = (i % 2 ? 38 : -38) + G.rand(-12, 12);
        var rad = (ang - 90) * Math.PI / 180;
        var leaf = S('path', {
          d: 'M0,-19 C10,-9 10,9 0,19 C-10,9 -10,-9 0,-19 Z', 'class': 'ln leaf',
          transform: 'translate(' + (cx + rr * Math.cos(rad)).toFixed(1) + ',' + (cy + rr * Math.sin(rad)).toFixed(1) + ') rotate(' + (ang + tilt).toFixed(1) + ')',
          style: 'fill:' + (i % 3 ? '#3f9a75' : '#55b98a') + ';stroke-width:2'
        }, ring);
        var mine = slices[3];
        for (var k2 = 0; k2 < 4; k2++) if (ang >= slices[k2].a0 && ang < slices[k2].a1) { mine = slices[k2]; break; }
        leaves.push({ el: leaf, slice: mine });
      }
      var berries = [];
      for (i = 0; i < 7; i++) {
        var ba = (G.rand(20, 340) - 90) * Math.PI / 180, br = R + G.rand(-10, 10);
        berries.push(S('circle', { cx: (cx + br * Math.cos(ba)).toFixed(1), cy: (cy + br * Math.sin(ba)).toFixed(1), r: 6, 'class': 'ln leaf', style: 'fill:#e4573d;stroke-width:2' }, ring));
      }
      /* bow, sitting at the bottom of the wreath */
      var by = cy + R;
      G.bow(ring, 300, by, 0.95, '#b52b40');

      /* the pointer stays still */
      var fixed = S('g', {}, s);
      G.ln(fixed, 'M300,34 L300,66');
      var pointer = G.ln(fixed, 'M287,66 L313,66 L300,92 Z', '#f3b146');
      var labels = S('g', {}, s);
      var hit = S('circle', { cx: cx, cy: cy, r: R + 44, style: 'fill:transparent' }, s);

      var theta = 0, omega = 0, spinning = false, spun = false, lastStep = 0;
      function spin(dir) {
        if (spun) return;
        spun = true; spinning = true;
        omega = (dir || 1) * G.rand(15, 22);
        c.hint('Round and round it goes', null);
        leaves.forEach(function (l) { l.el.style.fill = l.slice.col; });
        berries.forEach(function (b) { b.style.opacity = 0; });
      }
      var off = G.onFrame(function (dt) {
        if (!spinning) return;
        theta += omega * dt * 57.2958;
        omega *= Math.exp(-1.1 * dt);
        rot.setAttribute('transform', 'rotate(' + theta.toFixed(2) + ' 300 232)');
        var step = Math.floor(Math.abs(theta) / 14);
        if (step !== lastStep) {
          lastStep = step;
          G.tone(1150, 0.025, 'square', 0.022);
          pointer.setAttribute('transform', 'rotate(' + (omega > 0 ? 9 : -9) + ' 300 66)');
          setTimeout(function () { pointer.setAttribute('transform', ''); }, 50);
        }
        if (Math.abs(omega) < 0.12) { spinning = false; land(); }
      });
      c.onCleanup(off);

      function land() {
        var local = ((-theta % 360) + 360) % 360, win = slices[0];
        slices.forEach(function (sl) { if (local >= sl.a0 && local < sl.a1) win = sl; });
        slices.forEach(function (sl) {
          var mid = (sl.a0 + sl.a1) / 2 + theta, rad = (mid - 90) * Math.PI / 180;
          var co = Math.cos(rad), si = Math.sin(rad), lx, ly, an;
          if (si < -0.8) { lx = cx + (co >= 0 ? 1 : -1) * 64; ly = cy - (R + 54); an = co >= 0 ? 'start' : 'end'; }
          else { lx = cx + (R + 62) * co; ly = cy + (R + 50) * si; an = co > 0.3 ? 'start' : co < -0.3 ? 'end' : 'middle'; }
          var t1 = S('text', { x: lx.toFixed(1), y: ly.toFixed(1), 'class': 'w-pct w-fade', 'text-anchor': an, style: 'fill:' + sl.col + (sl === win ? '' : ';opacity:.55') }, labels);
          t1.textContent = sl.pct + '%';
          var t2 = S('text', { x: lx.toFixed(1), y: (ly + 21).toFixed(1), 'class': 'w-lab w-fade', 'text-anchor': an, style: sl === win ? '' : 'opacity:.55' }, labels);
          t2.textContent = sl.it.short;
        });
        leaves.forEach(function (l) { if (l.slice !== win) l.el.style.opacity = 0.34; });
        G.bell(784); G.bell(1047, 0.14);
        setTimeout(function () {
          c.finish({
            kicker: 'The wreath says ' + win.pct + '% of your 2027 is ' + win.it.short,
            line: win.it.line,
            note: win.it.note
          });
        }, 800);
      }

      /* flick it either way, or just tap it */
      var down = null, swing = 0;
      function angAt(e) { var p = c.pt(e); return Math.atan2(p.y - cy, p.x - cx); }
      hit.addEventListener('pointerdown', function (e) { down = angAt(e); swing = 0; });
      hit.addEventListener('pointermove', function (e) {
        if (down === null) return;
        var a2 = angAt(e), d = a2 - down;
        if (d > Math.PI) d -= 6.283; if (d < -Math.PI) d += 6.283;
        swing += d; down = a2;
      });
      hit.addEventListener('pointerup', function () { if (down === null) return; down = null; spin(swing < -0.05 ? -1 : 1); });
      hit.addEventListener('pointercancel', function () { if (down !== null) { down = null; spin(swing < 0 ? -1 : 1); } });
      hit.addEventListener('pointerleave', function () { if (down !== null && Math.abs(swing) > 0.05) { down = null; spin(swing < 0 ? -1 : 1); } });
      c.hint('Give the wreath a spin', function () { spin(1); });
    }
  };

  /* ================= 3. Snow globe: shake it and the snow spells your prophecy ================= */
  var globeDeck = G.deck([
    { word: 'GREECE', line: 'Your manager is sponsoring your trip to Greece. Go and ask them. It is a prophecy, so it will come true.', note: 'Santa is not responsible for what your manager says next.' },
    { word: 'PARTY', line: 'There is a party in your honour in 2027. You do not plan it. You just turn up.', note: 'Somebody else is handling the cake.' },
    { word: 'GOA', line: 'A team trip to Goa is in the snow. You are in charge of the playlist.', note: 'The snow did not say who is paying.' },
    { word: 'OFF', line: 'One full day OFF, gift-wrapped by Santa. Pick a date and disappear.', note: 'Status: with the reindeer, back tomorrow.' },
    { word: 'YES', line: 'Your manager will say YES to the next thing you ask. Ask for something big.', note: 'Santa recommends a trip. Or a long weekend.' },
    { word: 'TREAT', line: 'Someone on the team owes you a big treat. The snow knows who. You have to guess.', note: 'Start asking around.' }
  ]);
  P.globe = {
    title: 'A snow globe', tint: '#0c1c3c',
    build: function (c) {
      var s = c.svg(), cv = c.canvas(), x = cv.x, st = c.stage;
      var cx = 300, cy = 196, R = 150, FLOOR = 322, i;
      var item = globeDeck();
      var art = S('g', { 'class': 'boil' }, s);
      S('circle', { cx: cx, cy: cy, r: R, 'class': 'ln', style: 'fill:rgba(98,179,212,.12);stroke-width:3' }, art);
      G.ln(art, 'M192,128 C204,98 228,76 256,66', null, 'opacity:.55');
      G.ln(art, 'M212,' + FLOOR + ' L232,282 L252,' + FLOOR + ' Z', '#3f9a75');
      G.ln(art, 'M350,' + FLOOR + ' L374,270 L398,' + FLOOR + ' Z', '#3f9a75');
      G.ln(art, 'M190,330 L410,330 L432,400 L168,400 Z', '#5a3b78');
      G.ln(art, 'M244,350 h112 v30 h-112 Z', '#f3b146');
      var plate = S('text', { x: 300, y: 372, 'class': 'g-plate', 'text-anchor': 'middle' }, s);
      plate.textContent = '2027';

      var N = 420, ps = [];
      function restPos() {
        var px = cx + (Math.random() * 2 - 1) * 118;
        var edge = cy + Math.sqrt(Math.max(0, (R - 6) * (R - 6) - (px - cx) * (px - cx)));
        return { x: px, y: Math.min(edge, FLOOR + 4) - Math.random() * 12 };
      }
      for (i = 0; i < N; i++) {
        var r0 = restPos();
        ps.push({ x: r0.x, y: r0.y, vx: 0, vy: 0, r: 1.2 + Math.random() * 1.2, hx: r0.x, hy: r0.y, sx: 0, sy: 0, tx: 0, ty: 0, has: false, d: Math.random(), curl: (Math.random() - 0.5) * 50 });
      }

      var pts = null;
      function prep() {
        var oc = document.createElement('canvas'); oc.width = 260; oc.height = 120;
        var ox = oc.getContext('2d'), size = 92;
        var fam = ' DynaPuff, "Trebuchet MS", sans-serif';
        ox.font = '700 ' + size + 'px' + fam;
        var wd = ox.measureText(item.word).width;
        if (wd > 232) { size = size * 232 / wd; ox.font = '700 ' + size.toFixed(1) + 'px' + fam; }
        ox.textAlign = 'center'; ox.textBaseline = 'middle'; ox.fillStyle = '#fff';
        ox.fillText(item.word, 130, 62);
        var data = ox.getImageData(0, 0, 260, 120).data, out = [];
        for (var yy = 0; yy < 120; yy += 4) for (var xx = 0; xx < 260; xx += 4) {
          if (data[(yy * 260 + xx) * 4 + 3] > 128) out.push({ x: cx - 130 + xx, y: cy - 78 + yy });
        }
        pts = out;
      }
      if (document.fonts && document.fonts.load) document.fonts.load('700 80px DynaPuff').then(prep, prep); else prep();

      var total = 0, energy = 0, phase = 'rest', drag = false, lastX = 0, offx = 0, moved = 0, armed = false, formT = 0;
      function kick(e, dx) {
        if (phase === 'form' || phase === 'done') return;
        phase = 'swirl';
        energy = Math.min(1.5, energy + e); total += e;
        var lift = Math.min(1, e * 3);
        for (var k = 0; k < N; k++) {
          ps[k].vx += dx * (2 + Math.random() * 5);
          ps[k].vy -= (30 + Math.random() * 150) * lift;
        }
        if (Math.random() < 0.5) G.tone(1200 + Math.random() * 900, 0.04, 'sine', 0.015);
        if (!armed && total >= 2.2) { armed = true; c.hint('Now let it settle', null); setTimeout(startForm, 1100); }
        else if (!armed && total > 0.5) c.hint('Keep shaking', auto);
      }
      function auto() { offx = G.pick([-1, 1]) * 36; kick(0.75, offx * 2); }
      function startForm() {
        if (!c.alive()) return;
        if (!pts) prep();
        var order = G.shuffle(ps), tp = G.shuffle(pts);
        if (tp.length > 340) tp = tp.slice(0, 340);
        for (var k = 0; k < N; k++) {
          var p = order[k];
          p.sx = p.x; p.sy = p.y;
          if (k < tp.length) { p.has = true; p.tx = tp[k].x; p.ty = tp[k].y; }
          else { p.has = false; p.tx = p.hx; p.ty = p.hy; }
        }
        phase = 'form'; formT = 0;
        G.bell(1319); G.bell(1568, 0.18);
      }
      function onDown(e) { drag = true; lastX = e.clientX; moved = 0; try { st.setPointerCapture(e.pointerId); } catch (err) { /* fine without capture */ } }
      function onMove(e) {
        if (!drag) return;
        var dx = e.clientX - lastX; lastX = e.clientX; moved += Math.abs(dx);
        offx = G.clamp(offx + dx * 0.6, -46, 46);
        if (dx) kick(Math.abs(dx) * 0.011, dx);
      }
      function onUp() { if (drag && moved < 6) auto(); drag = false; }
      st.addEventListener('pointerdown', onDown);
      st.addEventListener('pointermove', onMove);
      st.addEventListener('pointerup', onUp);
      st.addEventListener('pointercancel', function () { drag = false; });

      var off = G.onFrame(function (dt) {
        var k, p;
        if (!drag) offx += (0 - offx) * (1 - Math.exp(-7 * dt));
        st.style.transform = 'translateX(' + offx.toFixed(1) + 'px) rotate(' + (offx * 0.16).toFixed(2) + 'deg)';
        if (phase === 'swirl') {
          for (k = 0; k < N; k++) {
            p = ps[k];
            var dx = p.x - cx, dy = p.y - cy, dist = Math.sqrt(dx * dx + dy * dy) || 1;
            p.vx += (-dy / dist) * 40 * energy * dt + (Math.random() - 0.5) * 170 * energy * dt;
            p.vy += (dx / dist) * 40 * energy * dt + (Math.random() - 0.5) * 170 * energy * dt + 34 * dt;
            var dk = Math.exp(-1.6 * dt); p.vx *= dk; p.vy *= dk;
            p.x += p.vx * dt; p.y += p.vy * dt;
            dx = p.x - cx; dy = p.y - cy; dist = Math.sqrt(dx * dx + dy * dy);
            if (dist > R - 7) {
              var nx = dx / dist, ny = dy / dist, dot = p.vx * nx + p.vy * ny;
              p.x = cx + nx * (R - 7); p.y = cy + ny * (R - 7);
              p.vx -= 1.6 * dot * nx; p.vy -= 1.6 * dot * ny;
            }
            if (p.y > FLOOR + 4) { p.y = FLOOR + 4; p.vy *= -0.3; }
          }
          energy *= Math.exp(-0.5 * dt);
        } else if (phase === 'form' || phase === 'done') {
          formT += dt;
          for (k = 0; k < N; k++) {
            p = ps[k];
            var u = G.clamp((formT - p.d * 0.7) / 1.2, 0, 1), e = u * u * (3 - 2 * u);
            p.x = p.sx + (p.tx - p.sx) * e + Math.sin(u * Math.PI) * p.curl;
            p.y = p.sy + (p.ty - p.sy) * e;
          }
          if (phase === 'form' && formT > 2.1) {
            phase = 'done';
            c.finish({ kicker: 'The snow has spoken', line: item.line, note: item.note });
          }
        }
        x.clearRect(0, 0, 600, 460);
        x.fillStyle = '#ffffff';
        var forming = phase === 'form' || phase === 'done';
        for (k = 0; k < N; k++) {
          p = ps[k];
          x.globalAlpha = forming && p.has ? 1 : 0.82;
          x.beginPath(); x.arc(p.x, p.y, forming && p.has ? 2.1 : p.r, 0, 6.283); x.fill();
        }
        x.globalAlpha = 1;
      });
      c.onCleanup(function () { off(); st.style.transform = ''; });
      c.hint('Give it a good shake', auto);
    }
  };

  /* ================= 4. Filter coffee: press and hold to pull it by the metre ================= */
  var coffeeDeck = G.deck([
    { line: 'Pick any five people. Each one owes you a chai, and they cannot say no.', note: 'Christmas rules. The biscuits are their problem.' },
    { line: 'Your next coffee is on your manager. Send them this screen and one coffee cup emoji.', note: 'Santa has already cc\'d them.' },
    { line: 'The next person who messages you "quick question?" owes you a treat.', note: 'The bigger the question, the bigger the treat.' },
    { line: 'A pour like this earns you a team treat. You pick the place, the team splits the bill.', note: 'Santa checked the froth. It passed.' }
  ]);
  var STEAM = [
    'M0,30 C-46,-6 -30,-46 0,-20 C30,-46 46,-6 0,30',
    'M0,-40 L11,-12 L40,-12 L17,6 L26,36 L0,18 L-26,36 L-17,6 L-40,-12 L-11,-12 Z',
    'M0,-42 L-22,-10 L-10,-10 L-30,18 L-8,18 L-8,36 L8,36 L8,18 L30,18 L10,-10 L22,-10 Z',
    'M0,-38 L0,38 M-33,-19 L33,19 M-33,19 L33,-19 M-9,-30 L0,-22 L9,-30 M-9,30 L0,22 L9,30'
  ];
  P.coffee = {
    title: 'A filter coffee', tint: '#24160f',
    build: function (c) {
      var s = c.svg(), art = S('g', { 'class': 'boil' }, s);
      var RIM = 352, M = 260, v;
      G.ln(art, 'M112,' + RIM + ' L112,' + (RIM - M));
      for (v = 0; v <= 5; v++) {
        var ty = RIM - M * v / 5;
        G.ln(art, 'M104,' + ty + ' L120,' + ty);
        var tx = S('text', { x: 96, y: ty + 5, 'class': 'c-tick', 'text-anchor': 'end' }, s);
        tx.textContent = (v / 5).toFixed(1);
      }
      var unit = S('text', { x: 100, y: RIM + 30, 'class': 'c-tick', 'text-anchor': 'middle' }, s);
      unit.textContent = 'metres';
      G.ln(s, 'M124,' + (RIM - M) + ' L474,' + (RIM - M), null, 'stroke-dasharray:2 10;opacity:.45');
      var rec = S('text', { x: 474, y: RIM - M - 10, 'class': 'c-tick', 'text-anchor': 'end' }, s);
      rec.textContent = 'elf record';
      G.ln(art, 'M238,' + RIM + ' L362,' + RIM + ' L348,398 L252,398 Z', '#aeb8cf');
      G.ln(art, 'M228,' + RIM + ' L372,' + RIM, null, 'stroke-width:4');
      G.ln(art, 'M262,366 L268,388', null, 'stroke-width:1.6;opacity:.6');
      G.ln(art, 'M170,400 C260,394 360,394 470,400', null, 'opacity:.4');
      var foam = [], fi;
      for (fi = 0; fi < 7; fi++) foam.push(S('circle', { cx: (250 + fi * 16.6).toFixed(1), cy: RIM - 3, r: 0, 'class': 'ln', style: 'fill:#f1dfc4;stroke-width:2' }, s));
      var stream = G.ln(s, 'M300,300 L300,301', null, 'stroke:#a8672f;stroke-width:7;opacity:0');
      var steam = S('g', {}, s);
      var tum = S('g', {}, s), tumArt = S('g', { 'class': 'boil' }, tum);
      G.ln(tumArt, 'M-21,-23 L21,-23 L17,23 L-17,23 Z', '#c3cce0');
      G.ln(tumArt, 'M-26,-23 L26,-23', null, 'stroke-width:4');
      G.ln(tumArt, 'M-10,-12 L-8,12', null, 'stroke-width:1.6;opacity:.6');
      var mark = S('g', {}, s);
      G.ln(mark, 'M126,0 l12,-7 v14 Z', '#f3b146', 'stroke-width:2');
      var read = S('text', { x: 146, y: 9, 'class': 'c-read' }, mark);

      var hgt = 0.12, tilt = 18, state = 'idle', poured = 0, held = 0, tickAcc = 0, bob = 0;
      /* the pouring lip stays on the centre line whatever the tilt */
      function lipOffset() {
        var th = tilt * Math.PI / 180;
        return { x: 24 * Math.cos(th) + 23 * Math.sin(th), y: 24 * Math.sin(th) - 23 * Math.cos(th) };
      }
      function place() {
        var lipY = RIM - M * hgt, o = lipOffset();
        tum.setAttribute('transform', 'translate(' + (300 - o.x).toFixed(1) + ',' + (lipY - o.y + bob).toFixed(1) + ') rotate(' + tilt.toFixed(1) + ')');
        mark.setAttribute('transform', 'translate(0,' + lipY.toFixed(1) + ')');
        read.textContent = hgt.toFixed(2) + ' m';
        return lipY;
      }
      place();

      var off = G.onFrame(function (dt, t) {
        if (state === 'idle') { bob = Math.sin(t * 2.4) * 3; place(); return; }
        if (state !== 'pour') return;
        bob = 0; held += dt;
        tilt += (125 - tilt) * (1 - Math.exp(-14 * dt));
        if (held > 0.2) { hgt = Math.min(1, hgt + 0.34 * dt); poured += dt; }
        var lipY = place();
        if (held > 0.2) {
          var wobble = Math.sin(t * 16) * 2.5;
          stream.setAttribute('d', 'M300,' + (lipY + 1).toFixed(1) + ' Q' + (300 + wobble).toFixed(1) + ',' + ((lipY + RIM) / 2).toFixed(1) + ' 300,' + (RIM - 2));
          stream.style.opacity = 1;
          var lvl = Math.min(1, poured / 1.3);
          for (var k = 0; k < 7; k++) foam[k].setAttribute('r', (lvl * (5 + ((k * 37) % 5))).toFixed(1));
          tickAcc += dt;
          if (tickAcc > 0.11) { tickAcc = 0; G.tone(240 + hgt * 520, 0.07, 'sine', 0.03); }
        }
        if (hgt >= 1) release();
      });

      function start() { if (state !== 'idle') return; state = 'pour'; held = 0; }
      function release() {
        if (state !== 'pour') return;
        if (held < 0.32) { state = 'idle'; tilt = 18; stream.style.opacity = 0; c.hint('Press and hold. A little longer than that.', keyPour); return; }
        state = 'done';
        c.hint('Let it settle', null);
        var lipY = RIM - M * hgt, o = lipOffset(), x0 = 300 - o.x, y0 = lipY - o.y, t0 = tilt, full = hgt >= 1;
        G.tween(260, function (k) {
          stream.setAttribute('d', 'M300,' + (lipY + (RIM - lipY) * k).toFixed(1) + ' L300,' + (RIM - 2));
        }).then(function () { stream.style.opacity = 0; });
        G.tween(640, function (k) {
          tum.setAttribute('transform', 'translate(' + (x0 + (432 - x0) * k).toFixed(1) + ',' + (y0 + (375 - y0) * k).toFixed(1) + ') rotate(' + (t0 * (1 - k)).toFixed(1) + ')');
        }, G.ease.inOut).then(function () {
          if (!c.alive()) return null;
          G.tone(180, 0.1, 'sine', 0.08);
          var a = G.ln(steam, 'M286,334 C276,318 296,308 288,292', null, 'stroke-width:2.4;opacity:.7');
          var b = G.ln(steam, 'M314,334 C324,318 304,308 312,292', null, 'stroke-width:2.4;opacity:.7');
          var sh = S('path', { d: G.pick(STEAM), 'class': 'ln', transform: 'translate(300,238)', style: 'stroke-width:3' }, steam);
          G.draw(a, 500); G.draw(b, 500, 120);
          return G.draw(sh, 1100, 350);
        }).then(function () {
          if (!c.alive()) return;
          if (full) { var sp = c.toScreen(300, 92); G.confetti(sp.x, sp.y, 30); }
          var cd = coffeeDeck();
          c.finish({
            kicker: hgt.toFixed(2) + ' metres. ' + (hgt < 0.35 ? 'A careful pour' : hgt < 0.7 ? 'Respectable' : full ? 'A full metre! The elves clapped' : 'Darshini-level skill'),
            line: cd.line,
            note: cd.note
          });
        });
      }
      /* keyboard: one press pours a random length */
      function keyPour(e) { if (e && e.detail === 0 && state === 'idle') { start(); setTimeout(release, G.rand(900, 2500)); } }
      c.stage.addEventListener('pointerdown', start);
      c.hintEl.addEventListener('pointerdown', start);
      window.addEventListener('pointerup', release);
      window.addEventListener('pointercancel', release);
      c.onCleanup(function () {
        off();
        window.removeEventListener('pointerup', release);
        window.removeEventListener('pointercancel', release);
      });
      c.hint('Press and hold to pull the coffee', keyPour);
    }
  };
})();
