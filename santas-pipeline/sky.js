/* Santa's Pipeline: the night sky, the sleigh, falling gifts and the collection row */
(function () {
  'use strict';
  var G = window.G, $ = function (id) { return document.getElementById(id); };
  var W = window.innerWidth, H = window.innerHeight, S = 1;
  var fx = new G.Fx($('fx'));
  var top = (G.top = new G.Fx($('top')));
  var COLORS = ['#f3b146', '#e4573d', '#62b3d4', '#f29cb2', '#55b98a', '#f6efe2'];
  var TYPES = ['lights', 'wreath', 'globe', 'coffee', 'list', 'fireworks', 'tree'];
  var ICONS = {
    lights: 'M10 3h4v3h-4z M8 11c0-2 2-5 4-5s4 3 4 5c0 4-2 8-4 9c-2-1-4-5-4-9z',
    wreath: 'M12 5a7 7 0 1 0 0 14a7 7 0 0 0 0-14z M9 18l3 2l3-2',
    globe: 'M12 3a7 7 0 1 0 0 14a7 7 0 0 0 0-14z M7 17l-1 4h12l-1-4',
    coffee: 'M7 6h10l-1.5 14h-7z M5.5 6h13',
    list: 'M7 4h10v16H7z M10 8h4 M10 12h4 M10 16h4',
    fireworks: 'M12 12V5 M12 12l5-5 M12 12h7 M12 12l5 5 M12 12v7 M12 12l-5 5 M12 12H5 M12 12L7 7',
    tree: 'M12 3l-5 7h3l-4 6h12l-4-6h3z M12 16v5'
  };
  var found = {}, paused = document.body.classList.contains('inviting'), finished = false;

  G.confetti = function (x, y, n, cols) {
    cols = cols || COLORS;
    for (var i = 0; i < n; i++) {
      var an = Math.random() * 6.283, sp = 120 + Math.random() * 300;
      top.add({ x: x, y: y, vx: Math.cos(an) * sp, vy: Math.sin(an) * sp - 160, g: 620, drag: 1.4, life: 1.1 + Math.random() * 0.9, fade: 0.5, size: 5 + Math.random() * 5, color: cols[i % cols.length], shape: i % 3 ? 'rect' : 'dot', rot: Math.random() * 6, vr: (Math.random() - 0.5) * 14 });
    }
  };
  G.sparkle = function (x, y, n, col) {
    for (var i = 0; i < n; i++) {
      top.add({ x: x, y: y, vx: (Math.random() - 0.5) * 150, vy: -100 + Math.random() * 130, g: 60, life: 0.5 + Math.random() * 0.5, fade: 0.4, size: 2.5 + Math.random() * 3, color: col || '#f3b146', shape: 'star' });
    }
  };

  /* ---------- sky furniture: stars, snow, shooting stars ---------- */
  var stars = [], snow = [], i;
  for (i = 0; i < 150; i++) stars.push({ x: G.rnd(), y: G.rnd() * 0.86, r: G.rand(0.4, 1.5), p: G.rand(0, 6.28), s: G.rand(0.6, 1.8), big: G.rnd() < 0.07 });
  for (i = 0; i < 60; i++) snow.push({ x: G.rnd(), y: G.rnd(), r: G.rand(0.8, 2.2), v: G.rand(12, 30), p: G.rand(0, 6.28) });
  var shoot = null, nextShoot = G.rand(3, 7);

  /* ---------- the ground: a snow line, houses with chimneys, one local signpost ---------- */
  var ph1 = G.rand(0, 6.28), ph2 = G.rand(0, 6.28);
  var jit = [G.rnd(), G.rnd(), G.rnd(), G.rnd(), G.rnd()];
  function small() { return W < 620; }
  /* where things stand on the snow, as fractions of the width: [house, house, house, signpost, first gift] */
  function spots() {
    return small()
      ? [0.1 + jit[0] * 0.05, -1, 0.87 + jit[2] * 0.05, 0.33 + jit[3] * 0.05, 0.71 + jit[4] * 0.04]
      : [0.08 + jit[0] * 0.1, 0.44 + jit[1] * 0.08, 0.87 + jit[2] * 0.07, 0.62 + jit[3] * 0.06, 0.28 + jit[4] * 0.08];
  }
  function hillY(x) { return H - (small() ? 124 : 78) - 16 * Math.sin(x * 0.0055 + ph1) - 8 * Math.sin(x * 0.016 + ph2); }
  function house(g, x, sc) {
    var hg = G.svg('g', { transform: 'translate(' + x.toFixed(1) + ',' + (hillY(x) + 3).toFixed(1) + ') scale(' + sc + ')' }, g);
    G.svg('circle', { cx: 15, cy: -58, r: 4, 'class': 'smoke' }, hg);
    G.svg('circle', { cx: 15, cy: -58, r: 4, 'class': 'smoke s2' }, hg);
    G.svg('circle', { cx: 15, cy: -58, r: 4, 'class': 'smoke s3' }, hg);
    G.ln(hg, 'M10,-52 h9 v18 h-9 Z', '#1d1a58');
    G.ln(hg, 'M-20,-28 h40 v28 h-40 Z', '#1d1a58');
    G.ln(hg, 'M-27,-27 L0,-50 L27,-27 Z', '#e4573d');
    G.ln(hg, 'M-21,-33 L0,-51 L21,-33', null, 'stroke-width:5.5');
    G.svg('rect', { x: -7, y: -20, width: 14, height: 12, rx: 2, 'class': 'ln win' }, hg);
  }
  function buildGround() {
    var g = $('ground'), x, d, line;
    g.setAttribute('viewBox', '0 0 ' + W + ' ' + H);
    g.innerHTML = '';
    line = 'M-4,' + hillY(-4).toFixed(1);
    for (x = 12; x <= W + 16; x += 16) line += ' L' + x + ',' + hillY(x).toFixed(1);
    d = line + ' L' + (W + 16) + ',' + (H + 4) + ' L-4,' + (H + 4) + ' Z';
    G.svg('path', { d: d, 'class': 'snowfill' }, g);
    var art = G.svg('g', { 'class': 'boil' }, g);
    G.ln(art, line);
    var sp = spots(), sc = small() ? 0.82 : 1;
    house(art, sp[0] * W, sc);
    if (sp[1] > 0) house(art, sp[1] * W, sc);
    house(art, sp[2] * W, sc);
    var sx = sp[3] * W, sg = G.svg('g', { transform: 'translate(' + sx.toFixed(1) + ',' + (hillY(sx) + 3).toFixed(1) + ') scale(' + sc + ')' }, g);
    G.ln(sg, 'M0,0 L0,-42');
    G.svg('rect', { x: -8, y: -64, width: 112, height: 25, rx: 3, 'class': 'ln', transform: 'rotate(-4 0 -50)', style: 'fill:#0b0a2a' }, sg);
    var st = G.svg('text', { x: 48, y: -47, 'class': 'sign', 'text-anchor': 'middle', transform: 'rotate(-4 0 -50)' }, sg);
    st.textContent = 'Office: optional';
  }

  /* ---------- the sleigh ---------- */
  var sleighEl = $('sleigh'), pass = null, trailAcc = 0;
  function newPass(first) {
    var margin = 300 * S + 40, speed = Math.max(88, W * 0.105);
    pass = {
      t: 0, dur: (W + 2 * margin) / speed, margin: margin,
      y0: G.rand(0.52, 0.6), amp: G.rand(0.03, 0.06), fr: G.rand(0.8, 1.7), ph: G.rand(0, 6.28),
      drops: [], gap: G.rand(1.2, 2.6)
    };
    if (first) pass.t = pass.dur * 0.36;
    var n = first ? 2 : G.irand(2, 3);
    for (var k = 0; k < n; k++) pass.drops.push(first ? G.rand(0.48, 0.82) : G.rand(0.3, 0.8));
    pass.drops.sort(function (a, b) { return a - b; });
  }
  function stepSleigh(dt) {
    if (!pass) return;
    pass.t += dt;
    var u = pass.t / pass.dur;
    if (u >= 1) { if (pass.t > pass.dur + pass.gap) newPass(false); return; }
    var span = W + 2 * pass.margin, x = -pass.margin + span * u;
    var a = pass.fr * u * 6.283 + pass.ph, amp = pass.amp * H, y = pass.y0 * H + amp * Math.sin(a);
    var rot = Math.atan(amp * Math.cos(a) * pass.fr * 6.283 / span) * 57.3 * 0.8;
    sleighEl.style.transform = 'translate(' + (x - 280).toFixed(1) + 'px,' + (y - 120).toFixed(1) + 'px) rotate(' + rot.toFixed(2) + 'deg) scale(' + S.toFixed(3) + ')';
    trailAcc += dt * 34;
    while (trailAcc > 1) {
      trailAcc -= 1;
      fx.add({ x: x - 250 * S + Math.random() * 20, y: y + 62 * S + Math.random() * 14, vx: -10 - Math.random() * 30, vy: -8 + Math.random() * 30, g: 26, life: 0.7 + Math.random() * 0.9, fade: 0.7, size: 2 + Math.random() * 3.2, color: Math.random() < 0.75 ? '#f3b146' : '#f6efe2', shape: Math.random() < 0.6 ? 'star' : 'dot' });
    }
    while (pass.drops.length && u >= pass.drops[0]) {
      pass.drops.shift();
      var gx = x - 214 * S;
      if (gx > 44 && gx < W - 44) dropGift(gx, y + 84 * S);
    }
  }

  var bubble = $('bubble'), bubbleT = null;
  function say(text) {
    bubble.textContent = text; bubble.hidden = false;
    bubble.style.transform = 'scale(' + (1 / S).toFixed(3) + ')';
    clearTimeout(bubbleT);
    bubbleT = setTimeout(function () { bubble.hidden = true; }, 2900);
  }
  var santaLines = G.deck(['Ho ho hold on, the pipeline is still running.', 'Ho ho ho. It works on my sleigh.', 'Ho ho ho. It is past 9 pm. Log off.', 'Ho ho ho. Your gift is in review.', 'Ho ho ho. Can you hear me? I think I am on mute.', 'Ho ho ho. Have you tried running it again?']);
  var noseLines = G.deck(['Run status: failed. The nose is always red.', 'Red means failed. He has been failing since 1939.', 'Please do not boop the run status.']);
  $('santa').addEventListener('click', function () { say(santaLines()); G.bell(660); G.bell(660, 0.16); G.bell(660, 0.32); });
  $('nose').addEventListener('click', function () { say(finished ? 'Run status: succeeded. Finally.' : noseLines()); G.tone(520, 0.14, 'sine', 0.09); });

  /* ---------- gifts ---------- */
  var gifts = [], MAXG = 6, firstOpen = true;
  var WRAPS = [['#e4573d', '#f3b146'], ['#62b3d4', '#f29cb2'], ['#f3b146', '#e4573d'], ['#f29cb2', '#62b3d4'], ['#55b98a', '#f3b146'], ['#8f7bea', '#f3b146']];
  function giftSVG(wrap, deco) {
    var a = wrap[0], b = wrap[1], d = '';
    if (deco === 1) d = '<circle cx="22" cy="80" r="2.4" fill="' + b + '"/><circle cx="24" cy="93" r="2.4" fill="' + b + '"/><circle cx="48" cy="79" r="2.4" fill="' + b + '"/><circle cx="46" cy="93" r="2.4" fill="' + b + '"/>';
    if (deco === 2) d = '<path d="M18,86 L27,75 M18,98 L28,84 M43,99 L53,87 M44,86 L52,76" stroke="' + b + '" stroke-width="2.2" fill="none" stroke-linecap="round"/>';
    return '<svg viewBox="0 0 70 110" aria-hidden="true"><g class="chute"><path class="ln" d="M9,30 L29,62 M35,30 L35,60 M61,30 L41,62" style="stroke-width:1.6"/><path class="ln" d="M8,31 C8,8 62,8 62,31 C55,25 49,25 44,31 C39,25 31,25 26,31 C21,25 15,25 8,31 Z" style="fill:' + a + '"/></g><g class="box"><rect class="ln" x="15" y="68" width="40" height="34" rx="3" style="fill:' + a + '"/>' + d + '<rect class="ln" x="31" y="62" width="8" height="40" style="fill:' + b + '"/><rect class="ln" x="12" y="61" width="46" height="11" rx="3" style="fill:' + a + '"/><rect class="ln" x="31" y="61" width="8" height="11" style="fill:' + b + '"/><path class="ln" d="M35,61 C25,47 16,55 35,61 C45,47 54,55 35,61 Z" style="fill:' + b + '"/></g></svg>';
  }
  function nextType() {
    var on = {};
    gifts.forEach(function (g) { on[g.type] = 1; });
    var fresh = TYPES.filter(function (t) { return !found[t] && !on[t]; });
    if (fresh.length) return G.pick(fresh);
    var off = TYPES.filter(function (t) { return !on[t]; });
    return G.pick(off.length ? off : TYPES);
  }
  function dropGift(x, y, noGold) {
    if (gifts.length >= MAXG) return null;
    var nFound = Object.keys(found).length;
    var gold = !noGold && nFound >= 2 && !gifts.some(function (g) { return g.gold; }) && G.rnd() < 0.14;
    var el = document.createElement('button');
    el.type = 'button';
    el.className = 'gift' + (gold ? ' gold' : '');
    el.setAttribute('aria-label', gold ? 'Open the golden gift' : 'Open this gift');
    el.innerHTML = giftSVG(gold ? ['#f3b146', '#fff3cf'] : G.pick(WRAPS), G.irand(0, 2));
    $('gifts').appendChild(el);
    var g = { el: el, x: x, y: y, vy: G.rand(34, 50), ph: G.rand(0, 6.28), type: gold ? 'golden' : nextType(), gold: gold, state: 'air', rot: 0 };
    el.addEventListener('click', function () { openGift(g); });
    gifts.push(g);
    return g;
  }
  function stepGifts(dt) {
    for (var k = 0; k < gifts.length; k++) {
      var g = gifts[k];
      if (g.state === 'air') {
        g.ph += dt * 1.6;
        g.y += g.vy * dt;
        g.x = G.clamp(g.x + Math.sin(g.ph) * 14 * dt, 36, W - 36);
        g.rot = Math.sin(g.ph) * 7;
        var gy = hillY(g.x) + 3;
        if (g.y >= gy) {
          g.y = gy; g.state = 'land'; g.rot = (Math.random() - 0.5) * 10;
          g.el.classList.add('land');
          G.tone(170, 0.12, 'sine', 0.05);
          for (var n = 0; n < 8; n++) fx.add({ x: g.x, y: g.y, vx: (Math.random() - 0.5) * 120, vy: -30 - Math.random() * 50, g: 160, life: 0.5 + Math.random() * 0.3, fade: 0.3, size: 3 + Math.random() * 3, color: '#f6efe2', shape: 'dot' });
        }
      }
      if (g.gold && Math.random() < dt * 5) fx.add({ x: g.x + (Math.random() - 0.5) * 40, y: g.y - 20 - Math.random() * 30, vx: 0, vy: -16, life: 0.7, fade: 0.5, size: 3 + Math.random() * 3, color: '#f3b146', shape: 'star' });
      g.el.style.transform = 'translate(' + (g.x - 32).toFixed(1) + 'px,' + (g.y - 93).toFixed(1) + 'px) rotate(' + g.rot.toFixed(1) + 'deg)';
    }
  }
  /* never leave the sky empty: if every gift has been opened, send one down straight away */
  function topUp() {
    if (gifts.length || !pass) return;
    var u = pass.t / pass.dur, gx = -pass.margin + (W + 2 * pass.margin) * u - 214 * S;
    if (u < 1 && gx > 60 && gx < W - 60) { pass.drops.unshift(u); return; }
    var g = dropGift(W * G.rand(0.25, 0.75), -20);
    if (g) g.vy = 96;
  }
  function openGift(g) {
    if (paused) return;
    var k = gifts.indexOf(g);
    if (k >= 0) gifts.splice(k, 1);
    var r = g.el.getBoundingClientRect(), ox = r.left + r.width / 2, oy = r.top + r.height * 0.78;
    g.el.remove();
    if (firstOpen) { firstOpen = false; gifts.forEach(function (o) { o.el.classList.remove('nudge'); }); }
    G.pop(); G.confetti(ox, oy, 16);
    paused = true;
    G.openPortal(g.type, ox, oy, function (done) {
      paused = false;
      topUp();
      if (done && g.type !== 'golden' && !found[g.type]) {
        found[g.type] = 1;
        markFound(g.type);
        if (Object.keys(found).length === TYPES.length) finale();
      }
    });
  }

  /* ---------- the collection row ---------- */
  var slotEls = {};
  TYPES.forEach(function (t) {
    var d = G.h('div', 'slot', $('slots'));
    d.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="' + ICONS[t] + '"/></svg>';
    slotEls[t] = d;
  });
  G.slotPos = function (type) {
    var el = slotEls[type] || $('foundText'), r = el.getBoundingClientRect();
    return { x: r.left + r.width / 2, y: r.top + r.height / 2 };
  };
  function markFound(type) {
    slotEls[type].classList.add('on');
    var n = Object.keys(found).length;
    $('foundText').textContent = n === TYPES.length ? 'All 7 gifts found' : n + ' of 7 gifts found';
    var p = G.slotPos(type);
    G.sparkle(p.x, p.y, 10);
    G.bell(1047);
  }
  function burstAt(x, y, col) {
    for (var n = 0; n < 40; n++) {
      var an = n / 40 * 6.283, sp = 150 + Math.random() * 130;
      top.add({ x: x, y: y, vx: Math.cos(an) * sp, vy: Math.sin(an) * sp, g: 70, drag: 1.9, life: 1.1 + Math.random() * 0.5, fade: 0.6, size: 4, color: col, shape: 'dot' });
    }
    G.noise(0.4, 0.1, 600);
  }
  function finale() {
    finished = true;
    document.body.classList.add('finale');
    $('introEyebrow').textContent = 'Run succeeded';
    $('introTitle').textContent = 'Merry Christmas, Prophecy.';
    $('introLead').textContent = 'All seven gifts delivered. Santa\'s pipeline finally ran green. With love, Khushi.';
    G.jingle();
    for (var n = 0; n < 16; n++) (function (k) {
      setTimeout(function () { burstAt(W * (0.12 + Math.random() * 0.76), H * (0.34 + Math.random() * 0.3), COLORS[k % 5]); }, 300 + k * 480);
    })(n);
  }

  /* ---------- music: the button opens a short list of songs, and Sound off ---------- */
  var soundBtn = $('sound'), songList = $('songs');
  function songItem(id, name, note) {
    var b = document.createElement('button');
    b.type = 'button'; b.className = 'song' + (id === 'off' ? ' off' : ''); b.setAttribute('role', 'menuitemradio'); b.dataset.song = id;
    b.innerHTML = '<span></span>' + (note ? '<small></small>' : '');
    b.firstChild.textContent = name;
    if (note) b.lastChild.textContent = note;
    songList.appendChild(b);
  }
  if (G.music) G.music.songs.forEach(function (s) { songItem(s.id, s.name, s.note); });
  songItem('off', 'Sound off');
  function paintSound() {
    var on = G.music ? G.music.current() : '';
    $('soundText').textContent = G.muted ? 'Sound off' : 'Music on';
    soundBtn.classList.toggle('off', G.muted);
    Array.prototype.forEach.call(songList.querySelectorAll('.song'), function (b) {
      b.setAttribute('aria-checked', (G.muted ? b.dataset.song === 'off' : b.dataset.song === on) ? 'true' : 'false');
    });
  }
  function showSongs(on) {
    songList.hidden = !on;
    soundBtn.setAttribute('aria-expanded', on ? 'true' : 'false');
    if (on) paintSound();
  }
  soundBtn.addEventListener('click', function () { showSongs(songList.hidden); });
  songList.addEventListener('click', function (e) {
    var b = e.target.closest('.song');
    if (!b) return;
    var id = b.dataset.song, wasMuted = G.muted;
    if (id === 'off') { G.muted = true; if (G.music) G.music.stop(); }
    else {
      G.muted = false;
      if (G.music) { G.music.use(id); G.music.start(); }
      if (wasMuted) G.bell(880);
    }
    paintSound();
    showSongs(false);
  });
  document.addEventListener('pointerdown', function (e) {
    if (!songList.hidden && !songList.contains(e.target) && !soundBtn.contains(e.target)) showSongs(false);
  });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !songList.hidden) { showSongs(false); soundBtn.focus(); } });
  paintSound();

  /* ---------- frame ---------- */
  G.onFrame(function (dt, t) {
    var x = fx.x, d = fx.d, k;
    x.setTransform(1, 0, 0, 1, 0, 0);
    x.clearRect(0, 0, fx.c.width, fx.c.height);
    x.setTransform(d, 0, 0, d, 0, 0);
    for (k = 0; k < stars.length; k++) {
      var s = stars[k], a = 0.5 + 0.5 * Math.sin(t * s.s + s.p);
      x.globalAlpha = 0.25 + 0.65 * a * a;
      if (s.big) G.star4(x, s.x * W, s.y * H, 3.5 + 2.5 * a, '#f3b146');
      else { x.fillStyle = '#f6efe2'; x.beginPath(); x.arc(s.x * W, s.y * H, s.r, 0, 6.283); x.fill(); }
    }
    x.fillStyle = '#f6efe2'; x.globalAlpha = 0.35;
    for (k = 0; k < snow.length; k++) {
      var f = snow[k];
      f.y += f.v * dt / H;
      if (f.y > 1.02) { f.y = -0.02; f.x = Math.random(); }
      x.beginPath(); x.arc(f.x * W + Math.sin(t * 0.7 + f.p) * 14, f.y * H, f.r, 0, 6.283); x.fill();
    }
    nextShoot -= dt;
    if (nextShoot <= 0 && !shoot) { shoot = { x: (0.3 + Math.random() * 0.6) * W, y: (0.05 + Math.random() * 0.25) * H, t: 0 }; nextShoot = 7 + Math.random() * 9; }
    if (shoot) {
      shoot.t += dt;
      var q = shoot.t / 0.7, hx = shoot.x - q * 230, hy = shoot.y + q * 95;
      var grad = x.createLinearGradient(hx, hy, hx + 80, hy - 33);
      grad.addColorStop(0, 'rgba(255,255,255,.95)'); grad.addColorStop(1, 'rgba(255,255,255,0)');
      x.globalAlpha = Math.max(0, 1 - q * q); x.strokeStyle = grad; x.lineWidth = 2; x.lineCap = 'round';
      x.beginPath(); x.moveTo(hx, hy); x.lineTo(hx + 80, hy - 33); x.stroke();
      if (q >= 1) shoot = null;
    }
    x.globalAlpha = 1;
    if (!paused) { stepSleigh(dt); stepGifts(dt); }
    fx.step(dt, false);
    top.step(dt, true);
  });

  /* ---------- start ---------- */
  function resize() {
    W = window.innerWidth; H = window.innerHeight;
    S = G.clamp(W * 0.52 / 560, 0.6, 1);
    buildGround();
    gifts.forEach(function (g) { g.x = G.clamp(g.x, 36, W - 36); if (g.state === 'land') g.y = hillY(g.x) + 3; });
  }
  /* the first frame already has the sleigh in view and two gifts to open */
  var started = false;
  function start() {
    if (started || W < 120 || H < 120) return;
    started = true;
    newPass(true);
    stepSleigh(0);
    var g1 = dropGift(W * spots()[4], 0, true);
    g1.state = 'land'; g1.y = hillY(g1.x) + 3; g1.rot = G.rand(-5, 5);
    g1.el.classList.add('land', 'nudge');
    dropGift(W * G.rand(0.42, 0.6), H * 0.76, true);
    stepGifts(0);
  }
  window.addEventListener('resize', function () { resize(); start(); });
  resize();
  $('skyNo').innerHTML = 'Sky no. ' + G.skyNo.toLocaleString('en-US') + '<span class="wide">. Nobody else gets this one.</span>';
  start();
  /* called when the invite is accepted: the sleigh comes in from the left */
  G.enterSky = function () {
    if (!paused) return;
    newPass(true);
    pass.t = pass.dur * 0.08;
    paused = false;
  };
})();
