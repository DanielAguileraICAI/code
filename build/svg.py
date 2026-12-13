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



# ---------- icons ----------
# Simple line icons on a 24 x 24 grid, drawn with strokes only. Each entry is a list of
# shapes: "c cx cy r" circle, "r x y w h rx" rectangle, "e cx cy rx ry" ellipse, else path data.
ICONS = {
    "person": ["c 12 8 4", "M4,21 C4,16.5 7.5,14 12,14 C16.5,14 20,16.5 20,21"],
    "people": ["c 9 8 3.5", "M2.5,20 C2.5,15.8 5.3,13.5 9,13.5 C12.7,13.5 15.5,15.8 15.5,20", "c 17 7.5 2.8", "M17.5,12.8 C20.2,13 21.8,15 21.8,18"],
    "hire": ["c 10 8 4", "M2.5,21 C2.5,16.5 6,14 10,14 C14,14 17.5,16.5 17.5,21", "M20,6 V12 M17,9 H23"],
    "leave": ["c 10 8 4", "M2.5,21 C2.5,16.5 6,14 10,14 C14,14 17.5,16.5 17.5,21", "M17,9 H23"],
    "factory": ["M3,21 V10 L8,13 V10 L13,13 V10 L18,13 V4 H21 V21 Z", "M7,17 H9 M12,17 H14 M16.5,17 H18.5"],
    "truck": ["r 2 6 12 11 1", "M14,10 H18 L21.5,13.5 V17 H14", "c 6.5 18.5 2", "c 17.5 18.5 2"],
    "store": ["M3,9 L5,4 H19 L21,9 Z", "M4.5,9 V20 H19.5 V9", "M10,20 V14.5 H14 V20"],
    "cart": ["M2.5,4 H5.5 L8,15 H18 L20.5,7.5 H6.6", "c 9.5 19 1.6", "c 17 19 1.6"],
    "box": ["M12,3 L20,7.5 V16.5 L12,21 L4,16.5 V7.5 Z", "M4,7.5 L12,12 L20,7.5", "M12,12 V21"],
    "euro": ["c 12 12 9.5", "M15.5,8.6 A4.6,4.6 0 1 0 15.5,15.4", "M7.2,11 H12.8 M7.2,13.6 H12.8"],
    "tag": ["M3,12 V4 H11 L21,14 L13,22 Z", "c 7.5 8 1.6"],
    "percent": ["M19,5 L5,19", "c 7 7 2.5", "c 17 17 2.5"],
    "gear": ["c 12 12 6.2", "c 12 12 2.4", "M12,2.6 V5.8 M12,18.2 V21.4 M2.6,12 H5.8 M18.2,12 H21.4 M5.4,5.4 L7.6,7.6 M16.4,16.4 L18.6,18.6 M5.4,18.6 L7.6,16.4 M16.4,7.6 L18.6,5.4"],
    "chip": ["r 7 7 10 10 1.5", "r 10 10 4 4 0.5", "M10,3 V7 M14,3 V7 M10,17 V21 M14,17 V21 M3,10 H7 M3,14 H7 M17,10 H21 M17,14 H21"],
    "phone": ["r 7 2.5 10 19 2", "M11,18 H13"],
    "network": ["c 12 5 2.6", "c 5 18 2.6", "c 19 18 2.6", "M10.7,7.3 L6.3,15.7 M13.3,7.3 L17.7,15.7 M7.6,18 H16.4"],
    "layers": ["M12,3 L21,8 L12,13 L3,8 Z", "M3,12.5 L12,17.5 L21,12.5", "M3,17 L12,22 L21,17"],
    "globe": ["c 12 12 9.5", "e 12 12 4.2 9.5", "M2.5,12 H21.5 M4.2,7 H19.8 M4.2,17 H19.8"],
    "leaf": ["M5,19.5 C4.5,10.5 10.5,4.8 20,4 C20.2,13.5 14.5,19.5 5.5,19.5 Z", "M5,19.5 L13.5,11"],
    "recycle": ["M19.8,13.5 A8,8 0 0 1 6.2,18", "M4.2,10.5 A8,8 0 0 1 17.8,6", "M18.4,2.4 L18,6.2 L14.2,5.8", "M5.6,21.6 L6,17.8 L9.8,18.2"],
    "cloud": ["M7,18.5 H17.5 A4,4 0 0 0 17.2,10.5 A5.6,5.6 0 0 0 6.4,11.2 A3.7,3.7 0 0 0 7,18.5 Z"],
    "sun": ["c 12 12 4", "M12,2.5 V5 M12,19 V21.5 M2.5,12 H5 M19,12 H21.5 M5.3,5.3 L7,7 M17,17 L18.7,18.7 M5.3,18.7 L7,17 M17,7 L18.7,5.3"],
    "bolt": ["M13,2.5 L4.5,13.5 H11 L10,21.5 L19.5,10 H13 Z"],
    "drop": ["M12,3 C9,7 5.5,11 5.5,14.8 A6.5,6.5 0 0 0 18.5,14.8 C18.5,11 15,7 12,3 Z"],
    "bulb": ["M8.6,15.2 C6.8,13.8 5.8,11.8 5.8,9.6 A6.2,6.2 0 0 1 18.2,9.6 C18.2,11.8 17.2,13.8 15.4,15.2 Z", "M9,18 H15 M10,21 H14"],
    "flask": ["M9,3 H15 M10,3 V9.5 L4.6,19 C4,20.1 4.7,21 5.9,21 H18.1 C19.3,21 20,20.1 19.4,19 L14,9.5 V3", "M7.2,15.5 H16.8"],
    "chart": ["M3.5,20.5 H20.5", "M6.5,20.5 V13 M11,20.5 V7.5 M15.5,20.5 V10.5 M20,20.5 V4.5"],
    "trend_up": ["M3,17 L9,11 L13,15 L21,7", "M15.5,7 H21 V12.5"],
    "trend_down": ["M3,7 L9,13 L13,9 L21,17", "M15.5,17 H21 V11.5"],
    "pie": ["c 12 12 9", "M12,3 V12 H21"],
    "target": ["c 12 12 9.5", "c 12 12 5.8", "c 12 12 2.2"],
    "flag": ["M5,21.5 V3.5", "M5,4 H18.5 L15.5,8 L18.5,12 H5"],
    "clock": ["c 12 12 9.5", "M12,6.5 V12 L15.8,14.4"],
    "scale": ["M12,3.5 V20 M7.5,20.5 H16.5 M4.5,6.5 H19.5", "M4.5,6.5 L2,13 H7 Z", "M19.5,6.5 L17,13 H22 Z"],
    "bank": ["M2.5,9 L12,3.5 L21.5,9 Z", "M5,9 V18 M9.6,9 V18 M14.4,9 V18 M19,9 V18", "M2.5,20.5 H21.5"],
    "home": ["M3,11.2 L12,4 L21,11.2", "M5.2,9.6 V20.5 H18.8 V9.6", "M10,20.5 V14.5 H14 V20.5"],
    "shield": ["M12,2.8 L20,6 V11.8 C20,16.6 16.6,19.9 12,21.2 C7.4,19.9 4,16.6 4,11.8 V6 Z", "M8.8,12 L11.1,14.3 L15.4,9.8"],
    "lock": ["r 5 10.5 14 10.5 2", "M8,10.5 V7.5 A4,4 0 0 1 16,7.5 V10.5"],
    "key": ["c 8 16 4.2", "M11,13 L20.5,3.5 M16.5,7.5 L19.5,10.5 M18.5,5.5 L21,8"],
    "link": ["M10.5,13.5 L13.5,10.5", "M9.2,11.3 L6.8,13.7 A3.2,3.2 0 0 0 11.3,18.2 L13.7,15.8", "M10.3,8.2 L12.7,5.8 A3.2,3.2 0 0 1 17.2,10.3 L14.8,12.7"],
    "cow": ["M8,5.6 C7,3.6 5.6,2.9 4,3.3", "M16,5.6 C17,3.6 18.4,2.9 20,3.3",
            "M7.6,15.4 C6.9,11.6 6.6,8.8 7,6.8 C7.4,5.3 9.4,4.8 12,4.8 C14.6,4.8 16.6,5.3 17,6.8 C17.4,8.8 17.1,11.6 16.4,15.4",
            "M7.1,8 C5.2,7.4 3.2,8 2.6,9.6 C4,10.6 5.6,10.6 7,10", "M16.9,8 C18.8,7.4 20.8,8 21.4,9.6 C20,10.6 18.4,10.6 17,10",
            "e 12 17.4 5.2 3.6", "c 9.6 10.2 0.6", "c 14.4 10.2 0.6", "c 10.2 17.6 0.6", "c 13.8 17.6 0.6"],
    "dog": ["M7.4,7.2 C8.4,5.2 10,4.5 12,4.5 C14,4.5 15.6,5.2 16.6,7.2 C17,9 17.1,11 17,13 C17,17 14.8,20 12,20 C9.2,20 7,17 7,13 C6.9,11 7,9 7.4,7.2 Z",
            "M7.6,6.8 C5.5,6 3.5,7.5 3.2,10.5 C3,12.8 4.2,14.2 5.6,13.6 C6.6,13.2 7,11.8 7.1,10.5",
            "M16.4,6.8 C18.5,6 20.5,7.5 20.8,10.5 C21,12.8 19.8,14.2 18.4,13.6 C17.4,13.2 17,11.8 16.9,10.5",
            "c 10 11 0.6", "c 14 11 0.6", "M10.7,14.8 H13.3 L12,16.3 Z",
            "M12,16.3 V17.4 M10.5,18 C11.2,18.3 11.6,18.1 12,17.4 C12.4,18.1 12.8,18.3 13.5,18"],
    "question": ["c 12 12 9.5", "M9.3,9.4 A2.8,2.8 0 1 1 13.3,11.9 C12.5,12.4 12,13 12,14 V14.4", "M12,17.2 V17.4"],
    "gem": ["M6.5,4 H17.5 L21.5,9 L12,20.5 L2.5,9 Z", "M2.5,9 H21.5", "M9.5,4 L8,9 L12,20.5 L16,9 L14.5,4"],
    "wall": ["r 3 5 18 14 1", "M3,9.7 H21 M3,14.3 H21 M9,5 V9.7 M15,5 V9.7 M6,9.7 V14.3 M12,9.7 V14.3 M18,9.7 V14.3 M9,14.3 V19 M15,14.3 V19"],
    "star": ["M12,3 L14.7,8.6 L20.8,9.4 L16.4,13.6 L17.4,19.7 L12,16.8 L6.6,19.7 L7.6,13.6 L3.2,9.4 L9.3,8.6 Z"],
    "warning": ["M12,3.5 L21.5,20 H2.5 Z", "M12,9.5 V14", "M12,16.8 V17.2"],
    "check": ["c 12 12 9.5", "M7.8,12.3 L10.8,15.2 L16.4,9.2"],
    "cross": ["c 12 12 9.5", "M8.5,8.5 L15.5,15.5 M15.5,8.5 L8.5,15.5"],
    "eye": ["M2,12 C5,6.6 8.5,5 12,5 C15.5,5 19,6.6 22,12 C19,17.4 15.5,19 12,19 C8.5,19 5,17.4 2,12 Z", "c 12 12 3"],
    "search": ["c 10.5 10.5 6.5", "M15.3,15.3 L21,21"],
    "book": ["M3.5,5.5 C6,4.3 9.2,4.4 12,6.3 C14.8,4.4 18,4.3 20.5,5.5 V19.5 C18,18.3 14.8,18.4 12,20.3 C9.2,18.4 6,18.3 3.5,19.5 Z", "M12,6.3 V20.3"],
    "cap": ["M1.8,9.2 L12,4.2 L22.2,9.2 L12,14.2 Z", "M6,11.2 V16 C6,17.6 9,19.3 12,19.3 C15,19.3 18,17.6 18,16 V11.2", "M22.2,9.2 V14.5"],
    "megaphone": ["M3,10 V14 H6.5 L15.5,19 V5 L6.5,10 Z", "M18.5,9 C20,10.6 20,13.4 18.5,15"],
    "door_in": ["M9,3.5 H19 V20.5 H9", "M2.5,12 H13.5 M10.5,9 L13.5,12 L10.5,15"],
    "swap": ["M4,8 H18.5 M15.5,5 L18.5,8 L15.5,11", "M20,16 H5.5 M8.5,13 L5.5,16 L8.5,19"],
    "plus": ["c 12 12 9.5", "M12,7.5 V16.5 M7.5,12 H16.5"],
    "minus": ["c 12 12 9.5", "M7.5,12 H16.5"],
    "puzzle": ["M4,8 H8.5 A2.2,2.2 0 1 1 12.5,8 H17 V12.5 A2.2,2.2 0 1 1 17,16.5 V21 H4 Z"],
    "rocket": ["M12,2.8 C15.6,5.4 17,9.4 16,14.5 H8 C7,9.4 8.4,5.4 12,2.8 Z", "c 12 9.2 1.8", "M8,14.5 L5,18.5 H8.6 M16,14.5 L19,18.5 H15.4", "M10.5,17.5 L12,21 L13.5,17.5"],
    "compass": ["c 12 12 9.5", "M15.5,8.5 L13.4,13.4 L8.5,15.5 L10.6,10.6 Z"],
    "map_pin": ["M12,21.5 C8,16.5 5.5,13 5.5,9.5 A6.5,6.5 0 0 1 18.5,9.5 C18.5,13 16,16.5 12,21.5 Z", "c 12 9.5 2.3"],
}


