/* Santa's Pipeline: Santa's list, fireworks, the tree and the golden gift */
(function () {
  'use strict';
  var G = window.G, S = G.svg, h = G.h, P = G.portals;

  /* ================= 5. Santa's list: a data preview with a rubber stamp ================= */
  var LIST_ROWS = [
    ['The "quick question" asker', 'It was never quick', 1],
    ['The "can you see my screen?" one', 'We could not', 1],
    ['Whoever deployed on Friday', 'We all know', 0],
    ['The mute button forgetter', 'We heard the pressure cooker', 1],
    ['Camera off since March', 'We believe in you', 1],
    ['The meeting that should be an email', 'It was a meeting', 0],
    ['The 2 am replier', 'Please go to sleep', 1],
    ['The "will check and revert" one', 'Still checking', 1],
    ['The standup that ran 40 minutes', 'It was a sitdown', 0],
    ['The one whose cat joins every call', 'The cat is nice', 1]
  ];
  var NICE = G.deck([
    { line: 'You are officially the nicest person on the team. Your reward: you get to give return gifts to everyone.', note: 'Nice people love giving. Santa is counting on you.' },
    { line: 'Nicest person of 2026, verified by Santa. Everyone now owes you one compliment. Collect them on Slack.', note: 'Screenshots count as receipts.' },
    { line: 'So nice that your manager owes you a treat just for existing. Show them this page.', note: 'Santa signed it twice.' }
  ]);
  var ROUNDED = G.deck([
    { line: 'Santa rounded you up to nice. To stay there, throw the team a small party in January.', note: 'This is how rounding works at the North Pole.' },
    { line: 'A little naughty, very loved. Your punishment: a two-hour lunch break.', note: 'Santa calls it a punishment. Nobody believes him.' },
    { line: 'Rounded up to nice, on one condition: you owe three people a chai. You pick the three.', note: 'Santa keeps receipts.' }
  ]);
  var YOU = G.deck([
    'Said "one last change" four times',
    'Named a file final_v7_FINAL',
    'Gave a full update while on mute',
    'Joined at 10:01 and blamed the Wi-Fi',
    'Has 212 unread emails and inner peace',
    'Replied "on it" and was on it, eventually'
  ]);
  var BOW = '<svg viewBox="0 0 120 76" aria-hidden="true">' + G.BOW.map(function (d) { return '<path class="ln" d="' + d + '" style="fill:#e4573d"></path>'; }).join('') + '<circle class="ln" cx="60" cy="36" r="7" style="fill:#e4573d"></circle></svg>';
  P.list = {
    title: "A page from Santa's list", tint: '#231233', free: true,
    build: function (c) {
      var wrap = h('div', 'scroll', c.stage);
      h('div', 'roll', wrap);
      var paper = h('div', 'paper', wrap), inner = h('div', 'paper-in', paper);
      h('div', 'roll', wrap);
      var band = h('div', 'band', wrap);
      var head = h('div', 'dp-head', inner);
      h('span', 'dp-name', head, 'naughty_or_nice');
      h('span', 'dp-tab', head, 'Data preview');
      var ul = h('ul', 'dp-rows', inner);
      G.shuffle(LIST_ROWS).slice(0, 3).forEach(function (r) {
        var li = h('li', '', ul), who = h('div', 'dp-who', li);
        h('strong', '', who, r[0]); h('span', '', who, r[1]);
        h('em', 'dp-v ' + (r[2] ? 'nice' : 'naughty'), li, r[2] ? 'Nice' : 'Naughty');
      });
      var you = h('li', 'you', ul), who = h('div', 'dp-who', you);
      h('strong', '', who, 'You'); h('span', '', who, YOU());
      var slot = h('div', 'dp-stamp', you);
      h('p', 'dp-foot', inner, 'Showing 4 of 8,142,000,000 rows');
      var bow = h('button', 'bow', wrap);
      bow.type = 'button'; bow.setAttribute('aria-label', 'Pull the ribbon'); bow.innerHTML = BOW;

      var pulled = false, nice = G.rnd() < 0.5;
      function stamp(text, cls) {
        if (!c.alive()) return;
        h('span', 'stamp ' + cls, slot, text);
        G.tone(86, 0.18, 'sine', 0.2); G.noise(0.12, 0.12, 300);
        wrap.classList.remove('shake'); void wrap.offsetWidth; wrap.classList.add('shake');
      }
      function pull() {
        if (pulled) return;
        pulled = true;
        c.hint('Santa is checking it twice', null);
        bow.classList.add('gone'); band.style.opacity = 0;
        G.noise(0.5, 0.05, 1800);
        var full = inner.scrollHeight;
        G.tween(900, function (k) { paper.style.height = (full * k).toFixed(1) + 'px'; }, G.ease.inOut)
          .then(function () { paper.style.height = 'auto'; return G.wait(650); })
          .then(function () {
            if (nice) { stamp('NICE', 'nice'); return G.wait(700); }
            stamp('NAUGHTY', 'naughty');
            return G.wait(1100).then(function () { stamp('ROUNDED UP TO NICE', 'nice small'); return G.wait(700); });
          })
          .then(function () {
            var v = nice ? NICE() : ROUNDED();
            c.finish({ kicker: nice ? 'Verdict: nice' : 'Verdict: naughty, rounded up to nice', line: v.line, note: v.note });
          });
      }
      bow.addEventListener('click', pull);
      c.hint('Pull the ribbon', pull);
    }
  };

  /* ================= 6. Fireworks: every burst is a radial chart ================= */
  var fireDeck = G.deck([
    { big: 'YOUR JOKES LIGHT UP EVERY MEETING', line: 'Official title for 2027: Chief Fun Officer. Your one job: a joke in every standup.', note: 'Bad jokes still count.' },
    { big: 'YOU ARE THE GREEN TICK', line: 'In a year of red runs, you were the green tick. Reward: decline every meeting today.', note: 'Santa already pressed decline for you.' },
    { big: 'YOU ARE THE CACHE HIT', line: 'Fast, reliable, there when it matters. Reward: log off early one day this week and tell nobody.', note: 'Santa will cover for you.' },
    { big: 'YOU MAKE MONDAYS BETTER', line: 'People smile when you join the call. Reward: the whole team owes you a treat.', note: 'Show them this. Fireworks are binding.' },
    { big: 'YOU ARE THE FIRST-TRY RUN', line: 'Rare, loved, slightly unexplained. Reward: an extra-long chai break, every day this week.', note: 'Santa is timing it. Generously.' }
  ]);
  var CAPS = ['chais, by weekday', 'late-night calls, by month', 'tabs open, by hour', 'naps, by sprint', '"quick" calls, by length', 'ideas, by cups of chai'];
  P.fireworks = {
    title: 'Fireworks', tint: '#0a0922',
    build: function (c) {
      var s = c.svg(), cv = c.canvas(), x = cv.x, st = c.stage;
      var art = S('g', { 'class': 'boil' }, s);
      G.ln(art, 'M-10,452 L-10,404 L38,404 L38,372 L84,372 L84,412 L126,412 L126,356 L154,338 L182,356 L182,424 L236,424 L236,384 L284,384 L284,404 L334,404 L334,362 L376,362 L376,418 L432,418 L432,388 L472,388 L472,346 L506,346 L506,408 L562,408 L562,392 L610,392 L610,452', null, 'opacity:.55');
      [[50, 384], [62, 384], [140, 372], [160, 372], [250, 396], [346, 376], [358, 376], [346, 392], [484, 360], [484, 376], [522, 420]].forEach(function (p) {
        S('rect', { x: p[0], y: p[1], width: 6, height: 8, style: 'fill:#f3b146;opacity:.75' }, s);
      });
      var item = fireDeck(), caps = G.shuffle(CAPS).slice(0, 3);
      var cols = G.shuffle(['#f3b146', '#e4573d', '#62b3d4', '#f29cb2', '#55b98a']);
      var rockets = [], bursts = [], taps = 0, ending = false, nb = 0, keep = null;

      function launch(tx, ty, cap) {
        rockets.push({ x0: tx + (Math.random() - 0.5) * 60, x: tx, y: ty, t: 0, col: cols[nb++ % cols.length], cap: cap || '' });
        G.noise(0.3, 0.035, 2600);
      }
      function boom(r) {
        var rays = [];
        for (var j = 0; j < 26; j++) rays.push(0.35 + Math.random() * 0.65);
        bursts.push({ x: r.x, y: r.y, t: 0, rays: rays, R: 62 + Math.random() * 30, col: r.col, cap: r.cap });
        G.noise(0.45, 0.14, 500); G.tone(110, 0.22, 'sine', 0.1);
      }
      function tap(px, py) {
        if (ending) return;
        taps++;
        launch(G.clamp(px, 80, 520), G.clamp(py, 96, 205), caps[taps - 1]);
        if (taps >= 3) { ending = true; c.hint('Stand back', null); setTimeout(grand, 1900); }
        else c.hint(taps === 1 ? 'Two more' : 'One more', auto);
      }
      function auto() { tap(120 + Math.random() * 360, 100 + Math.random() * 100); }
      function grand() {
        if (!c.alive()) return;
        for (var j = 0; j < 7; j++) (function (n) {
          setTimeout(function () { if (c.alive()) launch(70 + Math.random() * 460, 200 + Math.random() * 110); }, n * 260 + Math.random() * 120);
        })(j);
        var big = h('div', 'fw-big', st);
        item.big.split(' ').forEach(function (w, j) { var sp = h('span', '', big, w); sp.style.animationDelay = (0.5 + j * 0.22) + 's'; });
        setTimeout(function () { c.finish({ kicker: 'Santa\'s fireworks, in your honour', line: item.line, note: item.note }); }, 3000);
        keep = setInterval(function () { if (c.alive()) launch(70 + Math.random() * 460, 210 + Math.random() * 110); }, 1000);
      }
      st.addEventListener('click', function (e) { var p = c.pt(e); tap(p.x, p.y); });

      var off = G.onFrame(function (dt) {
        var a, j;
        x.clearRect(0, 0, 600, 460); x.lineCap = 'round';
        for (a = rockets.length - 1; a >= 0; a--) {
          var r = rockets[a]; r.t += dt;
          var k = Math.min(1, r.t / 0.55), e = 1 - Math.pow(1 - k, 2), e2 = Math.max(0, e - 0.12);
          x.globalAlpha = 0.9; x.strokeStyle = r.col; x.lineWidth = 2.6;
          x.beginPath();
          x.moveTo(r.x0 + (r.x - r.x0) * e2, 452 + (r.y - 452) * e2);
          x.lineTo(r.x0 + (r.x - r.x0) * e, 452 + (r.y - 452) * e);
          x.stroke();
          if (k >= 1) { rockets.splice(a, 1); boom(r); }
        }
        for (a = bursts.length - 1; a >= 0; a--) {
          var u = bursts[a]; u.t += dt;
          var p = 1 - Math.pow(1 - Math.min(1, u.t / 0.65), 3);
          var fade = u.t < 1.6 ? 1 : Math.max(0, 1 - (u.t - 1.6) / 1.1);
          if (fade <= 0) { bursts.splice(a, 1); continue; }
          var n = u.rays.length, droop = 16 * u.t * u.t;
          x.strokeStyle = u.col; x.fillStyle = u.col; x.lineWidth = 2.4;
          for (j = 0; j < n; j++) {
            var ang = j / n * 6.283 - 1.571, len = p * u.rays[j] * u.R, co = Math.cos(ang), si = Math.sin(ang);
            x.globalAlpha = fade * 0.9;
            x.beginPath();
            x.moveTo(u.x + co * len * 0.5, u.y + si * len * 0.5 + droop * 0.5);
            x.lineTo(u.x + co * len, u.y + si * len + droop);
            x.stroke();
            x.beginPath(); x.arc(u.x + co * len, u.y + si * len + droop, 2.8, 0, 6.283); x.fill();
          }
          if (u.cap && u.t > 0.4) {
            x.globalAlpha = Math.min(fade, (u.t - 0.4) * 3) * 0.92;
            x.fillStyle = '#f6efe2'; x.font = (window.innerWidth < 620 ? 23 : 17) + 'px "Shantell Sans", "Comic Sans MS", cursive'; x.textAlign = 'center';
            x.fillText(u.cap, G.clamp(u.x, 110, 490), u.y + u.R + 30);
          }
        }
        x.globalAlpha = 1;
      });
      c.onCleanup(function () { off(); if (keep) clearInterval(keep); });
      c.hint('Tap the sky. Three times.', auto);
    }
  };

  /* ================= 7. The tree: sort a year from big to small and you get one ================= */
  /* each stat on the tree carries its own gift; one of the five is unwrapped at the end */
  var TIERS = [
    { label: 'meetings', lo: 180, hi: 420, gift: function (n) { return n + ' meetings this year! Your gift: decline every meeting tomorrow, guilt-free.'; }, note: 'Not valid for meetings you are running.' },
    { label: 'late-night calls', lo: 40, hi: 160, gift: function (n) { return n + ' late-night calls this year! Your gift: you log off at 6 pm for one whole week.'; }, note: 'The other time zones have been informed.' },
    { label: 'can you hear me?', lo: 30, hi: 140, gift: function (n) { return 'You asked "can you hear me?" ' + n + ' times this year! Your gift: a chai break every time the answer is no.'; }, note: 'Santa blames the Wi-Fi too.' },
    { label: 'Slack pings', lo: 2000, hi: 9000, gift: function (n) { return n + ' Slack pings this year! Your gift: one full day on Do Not Disturb, no guilt.'; }, note: 'Status: with Santa, back tomorrow.' },
    { label: 'chais', lo: 300, hi: 900, gift: function (n) { return n + ' chais this year! Your gift: the next five are on your teammates.'; }, note: 'Show them this tree. Trees do not lie.' },
    { label: 'quick questions', lo: 60, hi: 190, gift: function (n) { return n + ' quick questions this year! Your gift: the next person who asks one owes you a treat.'; }, note: 'Santa will be counting.' },
    { label: 'pipelines run', lo: 150, hi: 1200, gift: function (n) { return n + ' pipelines run this year! Your gift: a long weekend to recover. Santa approved it.'; }, note: 'Your pipelines will miss you.' },
    { label: 'tabs opened', lo: 900, hi: 4000, gift: function (n) { return n + ' tabs opened this year! Your gift: an afternoon off to close them. Or to nap. Your call.'; }, note: 'Santa recommends the nap.' }
  ];
  P.tree = {
    title: 'A Christmas tree', tint: '#0e241b',
    build: function (c) {
      var s = c.svg(), art = S('g', { 'class': 'boil' }, s), labels = S('g', {}, s);
      var picks = G.shuffle(TIERS).slice(0, 5).map(function (t) { return { label: t.label, v: G.irand(t.lo, t.hi), t: t }; })
        .sort(function (a, b) { return b.v - a.v; });
      var widths = [286, 238, 190, 144, 100], baseY = 366, stepY = 56, n = 0, notes = [294, 392, 494, 587, 784];
      G.ln(art, 'M287,404 h26 v34 h-26 Z', '#8a5a3a');
      G.ln(art, 'M190,440 C260,433 340,433 410,440', null, 'opacity:.5');

      function add() {
        if (n >= 5) return;
        var i = n++, w = widths[i], y = baseY - i * stepY, hh = 74, x0 = 300 - w / 2, x1 = 300 + w / 2, nb = i < 3 ? 3 : 2, b;
        var g = S('g', { transform: 'translate(0,-260)' }, art);
        G.ln(g, 'M' + x0 + ',' + (y + hh / 2) + ' Q300,' + (y + hh / 2 + 18) + ' ' + x1 + ',' + (y + hh / 2) + ' L314,' + (y - hh / 2) + ' Q300,' + (y - hh / 2 - 8) + ' 286,' + (y - hh / 2) + ' Z', i % 2 ? '#55b98a' : '#3f9a75');
        var bc = G.shuffle(['#f3b146', '#e4573d', '#62b3d4', '#f29cb2']);
        for (b = 0; b < nb; b++) {
          var bx = 300 + (b - (nb - 1) / 2) * (w * 0.3) + G.rand(-6, 6);
          S('circle', { cx: bx.toFixed(1), cy: (y + hh / 2 - 9 + G.rand(-4, 5)).toFixed(1), r: 6, 'class': 'ln', style: 'fill:' + bc[b] + ';stroke-width:2' }, g);
        }
        G.tween(560, function (k) { g.setAttribute('transform', 'translate(0,' + ((1 - k) * -260).toFixed(1) + ')'); }, G.ease.bounce);
        var left = i % 2 === 0, lx = left ? x0 - 16 : x1 + 16, an = left ? 'end' : 'start';
        var t1 = S('text', { x: lx, y: y + 6, 'class': 't-num', 'text-anchor': an, style: 'opacity:0' }, labels);
        t1.textContent = picks[i].v.toLocaleString('en-US');
        var t2 = S('text', { x: lx, y: y + 26, 'class': 't-lab', 'text-anchor': an, style: 'opacity:0' }, labels);
        t2.textContent = picks[i].label;
        setTimeout(function () { t1.style.opacity = 1; t2.style.opacity = 1; }, 400);
        G.tone(notes[i], 0.24, 'triangle', 0.09);
        if (n === 5) { c.hint('And now the star', null); setTimeout(star, 800); }
        else c.hint((5 - n) + ' more', add);
      }
      function star() {
        if (!c.alive()) return;
        var g = S('g', {}, s);
        var glow = S('circle', { cx: 300, cy: 90, r: 34, style: 'fill:#f3b146;opacity:0;filter:blur(12px);transition:opacity .5s' }, g);
        var st = G.ln(g, G.starPath(300, 90, 25, 11), '#f3b146');
        G.tween(650, function (k) {
          st.setAttribute('transform', 'translate(0,' + ((1 - k) * -150).toFixed(1) + ') rotate(' + ((1 - k) * 220).toFixed(1) + ' 300 90)');
        }, G.ease.out).then(function () {
          if (!c.alive()) return;
          glow.style.opacity = 0.7;
          var p = c.toScreen(300, 90);
          G.sparkle(p.x, p.y, 18); G.bell(1568); G.bell(2093, 0.12);
          var t1 = S('text', { x: 338, y: 86, 'class': 't-num' }, labels); t1.textContent = '1';
          var t2 = S('text', { x: 338, y: 106, 'class': 't-lab' }, labels); t2.textContent = 'day it all worked';
          setTimeout(function () {
            var w = G.pick(picks);
            c.finish({ kicker: 'Your 2026, sorted into a tree', line: w.t.gift(w.v.toLocaleString('en-US')), note: w.t.note });
          }, 900);
        });
      }
      c.stage.addEventListener('click', add);
      c.hint('Tap to stack your year. Five taps.', add);
    }
  };

  /* ================= Bonus. The golden gift ================= */
  var goldDeck = G.deck([
    { line: 'Your manager is sponsoring a team trip, and you choose where. Go and tell them.', note: 'It is a golden ticket, so it will come true.' },
    { line: 'An extra holiday, gift-wrapped by Santa. Pick any day in 2027 and vanish.', note: 'Out-of-office reply: Santa said so.' },
    { line: 'The whole team owes you a party. You pick the date, the theme and the cake.', note: 'Golden tickets cannot be refused.' }
  ]);
  P.golden = {
    title: 'The golden gift', eyebrow: 'A rare drop', tint: '#2a1d06',
    build: function (c) {
      var s = c.svg(), rays = S('g', { style: 'opacity:0;transition:opacity .6s' }, s), i;
      for (i = 0; i < 14; i++) {
        var an = i / 14 * 6.283;
        G.ln(rays, 'M' + (300 + Math.cos(an) * 150).toFixed(1) + ',' + (280 + Math.sin(an) * 150).toFixed(1) + ' L' + (300 + Math.cos(an) * 205).toFixed(1) + ',' + (280 + Math.sin(an) * 205).toFixed(1), null, 'stroke:#f3b146;stroke-width:3');
      }
      var wrap = S('g', {}, s), art = S('g', { 'class': 'boil' }, wrap);
      G.ln(art, 'M214,214 h172 v150 h-172 Z', '#f3b146');
      G.ln(art, 'M286,214 h28 v150 h-28 Z', '#fff3cf');
      var lid = S('g', {}, art);
      G.ln(lid, 'M202,178 h196 v38 h-196 Z', '#f6c25e');
      G.ln(lid, 'M286,178 h28 v38 h-28 Z', '#fff3cf');
      G.bow(lid, 300, 172, 1.15, '#fff3cf');
      var taps = 0, open = false;
      function tap() {
        if (open) return;
        taps++;
        G.tone(200 + taps * 90, 0.09, 'square', 0.06);
        G.tween(320, function (k) { wrap.setAttribute('transform', 'rotate(' + (Math.sin(k * Math.PI * 4) * 5 * (1 - k)).toFixed(2) + ' 300 300)'); });
        lid.setAttribute('transform', 'translate(0,' + (-7 * taps) + ')');
        if (taps < 3) { c.hint(taps === 1 ? 'Again' : 'Once more', tap); return; }
        open = true;
        c.hint('There it goes', null);
        rays.style.opacity = 0.8;
        var p = c.toScreen(300, 200);
        G.confetti(p.x, p.y, 90, ['#f3b146', '#fff3cf', '#f6c25e', '#e4573d']);
        G.jingle();
        G.tween(700, function (k) { lid.setAttribute('transform', 'translate(' + (150 * k).toFixed(1) + ',' + (-21 - 250 * k).toFixed(1) + ') rotate(' + (70 * k).toFixed(1) + ' 300 190)'); lid.style.opacity = 1 - k * k; })
          .then(function () { var gd = goldDeck(); c.finish({ kicker: 'Golden ticket', line: gd.line, note: gd.note }); });
      }
      c.stage.addEventListener('click', tap);
      c.hint('Tap the box. It is stuck.', tap);
    }
  };
})();
