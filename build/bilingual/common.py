"""Helpers shared by the bilingual figure modules: one drawing, its words in English or Spanish."""
from svg import text_width


def money(L, v, dec=2, sign=False):
    """€2.30 in English, 2,30 € in Spanish; a typographic minus."""
    t = "%.*f" % (dec, abs(v))
    if L == "es":
        t = t.replace(".", ",")
    sg = "−" if v < 0 else ("+" if sign and v > 0 else "")
    return sg + (t + " €" if L == "es" else "€" + t)


def num(L, v, dec=2):
    t = "%.*f" % (dec, v)
    return (t.replace(".", ",") if L == "es" else t).replace("-", "−")


def pct(L, v):
    return "%d%%" % round(v)


def rows(s, x, y, w, items, rh=40, tone="blue", size=10.5):
    """Numbered calculation rows (heading, line with **bold** parts); raises if a line would not fit."""
    for i, (h, f) in enumerate(items):
        yy = y + i * rh
        if i:
            s.line(x, yy - 6, x + w, yy - 6, color="light", sw=1)
        s.circle(x + 9, yy + 8, 9, tone="solid_" + tone, text=str(i + 1), size=10, bold=True)
        s.text(x + 25, yy + 12, h, size=size, bold=True, color=tone, anchor="start")
        s.text(x + 25, yy + 28, f, size=size, anchor="start")
        for t in (h, f):
            if text_width(t, size, True) > w - 28:
                raise ValueError("row too wide: " + t)
    return y + len(items) * rh
