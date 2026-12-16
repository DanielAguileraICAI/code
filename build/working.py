"""Numeric workings, laid out like the problems on the PM page: numbered steps, each with what it does and why, the formula,
the numbers worked through in a monospace block and the result.

    WORK(
        STEP("Contribution per ticket", "What each ticket leaves after the coffee, milk and food it uses.",
             f="contribution = average ticket × (1 − cost of goods %)",
             calc=["4.80 × (1 − 0.31) = 3.31 €"]),
        STEP("Break-even", "Tickets a year that pay the fixed costs, then per day.",
             f="break-even = fixed costs ÷ contribution per ticket",
             calc=["326,000 / 3.312 = 98,430 tickets a year",
                   "98,430 / 350 days = 281 a day"],
             r="Break-even: 281 tickets a day."),
    )

Every "=" inside a calc block must be true arithmetic: check.py evaluates the numbers on its left and compares them with the
first number on its right (see verify). Words between numbers (units such as "days" or "tickets") are ignored, and so is a
label that ends in a colon at the start of a line.
"""
import re


def STEP(title, why="", calc=None, f=None, r=None, extra=""):
    title = title if title[-1:] in ".:?!" else title + "."
    out = '<li class="wk-step"><p class="wk-h"><b>%s</b>%s</p>' % (title, (" " + why) if why else "")
    for x in ([f] if isinstance(f, str) else (f or [])):
        out += '<div class="wk-f">%s</div>' % x
    if calc:
        out += '<div class="calc">%s</div>' % ("\n".join(calc) if isinstance(calc, (list, tuple)) else calc)
    out += extra
    if r:
        out += '<p class="wk-r">%s</p>' % r
    return out + "</li>"


def WORK(*steps):
    return '<ol class="wk">%s</ol>' % "".join(steps)


# ------------------------------------------------------------------ checking the arithmetic of calc blocks
_NUM = {"en": r"\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+(?:\.\d+)?", "es": r"\d{1,3}(?:\.\d{3})+(?:,\d+)?|\d+(?:,\d+)?"}


def _num(s, lang):
    return float(s.replace(",", "") if lang == "en" else s.replace(".", "").replace(",", "."))


def _expr(seg, lang):
    """The arithmetic in a segment as a Python expression, or None when it holds no number. Two numbers in a row with no
    operator between them (as in "0.800    SPI = 4,800 / 6,600") keep only the last expression."""
    seg = re.sub(r"<[^>]+>", "", seg).replace("&nbsp;", " ")
    seg = re.sub(r"(?<=[^\s\d)])/(?=[^\s\d(])", " ", seg)   # a unit such as €/h or bikes/year is not a division
    out, has = [], False
    for m in re.finditer(r"(%s)\s*(%%)?|([×÷/+\-−()])" % _NUM[lang], seg):
        if m.group(1):
            if out and out[-1] not in "*/+-(": out = []   # a new number with no operator before it starts a new expression
            out.append(repr(_num(m.group(1), lang) / (100 if m.group(2) else 1))); has = True
        else:
            out.append({"×": "*", "÷": "/", "−": "-"}.get(m.group(3), m.group(3)))
    return "".join(out) if has else None


def _first(seg, lang):
    """The first number of a segment, with its sign, and half a unit of its last shown digit."""
    seg = re.sub(r"<[^>]+>", "", seg)
    m = re.search(r"([−\-]?)\s*(%s)\s*(%%)?" % _NUM[lang], seg)
    if not m: return None, 0
    txt = m.group(2); sep = "." if lang == "en" else ","
    dec = len(txt.split(sep)[1]) if sep in txt else 0
    v, half = _num(txt, lang) * (-1 if m.group(1) else 1), 0.5 * 10 ** -dec
    if m.group(3): v, half = v / 100, half / 100
    return v, half


def verify(html, lang):
    """Every 'a = b' in the calc blocks of html, where a holds arithmetic: does a evaluate to b? Returns the lines that fail.
    A label that ends in ': ' at the start of a line is dropped first."""
    bad = []
    for blk in re.findall(r'<div class="calc">(.*?)</div>', html, re.S):
        for line in blk.split("\n"):
            parts = line.split("=")
            if ": " in parts[0]: parts[0] = parts[0].rsplit(": ", 1)[1]
            for a, b in zip(parts, parts[1:]):
                e = _expr(a, lang)
                if e is None or not re.search(r"[*/+\-]", e.lstrip("-")): continue
                want, half = _first(b, lang)
                if want is None: continue
                try: got = eval(e, {"__builtins__": {}})
                except Exception: bad.append("cannot read: " + line.strip()); continue
                if abs(got - want) > half + 0.006 * abs(want) + 1e-9:
                    bad.append("%s  (left gives %.4g)" % (line.strip(), got))
    return bad
