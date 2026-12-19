/* Santa's Pipeline: the way in.
   A frosted glass card that says Merry Christmas. Snow has settled on top of it, snow falls
   around it (and blurs behind the glass), little lumps keep sliding off its edge, and frost
   ferns creep in from the corners. Tapping "Let's play" shakes the snow off, clears the
   frost and starts the music. "Maybe later" swaps places with "Let's play" instead. */
(function () {
  'use strict';
  var G = window.G, $ = function (id) { return document.getElementById(id); };
  var box = $('invite'), card = $('invCard'), glass = card.querySelector('.inv-glass'), yes = $('invYes'), no = $('invNo');
  var back = $('invBack'), front = $('invFront');
  var accepted = false, tries = 0, swapped = false;
  var NO_LABELS = ['Maybe later', 'Nice try', 'Santa says no', "Fine, let's play"];
  var rnd = Math.random;

  document.body.classList.add('inviting');

  /* ---- frost ferns: a bent stem, side branches on both sides, twigs on those ---- */
  var NS = 'http://www.w3.org/2000/svg';
  function n1(v) { return v.toFixed(1); }
  function branch(out, x, y, ang, len, depth, side) {
    var bend = (rnd() - 0.5) * 0.34 * len;
    var ex = x + Math.cos(ang) * len, ey = y + Math.sin(ang) * len;
    var cx = (x + ex) / 2 - Math.sin(ang) * bend, cy = (y + ey) / 2 + Math.cos(ang) * bend;
    out[depth] += 'M' + n1(x) + ',' + n1(y) + 'Q' + n1(cx) + ',' + n1(cy) + ' ' + n1(ex) + ',' + n1(ey);
    if (depth >= 2 || len < 10) return;
    var nodes = depth === 0 ? 7 : 4;
    for (var i = 1; i <= nodes; i++) {
      var t = i / (nodes + 1) + (rnd() - 0.5) * 0.05, u = 1 - t;
      var px = u * u * x + 2 * u * t * cx + t * t * ex, py = u * u * y + 2 * u * t * cy + t * t * ey;
      var ta = Math.atan2(2 * u * (cy - y) + 2 * t * (ey - cy), 2 * u * (cx - x) + 2 * t * (ex - cx));
      for (var k = -1; k <= 1; k += 2) {
        branch(out, px, py, ta + k * (0.86 + rnd() * 0.2), len * side * (1 - t * 0.6) * (0.8 + rnd() * 0.4), depth + 1, 0.46);
      }
    }
  }
  function frost(sel, ox, oy, a0, a1, stems, len, w, side) {
    var svg = box.querySelector(sel), out = ['', '', ''];
    if (!svg) return;
    for (var s = 0; s < stems; s++) {
      var ang = a0 + (a1 - a0) * (stems === 1 ? 0.5 : s / (stems - 1)) + (rnd() - 0.5) * 0.18;
      branch(out, ox, oy, ang, len * (0.7 + rnd() * 0.42), 0, side);
    }
    out.forEach(function (d, i) {
      var p = document.createElementNS(NS, 'path');
      p.setAttribute('d', d);
      p.style.strokeWidth = (w * Math.pow(0.62, i)).toFixed(2);
      svg.appendChild(p);
    });
  }
  var D = Math.PI / 180;
  frost('.r-tl', 0, 0, 6 * D, 84 * D, 4, 215, 1.6, 0.3);
  frost('.r-br', 320, 320, 186 * D, 264 * D, 4, 215, 1.6, 0.3);
  frost('.f-tr', 180, 0, 108 * D, 162 * D, 2, 138, 1.6, 0.44);
  frost('.f-bl', 0, 180, -72 * D, -18 * D, 2, 130, 1.6, 0.44);

  /* ---- snow: far flakes behind the glass, near flakes that land on the card,
          and lumps that slide off the card's snowy top ---- */
  var bctx = back.getContext('2d'), fctx = front.getContext('2d');
  var dpr = Math.min(2, window.devicePixelRatio || 1), W = 0, H = 0, R = null;
  var far = [], near = [], lumps = [], dust = [];
  var raf = 0, last = 0, clock = 0, frames = 0, nextDrop = 2.2, stopped = false;
  var DRIPS = [0.02, 0.136, 0.391, 0.641, 0.882, 0.98];

  function flake(isNear, anywhere) {
    return {
      x: rnd() * W, y: anywhere ? rnd() * H : -8 - rnd() * 40,
      r: isNear ? 1.5 + rnd() * 1.9 : 0.6 + rnd() * 1.5,
      vy: isNear ? 36 + rnd() * 40 : 13 + rnd() * 30,
      sw: 6 + rnd() * 16, ph: rnd() * 6.28,
      a: isNear ? 0.7 + rnd() * 0.3 : 0.28 + rnd() * 0.5
    };
  }
  function measure() { R = glass.getBoundingClientRect(); }
  function size() {
    W = box.clientWidth; H = box.clientHeight;
    [back, front].forEach(function (c) { c.width = Math.round(W * dpr); c.height = Math.round(H * dpr); });
    bctx.setTransform(dpr, 0, 0, dpr, 0, 0); fctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    var nFar = Math.max(40, Math.min(120, Math.round(W * H / 10000)));
    var nNear = Math.max(9, Math.min(24, Math.round(W / 56)));
    while (far.length < nFar) far.push(flake(false, true));
    while (near.length < nNear) near.push(flake(true, true));
    far.length = nFar; near.length = nNear;
    measure();
  }
  /* snow leaves the card: from the drips and ends of the cap, or from all along it */
  function shed(n, everywhere, kick) {
    if (!R) return;
    var left = R.left - 16, w = R.width + 32;
    for (var i = 0; i < n; i++) {
      var fx = everywhere ? rnd() : DRIPS[Math.floor(rnd() * DRIPS.length)] + (rnd() - 0.5) * 0.02;
      var x = left + fx * w, y = R.top + (everywhere ? -14 + rnd() * 30 : 10 + rnd() * 18);
      lumps.push({ x: x, y: y, vx: (rnd() - 0.5) * (kick ? kick * 1.6 : 22), vy: kick ? -rnd() * kick : 0, r: 1.8 + rnd() * 3.2, s: rnd() * 6.28 });
      for (var d = 0; d < 2; d++) {
        dust.push({ x: x + (rnd() - 0.5) * 12, y: y + rnd() * 6, vx: (rnd() - 0.5) * 34, vy: 8 + rnd() * 42, r: 0.7 + rnd() * 0.9, life: 0.9 + rnd() * 1, t: 0 });
      }
    }
  }
  function draw(dt) {
    var i, f;
    bctx.clearRect(0, 0, W, H); fctx.clearRect(0, 0, W, H);
    bctx.fillStyle = '#e2ebff';
    for (i = 0; i < far.length; i++) {
      f = far[i];
      f.y += f.vy * dt; f.x += (Math.sin(clock * 0.7 + f.ph) * f.sw + 5) * dt;
      if (f.y > H + 6) { f.y = -6; f.x = rnd() * W; }
      if (f.x > W + 6) f.x = -6;
      bctx.globalAlpha = f.a; bctx.beginPath(); bctx.arc(f.x, f.y, f.r, 0, 6.2832); bctx.fill();
    }
    fctx.fillStyle = '#ffffff';
    for (i = 0; i < near.length; i++) {
      f = near[i];
      f.y += f.vy * dt; f.x += (Math.sin(clock * 0.9 + f.ph) * f.sw + 9) * dt;
      /* a near flake over the card lands on its snowy top instead of crossing the words */
      if (R && f.x > R.left - 16 && f.x < R.right + 16 && f.y > R.top - 22 && f.y < R.bottom + 8) { f.y = -8 - rnd() * 30; f.x = rnd() * W; }
      if (f.y > H + 8) { f.y = -8; f.x = rnd() * W; }
      if (f.x > W + 8) f.x = -8;
      fctx.globalAlpha = f.a * 0.22; fctx.beginPath(); fctx.arc(f.x, f.y, f.r * 2, 0, 6.2832); fctx.fill();
      fctx.globalAlpha = f.a; fctx.beginPath(); fctx.arc(f.x, f.y, f.r, 0, 6.2832); fctx.fill();
    }
    for (i = lumps.length - 1; i >= 0; i--) {
      f = lumps[i];
      f.vy += 640 * dt; f.x += f.vx * dt; f.y += f.vy * dt;
      if (f.y > H + 12) { lumps.splice(i, 1); continue; }
      fctx.globalAlpha = 0.96;
      fctx.beginPath(); fctx.arc(f.x, f.y, f.r, 0, 6.2832);
      fctx.arc(f.x + Math.cos(f.s) * f.r * 0.8, f.y + Math.sin(f.s) * f.r * 0.6, f.r * 0.66, 0, 6.2832); fctx.fill();
    }
    for (i = dust.length - 1; i >= 0; i--) {
      f = dust[i];
      f.t += dt; f.x += f.vx * dt; f.y += f.vy * dt; f.vx *= 0.985;
      if (f.t >= f.life) { dust.splice(i, 1); continue; }
      fctx.globalAlpha = 0.85 * (1 - f.t / f.life); fctx.beginPath(); fctx.arc(f.x, f.y, f.r, 0, 6.2832); fctx.fill();
    }
    bctx.globalAlpha = 1; fctx.globalAlpha = 1;
  }
  function frame(now) {
    if (stopped) return;
    raf = requestAnimationFrame(frame);
    var dt = Math.min(0.05, (now - last) / 1000 || 0.016);
    last = now; clock += dt;
    if (frames++ % 12 === 0 || clock < 1.3) measure();
    if (!accepted && clock > nextDrop) { shed(rnd() < 0.35 ? 2 : 1, false, 0); nextDrop = clock + 1.2 + rnd() * 2.2; }
    draw(dt);
  }
  function onResize() { size(); if (G.reduced) draw(0); }
  size();
  window.addEventListener('resize', onResize);
  if (G.reduced) draw(0);
  else {
    raf = requestAnimationFrame(frame);
    /* the card lands and a little snow jumps off it */
    setTimeout(function () { if (!accepted) { measure(); shed(12, true, 46); } }, 620);
  }
  function stopSnow() { stopped = true; cancelAnimationFrame(raf); window.removeEventListener('resize', onResize); }

  /* ---- "Maybe later" swaps places with "Let's play", twice, then gives in ---- */
  function place() {
    if (!swapped) { no.style.transform = ''; yes.style.transform = ''; return; }
    var gap = 10;
    no.style.transform = 'translateX(' + (yes.offsetWidth + gap) + 'px) rotate(4deg)';
    yes.style.transform = 'translateX(' + -(no.offsetWidth + gap) + 'px)';
  }
  function dodge() {
    if (accepted || tries >= 3) return;
    tries++;
    no.textContent = NO_LABELS[tries];
    G.tone(330 - tries * 40, 0.12, 'triangle', 0.06);
    if (tries >= 3) { swapped = false; place(); no.classList.add('inv-yes'); no.classList.remove('inv-no'); return; }
    swapped = !swapped;
    place();
  }
  no.addEventListener('pointerenter', function (e) { if (e.pointerType === 'mouse') dodge(); });
  no.addEventListener('click', function () { if (tries >= 3) accept(no); else dodge(); });

  function accept(btn) {
    if (accepted) return;
    accepted = true;
    G.unlock();
    btn = btn || yes;
    btn.textContent = 'Ho ho ho!';
    btn.classList.add('done');
    var r = btn.getBoundingClientRect();
    if (G.confetti) G.confetti(r.left + r.width / 2, r.top, 60);
    G.bell(784); G.bell(988, 0.1); G.bell(1175, 0.2);
    if (G.music) G.music.start();
    if (G.enterSky) G.enterSky();
    /* the card shakes and all its snow comes off */
    if (!G.reduced) {
      card.classList.add('shed');
      measure(); shed(46, true, 90);
      G.noise(0.5, 0.05, 420);
    }
    setTimeout(function () {
      box.classList.add('gone');
      document.body.classList.remove('inviting');
    }, G.reduced ? 200 : 760);
    setTimeout(function () { box.hidden = true; stopSnow(); }, 2000);
  }
  yes.addEventListener('click', function () { accept(yes); });
  setTimeout(function () { try { yes.focus({ preventScroll: true }); } catch (e) { /* no focus */ } }, 900);
})();