def icon_svg(name, x, y, size=22, color="blue", sw=1.8):
    """The icon `name` (or a list of shapes in the same 24 x 24 notation, for an icon drawn for one figure)
    with its top-left corner at (x, y), `size` wide, as an SVG group."""
    shapes = name if isinstance(name, (list, tuple)) else ICONS.get(name)
    if shapes is None:
        raise KeyError("unknown icon: %s" % name)
    k = size / 24.0
    parts = []
    for sh in shapes:
        t = sh.split()
        if t[0] == "c":
            parts.append('<circle cx="%s" cy="%s" r="%s"/>' % tuple(t[1:4]))
        elif t[0] == "r":
            parts.append('<rect x="%s" y="%s" width="%s" height="%s" rx="%s"/>' % tuple(t[1:6]))
        elif t[0] == "e":
            parts.append('<ellipse cx="%s" cy="%s" rx="%s" ry="%s"/>' % tuple(t[1:5]))
        else:
            parts.append('<path d="%s"/>' % sh)
    return ('<g transform="translate(%s %s) scale(%s)" fill="none" stroke="%s" stroke-width="%s" '
            'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</g>') % (
        _num(x), _num(y), _num(round(k, 4)), col(color), _num(sw), "".join(parts))



HEAD_LEN = 8      # arrowhead length (user units; see the marker in render)
HEAD_TRIM = 7.6   # the stroke stops at the head's base (0.4 inside it, so no hairline gap shows); the marker refX 0.5 = 10 - HEAD_TRIM / 0.8 keeps the tip where the path used to end
_TOK = re.compile(r"[MmLlHhVvCcSsQqTtAaZz]|[-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?")
_NARG = dict(M=2, L=2, H=1, V=1, C=6, S=4, Q=4, T=2, A=7, Z=0)


