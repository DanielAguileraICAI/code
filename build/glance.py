"""One-glance summaries of the frameworks, drawn from the map itself.

A framework node in framework/*.txt that ends in %grid, %flow, %cycle, %stack, %matrix, %diamond or %star has its points
(its children, never its loose notes) drawn in that shape: the summary sits first among the node's slides on the map and at
the top of its theory step, so the map, the theory and the summary always show the same points.
"""
import math
import re

from svg import Svg, wrap, _edge as _edge_c


def _edge(x, y, w, h, tx, ty):
    """Point on the border of the box with top-left (x, y), towards (tx, ty)."""
    return _edge_c(x + w / 2, y + h / 2, w, h, tx, ty)

W = 640
TONES = ["blue", "green", "orange", "purple", "red"]
TS, NS = 12.5, 10.5          # title and note sizes
PAD = 9


def _need(w, t, n):
    """Height a tile of width w needs for its title and note."""
    tl = wrap(t, w - 2 * PAD, TS, True)
    nl = wrap(n, w - 2 * PAD, NS) if n else []
    return 2 * PAD + len(tl) * TS * 1.25 + (3 + len(nl) * NS * 1.25 if nl else 0)


def _tile(s, x, y, w, h, k, tone, dash=False):
    k["tone"] = tone
    s.els.append('<g class="gk" data-gk="%d">' % k.get("i", -1))
    s.box(x, y, w, h, text=k.get("n", ""), title=k["t"], tone=tone, size=NS, title_size=TS, dash=dash, pad=PAD)
    s.els.append("</g>")


def _tone(i):
    return TONES[i % len(TONES)]


def grid(ks, label):
    n = len(ks)
    cols = {1: 1, 2: 2, 4: 2, 7: 4, 8: 4}.get(n, 3)
    gap, x0 = 12, 8
    w = (W - 2 * x0 - (cols - 1) * gap) / cols
    rows = [ks[i:i + cols] for i in range(0, n, cols)]
    hs = [max(max(_need(w, k["t"], k.get("n")) for k in r), 54) for r in rows]
    H = 8 + sum(hs) + gap * (len(rows) - 1) + 8
    s = Svg(W, H, label)
    y, i = 8, 0
    for r, h in zip(rows, hs):
        xs = x0 + (W - 2 * x0 - (len(r) * w + (len(r) - 1) * gap)) / 2
        for j, k in enumerate(r):
            _tile(s, xs + j * (w + gap), y, w, h, k, _tone(i)); i += 1
        y += h + gap
    return s


def flow(ks, label):
    n = len(ks)
    if n > 5:
        return flow2(ks, label)
    gap, x0 = 24, 6
    w = (W - 2 * x0 - (n - 1) * gap) / n
    h = max(max(_need(w, k["t"], k.get("n")) for k in ks), 60)
    s = Svg(W, h + 16, label)
    for i, k in enumerate(ks):
        x = x0 + i * (w + gap)
        _tile(s, x, 8, w, h, k, _tone(i))
        if i < n - 1:
            s.arrow(x + w + 3, 8 + h / 2, x + w + gap - 3, 8 + h / 2, color="muted", sw=1.6)
    return s


def flow2(ks, label):
    """A sequence too long for one row: two rows read left to right, joined by an elbow arrow."""
    n = len(ks); top = (n + 1) // 2
    rows = [ks[:top], ks[top:]]
    gap, x0, rg = 24, 6, 34
    w = (W - 2 * x0 - (top - 1) * gap) / top
    hs = [max(max(_need(w, k["t"], k.get("n")) for k in r), 60) for r in rows]
    s = Svg(W, 8 + hs[0] + rg + hs[1] + 8, label)
    y, i, last = 8, 0, None
    for r, h in zip(rows, hs):
        for j, k in enumerate(r):
            x = x0 + j * (w + gap)
            _tile(s, x, y, w, h, k, _tone(i)); i += 1
            if j < len(r) - 1:
                s.arrow(x + w + 3, y + h / 2, x + w + gap - 3, y + h / 2, color="muted", sw=1.6)
        if last is None:
            last = (x0 + (len(r) - 1) * (w + gap) + w / 2, y + h)
        y += h + rg
    ym = 8 + hs[0] + rg / 2
    s.path("M%.1f %.1f L%.1f %.1f L%.1f %.1f L%.1f %.1f" % (last[0], last[1] + 3, last[0], ym, x0 + w / 2, ym, x0 + w / 2, 8 + hs[0] + rg - 3),
           color="muted", sw=1.6, head="end")
    return s


