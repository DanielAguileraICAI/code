/* Framework view: a zoomable mind map in the style of an XMind map (dark root, coloured branches, tinted nodes, curved links).
   Scroll or pinch to zoom, drag to move, click a knob or a node to open/close it, click a node with a diagram to see it. */
(function () {
  var sec = document.getElementById('cheat-frame'); if (!sec) return;
  var DATA = JSON.parse(document.getElementById('fw-data').textContent);
  var svg = document.getElementById('fw-svg'), vp = document.getElementById('fw-vp'), stage = document.getElementById('fw-stage');
  var panel = document.getElementById('fw-panel'), q = document.getElementById('fw-q'), qn = document.getElementById('fw-n');
  // pastel fill per branch + a slightly stronger shade of the same hue for its links and knobs
  var PAL = [['#b7d0f6', '#7ea6e3'], ['#b4e2c9', '#6dbb93'], ['#f9cfaa', '#e39d64'], ['#d6c5f1', '#a68ad9'], ['#f5b9b7', '#dc807d'],
    ['#ade0dd', '#5db8b3'], ['#f4e2a2', '#d2b14e'], ['#f4c3dc', '#d989b2'], ['#c5cdf2', '#8a98dc'], ['#d0e2b0', '#97b962']];
  var FONT = "Inter, system-ui, -apple-system, 'Segoe UI', sans-serif";
  var ST = [ // per depth: size, weight, max width, padX, padY, rx
    [22, 700, 360, 20, 13, 16], [15, 700, 240, 15, 9, 11], [13, 600, 250, 11, 7, 8], [12.5, 400, 280, 9, 5, 6]];
  var HG = [64, 44, 30, 26], VG = [0, 28, 12, 6];
  var N = [], rendered = false, k = 1, tx = 0, ty = 0, hits = [], hitAt = -1, figCache = {}, uid = 0;
  var ctx = document.createElement('canvas').getContext('2d');

  function st(d) { return ST[Math.min(d, 3)]; }
  function tint(hex, a) {
    var r = parseInt(hex.substr(1, 2), 16), g = parseInt(hex.substr(3, 2), 16), b = parseInt(hex.substr(5, 2), 16);
    function m(c) { return Math.round(c * a + 255 * (1 - a)); }
    return 'rgb(' + m(r) + ',' + m(g) + ',' + m(b) + ')';
  }
  function esc(s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;'); }

  (function prep(n, d, p, col, side) {
    n.i = N.length; N.push(n); n.d = d; n.p = p; n.col = col[1]; n.pc = col[0]; n.side = side;
    n.cl = d >= 1 && !!(n.k && n.k.length);
    (n.k || []).forEach(function (c, j) { prep(c, d + 1, n, d === 0 ? PAL[j % PAL.length] : col, d === 0 ? (c.s === 'L' ? 'L' : 'R') : side); });
  })(DATA, 0, null, ['#2b3445', '#2b3445'], 'R');
  function defaults() { N.forEach(function (n) { n.cl = n.d >= 1 && !!(n.k && n.k.length); }); }

  // ---- figures borrowed from the theory steps, with their ids renamed so the page keeps unique ids
  function figOf(id, full) {
    var key = id + (full ? '#f' : '');
    if (key in figCache) return figCache[key];
    var st0 = document.getElementById(id), f = st0 && st0.querySelector('figure svg'), out = null;
    if (f) {
      var vb = (f.getAttribute('viewBox') || '0 0 640 300').split(/\s+/).map(Number), suf = '-fw@@';
      var html = f.outerHTML.replace(/\sid="([^"]+)"/g, function (m, a) { return ' id="' + a + suf + '"'; })
        .replace(/url\(#([^)]+)\)/g, function (m, a) { return 'url(#' + a + suf + ')'; })
        .replace(/href="#([^"]+)"/g, function (m, a) { return 'href="#' + a + suf + '"'; });
      out = {w: vb[2], h: vb[3], html: html};
    }
    figCache[key] = out; return out;
  }

  // ---- measure
  function lines(t, size, weight, maxw) {
    ctx.font = weight + ' ' + size + 'px ' + FONT;
    var words = t.split(' '), out = [], cur = '';
    words.forEach(function (w) { var c = cur ? cur + ' ' + w : w; if (cur && ctx.measureText(c).width > maxw) { out.push(cur); cur = w; } else cur = c; });
    if (cur) out.push(cur);
    return out;
  }
  function measure(n) {
    var s = st(n.d), ls = lines(n.t, s[0], s[1], s[2]);
    ctx.font = s[1] + ' ' + s[0] + 'px ' + FONT;
    var tw = 0; ls.forEach(function (l) { tw = Math.max(tw, ctx.measureText(l).width); });
    n.ls = ls; n.lh = s[0] * 1.3;
    n.w = Math.ceil(tw) + 2 * s[3]; n.h = Math.ceil(ls.length * n.lh) + 2 * s[4];
    n.th = null;
    if (n.g && n.d > 0) {
      var f = figOf(n.g);
      if (f) {
        var w = n.d <= 1 ? 220 : 180, h = Math.min(130, w * f.h / f.w); w = h * f.w / f.h;
        n.th = {w: w, h: h, y: n.h - s[4] + 6};
        n.w = Math.max(n.w, w + 2 * s[3]); n.h += h + 8;
      }
    }
  }

  // ---- layout: balanced tree, right and left of the root
  function vis(n) { return !n.cl && n.k ? n.k : []; }
  function size(n) {
    var ks = vis(n), sum = 0;
    ks.forEach(function (c, j) { size(c); sum += c.sh + (j ? VG[Math.min(c.d, 3)] : 0); });
    n.kh = sum; n.sh = Math.max(n.h, sum);
  }
  function place(n, top) {
    n.cy = top + n.sh / 2; n.y = n.cy - n.h / 2;
    var ks = vis(n), y = n.cy - n.kh / 2;
    ks.forEach(function (c) {
      var hg = HG[Math.min(n.d, 3)];
      c.x = n.side === 'L' && n.d > 0 ? n.x - hg - c.w : n.x + n.w + hg;
      place(c, y); y += c.sh + VG[Math.min(c.d, 3)];
    });
  }
  function layout() {
    N.forEach(measure);
    var r = DATA; r.x = -r.w / 2; r.cy = 0; r.y = -r.h / 2;
    ['R', 'L'].forEach(function (side) {
      var ks = (r.k || []).filter(function (c) { return c.side === side; }), tot = 0;
      ks.forEach(function (c, j) { size(c); tot += c.sh + (j ? VG[1] : 0); });
      var y = -tot / 2;
      ks.forEach(function (c) { c.x = side === 'R' ? r.x + r.w + HG[0] : r.x - HG[0] - c.w; place(c, y); y += c.sh + VG[1]; });
    });
  }
  function shown(n) { for (var p = n.p; p; p = p.p) if (p.cl) return false; return true; }

  // ---- draw
  function draw() {
    var P = [], G = [];
    N.forEach(function (n) {
      if (!shown(n)) return;
      var s = st(n.d), dd = Math.min(n.d, 4);
      if (n.p) {
        var p = n.p, L = n.side === 'L', x1 = L ? p.x : p.x + p.w, y1 = p.cy, x2 = L ? n.x + n.w : n.x, y2 = n.cy, xm = (x1 + x2) / 2;
        if (p.d === 0) { x1 = L ? p.x + 8 : p.x + p.w - 8; }
        P.push('<path d="M' + x1.toFixed(1) + ' ' + y1.toFixed(1) + 'C' + xm.toFixed(1) + ' ' + y1.toFixed(1) + ' ' + xm.toFixed(1) + ' ' + y2.toFixed(1) + ' ' + x2.toFixed(1) + ' ' + y2.toFixed(1) +
          '" fill="none" stroke="' + n.col + '" stroke-width="' + [0, 3, 2, 1.5, 1.3][dd] + '" stroke-opacity="' + (n.d > 2 ? 0.75 : 0.9) + '"/>');
      }
      var fill = n.d === 0 ? '#2b3445' : n.d === 1 ? n.pc : tint(n.pc, n.d === 2 ? 0.5 : 0.26);
      var tc = n.d === 0 ? '#ffffff' : '#17202e';
      var o = '<g class="fn d' + dd + (n.g ? ' has-fig' : '') + '" data-i="' + n.i + '" transform="translate(' + n.x.toFixed(1) + ',' + n.y.toFixed(1) + ')">';
      o += '<rect class="bx" width="' + n.w + '" height="' + n.h + '" rx="' + s[5] + '" fill="' + fill + '"' + (n.d === 2 ? ' stroke="' + n.pc + '"' : '') + '/>';
      n.ls.forEach(function (l, j) {
        o += '<text x="' + s[3] + '" y="' + (s[4] + s[0] * 0.98 + j * n.lh).toFixed(1) + '" font-size="' + s[0] + '" font-weight="' + s[1] + '" fill="' + tc + '">' + esc(l) + '</text>';
      });
      if (n.th) {
        var f = figOf(n.g), t = n.th;
        o += '<g class="th" transform="translate(' + ((n.w - t.w) / 2).toFixed(1) + ',' + t.y.toFixed(1) + ')"><rect width="' + t.w.toFixed(1) + '" height="' + t.h.toFixed(1) + '" rx="5" fill="#fff" stroke="' + tint(n.col, 0.35) + '"/>' +
          f.html.replace(/@@/g, 'n' + n.i).replace('<svg', '<svg width="' + t.w.toFixed(1) + '" height="' + t.h.toFixed(1) + '"') + '</g>';
      }
      if (n.k && n.k.length && n.d > 0) {
        var kx = n.side === 'L' ? -9 : n.w + 9;
        o += '<g class="kn" data-i="' + n.i + '" transform="translate(' + kx + ',' + (n.h / 2).toFixed(1) + ')"><circle r="' + (n.cl ? 9 : 7) + '" fill="#fff" stroke="' + n.col + '" stroke-width="1.5"/>' +
          '<text text-anchor="middle" y="' + (n.cl ? 3.6 : 3.8) + '" font-size="' + (n.cl ? 10 : 11) + '" font-weight="700" fill="#3a4556">' + (n.cl ? n.k.length : '−') + '</text></g>';
      }
      G.push(o + '</g>');
    });
    vp.innerHTML = '<g class="links">' + P.join('') + '</g>' + G.join('');
    paintHits(); apply();
  }
  function relayout(anchor) {
    var sx, sy; if (anchor) { sx = anchor.x * k + tx; sy = anchor.cy * k + ty; }
    layout(); if (anchor) { tx = sx - anchor.x * k; ty = sy - anchor.cy * k; }
    draw();
  }

  // ---- view transform
  function apply() {
    vp.setAttribute('transform', 'translate(' + tx.toFixed(1) + ',' + ty.toFixed(1) + ') scale(' + k.toFixed(4) + ')');
    svg.setAttribute('class', k < 0.16 ? 'lod2' : k < 0.32 ? 'lod1' : '');
  }
  function box(list) {
    var a = 1e9, b = 1e9, c = -1e9, d = -1e9;
    list.forEach(function (n) { if (!shown(n)) return; a = Math.min(a, n.x); b = Math.min(b, n.y); c = Math.max(c, n.x + n.w); d = Math.max(d, n.y + n.h); });
    return [a, b, c, d];
  }
  function fitTo(bx, maxk) {
    var W = stage.clientWidth, H = stage.clientHeight; if (!W || !H) return;
    var w = bx[2] - bx[0] + 60, h = bx[3] - bx[1] + 60;
    k = Math.max(0.04, Math.min(maxk || 1.2, W / w, H / h));
    tx = W / 2 - (bx[0] + bx[2]) / 2 * k; ty = H / 2 - (bx[1] + bx[3]) / 2 * k; apply();
  }
  function sub(n, out) { out.push(n); if (!n.cl) (n.k || []).forEach(function (c) { sub(c, out); }); return out; }
  function fit() { fitTo(box(N)); }
  function zoomAt(f, px, py) { var nk = Math.max(0.04, Math.min(3, k * f)); f = nk / k; tx = px - (px - tx) * f; ty = py - (py - ty) * f; k = nk; apply(); }
  function center(n, kk) {
    var W = stage.clientWidth, H = stage.clientHeight; k = kk || Math.max(k, 0.9);
    tx = W / 2 - (n.x + n.w / 2) * k; ty = H / 2 - n.cy * k; apply();
  }

  // ---- open / close
  function openPath(n) { for (var p = n.p; p; p = p.p) p.cl = false; }
  function toggle(n) { if (!n.k || !n.k.length) return; n.cl = !n.cl; if (!n.cl) n.k.forEach(function (c) { if (c.k && c.k.length) c.cl = true; }); relayout(n); }

  // ---- panel with the theory diagram
  function showPanel(n) {
    var f = figOf(n.g, true), stp = document.getElementById(n.g), kp = stp && stp.querySelector('.kp');
    var path = []; for (var p = n.p; p; p = p.p) path.unshift(p.t);
    var h3 = stp && stp.querySelector('h3'), tt = h3 ? h3.textContent.replace(/^[\d.]+/, '') : n.t;
    panel.innerHTML = '<button type="button" class="fw-x" aria-label="Close">×</button><p class="fw-path">' + esc(path.join(' › ')) + '</p><h3>' + esc(n.t) + '</h3>' +
      (f ? '<div class="fw-fig">' + f.html.replace(/@@/g, 'p' + (++uid)) + '</div>' : '') + (kp ? '<div class="fw-kp">' + kp.innerHTML + '</div>' : '') +
      '<p><a class="fw-open" href="#' + esc(n.g) + '">' + esc(sec.dataset.open) + ': ' + esc(tt) + ' ↗</a></p>';
    panel.classList.add('on'); panel.scrollTop = 0;
  }
  panel.addEventListener('click', function (e) { if (e.target.closest('.fw-x')) panel.classList.remove('on'); });

  // ---- search
  function paintHits() { hits.forEach(function (n, j) { var g = vp.querySelector('.fn[data-i="' + n.i + '"]'); if (g) g.classList.add(j === hitAt ? 'cur' : 'hit'); }); }
  function search(go) {
    var s = (q.value || '').trim().toLowerCase();
    var nh = s.length < 2 ? [] : N.filter(function (n) { return n.t.toLowerCase().indexOf(s) >= 0; });
    var same = nh.length === hits.length && nh.every(function (n, j) { return n === hits[j]; });
    hits = nh; if (!same) hitAt = -1;
    if (go && hits.length) { hitAt = (hitAt + 1) % hits.length; var n = hits[hitAt]; openPath(n); layout(); draw(); center(n, Math.max(k, 1)); }
    else draw();
    qn.textContent = s.length < 2 ? '' : hits.length ? (hitAt >= 0 ? (hitAt + 1) + ' ' + sec.dataset.of + ' ' + hits.length : hits.length + '') : sec.dataset.none;
  }
  var qt = null;
  q.addEventListener('input', function () { clearTimeout(qt); qt = setTimeout(function () { search(false); }, 180); });
  q.addEventListener('keydown', function (e) { if (e.key === 'Enter') { e.preventDefault(); search(true); } if (e.key === 'Escape') { q.value = ''; search(false); } });

  // ---- pointer: drag to pan, pinch to zoom, click to open
  var pts = {}, drag = null, moved = false, pinch = null;
  stage.addEventListener('pointerdown', function (e) {
    if (e.target.closest('#fw-panel') || e.button > 0) return;
    pts[e.pointerId] = [e.clientX, e.clientY]; moved = false;
    var ids = Object.keys(pts);
    if (ids.length === 1) drag = [e.clientX, e.clientY, tx, ty];
    if (ids.length === 2) { var a = pts[ids[0]], b = pts[ids[1]]; pinch = [Math.hypot(a[0] - b[0], a[1] - b[1]), k]; drag = null; }
    stage.setPointerCapture && stage.setPointerCapture(e.pointerId);
  });
  stage.addEventListener('pointermove', function (e) {
    if (!(e.pointerId in pts)) return; pts[e.pointerId] = [e.clientX, e.clientY];
    var ids = Object.keys(pts);
    if (pinch && ids.length === 2) {
      var a = pts[ids[0]], b = pts[ids[1]], r = stage.getBoundingClientRect(), d = Math.hypot(a[0] - b[0], a[1] - b[1]);
      zoomAt(pinch[1] * d / pinch[0] / k, (a[0] + b[0]) / 2 - r.left, (a[1] + b[1]) / 2 - r.top); moved = true; return;
    }
    if (drag) { var dx = e.clientX - drag[0], dy = e.clientY - drag[1]; if (Math.abs(dx) + Math.abs(dy) > 4) { moved = true; stage.classList.add('drag'); } if (moved) { tx = drag[2] + dx; ty = drag[3] + dy; apply(); } }
  });
  function up(e) {
    var wasDrag = moved; delete pts[e.pointerId]; if (Object.keys(pts).length < 2) pinch = null; if (!Object.keys(pts).length) drag = null;
    stage.classList.remove('drag');
    if (wasDrag || e.type === 'pointercancel') return;
    var el = document.elementFromPoint(e.clientX, e.clientY); if (!el || el.closest('#fw-panel')) return;
    var kn = el.closest('.kn'); if (kn) { toggle(N[+kn.dataset.i]); return; }
    var g = el.closest('.fn'); if (!g) return;
    var n = N[+g.dataset.i];
    if (n.g && figOf(n.g)) showPanel(n); else if (n.k && n.k.length) toggle(n);
  }
  stage.addEventListener('pointerup', up); stage.addEventListener('pointercancel', up);
  stage.addEventListener('wheel', function (e) {
    if (e.target.closest('#fw-panel')) return; e.preventDefault();
    var r = stage.getBoundingClientRect(), dy = e.deltaMode === 1 ? e.deltaY * 16 : e.deltaY;
    zoomAt(Math.exp(-dy * (e.ctrlKey ? 0.01 : 0.0018)), e.clientX - r.left, e.clientY - r.top);
  }, {passive: false});
  stage.addEventListener('dblclick', function (e) { var g = e.target.closest('.fn'); if (g) center(N[+g.dataset.i], Math.max(k * 1.6, 1)); });

  // ---- toolbar, contents, keys
  document.getElementById('fw-bar').addEventListener('click', function (e) {
    var b = e.target.closest('button[data-fw]'); if (!b) return; var W = stage.clientWidth / 2, H = stage.clientHeight / 2;
    ({ 'in': function () { zoomAt(1.3, W, H); }, out: function () { zoomAt(1 / 1.3, W, H); }, fit: fit,
      all: function () { N.forEach(function (n) { n.cl = false; }); layout(); draw(); fit(); },
      reset: function () { defaults(); layout(); draw(); fit(); panel.classList.remove('on'); },
      fs: function () { stage.classList.toggle('fs'); document.body.classList.toggle('fw-fs', stage.classList.contains('fs')); setTimeout(fit, 60); } })[b.dataset.fw]();
  });
  document.addEventListener('click', function (e) {
    var a = e.target.closest('a[data-fwb]'); if (!a) return; e.preventDefault();
    var sw = document.querySelector('#view-switch button[data-view="frame"]'); if (sw && !document.body.classList.contains('view-frame')) sw.click();
    setTimeout(function () {
      ensure(); var i = +a.dataset.fwb;
      if (i < 0) { fit(); return; }
      var n = DATA.k[i]; n.cl = false; n.k && n.k.forEach(function (c) { if (c.k && c.k.length) c.cl = true; });
      layout(); draw(); fitTo(box(sub(n, [])), 1.1);
    }, 30);
  });
  document.addEventListener('keydown', function (e) {
    if (!document.body.classList.contains('view-frame') || /input|textarea|select/i.test(e.target.tagName)) return;
    var W = stage.clientWidth / 2, H = stage.clientHeight / 2;
    if (e.key === '+' || e.key === '=') zoomAt(1.3, W, H); else if (e.key === '-') zoomAt(1 / 1.3, W, H); else if (e.key === '0') fit();
    else if (e.key === '/') { e.preventDefault(); q.focus(); } else if (e.key === 'Escape') { panel.classList.remove('on'); if (stage.classList.contains('fs')) { stage.classList.remove('fs'); document.body.classList.remove('fw-fs'); } }
  });

  // ---- render when the view is first opened
  function ensure() { if (rendered || !stage.clientWidth) return; rendered = true; layout(); draw(); fit(); }
  new MutationObserver(function () { if (document.body.classList.contains('view-frame')) setTimeout(ensure, 0); }).observe(document.body, {attributes: true, attributeFilter: ['class']});
  if (document.body.classList.contains('view-frame')) setTimeout(ensure, 0);
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(function () { if (rendered) { layout(); draw(); } });
  window.addEventListener('resize', function () { if (rendered && stage.classList.contains('fs')) fit(); });
  window.__fw = {N: N, fit: fit, search: function (s) { q.value = s; search(true); }, toggle: function (i) { toggle(N[i]); }, show: function (i) { showPanel(N[i]); }, ensure: ensure};
})();