def _abs_segments(d):
    """Path data as absolute segments [(cmd, [numbers])] with H/V as L, S as C, T as Q."""
    toks = _TOK.findall(d)
    segs, i, cmd = [], 0, None
    cx = cy = sx = sy = 0.0
    last_c = last_q = None
    while i < len(toks):
        if toks[i].isalpha():
            cmd = toks[i]; i += 1
            if cmd in "Zz":
                segs.append(("Z", [])); cx, cy = sx, sy; last_c = last_q = None
                continue
        U, rel, n = cmd.upper(), cmd.islower(), _NARG[cmd.upper()]
        v = [float(t) for t in toks[i:i + n]]; i += n
        ox, oy = (cx, cy) if rel else (0.0, 0.0)
        if U == "M":
            cx, cy = v[0] + ox, v[1] + oy; sx, sy = cx, cy; segs.append(("M", [cx, cy]))
            cmd = "l" if rel else "L"; last_c = last_q = None; continue
        if U == "H":
            cx = v[0] + (cx if rel else 0); segs.append(("L", [cx, cy])); last_c = last_q = None; continue
        if U == "V":
            cy = v[0] + (cy if rel else 0); segs.append(("L", [cx, cy])); last_c = last_q = None; continue
        if U == "L":
            cx, cy = v[0] + ox, v[1] + oy; segs.append(("L", [cx, cy])); last_c = last_q = None; continue
        if U in "CS":
            if U == "C":
                x1, y1, x2, y2, x, y = v[0] + ox, v[1] + oy, v[2] + ox, v[3] + oy, v[4] + ox, v[5] + oy
            else:
                x1, y1 = (2 * cx - last_c[0], 2 * cy - last_c[1]) if last_c else (cx, cy)
                x2, y2, x, y = v[0] + ox, v[1] + oy, v[2] + ox, v[3] + oy
            segs.append(("C", [x1, y1, x2, y2, x, y])); last_c = (x2, y2); last_q = None; cx, cy = x, y; continue
        if U in "QT":
            if U == "Q":
                x1, y1, x, y = v[0] + ox, v[1] + oy, v[2] + ox, v[3] + oy
            else:
                x1, y1 = (2 * cx - last_q[0], 2 * cy - last_q[1]) if last_q else (cx, cy)
                x, y = v[0] + ox, v[1] + oy
            segs.append(("Q", [x1, y1, x, y])); last_q = (x1, y1); last_c = None; cx, cy = x, y; continue
        if U == "A":
            x, y = v[5] + ox, v[6] + oy
            segs.append(("A", v[:5] + [x, y])); cx, cy = x, y; last_c = last_q = None; continue
    return segs