def stack(ks, label):
    n, gap, w = len(ks), 22, 470
    x = (W - w) / 2
    hs = [max(_need(w, k["t"], k.get("n")), 44) for k in ks]
    s = Svg(W, 8 + sum(hs) + gap * (n - 1) + 8, label)
    y = 8
    for i, (k, h) in enumerate(zip(ks, hs)):
        _tile(s, x, y, w, h, k, _tone(i))
        if i < n - 1:
            s.arrow(W / 2, y + h + 3, W / 2, y + h + gap - 3, color="muted", sw=1.6)
        y += h + gap
    return s


def matrix(ks, label):
    if len(ks) != 4:
        return grid(ks, label)
    gap, x0, w = 10, 34, (W - 34 - 8 - 10) / 2
    hs = [max(_need(w, ks[0]["t"], ks[0].get("n")), _need(w, ks[1]["t"], ks[1].get("n")), 70),
          max(_need(w, ks[2]["t"], ks[2].get("n")), _need(w, ks[3]["t"], ks[3].get("n")), 70)]
    H = 8 + hs[0] + gap + hs[1] + 22
    s = Svg(W, H, label)
    y = 8
    for r in range(2):
        for c in range(2):
            i = 2 * r + c
            _tile(s, x0 + c * (w + gap), y, w, hs[r], ks[i], _tone(i))
        y += hs[r] + gap
    s.arrow(18, H - 14, 18, 10, color="muted", sw=1.3)
    s.arrow(18, H - 14, W - 8, H - 14, color="muted", sw=1.3)
    return s


def diamond(ks, label):
    """Four determinants on the vertices (left, right, bottom, top) joined as a rhombus; any further points are dashed
    outside forces in opposite corners, each pressing on the nearest side."""
    if len(ks) < 4:
        return grid(ks, label)
    core, out = ks[:4], ks[4:6]
    w, gv = 182, 22
    h = max(max(_need(w, k["t"], k.get("n")) for k in core), 56)
    H = 3 * h + 2 * gv + 16
    s = Svg(W, H, label)
    cx, cy = W / 2, H / 2
    pos = [(8, cy - h / 2), (W - 8 - w, cy - h / 2), (cx - w / 2, H - 8 - h), (cx - w / 2, 8)]
    c = [(x + w / 2, y + h / 2) for x, y in pos]
    L, R, Bm, T = c
    for a, b in ((T, L), (T, R), (Bm, L), (Bm, R)):
        s.line(a[0], a[1], b[0], b[1], color="line", sw=1.6)
    s.line(L[0], L[1], R[0], R[1], color="line", sw=1, dash=True)
    s.line(T[0], T[1], Bm[0], Bm[1], color="line", sw=1, dash=True)
    for i, ((x, y), k) in enumerate(zip(pos, core)):
        _tile(s, x, y, w, h, k, _tone(i))
    ow = 150
    for j, k in enumerate(out):
        oh = max(_need(ow, k["t"], k.get("n")), 46)
        x, y = (8, 8) if j == 0 else (W - 8 - ow, H - 8 - oh)
        _tile(s, x, y, ow, oh, k, "grey", dash=True)
        a, b = (T, L) if j == 0 else (Bm, R)
        mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        sx, sy = _edge(x, y, ow, oh, mx, my)
        s.arrow(sx, sy, mx + (6 if j == 0 else -6), my + (6 if j == 0 else -6), color="muted", sw=1.2, dash=True)
    return s


