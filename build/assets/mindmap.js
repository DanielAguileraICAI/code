/* Framework view: three zoomable mind maps in an XMind-like style: case analysis, by unit, and the tool schemas.
   Scroll or pinch to zoom, drag to move, click a node (or its knob) to open it, click a picture for its theory step.
   A node with pictures shows them after its children, with a bracket that gathers them, once the node is open: its slides and
   loose notes pack into a near-square grid (1 to 3 columns) that reads left to right, then top to bottom, centred on the node,
   and the same open bracket gathers the grid on its near side; the line from the node meets both brackets at their tips. */
(function () {
  var sec = document.getElementById('cheat-frame'); if (!sec) return;
  function json(id) { var e = document.getElementById(id); return e ? JSON.parse(e.textContent) : null; }
  var svg = document.getElementById('fw-svg'), vp = document.getElementById('fw-vp'), stage = document.getElementById('fw-stage');
  var panel = document.getElementById('fw-panel'), q = document.getElementById('fw-q'), qn = document.getElementById('fw-n'), goBtn = document.getElementById('fw-go');
  // pastel fill per branch + a stronger shade of the same hue for its links and knobs
  var PAL = [['#b7d0f6', '#7ea6e3'], ['#b4e2c9', '#6dbb93'], ['#f9cfaa', '#e39d64'], ['#d6c5f1', '#a68ad9'], ['#f5b9b7', '#dc807d'],
    ['#ade0dd', '#5db8b3'], ['#f4e2a2', '#d2b14e'], ['#f4c3dc', '#d989b2'], ['#c5cdf2', '#8a98dc'], ['#d0e2b0', '#97b962']];
  var ROOT = ['#2b3445', '#2b3445'];
  var FONT = "Inter, system-ui, -apple-system, 'Segoe UI', sans-serif";
  var ST = [ // per depth: size, weight, max width, padX, padY, rx, note size
    [24, 700, 380, 24, 15, 18, 13.5], [16, 700, 250, 16, 10, 12, 12.5], [13.5, 600, 250, 12, 8, 9, 11.5], [12.5, 500, 270, 10, 6, 7, 11]];
  var HG = [76, 50, 34, 28], VG = [0, 26, 12, 7], LW = [0, 2.4, 1.7, 1.3, 1.1], PICW = 380, PICH = 260;
  var ctx = document.createElement('canvas').getContext('2d');
  var MAPS = {}, M = null, rendered = false, k = 1, tx = 0, ty = 0, hits = [], hitAt = -1, figCache = {}, uid = 0, cam = null, touched = false, introT = null;

  function st(d) { return ST[Math.min(d, 3)]; }
  function f1(v) { return (+v).toFixed(1); }
  function tint(hex, a) {
    var r = parseInt(hex.substr(1, 2), 16), g = parseInt(hex.substr(3, 2), 16), b = parseInt(hex.substr(5, 2), 16);
    function m(c) { return Math.round(c * a + 255 * (1 - a)); }
    return 'rgb(' + m(r) + ',' + m(g) + ',' + m(b) + ')';
  }
  function esc(s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;'); }

  function build(data, name) { var m = {name: name, root: data, N: [], started: false, view: null, measured: false}; prep(m, data, 0, null, ROOT, 'R'); return m; }
  function prep(m, n, d, p, col, side) {
    n.i = m.N.length; m.N.push(n); n.d = d; n.p = p; n.col = col[1]; n.pc = col[0]; n.side = side;
    (n.k || []).forEach(function (c, j) { prep(m, c, d + 1, n, d === 0 ? PAL[j % PAL.length] : col, d === 0 ? (c.s === 'L' ? 'L' : 'R') : side); });
  }
  // a map with pc set (the tools map) starts with every picture folded: its node shows a "+" that unfolds the slide;
  // a map with bo set (the tools map, its buckets) starts with its first branches open, so every tool's name shows at first look
  // (bo, not pc: prep() gives every node, the root too, a pc colour)
  function defaults(m) { m.N.forEach(function (n) { n.zc = !!(m.root.pc && n.d >= 1 && n.g && !(n.k && n.k.length)); n.cl = (n.d >= 1 && !!(n.k && n.k.length) && !(m.root.bo && n.d === 1)) || n.zc; }); }
  function kids(n) { return n.k && n.k.length ? n.k : null; }

  // ---- figures borrowed from the theory steps, with their ids renamed so the page keeps unique ids
  // a slide: its drawing, its title (or the step's) and its side notes; id = a step (its first slide) or a slide's own id
  function figOf(id) {
    if (id in figCache) return figCache[id];
    var el = document.getElementById(id), fig = !el ? null : el.tagName === 'FIGURE' ? el : (el.querySelector('figure:not(.glance)') || el.querySelector('figure'));
    var f = fig && fig.querySelector('svg'), out = null;
    if (f) {
      var vb = (f.getAttribute('viewBox') || '0 0 640 300').split(/\s+/).map(Number), suf = '-fw@@';
      var html = f.outerHTML.replace(/\sid="([^"]+)"/g, function (m, a) { return ' id="' + a + suf + '"'; })
        .replace(/url\(#([^)]+)\)/g, function (m, a) { return 'url(#' + a + suf + ')'; })
        .replace(/href="#([^"]+)"/g, function (m, a) { return 'href="#' + a + suf + '"'; });
      var tt = fig.querySelector('.fig-t'), sp = fig.closest('.step'), h3 = sp && sp.querySelector('h3');
      var ac = fig.querySelector('p.fig-acr');
      out = {w: vb[2], h: vb[3], html: html, id: fig.id || id, acr: ac ? ac.outerHTML : '',
        title: tt ? tt.textContent : h3 ? h3.textContent.replace(/^[\d.\s]+/, '') : '',
        side: Array.prototype.map.call(fig.querySelectorAll('.fig-side li'), function (li) { return li.textContent.replace(/\s+/g, ' ').trim(); })};
    }
    figCache[id] = out; return out;
  }

  // ---- measure
  function lines(t, size, weight, maxw) {
    ctx.font = weight + ' ' + size + 'px ' + FONT;
    var out = [], cur = '';
    String(t).split(' ').forEach(function (w) { var c = cur ? cur + ' ' + w : w; if (cur && ctx.measureText(c).width > maxw) { out.push(cur); cur = w; } else cur = c; });
    if (cur) out.push(cur);
    return out;
  }
  function width(ls, font) { ctx.font = font; var w = 0; ls.forEach(function (l) { w = Math.max(w, ctx.measureText(l).width); }); return w; }
  function measure(n) {
    var s = st(n.d);
    n.ls = lines(n.t, s[0], s[1], s[2]); n.lh = s[0] * 1.28;
    n.ns = n.n ? lines(n.n, s[6], 400, Math.max(s[2], 210)) : []; n.nh = s[6] * 1.34;
    var tw = Math.max(width(n.ls, s[1] + ' ' + s[0] + 'px ' + FONT), width(n.ns, '400 ' + s[6] + 'px ' + FONT));
    n.w = Math.ceil(tw) + 2 * s[3];
    n.h = Math.ceil(n.ls.length * n.lh + (n.ns.length ? 5 + n.ns.length * n.nh : 0)) + 2 * s[4];
    n.pic = null; n.blk = null;
    var ids = n.d > 0 ? (n.gs || (n.g ? [n.g] : [])) : [], figs = [], notes = n.d > 0 ? n.ln || [] : [];
    ids.forEach(function (id) {
      var f = figOf(id); if (!f) return;
      var big = !/-f\d+$/.test(id) || /-f1$/.test(id);  // the framework itself (a step's main figure) is drawn larger
      var PW = big ? PICW * 1.3 : PICW, PH = big ? PICH * 1.3 : PICH;
      var w = PW, h = w * f.h / f.w; if (h > PH) { h = PH; w = h * f.w / f.h; }
      var sw = f.side.length ? 170 : 0, sl = [];
      f.side.forEach(function (x) { lines(x, 10.5, 400, sw - 10).forEach(function (l, j) { sl.push([l, j === 0]); }); });
      // a slide titled exactly like its node says nothing new: no title (once per view)
      var same = ids.length === 1 && f.title && f.title.trim().toLowerCase() === String(n.t || '').trim().toLowerCase();
      var tl = f.title && !same ? lines(f.title, 12.5, 700, w + (sw ? sw + 14 : 0)) : [], th = tl.length * 16 + (tl.length ? 6 : 0);
      figs.push({f: f, w: w, h: h, sw: sw, sl: sl, tl: tl, th: th,
        W: w + (sw ? sw + 14 : 0), H: th + Math.max(h, sl.length * 14 + sl.filter(function (z) { return z[1]; }).length * 5)});
    });
    // the slides (the framework first) and then the loose notes (one stack of cards, never a branch), laid out by arrange()
    if (figs.length || notes.length) n.blk = {figs: figs, notes: notes};
  }

  // ---- an open node's blocks: a near-square grid of 1 to 3 columns that reads left to right, then top to bottom
  // packed like a masonry wall: each block, in reading order, drops into the column whose bottom is highest (ties: the leftmost),
  // with the same gap between blocks and between columns; the loose notes are cards packed the same way
  var GAP = 24, NW = 236, GK = 72, GL = 50;  // GK, GL: from the branches' far edge (or the node) to the grid, room for the brackets
  function cp(it, x, y) { var o = {}; for (var a in it) o[a] = it[a]; o.x = x; o.y = y; return o; }
  function card(z, W) {  // a loose note as a card, as wide as the column it sits in
    var tl = lines(z.t, 12, 700, W - 20), nl = z.n ? lines(z.n, 10.5, 400, W - 20) : [];
    return {ln: true, W: W, tl: tl, nl: nl, H: 20 + tl.length * 15 + (nl.length ? 4 + nl.length * 13.5 : 0)};
  }
  function grid(b, c) {
    var bot = [], cw = [], col = [], items = [], X = [0], j;
    for (j = 0; j < c; j++) { bot[j] = 0; cw[j] = 0; }
    function low() { var m = 0; for (var j = 1; j < c; j++) if (bot[j] < bot[m] - 0.5) m = j; return m; }
    function put(it, j) { items.push(cp(it, 0, bot[j])); col.push(j); bot[j] += it.H + GAP; cw[j] = Math.max(cw[j], it.W); }
    b.figs.forEach(function (it) { put(it, low()); });
    b.notes.forEach(function (z) { var j = low(); put(card(z, Math.max(NW, cw[j])), j); });
    for (j = 1; j < c; j++) X[j] = X[j - 1] + cw[j - 1] + GAP;
    items.forEach(function (it, i) { it.x = X[col[i]]; });
    return {w: X[c - 1] + cw[c - 1], h: Math.max.apply(null, bot) - GAP, cols: c, items: items};
  }
  // columns: whichever makes the whole opening (its branches, the brackets and the grid) closest to as tall as it is wide
  function arrange(n) {
    var b = n.blk; n.pic = null; if (!b) return;
    var cnt = b.figs.length + (b.notes.length ? 1 : 0), cs = cnt < 2 ? [1] : cnt === 2 ? [1, 2] : [2, 3];
    var ks = kids(n) || [], kw = 0, kh = 0, best = null;
    ks.forEach(function (c, j) { kw = Math.max(kw, c.w); kh += c.h + (j ? VG[Math.min(c.d, 3)] : 0); });
    var lead = ks.length ? 18 + HG[Math.min(n.d, 3)] + kw + GK : GL;
    cs.forEach(function (c) {
      var g = grid(b, c), s = Math.abs(Math.log((lead + g.w) / Math.max(kh, g.h)));
      if (!best || s < best.s - 1e-9) { best = g; best.s = s; }
    });
    n.pic = best;
  }

  // ---- layout: balanced tree, right and left of the root; a picture sits after the node's open children
  function vis(n) { return !n.cl && n.k ? n.k : []; }
  function picOn(n) { return !!n.pic && (n.zc ? !n.cl : (!n.cl || !kids(n))); }
  function size(n) {
    var ks = vis(n), sum = 0;
    ks.forEach(function (c, j) { size(c); sum += c.sh + (j ? VG[Math.min(c.d, 3)] : 0); });
    n.pv = picOn(n);
    n.kh = sum;
    n.sh = Math.max(n.h, sum, n.pv ? n.pic.h : 0);   // the grid is centred on the node, like its branches
  }
  function place(n, top) {
    n.cy = top + n.sh / 2; n.y = n.cy - n.h / 2;
    var ks = vis(n), y = n.cy - n.kh / 2, L = n.side === 'L' && n.d > 0, kn = (kids(n) || n.zc) && n.d > 0 ? 18 : 0;
    var ext = L ? n.x - kn : n.x + n.w + kn;
    ks.forEach(function (c) {
      var hg = HG[Math.min(n.d, 3)];
      c.x = L ? n.x - hg - c.w : n.x + n.w + hg;
      var e = place(c, y); ext = L ? Math.min(ext, e) : Math.max(ext, e); y += c.sh + VG[Math.min(c.d, 3)];
    });
    n.br = null;
    if (n.pv) {
      var gap = ks.length ? GK : GL;
      if (ks.length) n.br = {x: L ? ext - 12 : ext + 12, y1: n.cy - n.kh / 2 + 4, y2: n.cy + n.kh / 2 - 4};
      n.pic.x = L ? ext - gap - n.pic.w : ext + gap; n.pic.y = n.cy - n.pic.h / 2; n.pic.from = ext;
      ext = L ? n.pic.x : n.pic.x + n.pic.w;
    }
    return ext;
  }
  function layout(m) {
    if (!m.measured) { m.N.forEach(measure); m.N.forEach(arrange); m.measured = true; }
    var r = m.root; r.x = -r.w / 2; r.cy = 0; r.y = -r.h / 2;
    ['R', 'L'].forEach(function (side) {
      var ks = (r.k || []).filter(function (c) { return c.side === side; }), tot = 0;
      ks.forEach(function (c, j) { size(c); tot += c.sh + (j ? VG[1] : 0); });
      var y = -tot / 2;
      ks.forEach(function (c) { c.x = side === 'R' ? r.x + r.w + HG[0] : r.x - HG[0] - c.w; place(c, y); y += c.sh + VG[1]; });
    });
  }
  function shown(n) { for (var p = n.p; p; p = p.p) if (p.cl) return false; return true; }

  // ---- draw (the same markup feeds the live map and the preview in Theory)
  function markup(m, prev) {
    var P = [], G = [], ve = prev ? '' : ' vector-effect="non-scaling-stroke"';
    m.N.forEach(function (n) {
      n.on = shown(n); if (!n.on) return;
      var s = st(n.d), dd = Math.min(n.d, 4), L = n.side === 'L';
      if (n.p) {
        var p = n.p, x1 = L ? p.x : p.x + p.w, y1 = p.cy, x2 = L ? n.x + n.w : n.x, y2 = n.cy;
        if (p.d === 0) x1 = L ? p.x + 10 : p.x + p.w - 10; else x1 += L ? -18 : 18;
        var xm = (x1 + x2) / 2;
        P.push('<path d="M' + f1(x1) + ' ' + f1(y1) + 'C' + f1(xm) + ' ' + f1(y1) + ' ' + f1(xm) + ' ' + f1(y2) + ' ' + f1(x2) + ' ' + f1(y2) +
          '" fill="none" stroke="' + n.col + '" stroke-width="' + LW[dd] + '" stroke-linecap="round"' + ve + '/>');
      }
      var fill = n.d === 0 ? '#2b3445' : n.d === 1 ? n.pc : tint(n.pc, n.d === 2 ? 0.5 : 0.24);
      var tc = n.d === 0 ? '#ffffff' : '#17202e', nc = n.d === 0 ? '#c9d3e3' : '#4a5568';
      var o = '<g class="fn d' + dd + '" data-i="' + n.i + '" style="transform:translate(' + f1(n.x) + 'px,' + f1(n.y) + 'px)">';
      o += '<rect class="bx" width="' + n.w + '" height="' + n.h + '" rx="' + s[5] + '" fill="' + fill + '"' + (n.d === 2 ? ' stroke="' + n.pc + '"' + ve : '') + '/>';
      n.ls.forEach(function (l, j) {
        o += '<text x="' + s[3] + '" y="' + f1(s[4] + s[0] * 0.95 + j * n.lh) + '" font-size="' + s[0] + '" font-weight="' + s[1] + '" fill="' + tc + '">' + esc(l) + '</text>';
      });
      var y0 = s[4] + n.ls.length * n.lh + 5;
      n.ns.forEach(function (l, j) {
        o += '<text class="nt" x="' + s[3] + '" y="' + f1(y0 + s[6] * 0.95 + j * n.nh) + '" font-size="' + s[6] + '" fill="' + nc + '">' + esc(l) + '</text>';
      });
      if ((kids(n) || n.zc) && n.d > 0) {
        var kx = L ? -9 : n.w + 9;
        o += '<g class="kn" data-i="' + n.i + '" transform="translate(' + kx + ',' + f1(n.h / 2) + ')"><circle r="' + (n.cl ? 9 : 7) + '" fill="#fff" stroke="' + n.col + '" stroke-width="1.5"' + ve + '/>' +
          '<text text-anchor="middle" y="' + (n.cl ? 3.6 : 3.8) + '" font-size="' + (n.cl ? 10 : 11) + '" font-weight="700" fill="#3a4556">' + (n.cl ? (kids(n) ? n.k.length : '+') : '−') + '</text></g>';
      }
      G.push(o + '</g>');
      if (n.pv && !prev) {
        var t = n.pic, d = L ? -1 : 1, gx = L ? t.x + t.w + 12 : t.x - 12, gm = t.y + t.h / 2, xe = gx - 15 * d;
        var gb = brace(gx, t.y, t.y + t.h, gm, -d);   // the grid's own bracket, its hooks towards the grid, its tip towards the node
        if (n.br) {   // the branches' bracket, then the line from its tip to the grid's
          var b = n.br, xt = b.x + 15 * d;
          P.push('<path class="br" d="' + brace(b.x, b.y1, b.y2, n.cy, d) + 'M' + f1(xt) + ' ' + f1(n.cy) + lineTo(xt, n.cy, xe, gm) + gb +
            '" fill="none" stroke="' + n.col + '" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"' + ve + '/>');
        } else {
          P.push('<path class="br" d="M' + f1(t.from) + ' ' + f1(n.cy) + lineTo(t.from, n.cy, xe, gm) + '" fill="none" stroke="' + n.col + '" stroke-width="1.3" stroke-dasharray="3 4" stroke-linecap="round"' + ve + '/>');
          P.push('<path class="br" d="' + gb + '" fill="none" stroke="' + n.col + '" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"' + ve + '/>');
        }
        var o2 = '<g class="pcs" style="transform:translate(' + f1(t.x) + 'px,' + f1(t.y) + 'px)">';
        t.items.forEach(function (it, ii) {
          var gx = it.x;  // the grid reads left to right on both sides
          if (it.ln) {
            var q = '<g class="pc ln" data-i="' + n.i + '" data-k="' + ii + '" transform="translate(' + f1(gx) + ',' + f1(it.y) + ')">' +
              '<rect class="lnb" width="' + f1(it.W) + '" height="' + f1(it.H) + '" rx="8" fill="' + tint(n.pc, 0.1) + '" stroke="' + n.pc + '" stroke-width="1" stroke-dasharray="4 3"/>';
            it.tl.forEach(function (l, j) { q += '<text class="pt" x="10" y="' + f1(22 + j * 15) + '" font-size="12" font-weight="700" fill="#17202e">' + esc(l) + '</text>'; });
            it.nl.forEach(function (l, j) { q += '<text class="ps" x="10" y="' + f1(22 + it.tl.length * 15 + 2 + j * 13.5) + '" font-size="10.5" fill="#3c4656">' + esc(l) + '</text>'; });
            o2 += q + '</g>'; return;
          }
          var g = '<g class="pc" data-i="' + n.i + '" data-k="' + ii + '" transform="translate(' + f1(gx) + ',' + f1(it.y) + ')">' +
            '<rect class="hb" width="' + f1(it.W) + '" height="' + f1(it.H) + '" fill="#fff" fill-opacity="0"/>';
          it.tl.forEach(function (l, j) { g += '<text class="pt" x="0" y="' + (12 + j * 16) + '" font-size="12.5" font-weight="700" fill="#17202e">' + esc(l) + '</text>'; });
          g += '<g transform="translate(0,' + f1(it.th) + ')"><rect class="ph" width="' + f1(it.w) + '" height="' + f1(it.h) + '" rx="8" fill="' + tint(n.pc, 0.2) + '"/>' +
            it.f.html.replace(/@@/g, 'n' + n.i + 'k' + ii).replace('<svg', '<svg class="pf" width="' + f1(it.w) + '" height="' + f1(it.h) + '"') + '</g>';
          if (it.sw) {
            var sy = it.th + 10, sx = it.w + 14;
            g += '<line class="ps" x1="' + f1(sx - 7) + '" y1="' + f1(it.th + 2) + '" x2="' + f1(sx - 7) + '" y2="' + f1(it.th + Math.min(it.h, it.sl.length * 14 + 20)) + '" stroke="' + n.pc + '" stroke-width="2"/>';
            it.sl.forEach(function (z) { if (z[1] && sy > it.th + 10) sy += 5; g += '<text class="ps" x="' + f1(sx) + '" y="' + f1(sy) + '" font-size="10.5" fill="#3c4656">' + esc(z[0]) + '</text>'; sy += 14; });
          }
          o2 += g + '</g>';
        });
        G.push(o2 + '</g>');
      }
    });
    return '<g class="links">' + P.join('') + '</g>' + G.join('');
  }
  // the open bracket: hooks at x0 (top ya, bottom yb), its spine 7 further out (d = +1 right, -1 left), its tip 15 out at ym
  function brace(x0, ya, yb, ym, d) {
    var xb = x0 + 7 * d, xt = x0 + 15 * d, r = Math.max(0, Math.min(8, (yb - ya) / 4));
    return 'M' + f1(x0) + ' ' + f1(ya) + 'Q' + f1(xb) + ' ' + f1(ya) + ' ' + f1(xb) + ' ' + f1(ya + r) + 'L' + f1(xb) + ' ' + f1(ym - r) +
      'Q' + f1(xb) + ' ' + f1(ym) + ' ' + f1(xt) + ' ' + f1(ym) + 'Q' + f1(xb) + ' ' + f1(ym) + ' ' + f1(xb) + ' ' + f1(ym + r) +
      'L' + f1(xb) + ' ' + f1(yb - r) + 'Q' + f1(xb) + ' ' + f1(yb) + ' ' + f1(x0) + ' ' + f1(yb);
  }
  // from one tip to the other: straight when they share a line, else a gentle curve
  function lineTo(x1, y1, x2, y2) {
    if (Math.abs(y2 - y1) < 0.5) return 'L' + f1(x2) + ' ' + f1(y2);
    var xm = (x1 + x2) / 2; return 'C' + f1(xm) + ' ' + f1(y1) + ' ' + f1(xm) + ' ' + f1(y2) + ' ' + f1(x2) + ' ' + f1(y2);
  }
  function bbox(m) {
    var a = 1e9, b = 1e9, c = -1e9, d = -1e9;
    m.N.forEach(function (n) {
      if (!n.on) return; a = Math.min(a, n.x - 12); b = Math.min(b, n.y); c = Math.max(c, n.x + n.w + 12); d = Math.max(d, n.y + n.h);
      if (n.pv) { a = Math.min(a, n.pic.x); b = Math.min(b, n.pic.y); c = Math.max(c, n.pic.x + n.pic.w); d = Math.max(d, n.pic.y + n.pic.h); }
    });
    return [a, b, c, d];
  }
  function draw(old) { hideGo(); vp.innerHTML = markup(M, false); paintHits(); apply(); if (old) flip(old); }
  function relayout(anchor) {
    var old = snap(), sx, sy; if (anchor) { sx = anchor.x * k + tx; sy = anchor.cy * k + ty; }
    layout(M); if (anchor) { tx = sx - anchor.x * k; ty = sy - anchor.cy * k; }
    draw(old);
  }

  // ---- motion: nodes glide from where they were (new ones grow out of their parent), links fade back in
  function snap() { var o = {}; M.N.forEach(function (n) { if (!n.on) return; o[n.i] = [n.x, n.y]; if (n.pv) o['p' + n.i] = [n.pic.x, n.pic.y]; }); return o; }
  function flip(old) {
    var els = vp.querySelectorAll('.fn,.pcs'); if (els.length > 900 || !window.requestAnimationFrame) return;
    var moves = [];
    Array.prototype.forEach.call(els, function (el) {
      var n = M.N[+(el.dataset.i || el.firstChild.dataset.i)], pic = el.classList.contains('pcs'), to = pic ? [n.pic.x, n.pic.y] : [n.x, n.y], from = old[pic ? 'p' + n.i : n.i], grow = !from;
      if (!from) for (var a = pic ? n : n.p; a; a = a.p) if (old[a.i]) { from = [old[a.i][0] + (a.w || 0) / 2, old[a.i][1]]; break; }
      if (!from || (!grow && Math.abs(from[0] - to[0]) < 0.5 && Math.abs(from[1] - to[1]) < 0.5)) return;
      el.style.transition = 'none'; el.style.transform = 'translate(' + f1(from[0]) + 'px,' + f1(from[1]) + 'px)' + (grow ? ' scale(.4)' : '');
      if (grow) el.style.opacity = '0';
      moves.push([el, to]);
    });
    var lk = vp.querySelector('.links'); lk.style.transition = 'none'; lk.style.opacity = '0';
    vp.getBoundingClientRect();
    requestAnimationFrame(function () {
      moves.forEach(function (m) {
        m[0].style.transition = 'transform .7s cubic-bezier(.2,.75,.25,1), opacity .55s ease';
        m[0].style.transform = 'translate(' + f1(m[1][0]) + 'px,' + f1(m[1][1]) + 'px)'; m[0].style.opacity = '';
      });
      lk.style.transition = 'opacity .5s ease .45s'; lk.style.opacity = '1';
    });
  }

  // ---- view transform and camera
  function apply() {
    vp.setAttribute('transform', 'translate(' + f1(tx) + ',' + f1(ty) + ') scale(' + k.toFixed(4) + ')');
    svg.setAttribute('class', k < 0.2 ? 'lod2' : k < 0.36 ? 'lod1' : '');
  }
  function stop() { if (cam) { cancelAnimationFrame(cam); cam = null; } }
  function camTo(nk, ntx, nty, ms) {
    stop(); var k0 = k, t0 = 0; ms = ms || 700;
    var W = stage.clientWidth / 2, H = stage.clientHeight / 2, cx0 = (W - tx) / k0, cy0 = (H - ty) / k0, cx1 = (W - ntx) / nk, cy1 = (H - nty) / nk;
    function step(t) {
      if (!t0) t0 = t; var u = Math.min(1, (t - t0) / ms), e = u < .5 ? 2 * u * u : 1 - Math.pow(-2 * u + 2, 2) / 2;
      k = k0 * Math.pow(nk / k0, e); var cx = cx0 + (cx1 - cx0) * e, cy = cy0 + (cy1 - cy0) * e; tx = W - cx * k; ty = H - cy * k; apply();
      cam = u < 1 ? requestAnimationFrame(step) : null;
    }
    cam = requestAnimationFrame(step);
  }
  function fitTo(bx, maxk, anim, mink) {
    var W = stage.clientWidth, H = stage.clientHeight; if (!W || !H) return;
    var w = bx[2] - bx[0] + 80, h = bx[3] - bx[1] + 80;
    var T = Math.min(92, H * 0.15), B = Math.min(64, H * 0.09), Hu = H - T - B, cy = T + Hu / 2;  // keep clear of the top bar and the view controls
    var nk = Math.max(mink || 0.04, Math.min(maxk || 1.2, W / w, Hu / h));
    var ntx = W / 2 - (bx[0] + bx[2]) / 2 * nk, nty = cy - (bx[1] + bx[3]) / 2 * nk;
    if (mink && nk === mink) nty = cy - M.root.cy * nk;
    if (anim) camTo(nk, ntx, nty); else { stop(); k = nk; tx = ntx; ty = nty; apply(); }
  }
  function fit(anim) { fitTo(bbox(M), 1.2, anim); }
  function zoomAt(f, px, py) { stop(); var nk = Math.max(0.04, Math.min(12, k * f)); f = nk / k; tx = px - (px - tx) * f; ty = py - (py - ty) * f; k = nk; apply(); }
  function center(n, kk) { var W = stage.clientWidth, H = stage.clientHeight; kk = kk || Math.max(k, 0.9); camTo(kk, W / 2 - (n.x + n.w / 2) * kk, H / 2 - n.cy * kk, 550); }

  // ---- open / close
  function openPath(n) { for (var p = n.p; p; p = p.p) p.cl = false; }
  function toggle(n) { if ((!kids(n) && !n.zc) || n.d === 0) return; n.cl = !n.cl; if (!n.cl && kids(n)) n.k.forEach(function (c) { if (kids(c)) c.cl = true; }); relayout(n); }

  // ---- the first look: only the main branches, folded; the reader opens what they need
  function start(m) {
    m.started = true; defaults(m); layout(m); draw(null); fit(false);
    clearTimeout(introT); touched = false;
  }
  function use(name) {
    if (!MAPS[name]) return;
    if (M) M.view = [k, tx, ty];
    M = MAPS[name]; hits = []; hitAt = -1; q.value = ''; qn.textContent = ''; panel.classList.remove('on');
    Array.prototype.forEach.call(sec.querySelectorAll('[data-map]'), function (b) { b.setAttribute('aria-pressed', b.dataset.map === name ? 'true' : 'false'); });
    try { localStorage.setItem('codeMap', name); } catch (e) {}
    if (!M.started) { start(M); return; }
    layout(M); draw(null);
    if (M.view) { stop(); k = M.view[0]; tx = M.view[1]; ty = M.view[2]; apply(); } else fit(false);
  }

  // ---- panel with the theory diagram
  function target(n) { return n.a || n.g || null; }
  function showPanel(n) {
    var f = n.g && figOf(n.g), stp = n.g && document.getElementById(n.g), kp = stp && stp.querySelector('.kp');
    var path = []; for (var p = n.p; p; p = p.p) path.unshift(p.t);
    var h3 = stp && stp.querySelector('h3'), tt = h3 ? h3.textContent.replace(/^[\d.]+/, '') : n.t;
    panel.innerHTML = '<button type="button" class="fw-x" aria-label="Close">×</button><p class="fw-path">' + esc(path.join(' › ')) + '</p><h3>' + esc(n.t) + '</h3>' +
      (n.n ? '<p class="fw-note">' + esc(n.n) + '</p>' : '') +
      (f ? '<div class="fw-fig">' + f.html.replace(/@@/g, 'p' + (++uid)) + '</div>' + f.acr : '') + (kp ? '<div class="fw-kp">' + kp.innerHTML + '</div>' : '') +
      (target(n) && document.getElementById(target(n)) ? '<p><a class="fw-open" href="#' + esc(target(n)) + '">' + esc(sec.dataset.open) + ': ' + esc(tt) + ' ↗</a></p>' : '');
    panel.classList.add('on'); panel.scrollTop = 0;
  }
  panel.addEventListener('click', function (e) { if (e.target.closest('.fw-x')) panel.classList.remove('on'); });

  // ---- hover: a "go to the section" button above a picture or a node that has a theory section
  var goT = null, goFor = null, pts = {}, drag = null, moved = false, pinch = null;
  function hideGo() { clearTimeout(goT); goBtn.hidden = true; goFor = null; }
  function goable(n, k) { var ids = n.gs || (n.g ? [n.g] : []), h = ids[k || 0], f = h && figOf(h); return f && document.getElementById(f.id) ? f.id : h && document.getElementById(h) ? h : null; }
  function showGo(el) {
    var n = M.N[+el.dataset.i], h = goable(n, +(el.dataset.k || 0)); if (!h) { goT = setTimeout(hideGo, 300); return; }
    clearTimeout(goT); if (goFor === el && !goBtn.hidden) return; goFor = el;
    goBtn.href = '#' + h; goBtn.hidden = false;
    goBtn.style.setProperty('--gb', tint(n.pc, 0.45)); goBtn.style.setProperty('--gh', n.pc); goBtn.style.setProperty('--gl', n.col);
    var box = el.classList.contains('pc') ? el : el.querySelector('rect.bx') || el;
    var r = box.getBoundingClientRect(), sr = stage.getBoundingClientRect(), bw = goBtn.offsetWidth, bh = goBtn.offsetHeight;
    var x = Math.max(6, Math.min(sr.width - bw - 6, r.right - sr.left - bw * 0.6)), y = r.top - sr.top - bh * 0.55;
    if (y < 56) y = r.bottom - sr.top - bh * 0.45;
    goBtn.style.left = f1(x) + 'px'; goBtn.style.top = f1(y) + 'px';
  }
  function goTo(h) { goBtn.href = '#' + h; goBtn.hidden = false; goBtn.click(); }
  stage.addEventListener('pointerover', function (e) {
    if (e.pointerType === 'touch' || moved || pinch) return;
    if (e.target.closest('#fw-go')) { clearTimeout(goT); return; }
    var el = e.target.closest('.pc') || e.target.closest('.fn');
    if (el) showGo(el); else if (!e.target.closest('#fw-panel')) { clearTimeout(goT); goT = setTimeout(hideGo, 350); }
  });
  stage.addEventListener('pointerleave', function () { clearTimeout(goT); goT = setTimeout(hideGo, 350); });
  goBtn.addEventListener('click', function () { setTimeout(hideGo, 0); });

  // ---- search
  function paintHits() { hits.forEach(function (n, j) { var g = vp.querySelector('.fn[data-i="' + n.i + '"]'); if (g) g.classList.add(j === hitAt ? 'cur' : 'hit'); }); }
  function search(go) {
    touched = true;
    var s = (q.value || '').trim().toLowerCase();
    var nh = s.length < 2 ? [] : M.N.filter(function (n) { return (n.t + ' ' + (n.n || '')).toLowerCase().indexOf(s) >= 0; });
    var same = nh.length === hits.length && nh.every(function (n, j) { return n === hits[j]; });
    hits = nh; if (!same) hitAt = -1;
    if (go && hits.length) { hitAt = (hitAt + 1) % hits.length; var n = hits[hitAt]; openPath(n); layout(M); draw(null); center(n, Math.max(k, 1)); }
    else draw(null);
    qn.textContent = s.length < 2 ? '' : hits.length ? (hitAt >= 0 ? (hitAt + 1) + ' ' + sec.dataset.of + ' ' + hits.length : hits.length + '') : sec.dataset.none;
  }
  var qt = null;
  q.addEventListener('input', function () { clearTimeout(qt); qt = setTimeout(function () { search(false); }, 180); });
  q.addEventListener('keydown', function (e) { if (e.key === 'Enter') { e.preventDefault(); search(true); } if (e.key === 'Escape') { q.value = ''; search(false); } });

  // ---- pointer: drag to pan, pinch to zoom, click to open
  stage.addEventListener('pointerdown', function (e) {
    if (e.target.closest('#fw-panel') || e.target.closest('#fw-go') || e.target.closest('.fw-tools') || e.button > 0) return;
    touched = true; stop();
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
    if (drag) { var dx = e.clientX - drag[0], dy = e.clientY - drag[1]; if (Math.abs(dx) + Math.abs(dy) > 4) { if (!moved) hideGo(); moved = true; stage.classList.add('drag'); } if (moved) { tx = drag[2] + dx; ty = drag[3] + dy; apply(); } }
  });
  function up(e) {
    var wasDrag = moved; delete pts[e.pointerId]; if (Object.keys(pts).length < 2) pinch = null; if (!Object.keys(pts).length) { drag = null; moved = false; }
    stage.classList.remove('drag');
    if (wasDrag || e.type === 'pointercancel') return;
    var el = document.elementFromPoint(e.clientX, e.clientY); if (!el || el.closest('#fw-panel') || el.closest('#fw-go')) return;
    var kn = el.closest('.kn'); if (kn) { toggle(M.N[+kn.dataset.i]); return; }
    var pc = el.closest('.pc'); if (pc) { var hp = goable(M.N[+pc.dataset.i], +pc.dataset.k); if (hp) goTo(hp); return; }
    var g = el.closest('.fn'); if (!g) return;
    var n = M.N[+g.dataset.i];
    if (kids(n) || n.zc) toggle(n); else if (goable(n)) goTo(goable(n));
  }
  stage.addEventListener('pointerup', up); stage.addEventListener('pointercancel', up);
  stage.addEventListener('wheel', function (e) {
    if (e.target.closest('#fw-panel')) return; e.preventDefault(); touched = true; hideGo();
    var r = stage.getBoundingClientRect(), dy = e.deltaMode === 1 ? e.deltaY * 16 : e.deltaY;
    zoomAt(Math.exp(-dy * (e.ctrlKey ? 0.01 : 0.0018)), e.clientX - r.left, e.clientY - r.top);
  }, {passive: false});
  stage.addEventListener('dblclick', function (e) { var g = e.target.closest('.fn'); if (g) center(M.N[+g.dataset.i], Math.max(k * 1.6, 1)); });

  // ---- toolbar and keys
  document.getElementById('cheat-frame').addEventListener('click', function (e) {  // the mode buttons sit in the top bar, the view icons in the stage
    var mb = e.target.closest('button[data-map]'); if (mb) { touched = true; use(mb.dataset.map); return; }
    var b = e.target.closest('button[data-fw]'); if (!b) return; touched = true;
    var W = stage.clientWidth / 2, H = stage.clientHeight / 2;
    ({ 'in': function () { zoomAt(1.3, W, H); }, out: function () { zoomAt(1 / 1.3, W, H); }, fit: function () { fit(true); },
      all: function () { M.N.forEach(function (n) { n.cl = false; }); layout(M); draw(null); fit(true); },
      reset: function () { defaults(M); layout(M); draw(null); fit(true); panel.classList.remove('on'); } })[b.dataset.fw]();
  });
  document.addEventListener('keydown', function (e) {
    if (!document.body.classList.contains('view-frame') || /input|textarea|select/i.test(e.target.tagName)) return;
    var W = stage.clientWidth / 2, H = stage.clientHeight / 2;
    if (e.key === '+' || e.key === '=') zoomAt(1.3, W, H); else if (e.key === '-') zoomAt(1 / 1.3, W, H); else if (e.key === '0') fit(true);
    else if (e.key === '/') { e.preventDefault(); q.focus(); } else if (e.key === 'Escape') panel.classList.remove('on');
  });

  // ---- the preview at the start of Theory: the main branches of the case map
  function preview() {
    var ps = document.getElementById('fw-prev-svg'), d = json('fw-data'); if (!ps || !d) return;
    var m = build(d, 'prev'); defaults(m); layout(m);
    var html = markup(m, true), b = bbox(m), pad = 16;
    ps.setAttribute('viewBox', f1(b[0] - pad) + ' ' + f1(b[1] - pad) + ' ' + f1(b[2] - b[0] + 2 * pad) + ' ' + f1(b[3] - b[1] + 2 * pad));
    ps.innerHTML = html;
  }

  // ---- render when the view is first opened
  MAPS.case = build(json('fw-data'), 'case'); var ud = json('fw-data-unit'); if (ud) MAPS.unit = build(ud, 'unit');
  var td = json('fw-data-tools'); if (td && td.k && td.k.length) MAPS.tools = build(td, 'tools');
  function ensure() {
    if (rendered || !stage.clientWidth) return; rendered = true;
    var pick = 'case'; try { pick = localStorage.getItem('codeMap') || 'case'; } catch (e) {}
    use(MAPS[pick] ? pick : 'case');
  }
  new MutationObserver(function () { if (document.body.classList.contains('view-frame')) setTimeout(ensure, 0); else hideGo(); }).observe(document.body, {attributes: true, attributeFilter: ['class']});
  if (document.body.classList.contains('view-frame')) setTimeout(ensure, 0);
  preview();
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(function () {
    Object.keys(MAPS).forEach(function (n) { MAPS[n].measured = false; }); preview();
    if (rendered) { layout(M); draw(null); }
  });
  window.addEventListener('resize', function () { if (rendered && document.body.classList.contains('view-frame')) apply(); });
  window.__fw = {use: use, map: function () { return M && M.name; }, nodes: function () { return M.N; }, fit: fit, ensure: ensure,
    search: function (s) { q.value = s; search(true); }, toggle: function (i) { toggle(M.N[i]); }, show: function (i) { showPanel(M.N[i]); },
    go: function (i) { var h = goable(M.N[i]); if (h) goTo(h); return h; },
    hover: function (i, pic) { var el = vp.querySelector((pic ? '.pc' : '.fn') + '[data-i="' + i + '"]'); if (el) showGo(el); return goBtn.hidden ? null : goBtn.getAttribute('href'); },
    open: function (i, z) { var n = M.N[i]; touched = true; clearTimeout(introT); openPath(n); n.cl = false; layout(M); draw(null); if (n.pic) { var t = n.pic, kk = z || 0.8; camTo(kk, stage.clientWidth / 2 - (t.x + t.w / 2 - 150) * kk, stage.clientHeight / 2 - (t.y + t.h / 2) * kk, 1); } return n.pic ? n.pic.items.filter(function (it) { return !it.ln; }).length : 0; },
    all: function () { M.N.forEach(function (n) { n.cl = false; }); layout(M); draw(null); }, quiet: function () { touched = true; clearTimeout(introT); },
    frame: function (i) {  // fit the view to a node and what it opens (its branches and its grid)
      var n = M.N[i], b = [n.x, n.y, n.x + n.w, n.y + n.h];
      function add(x0, y0, x1, y1) { b = [Math.min(b[0], x0), Math.min(b[1], y0), Math.max(b[2], x1), Math.max(b[3], y1)]; }
      vis(n).forEach(function (c) { add(c.x, c.y, c.x + c.w, c.y + c.h); });
      if (n.pv) add(n.pic.x, n.pic.y, n.pic.x + n.pic.w, n.pic.y + n.pic.h);
      fitTo(b, 1.2, false); return n.pv ? {cols: n.pic.cols, w: Math.round(n.pic.w), h: Math.round(n.pic.h), items: n.pic.items.length} : null;
    }};
})();