def _unit(px, py, rx, ry):
    dx, dy = rx - px, ry - py
    L = math.hypot(dx, dy)
    return (dx / L, dy / L, L) if L > 1e-6 else (0.0, 0.0, 0.0)


def trim_for_heads(d, start, end, by=HEAD_TRIM):
    """Shorten a path by `by` at each arrowhead end, along its tangent, so the stroke stops at the head's base.
    The marker's refX puts the tip `by` beyond the new end, i.e. exactly where the path used to end."""
    try:
        segs = _abs_segments(d)
    except Exception:
        return d
    draw = [k for k, (c, _) in enumerate(segs) if c in "LCQA"]
    if not draw or any(c == "Z" for c, _ in segs):
        return d

    def tangent_ref(c, v, x, y, other):
        # the point the curve comes from at (x, y): a control point that is not on top of it, else `other`
        cands = [(v[2], v[3]), (v[0], v[1])] if c == "C" else [(v[0], v[1])] if c == "Q" else []
        for q in cands + [other]:
            if math.hypot(q[0] - x, q[1] - y) > 1e-6:
                return q
        return other

    if end:
        k = draw[-1]; c, v = segs[k]; v = list(v)
        x, y = v[-2], v[-1]
        ux, uy, L = _unit(x, y, *tangent_ref(c, v, x, y, segs[k - 1][1][-2:]))
        b = by if c != "L" else min(by, L * 0.6)
        dx, dy = ux * b, uy * b
        v[-2] += dx; v[-1] += dy
        for ci in ((2,) if c == "C" else (0,) if c == "Q" else ()):
            if math.hypot(v[ci] - x, v[ci + 1] - y) < b * 1.3:   # keep the control point behind the new end
                v[ci] += dx; v[ci + 1] += dy
        segs[k] = (c, v)
    if start:
        k = draw[0]; c, v = segs[k]; v = list(v)
        x, y = segs[k - 1][1][-2:]
        cand = (v[0], v[1]) if c in "CQ" and math.hypot(v[0] - x, v[1] - y) > 1e-6 else (v[-2], v[-1])
        ux, uy, L = _unit(x, y, *cand)
        b = by if c != "L" else min(by, math.hypot(v[-2] - x, v[-1] - y) * 0.4)
        dx, dy = ux * b, uy * b
        segs[k - 1] = (segs[k - 1][0], [x + dx, y + dy])
        if c in "CQ" and math.hypot(v[0] - x, v[1] - y) < b * 1.3:
            v[0] += dx; v[1] += dy
        segs[k] = (c, v)
    return " ".join(c + ",".join(_num(round(n, 2)) for n in v) if c != "A" else
                    "A" + " ".join(_num(round(n, 2)) for n in v) for c, v in segs)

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
        if head in ("end", "start", "both"):
            d = trim_for_heads(d, head in ("start", "both"), head in ("end", "both"))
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

    def icon(self, name, cx, cy, size=22, color="blue", badge=None, sw=1.8):
        """A line icon centred at (cx, cy): a name from ICONS, or a list of shapes drawn for this figure.
        badge: a tone ("blue", "green"...) draws a soft disc behind it."""
        if badge:
            self.els.append('<circle cx="%s" cy="%s" r="%s" fill="%s" stroke="%s" stroke-width="1"/>' % (
                _num(cx), _num(cy), _num(size * 0.72), col(badge + "_s"), col(badge)))
        self.els.append(icon_svg(name, cx - size / 2.0, cy - size / 2.0, size, color, sw))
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

    # ---------- layers ----------
    def group(self, cls, src=None):
        """Open a <g> layer: "tpl" wraps a template's own labels (muted while an example shows; "tpl off" hides them, for labels the
        example takes the place of), "tex" the worked example that fills the template (hidden until the slide's "See example" button
        shows it). The example's one source line (src, or self.src set before) rides on the first "tex" layer."""
        src = src or getattr(self, "src", None)
        if cls != "tex" or getattr(self, "_src_done", False):
            src = None
        elif src:
            self._src_done = True
        self.els.append('<g class="%s"%s>' % (cls, ' data-src="%s"' % esc(src) if src else ""))
        return self

    def end(self):
        self.els.append("</g>")
        return self

    def tag(self, x, y, s, tone="blue", size=10, r=4.5, dot="left", bold=True, color="fg"):
        """An example marker: a ring in the tone and a short label beside it (left: label right of the ring; right: label left of
        it; below: label under it). Returns the label's right edge."""
        self.els.append('<circle cx="%s" cy="%s" r="%s" fill="%s" stroke="%s" stroke-width="1.8"/>'
                        % (_num(x), _num(y), _num(r), "none" if color == "#ffffff" else "#ffffff", col(tone)))
        lines = str(s).split("\n")
        n = len(lines)
        wd = max(text_width(l, size, bold) for l in lines)
        if dot == "below":
            self.text(x, y + r + size + 1, s, size=size, color=color, anchor="middle", bold=bold, lh=1.15)
            return x + wd / 2
        ty = y - (n - 1) * size * 0.575 + size * 0.36
        if dot == "right":
            self.text(x - r - 4, ty, s, size=size, color=color, anchor="end", bold=bold, lh=1.15)
            return x
        self.text(x + r + 4, ty, s, size=size, color=color, anchor="start", bold=bold, lh=1.15)
        return x + r + 4 + wd

    def tag_rows(self, x, y, items, maxw, step=18, size=10, gap=14, color="fg"):
        """Example markers flowed in rows from x on centre line y, wrapping at maxw: items are (label, tone) or (label, tone, r).
        Returns the last row's centre line."""
        cx, x1 = x, x + maxw
        for it in items:
            lab, tone, r = (tuple(it) + (4.5,))[:3]
            wd = 2 * r + 4 + text_width(lab, size, True) / 0.92
            if cx > x and cx + wd > x1:
                cx, y = x, y + step
            cx = self.tag(cx + r, y, lab, tone=tone, size=size, r=r, color=color) + gap
        return y

    def tag_row(self, x, y, items, size=10, gap=14):
        """Example markers in one row on centre line y."""
        return self.tag_rows(x, y, items, 10 ** 6, size=size, gap=gap)

    # ---------- output ----------
    def render(self):
        defs = ""
        if self.markers:
            defs = "<defs>" + "".join(
                '<marker id="%s" viewBox="0 0 10 8" refX="0.5" refY="4" markerWidth="8" markerHeight="6.4" markerUnits="userSpaceOnUse" '
                'orient="auto-start-reverse"><path d="M0,0 L10,4 L0,8 z" fill="%s"/></marker>' % (mid, c)
                for c, mid in self.markers.items()) + "</defs>"
        return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %s %s" role="img" aria-label="%s" '
                'font-family="%s">%s<rect width="%s" height="%s" fill="%s"/>%s</svg>') % (
            _num(self.w), _num(self.h), esc(self.label), FONT, defs, _num(self.w), _num(self.h), self.bg,
            "".join(self.els))

    __str__ = render


