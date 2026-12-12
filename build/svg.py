"""SVG helpers for the CODE study page, in the house style of the DL page.

Every figure is drawn by hand from these primitives. Coordinates are in the
figure's own viewBox: main figures are 640 wide, mini (glance) figures 200x110.

    from svg import Svg
    s = Svg(640, 260, "Aria label: what the figure shows")
    s.box(20, 40, 140, 50, "Ingresos", tone="blue", bold=True)
    s.arrow(160, 65, 240, 65, label="+ precio")
    html = s.render()

Text: plain strings; "\n" forces a line break; **bold** marks bold runs;
long text in box() wraps automatically to the box width.
"""
import itertools
import math
import re

FONT = "Inter, system-ui, sans-serif"

C = {
    "fg": "#17202e", "muted": "#576274", "line": "#c3ccd9", "light": "#dde2ea",
    "grey": "#f4f6f9", "white": "#ffffff",
    "blue": "#2f5bd3", "blue_s": "#e8eefc",
    "orange": "#b8460f", "orange_s": "#fbece3",
    "green": "#1f7a4d", "green_s": "#e6f2ec",
    "red": "#b03a3a", "red_s": "#f9e6e6",
    "purple": "#6b3fb3", "purple_s": "#efe9f8",
}

# tone -> (fill, stroke, text colour)
TONES = {
    "grey": (C["grey"], C["line"], C["fg"]),
    "white": (C["white"], C["line"], C["fg"]),
    "blue": (C["blue_s"], C["blue"], C["fg"]),
    "orange": (C["orange_s"], C["orange"], C["fg"]),
    "green": (C["green_s"], C["green"], C["fg"]),
    "red": (C["red_s"], C["red"], C["fg"]),
    "purple": (C["purple_s"], C["purple"], C["fg"]),
    "solid_blue": (C["blue"], C["blue"], "#ffffff"),
    "solid_orange": (C["orange"], C["orange"], "#ffffff"),
    "solid_green": (C["green"], C["green"], "#ffffff"),
    "solid_red": (C["red"], C["red"], "#ffffff"),
    "solid_dark": (C["fg"], C["fg"], "#ffffff"),
    "dashed": (C["white"], C["line"], C["muted"]),
    "none": ("none", "none", C["fg"]),
}

_ids = itertools.count(1)


def col(c):
    """Colour name from C, or a literal #hex."""
    return C.get(c, c)


def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def _runs(line):
    """Split '**bold** rest' into [(text, bold)]."""
    out, bold = [], False
    for part in re.split(r"(\*\*)", line):
        if part == "**":
            bold = not bold
        elif part:
            out.append((part, bold))
    return out


def _plain(line):
    return line.replace("**", "")


def text_width(s, size, bold=False):
    """Rough width of a string in Inter at this size."""
    w = 0.0
    for ch in _plain(s):
        if ch in "il.,:;|!'1()[]ftj ":
            w += 0.30
        elif ch in "mwMW%@":
            w += 0.86
        elif ch.isupper() or ch in "0123456789€$#&":
            w += 0.64
        else:
            w += 0.53
    return w * size * (1.06 if bold else 1.0)


def wrap(s, width, size, bold=False):
    """Wrap text into lines that fit `width` px. Keeps explicit \n breaks and **bold** markers."""
    lines = []
    for para in str(s).split("\n"):
        words = para.split(" ")
        cur = ""
        open_bold = False
        for w in words:
            cand = (cur + " " + w) if cur else w
            if cur and text_width(cand, size, bold) > width:
                # close bold run across the break
                if cur.count("**") % 2 == 1:
                    lines.append(cur + "**")
                    cur = "**" + w
                else:
                    lines.append(cur)
                    cur = w
            else:
                cur = cand
        lines.append(cur)
    return lines