def star(ks, label):
    """The last point in the centre, up to four around it (top, left, right, bottom), each pressing on the centre."""
    if len(ks) != 5:
        return grid(ks, label)
    around, mid = ks[:4], ks[4]
    w = 180
    h = max(max(_need(w, k["t"], k.get("n")) for k in ks), 54)
    H = 3 * h + 2 * 34 + 16
    s = Svg(W, H, label)
    cx, cy = W / 2, H / 2
    pos = [(cx - w / 2, 8), (8, cy - h / 2), (W - 8 - w, cy - h / 2), (cx - w / 2, H - 8 - h)]
    mx, my = cx - w / 2, cy - h / 2
    _tile(s, mx, my, w, h, mid, "solid_blue")
    for i, ((x, y), k) in enumerate(zip(pos, around)):
        _tile(s, x, y, w, h, k, _tone(i + 1))
        sx, sy = _edge(x, y, w, h, cx, cy)
        ex, ey = _edge(mx - 4, my - 4, w + 8, h + 8, x + w / 2, y + h / 2)
        s.arrow(sx, sy, ex, ey, color="muted", sw=1.6)
    return s


def cycle(ks, label):
    n = len(ks)
    if n < 3 or n > 6:
        return flow(ks, label)
    w = 168
    h = max(max(_need(w, k["t"], k.get("n")) for k in ks), 52)
    H = 2 * h + 150 if n > 4 else 2 * h + 110
    s = Svg(W, H, label)
    cx, cy, rx, ry = W / 2, H / 2, W / 2 - w / 2 - 10, H / 2 - h / 2 - 8
    pts = []
    for i in range(n):
        a = -math.pi / 2 + 2 * math.pi * i / n
        pts.append((cx + rx * math.cos(a) - w / 2, cy + ry * math.sin(a) - h / 2))
    for i, (x, y) in enumerate(pts):
        nx_, ny_ = pts[(i + 1) % n]
        sx, sy = _edge(x - 3, y - 3, w + 6, h + 6, nx_ + w / 2, ny_ + h / 2)
        ex, ey = _edge(nx_ - 3, ny_ - 3, w + 6, h + 6, x + w / 2, y + h / 2)
        s.arrow(sx, sy, ex, ey, color="muted", sw=1.6)
    for i, ((x, y), k) in enumerate(zip(pts, ks)):
        _tile(s, x, y, w, h, k, _tone(i))
    return s


SHAPES = {"grid": grid, "flow": flow, "stack": stack, "matrix": matrix, "diamond": diamond, "star": star, "cycle": cycle}


PTS = {}    # "<step>-sum" -> [(point title, tone)] in tile order
TOOLS = {}  # step id -> the framework node's title and note


def collect(fw, lang):
    """{"<step>-sum": (title, svg)} for every framework node with a layout tag that opens a theory step (its first slide is
    the step's main figure). The summary becomes that node's first slide on the map and tops the step in the theory."""
    out = {}
    PTS.clear(); TOOLS.clear()
    lab = "at a glance" if lang == "en" else "de un vistazo"

    def walk(node):
        g = node.get("g")
        if node.get("lay") and node.get("k") and g and not re.search(r"-f\d+$", g):
            ks = [{"t": c["t"], "n": c.get("n", ""), "i": j} for j, c in enumerate(node["k"])]
            title = "%s, %s" % (node["t"], lab)
            fid = g + "-sum"
            out[fid] = (title, SHAPES[node["lay"]](ks, title).render())
            PTS[fid] = [(k["t"], k.get("tone", "blue")) for k in ks]
            TOOLS[g] = {"t": node["t"], "n": node.get("n", "")}
            node["gs"] = [fid] + (node.get("gs") or [g])
        for c in node.get("k", []):
            walk(c)
    walk(fw)
    return out