# ---------- matrix axes: one layout for every tool-slide matrix ----------
AX_SIZE = 10        # axis text: titles and ticks, muted; titles bold
AX_GAP = 8          # plot edge to the axis line, on both axes
AX_TICK = 6         # y axis line to the right edge of its ticks
AX_TITLE = 9        # left edge of the widest y tick to the y title's baseline (the same clear gap as x ticks to x title)
AX_CAP = 7.5        # cap height of the rotated y title: its glyphs reach this far left of its baseline
AX_XTICK = 15       # x axis line to the x ticks' baseline
AX_XTITLE = 31      # x axis line to the x title's baseline
AX_BELOW = AX_GAP + AX_XTITLE   # plot bottom to the x title's baseline
AX_FOOT = AX_BELOW + 3 + 16     # plot bottom to the figure's bottom edge (descender, then the 16 margin)
AX_LH = 12.5        # line step of a y title too long for the plot's height (it wraps; the extra lines go further left)
_AXW = 1.08         # the width estimate runs short of the rendered text


def _ytitle_lines(ytitle, span):
    """The y title as rotated lines that fit the plot's height."""
    if not ytitle or text_width(ytitle, AX_SIZE, True) * _AXW <= span:
        return [ytitle] if ytitle else []
    return wrap(ytitle, span / _AXW, AX_SIZE, True)