class Svg:
    def __init__(self, w=640, h=300, label="", bg="#ffffff"):
        self.w, self.h = w, h
        self.label = label
        self.uid = "f%d" % next(_ids)
        self.els = []
        self.markers = {}
        self.bg = bg

    # ---------- low level ----------
    def raw(self, s):
        self.els.append(s)
        return self

    def marker(self, color="muted"):
        c = col(color)
        if c not in self.markers:
            mid = "%s-m%d" % (self.uid, len(self.markers) + 1)
            self.markers[c] = mid
        return self.markers[c]

    def text(self, x, y, s, size=12, color="fg", anchor="middle", bold=False, weight=None,
             italic=False, lh=1.25, valign="baseline", opacity=None):
        """Text at (x, y). Multi-line with \n. valign='middle' centres the block on y."""
        lines = str(s).split("\n") if not isinstance(s, list) else s
        fw = weight or (600 if bold else None)
        n = len(lines)
        dy = size * lh
        if valign == "middle":
            y0 = y - (n - 1) * dy / 2 + size * 0.36
        elif valign == "top":
            y0 = y + size * 0.9
        else:
            y0 = y
        attrs = 'text-anchor="%s" font-size="%s" fill="%s"' % (
            {"middle": "middle", "start": "start", "end": "end"}[anchor], _num(size), col(color))
        if fw:
            attrs += ' font-weight="%s"' % fw
        if italic:
            attrs += ' font-style="italic"'
        if opacity is not None:
            attrs += ' opacity="%s"' % opacity
        for i, ln in enumerate(lines):
            yy = y0 + i * dy
            inner = "".join(
                ('<tspan font-weight="700">%s</tspan>' % esc(t)) if b else esc(t) for t, b in _runs(ln))
            self.els.append('<text x="%s" y="%s" %s>%s</text>' % (_num(x), _num(yy), attrs, inner))
        return self

    def rect(self, x, y, w, h, fill="white", stroke="line", rx=6, sw=1.2, dash=False, opacity=None):
        a = '<rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="%s" stroke="%s" stroke-width="%s"' % (
            _num(x), _num(y), _num(w), _num(h), _num(rx), col(fill), col(stroke), _num(sw))
        if dash:
            a += ' stroke-dasharray="%s"' % ("4 3" if dash is True else dash)
        if opacity is not None:
            a += ' fill-opacity="%s"' % opacity
        self.els.append(a + "/>")
        return self

    def circle(self, cx, cy, r, tone="grey", text=None, size=12, bold=False, sw=1.2, fill=None, stroke=None):
        f, st, tc = TONES[tone]
        self.els.append('<circle cx="%s" cy="%s" r="%s" fill="%s" stroke="%s" stroke-width="%s"/>' % (
            _num(cx), _num(cy), _num(r), col(fill or f), col(stroke or st), _num(sw)))
        if text:
            lines = wrap(text, r * 1.7, size, bold)
            self.text(cx, cy, "\n".join(lines), size=size, color=tc, bold=bold, valign="middle")
        return self

    def line(self, x1, y1, x2, y2, color="line", sw=1.2, dash=False):
        a = '<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="%s"' % (
            _num(x1), _num(y1), _num(x2), _num(y2), col(color), _num(sw))
        if dash:
            a += ' stroke-dasharray="%s"' % ("4 3" if dash is True else dash)
        self.els.append(a + "/>")
        return self

    def path(self, d, color="muted", sw=1.4, fill="none", dash=False, head=None, opacity=None):
        a = '<path d="%s" fill="%s" stroke="%s" stroke-width="%s"' % (d, col(fill), col(color), _num(sw))
        if dash:
            a += ' stroke-dasharray="%s"' % ("4 3" if dash is True else dash)
        if opacity is not None:
            a += ' fill-opacity="%s"' % opacity
        if head in ("end", "both"):
            a += ' marker-end="url(#%s)"' % self.marker(color)
        if head in ("start", "both"):
            a += ' marker-start="url(#%s)"' % self.marker(color)
        self.els.append(a + "/>")
        return self

    def polygon(self, pts, fill="grey", stroke="line", sw=1.2, opacity=None):
        p = " ".join("%s,%s" % (_num(a), _num(b)) for a, b in pts)
        a = '<polygon points="%s" fill="%s" stroke="%s" stroke-width="%s"' % (p, col(fill), col(stroke), _num(sw))
        if opacity is not None:
            a += ' fill-opacity="%s"' % opacity
        self.els.append(a + "/>")
        return self

    # ---------- shapes with text ----------
    def box(self, x, y, w, h, text="", tone="grey", size=12, bold=False, rx=7, title=None,
            title_size=None, align="middle", dash=False, sw=1.2, color=None, pad=8, valign="middle"):
        """Rounded box with wrapped text. title= puts a bold first line in the tone's stroke colour."""
        f, st, tc = TONES[tone]
        self.rect(x, y, w, h, fill=f, stroke=st, rx=rx, sw=sw, dash=dash or (tone == "dashed"))
        tcol = color or tc
        ts = title_size or size
        lines = []
        if title:
            tl = wrap(title, w - 2 * pad, ts, True)
        else:
            tl = []
        body = wrap(text, w - 2 * pad, size, bold) if text else []
        lh_t, lh_b = ts * 1.25, size * 1.25
        total = len(tl) * lh_t + len(body) * lh_b + (3 if tl and body else 0)
        if valign == "top":
            ytop = y + pad
        else:
            ytop = y + (h - total) / 2
        tx = {"middle": x + w / 2, "start": x + pad, "end": x + w - pad}[align]
        yy = ytop
        tstroke = st if tone not in ("grey", "white", "none", "dashed") and not tone.startswith("solid") else tcol
        for ln in tl:
            self.text(tx, yy + ts * 0.92, ln, size=ts, color=tstroke if not tone.startswith("solid") else tcol,
                      anchor=align, weight=700)
            yy += lh_t
        if tl and body:
            yy += 3
        for ln in body:
            self.text(tx, yy + size * 0.92, ln, size=size, color=tcol, anchor=align, bold=bold)
            yy += lh_b
        return (x, y, w, h)

    def pill(self, x, y, text, tone="blue", size=11, h=None, anchor="start", bold=True, pad=9):
        """Small rounded label; returns its width. anchor='middle' centres it on x."""
        h = h or size + 9
        w = text_width(text, size, bold) + 2 * pad
        if anchor == "middle":
            x = x - w / 2
        elif anchor == "end":
            x = x - w
        f, st, tc = TONES[tone]
        self.rect(x, y, w, h, fill=f, stroke=st, rx=h / 2)
        self.text(x + w / 2, y + h / 2, text, size=size, color=st if not tone.startswith("solid") and tone not in ("grey", "white") else tc,
                  bold=bold, valign="middle")
        return w

    def arrow(self, x1, y1, x2, y2, color="muted", label=None, lpos=0.5, loff=None, lsize=11,
              lcolor=None, dash=False, sw=1.5, curve=0, head="end", lbold=False, lanchor="middle", lbg=False):
        """Straight (curve=0) or arched arrow. curve>0 bends to the left of the direction of travel."""
        if curve:
            mx, my = (x1 + x2) / 2, (y1 + y2) / 2
            dx, dy = x2 - x1, y2 - y1
            L = math.hypot(dx, dy) or 1
            cx, cy = mx - dy / L * curve, my + dx / L * curve
            d = "M%s,%s Q%s,%s %s,%s" % tuple(_num(v) for v in (x1, y1, cx, cy, x2, y2))
            lx = (1 - lpos) ** 2 * x1 + 2 * (1 - lpos) * lpos * cx + lpos ** 2 * x2
            ly = (1 - lpos) ** 2 * y1 + 2 * (1 - lpos) * lpos * cy + lpos ** 2 * y2
        else:
            d = "M%s,%s L%s,%s" % tuple(_num(v) for v in (x1, y1, x2, y2))
            lx, ly = x1 + (x2 - x1) * lpos, y1 + (y2 - y1) * lpos
        self.path(d, color=color, sw=sw, dash=dash, head=head if head != "none" else None)
        if label:
            if loff is None:
                loff = (0, -6) if abs(y2 - y1) < abs(x2 - x1) else (6, 4)
                if loff == (6, 4):
                    lanchor = "start" if lanchor == "middle" else lanchor
            tx, ty = lx + loff[0], ly + loff[1]
            if lbg:
                lines = str(label).split("\n")
                wmax = max(text_width(l, lsize, lbold) for l in lines)
                bx = {"middle": tx - wmax / 2, "start": tx, "end": tx - wmax}[lanchor]
                self.rect(bx - 3, ty - lsize, wmax + 6, lsize * 1.25 * len(lines) + 3, fill="white", stroke="white", rx=3, sw=0)
            self.text(tx, ty, label, size=lsize, color=lcolor or ("muted" if color in ("muted", "line") else color),
                      anchor=lanchor, bold=lbold)
        return self

    # ---------- composites ----------
    def flow(self, items, x, y, w, h, gap=26, tones=None, size=12, bold=False, color="muted", labels=None):
        """Left-to-right chain of boxes joined by arrows. items = list of strings (or (title, text))."""
        n = len(items)
        bw = (w - gap * (n - 1)) / n
        boxes = []
        for i, it in enumerate(items):
            bx = x + i * (bw + gap)
            tone = (tones[i] if tones else "grey")
            if isinstance(it, tuple):
                self.box(bx, y, bw, h, it[1], tone=tone, size=size, title=it[0])
            else:
                self.box(bx, y, bw, h, it, tone=tone, size=size, bold=bold)
            boxes.append((bx, y, bw, h))
            if i:
                lab = labels[i - 1] if labels else None
                self.arrow(bx - gap + 2, y + h / 2, bx - 2, y + h / 2, color=color, label=lab, lsize=10)
        return boxes

    def matrix(self, x, y, w, h, rows, cols, cells, xlabel=None, ylabel=None, xticks=None, yticks=None,
               tones=None, size=11, gap=4, titles=None, xlow_high=None, ylow_high=None):
        """Grid of rows x cols cells. cells[r][c] = text (row 0 is the TOP row).
        tones[r][c] tone names; titles[r][c] optional bold first line.
        xticks: labels under each column; yticks: labels left of each row (top to bottom)."""
        cw = (w - gap * (cols - 1)) / cols
        ch = (h - gap * (rows - 1)) / rows
        for r in range(rows):
            for c in range(cols):
                cx, cy = x + c * (cw + gap), y + r * (ch + gap)
                tone = tones[r][c] if tones else "grey"
                t = titles[r][c] if titles else None
                self.box(cx, cy, cw, ch, cells[r][c] if cells else "", tone=tone, size=size, title=t)
        if xticks:
            for c, t in enumerate(xticks):
                self.text(x + c * (cw + gap) + cw / 2, y + h + 15, t, size=10.5, color="muted")
        if yticks:
            for r, t in enumerate(yticks):
                self.text(x - 8, y + r * (ch + gap) + ch / 2, t, size=10.5, color="muted", anchor="end", valign="middle")
        if xlabel:
            yy = y + h + (32 if xticks else 18)
            self.arrow(x, yy - 4, x + w, yy - 4, color="muted", sw=1.2)
            self.text(x + w / 2, yy + 10, xlabel, size=11, color="fg", bold=True)
        if ylabel:
            xx = x - (70 if yticks else 14)
            self.arrow(xx, y + h, xx, y, color="muted", sw=1.2)
            self.raw('<text x="%s" y="%s" text-anchor="middle" font-size="11" font-weight="600" fill="%s" transform="rotate(-90 %s %s)">%s</text>' % (
                _num(xx - 7), _num(y + h / 2), C["fg"], _num(xx - 7), _num(y + h / 2), esc(ylabel)))
        return (cw, ch)

    def vtext(self, x, y, s, size=11, color="fg", bold=True):
        """Vertical text (reads bottom to top), centred on (x, y)."""
        self.raw('<text x="%s" y="%s" text-anchor="middle" font-size="%s" %sfill="%s" transform="rotate(-90 %s %s)">%s</text>' % (
            _num(x), _num(y), _num(size), 'font-weight="600" ' if bold else "", col(color), _num(x), _num(y), esc(s)))
        return self

    def hbars(self, x, y, w, data, bar_h=18, gap=8, label_w=120, vmax=None, fmt="{:g}", size=11, unit=""):
        """Horizontal bar chart. data = [(label, value, tone)]. Returns the height used."""
        vmax = vmax or max(abs(d[1]) for d in data) or 1
        for i, d in enumerate(data):
            lab, v = d[0], d[1]
            tone = d[2] if len(d) > 2 else "blue"
            yy = y + i * (bar_h + gap)
            self.text(x + label_w - 8, yy + bar_h / 2, lab, size=size, anchor="end", valign="middle")
            bw = (w - label_w - 50) * abs(v) / vmax
            f, st, _ = TONES[tone]
            self.rect(x + label_w, yy, max(bw, 1), bar_h, fill=st, stroke=st, rx=3, opacity=0.85)
            self.text(x + label_w + bw + 6, yy + bar_h / 2, fmt.format(v) + unit, size=size, anchor="start",
                      valign="middle", color="fg", bold=True)
        return len(data) * (bar_h + gap) - gap

    def vbars(self, x, y, w, h, data, vmax=None, fmt="{:g}", size=10.5, unit="", gap_ratio=0.35, base=True):
        """Vertical bars inside the box (x, y, w, h); labels under, values on top. data = [(label, value, tone)]."""
        vmax = vmax or max(d[1] for d in data) or 1
        n = len(data)
        slot = w / n
        bw = slot * (1 - gap_ratio)
        for i, d in enumerate(data):
            lab, v = d[0], d[1]
            tone = d[2] if len(d) > 2 else "blue"
            bh = (h - 30) * v / vmax
            bx = x + i * slot + (slot - bw) / 2
            by = y + h - 18 - bh
            f, st, _ = TONES[tone]
            self.rect(bx, by, bw, bh, fill=st, stroke=st, rx=2, opacity=0.85)
            self.text(bx + bw / 2, by - 4, fmt.format(v) + unit, size=size, bold=True)
            self.text(bx + bw / 2, y + h - 4, lab, size=size, color="muted")
        if base:
            self.line(x, y + h - 18, x + w, y + h - 18, color="muted")
        return self

    def tree(self, x, y, node, col_w=150, gap_x=30, leaf_h=30, gap_y=8, size=11, tones=None, depth=0, color="muted"):
        """Left-to-right tree. node = (text, [children]) or text. tones = list per depth.
        Returns (top, bottom, mid_y). Each level is col_w wide, levels gap_x apart."""
        if isinstance(node, str):
            node = (node, [])
        label, kids = node[0], node[1] if len(node) > 1 else []
        tone = (tones[depth] if tones and depth < len(tones) else "grey")
        if not kids:
            self.box(x, y, col_w, leaf_h, label, tone=tone, size=size)
            return (y, y + leaf_h, y + leaf_h / 2)
        cy = y
        mids = []
        for k in kids:
            t, b, m = self.tree(x + col_w + gap_x, cy, k, col_w, gap_x, leaf_h, gap_y, size, tones, depth + 1, color)
            mids.append(m)
            cy = b + gap_y
        bottom = cy - gap_y
        mid = (mids[0] + mids[-1]) / 2
        self.box(x, mid - leaf_h / 2, col_w, leaf_h, label, tone=tone, size=size, bold=depth == 0)
        jx = x + col_w + gap_x / 2
        self.line(x + col_w, mid, jx, mid, color=color)
        if len(mids) > 1:
            self.line(jx, mids[0], jx, mids[-1], color=color)
        for m in mids:
            self.line(jx, m, x + col_w + gap_x, m, color=color)
        return (y, bottom, mid)

    @staticmethod
    def tree_height(node, leaf_h=30, gap_y=8):
        if isinstance(node, str) or len(node) < 2 or not node[1]:
            return leaf_h
        return sum(Svg.tree_height(k, leaf_h, gap_y) for k in node[1]) + gap_y * (len(node[1]) - 1)

    def hub(self, cx, cy, center, spokes, r=110, bw=130, bh=40, size=11, tone="blue", spoke_tone="grey",
            start_deg=-90, center_w=None, center_h=None, arrows="in", color="muted"):
        """Centre box with boxes around it. arrows: 'in' (to centre), 'out', 'none', 'both'."""
        n = len(spokes)
        cw, chh = center_w or bw, center_h or bh + 8
        self.box(cx - cw / 2, cy - chh / 2, cw, chh, center, tone=tone, size=size + 1, bold=True)
        out = []
        for i, sp in enumerate(spokes):
            a = math.radians(start_deg + 360 * i / n)
            px, py = cx + r * 1.55 * math.cos(a), cy + r * math.sin(a)
            st = spoke_tone
            if isinstance(sp, tuple):
                sp, st = sp
            self.box(px - bw / 2, py - bh / 2, bw, bh, sp, tone=st, size=size)
            out.append((px, py))
            if arrows != "none":
                # edge points
                ex1, ey1 = _edge(px, py, bw, bh, cx, cy)
                ex2, ey2 = _edge(cx, cy, cw, chh, px, py)
                if arrows == "in":
                    self.arrow(ex1, ey1, ex2, ey2, color=color, sw=1.3)
                elif arrows == "out":
                    self.arrow(ex2, ey2, ex1, ey1, color=color, sw=1.3)
                else:
                    self.arrow(ex2, ey2, ex1, ey1, color=color, sw=1.3, head="both")
        return out

    def legend(self, x, y, items, size=10.5, gap=16):
        """items = [(tone, text)] laid out in a row."""
        cx = x
        for tone, t in items:
            f, st, _ = TONES[tone]
            self.rect(cx, y - 9, 12, 12, fill=f, stroke=st, rx=3)
            self.text(cx + 17, y + 1, t, size=size, color="muted", anchor="start")
            cx += 17 + text_width(t, size) + gap
        return self

    # ---------- output ----------
    def render(self):
        defs = ""
        if self.markers:
            defs = "<defs>" + "".join(
                '<marker id="%s" viewBox="0 0 10 8" refX="10" refY="4" markerWidth="8" markerHeight="6.4" markerUnits="userSpaceOnUse" '
                'orient="auto-start-reverse"><path d="M0,0 L10,4 L0,8 z" fill="%s"/></marker>' % (mid, c)
                for c, mid in self.markers.items()) + "</defs>"
        return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %s %s" role="img" aria-label="%s" '
                'font-family="%s">%s<rect width="%s" height="%s" fill="%s"/>%s</svg>') % (
            _num(self.w), _num(self.h), esc(self.label), FONT, defs, _num(self.w), _num(self.h), self.bg,
            "".join(self.els))

    __str__ = render


def _edge(x, y, w, h, tx, ty):
    """Point on the border of a w x h box centred at (x, y), towards (tx, ty)."""
    dx, dy = tx - x, ty - y
    if dx == 0 and dy == 0:
        return x, y
    sx = (w / 2) / abs(dx) if dx else 1e9
    sy = (h / 2) / abs(dy) if dy else 1e9
    s = min(sx, sy)
    return x + dx * s, y + dy * s


def _num(v):
    if isinstance(v, str):
        return v
    v = round(float(v), 1)
    return str(int(v)) if v == int(v) else str(v)