def axes_room(*yticks, ytitle=None, span=None):
    """Room the y axis takes left of the plot: the y title, its gap, the widest tick (cuts included), the tick gap and the axis gap.
    A matrix whose y title should sit on the left margin starts at margin + axes_room(ticks). Give ytitle and span (the plot's
    height) when the title may be too long for the plot: each extra line adds AX_LH."""
    tw = max(text_width(t, AX_SIZE) for t in yticks if t) * _AXW
    extra = (len(_ytitle_lines(ytitle, span)) - 1) * AX_LH if ytitle and span else 0
    return AX_GAP + AX_TICK + tw + AX_TITLE + AX_CAP + extra


def matrix_axes(s, x0, y0, x1, y1, ytitle, xtitle, ylo, yhi, xlo, xhi, xrev=False, yrev=False, ax=None, ycut=None, xcut=None):
    """The matrix axes, the same on every tool slide. The plot spans (x0, y0)-(x1, y1).
    y: an arrow AX_GAP left of the plot (or at `ax`) pointing to the high end (the top; the bottom if yrev), the low and high ticks
       horizontal beside its two ends, right-aligned AX_TICK from the line, and the title rotated, AX_TITLE left of the widest tick.
    x: an arrow AX_GAP under the plot pointing to the high end (the right; the left if xrev), the ticks under its two ends and the
       title centred under them. All text AX_SIZE muted, the titles bold.
    ycut=(y, label), xcut=(x, label): a cut marked on the axis line, its label in the tick row.
    Returns the x title's baseline (the figure ends AX_FOOT under the plot)."""
    ax = x0 - AX_GAP if ax is None else ax
    ay = y1 + AX_GAP
    tr = ax - AX_TICK
    top, bot = (ylo, yhi) if yrev else (yhi, ylo)
    s.arrow(ax, y0 if yrev else y1, ax, y1 if yrev else y0, color="muted", sw=1.4)
    s.text(tr, y0 + AX_CAP, top, size=AX_SIZE, color="muted", anchor="end")
    s.text(tr, y1, bot, size=AX_SIZE, color="muted", anchor="end")
    ticks = [top, bot]
    if ycut:
        s.line(ax - 3, ycut[0], ax + 3, ycut[0], color="muted", sw=1.4)
        s.text(tr, ycut[0] + 3.5, ycut[1], size=AX_SIZE, color="muted", anchor="end")
        ticks.append(ycut[1])
    tw = max(text_width(t, AX_SIZE) for t in ticks if t) * _AXW
    tl = _ytitle_lines(ytitle, y1 - y0)
    for k, ln in enumerate(tl):     # rotated, the first line is the leftmost
        s.vtext(tr - tw - AX_TITLE - (len(tl) - 1 - k) * AX_LH, (y0 + y1) / 2, ln, size=AX_SIZE, color="muted", bold=True)
    left, right = (xhi, xlo) if xrev else (xlo, xhi)
    s.arrow(x1 if xrev else x0, ay, x0 if xrev else x1, ay, color="muted", sw=1.4)
    s.text(x0, ay + AX_XTICK, left, size=AX_SIZE, color="muted", anchor="start")
    s.text(x1, ay + AX_XTICK, right, size=AX_SIZE, color="muted", anchor="end")
    if xcut:
        s.line(xcut[0], ay - 3, xcut[0], ay + 3, color="muted", sw=1.4)
        s.text(xcut[0], ay + AX_XTICK, xcut[1], size=AX_SIZE, color="muted")
    s.text((x0 + x1) / 2, ay + AX_XTITLE, xtitle, size=AX_SIZE, color="muted", bold=True)
    return ay + AX_XTITLE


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
