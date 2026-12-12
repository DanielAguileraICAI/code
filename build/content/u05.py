"""Unit 5: the numbers behind a strategy answer (from the author's consulting frameworks): profit tree, break-even, DOL, NPV,
unit economics and the KPIs in the exhibits. Every number in this module was checked with a short script."""
import math
from svg import Svg, C, text_width


def _m(v, dec=0, sign=False):
    """Number in English style with a real minus sign: -2250 -> '−2,250'."""
    t = ("{:,.%df}" % dec).format(abs(v))
    return ("−" if v < 0 else ("+" if sign and v > 0 else "")) + t


def _calc(s, x, y, w, rows, rh=40, tone="blue", size=10.5, start=1):
    """Numbered calculation rows: (heading, formula with **result**). Raises if a line would not fit."""
    for i, (h, f) in enumerate(rows):
        yy = y + i * rh
        if i:
            s.line(x, yy - 6, x + w, yy - 6, color="light", sw=1)
        s.circle(x + 9, yy + 8, 9, tone="solid_" + tone, text=str(start + i), size=10, bold=True)
        s.text(x + 25, yy + 12, h, size=size, bold=True, color=tone, anchor="start")
        s.text(x + 25, yy + 28, f, size=size, anchor="start")
        for t in (h, f):
            if text_width(t, size, True) > w - 28:
                raise ValueError("calc row too wide: " + t)
    return y + len(rows) * rh


def _bridge(s, x, base, k, items, step=48, bw=32, size=10, dec=0):
    """Waterfall: items = (label, value, 'tot' | 'delta'). Totals in blue, rises green, falls red."""
    level = 0
    for i, (lab, v, kind) in enumerate(items):
        bx = x + i * step
        if kind == "tot":
            a, b, c, txt = 0, v, "blue", _m(v, dec)
        else:
            a, b, c, txt = level, level + v, ("green" if v > 0 else "red"), _m(v, dec, True)
        level = b
        top, bot = base - max(a, b) * k, base - min(a, b) * k
        s.rect(bx, top, bw, max(bot - top, 1), fill=c, stroke=c, rx=2, opacity=0.85)
        s.text(bx + bw / 2, top - 5, txt, size=size, bold=True, color="fg" if kind == "tot" else c)
        s.text(bx + bw / 2, base + 14, lab, size=size - 0.5, color="muted")
        if i < len(items) - 1:
            s.line(bx + bw, base - level * k, bx + step, base - level * k, color="muted", sw=1, dash="2 2")
    s.line(x - 6, base, x + (len(items) - 1) * step + bw + 6, base, color="muted")

N = 5
TITLE = "The numbers: profit tree, break-even and NPV"
SHORT = "The numbers"

INTRO = [
    "The course uses numbers without teaching them: a case gives a results table, a cost structure or an investment, and expects you to turn "
    "it into an argument. This unit gathers the finance and case-interview tools of your consulting framework (the “Rentabilidad” branch: "
    "revenue = customers × frequency × spend per customer, fixed against variable costs, the degree of operating leverage, the value chain "
    "with OEE) and shows how each one feeds a strategy answer.",
    "Six tools: the profit tree to find where profit is lost; break-even to judge a cost structure, a new store or a price cut; operating "
    "leverage (DOL) to read risk; payback, NPV and IRR to decide on an investment; unit economics (CAC, LTV, churn) for subscription and "
    "platform businesses; and the margins and returns (EBITDA, ROE, ROI, plus OEE in a plant) that the exhibits are full of.",
    "Rule for the exam: every number ends in a “so…”. “Break-even is 133,333 visits” is arithmetic; “break-even is 365 visits a day and the "
    "store expects 450, so it can lose 19% of its traffic before it loses money” is strategy.",
]

KEYWORDS = [
    ("Contribution margin (margen de contribución)", "price minus variable cost per unit: what each extra sale adds to cover fixed costs."),
    ("Break-even point (punto muerto)", "the volume at which revenue equals total cost: fixed costs / unit contribution."),
    ("Degree of operating leverage (grado de apalancamiento operativo)", "contribution / EBIT: the % change in EBIT for each 1% change in sales."),
    ("NPV (VAN)", "present value of future cash flows at the cost of capital, minus the investment; positive creates value."),
    ("IRR (TIR)", "the discount rate at which NPV is zero; compare it with the cost of capital."),
    ("LTV / CAC", "the margin a customer brings over their life against what it cost to win them; aim above 3."),
    ("EBITDA", "operating profit before depreciation and amortisation; a rough measure of operating cash generation."),
    ("ROE (rentabilidad financiera)", "net income / equity; DuPont splits it into net margin × asset turnover × leverage."),
]

SM_BIG = dict(
    title="The formulas to have ready in the exam",
    sm=[
        "<b>Revenue</b> = customers × purchase frequency × average ticket; <b>profit</b> = revenue − fixed costs − variable costs.",
        "<b>Break-even units</b> = fixed costs / (price − variable cost); in revenue = fixed costs / contribution ratio; "
        "<b>margin of safety</b> = (expected − break-even) / expected.",
        "<b>DOL</b> = contribution / EBIT = %ΔEBIT / %Δsales; EBIT turns negative if sales fall more than 1 / DOL.",
        "<b>NPV</b> = Σ CF<sub>t</sub> / (1 + r)<sup>t</sup> − I<sub>0</sub>; <b>IRR</b>: the r that makes NPV = 0; <b>payback</b>: years until "
        "cumulative cash turns positive.",
        "<b>LTV</b> = monthly margin per customer / monthly churn; <b>LTV / CAC</b> above 3; <b>CAC payback</b> = CAC / monthly margin.",
        "<b>ROE</b> = net margin × asset turnover × assets / equity; <b>OEE</b> = availability × performance × quality.",
    ],
    rule="Every number ends in “so…”: what it means for the decision.",
)


# ------------------------------------------------------------------ 5.1 profit tree
def fig_profit_tree():
    s = Svg(640, 334, "Profit tree of Café Brisa, 2025 to 2026: profit splits into revenue and costs; revenue into customers, visits per customer and ticket; "
                      "costs into variable and fixed. Only visits per customer moved. On the right, the levers for each leaf.")
    s.text(387, 16, "2025 → 2026", size=11, color="muted", bold=True)
    s.text(559, 16, "Levers (your framework)", size=11, color="muted", bold=True)
    # nodes
    s.box(10, 147, 116, 60, "€3.6m → €2.0m\n= revenue − costs", title="Profit", tone="orange", size=10.5, title_size=12)
    s.box(148, 71, 140, 66, "€29.3m → €27.0m\n= customers × visits × ticket", title="Revenue", tone="orange", size=10, title_size=11.5)
    s.box(148, 221, 140, 58, "€25.7m → €25.0m\n= variable + fixed", title="Costs", tone="grey", size=10, title_size=11.5)
    leaves = [
        (54, "Customers", "250k → 250k", "white", "new segments, channels, more stores, conversion rate"),
        (104, "Visits per customer", "26 → 24 a year (−8%)", "red", "loyalty scheme, subscription, seasonal products"),
        (154, "Average ticket", "€4.50 → €4.50", "white", "cross-selling, up-selling, bundles, premium range"),
        (224, "Variable costs", "€1.35 a visit: €8.8m → €8.1m", "white", "purchasing, waste, packaging, card fees"),
        (276, "Fixed costs", "rent, staff, overheads: €16.9m → €16.9m", "white", "rent, staffing to traffic, shared services"),
    ]
    for mid, t, b, tone, lev in leaves:
        s.box(312, mid - 22, 150, 44, b, title=t, tone=tone, size=10, title_size=10.5)
        hot = tone == "red"
        s.arrow(463, mid, 485, mid, color="orange" if hot else "muted", sw=1.3)
        s.box(486, mid - 22, 146, 44, lev, tone="none", size=10, align="start", pad=2, color=C["orange"] if hot else C["muted"])
    # connectors
    s.line(126, 177, 137, 177, color="muted")
    s.line(137, 104, 137, 250, color="muted")
    s.line(137, 104, 148, 104, color="muted")
    s.line(137, 250, 148, 250, color="muted")
    s.line(288, 104, 300, 104, color="muted")
    s.line(300, 54, 300, 154, color="muted")
    for m in (54, 104, 154):
        s.line(300, m, 312, m, color="muted")
    s.line(288, 250, 300, 250, color="muted")
    s.line(300, 224, 300, 276, color="muted")
    for m in (224, 276):
        s.line(300, m, 312, m, color="muted")
    s.text(320, 322, "0.5m fewer visits × €3.15 contribution (€4.50 − €1.35) = −€1.6m: the whole drop in profit",
           size=10.5, color="orange", bold=True)
    return s.render()


def mini_profit_tree():
    s = Svg(200, 110, "Profit splits into revenue (customers times visits times ticket) and costs (fixed plus variable).")
    s.box(72, 4, 56, 20, "Profit", tone="solid_dark", size=10, bold=True, rx=5, pad=2)
    s.line(100, 24, 58, 36, color="muted")
    s.line(100, 24, 158, 36, color="muted")
    s.box(10, 36, 96, 20, "Revenue", tone="blue", size=10, bold=True, rx=5, pad=2)
    s.box(124, 36, 70, 20, "Costs", tone="grey", size=10, bold=True, rx=5, pad=2)
    for x, t in [(2, "cust."), (42, "visits"), (82, "ticket")]:
        s.box(x, 66, 30, 20, t, tone="white", size=9, rx=4, pad=1)
    s.text(37, 80, "×", size=10, bold=True)
    s.text(77, 80, "×", size=10, bold=True)
    s.box(122, 66, 32, 20, "fixed", tone="white", size=9, rx=4, pad=1)
    s.text(159, 80, "+", size=10, bold=True)
    s.box(164, 66, 32, 20, "var.", tone="white", size=9, rx=4, pad=1)
    s.line(57, 56, 57, 65, color="muted")
    s.line(159, 56, 159, 62, color="muted")
    s.text(100, 104, "follow the branch that moved", size=9.5, color="orange", bold=True)
    return s.render()


# ------------------------------------------------------------------ 5.2 break-even
def fig_breakeven():
    s = Svg(640, 352, "Break-even chart for a new store: fixed costs of 420 thousand euros, revenue and total cost lines crossing at 365 visits a day "
                      "(600 thousand euros), profit area to the right, and the expected 450 visits a day with 97 thousand euros of profit.")
    X0, X1, Y0, Y1 = 70, 410, 290, 40
    qx = lambda q: X0 + q * (X1 - X0) / 600
    vy = lambda v: Y0 - v * (Y0 - Y1) / 1000
    rev = lambda q: q * 365 * 4.5 / 1000
    tc = lambda q: 420 + q * 365 * 1.35 / 1000
    be = 420000 / 3.15 / 365
    # areas
    s.polygon([(qx(0), vy(0)), (qx(0), vy(420)), (qx(be), vy(rev(be)))], fill="red_s", stroke="none", sw=0)
    s.polygon([(qx(be), vy(rev(be))), (qx(600), vy(rev(600))), (qx(600), vy(tc(600)))], fill="green_s", stroke="none", sw=0)
    # grid and axes
    for v in (250, 500, 750, 1000):
        s.line(X0, vy(v), X1, vy(v), color="light", sw=1)
    s.line(X0, Y0, X1, Y0, color="muted")
    s.line(X0, Y1, X0, Y0, color="muted")
    for q in (0, 150, 300, 450, 600):
        s.text(qx(q), Y0 + 14, "%d" % q, size=10, color="muted")
    for v, t in [(0, "0"), (250, "250"), (500, "500"), (750, "750"), (1000, "1,000")]:
        s.text(X0 - 6, vy(v) + 4, t, size=10, color="muted", anchor="end")
    s.text((X0 + X1) / 2, 346, "Visits per day", size=10.5, bold=True)
    s.vtext(24, 165, "€k a year", size=10.5)
    # lines
    s.line(qx(0), vy(420), qx(600), vy(420), color="blue", sw=1.4, dash="6 4")
    s.line(qx(0), vy(tc(0)), qx(600), vy(tc(600)), color="red", sw=2)
    s.line(qx(0), vy(0), qx(600), vy(rev(600)), color="green", sw=2)
    s.text(X1 - 4, vy(rev(600)) - 8, "Revenue: €4.50 a visit", size=10.5, color="green", bold=True, anchor="end")
    s.text(X1 - 4, vy(tc(600)) + 28, "Total cost", size=10.5, color="red", bold=True, anchor="end")
    s.text(X1 - 4, vy(420) + 16, "Fixed €420k", size=10.5, color="blue", bold=True, anchor="end")
    s.text(qx(70), vy(300) + 4, "loss", size=10.5, color="red", bold=True)
    # break-even point
    bx, by_ = qx(be), vy(rev(be))
    s.circle(bx, by_, 5, tone="solid_dark")
    s.text(bx - 10, by_ - 26, "Break-even", size=10.5, bold=True, anchor="end")
    s.text(bx - 10, by_ - 13, "365 a day; €600k", size=10.5, anchor="end")
    # expected volume
    ex = qx(450)
    s.line(ex, Y0, ex, vy(rev(450)), color="fg", sw=1, dash="3 3")
    s.arrow(ex, vy(tc(450)) - 1, ex, vy(rev(450)) + 1, color="green", head="both", sw=1.6)
    s.text(ex + 6, vy(rev(450)) + 16, "€97k", size=10.5, color="green", bold=True, anchor="start")
    # margin of safety
    s.arrow(bx, Y0 + 24, ex, Y0 + 24, color="fg", head="both", sw=1.2)
    s.text((bx + ex) / 2, Y0 + 38, "margin of safety 19%", size=10, bold=True)
    # right panel
    RX, RW = 432, 198
    s.box(RX, 34, RW, 48, "€4.50 − €1.35 = **€3.15** a visit (70% of the ticket)", title="Contribution", tone="blue", size=10.5, title_size=11)
    s.box(RX, 92, RW, 62, "€420k / €3.15 = 133,333 visits a year = **365 a day**", title="Break-even volume", tone="blue", size=10.5, title_size=11)
    s.box(RX, 164, RW, 48, "€420k / 0.70 = **€600k**", title="Break-even revenue", tone="blue", size=10.5, title_size=11)
    s.box(RX, 222, RW, 76, "(164,250 − 133,333) × €3.15 = **€97k** profit; margin of safety (450 − 365) / 450 = **19%**",
          title="Expected: 450 visits a day", tone="green", size=10.5, title_size=11)
    return s.render()


def mini_breakeven():
    s = Svg(200, 110, "One visit's ticket of 4.50 euros split into 1.35 of variable cost and 3.15 of contribution; 420 thousand of fixed costs divided by 3.15 gives 133 thousand visits.")
    s.text(100, 12, "one visit = €4.50", size=9.5, bold=True)
    s.rect(10, 18, 54, 24, fill="red_s", stroke="red", rx=3)
    s.text(37, 34, "var. 1.35", size=9, color="red", bold=True)
    s.rect(64, 18, 126, 24, fill="green_s", stroke="green", rx=3)
    s.text(127, 34, "contribution €3.15", size=9, color="green", bold=True)
    s.text(100, 66, "€420k fixed ÷ €3.15", size=10)
    s.text(100, 86, "= 133k visits", size=10.5, bold=True)
    s.text(100, 102, "365 a day to break even", size=9.5, color="muted")
    return s.render()


# ------------------------------------------------------------------ 5.3 operating leverage
def fig_dol():
    s = Svg(640, 322, "Two firms with sales of 100 and EBIT of 10: A has fixed costs of 60 and DOL 7, B has fixed costs of 20 and DOL 3; "
                      "a chart shows EBIT as sales move from minus 20 to plus 20 percent.")
    s.text(140, 18, "Cost structure (sales = 100)", size=11.5, bold=True)
    base = 250
    for x, name, vc, fc, dol in [(50, "A: fixed-heavy", 30, 60, "DOL = 70 / 10 = 7"), (170, "B: variable-heavy", 70, 20, "DOL = 30 / 10 = 3")]:
        y = base
        for v, lab, f, st in [(vc, "variable %d" % vc, "orange_s", "orange"), (fc, "fixed %d" % fc, "blue_s", "blue"), (10, "EBIT 10", "green", "green")]:
            h = v * 2
            s.rect(x, y - h, 70, h, fill=f, stroke=st, rx=0, sw=1.2)
            s.text(x + 35, y - h / 2 + 4, lab, size=10, bold=True, color="white" if f == "green" else "fg")
            y -= h
        s.text(x + 35, base + 16, name, size=10.5, color="muted")
        s.text(x + 35, base + 32, dol, size=10.5, bold=True)
    # chart
    X0, X1, Y0, Y1 = 320, 620, 270, 56
    sx = lambda p: X0 + (p + 20) / 40 * (X1 - X0)
    ey = lambda e: Y0 - (e + 6) / 32 * (Y0 - Y1)
    s.text((X0 + X1) / 2, 18, "DOL = contribution / EBIT = %ΔEBIT / %Δsales", size=11.5, bold=True)
    for x, c, t in [(X0 + 40, "blue", "A: DOL 7"), (X0 + 170, "orange", "B: DOL 3")]:
        s.line(x, 37, x + 22, 37, color=c, sw=2.4)
        s.text(x + 28, 41, t, size=10.5, color=c, bold=True, anchor="start")
    for e in (0, 10, 20):
        s.line(X0, ey(e), X1, ey(e), color="light" if e else "muted", sw=1, dash=False if e else "4 3")
        s.text(X0 - 6, ey(e) + 4, "%d" % e, size=10, color="muted", anchor="end")
    s.line(X0, Y0, X1, Y0, color="muted")
    s.line(X0, Y1, X0, Y0, color="muted")
    for p in (-20, -10, 0, 10, 20):
        s.text(sx(p), Y0 + 14, ("%+d%%" % p) if p else "0", size=10, color="muted")
    s.text((X0 + X1) / 2, Y0 + 32, "Change in sales", size=10.5, bold=True)
    s.vtext(292, 163, "EBIT (€m)", size=10.5)
    ea = lambda p: 10 + 70 * p / 100
    eb = lambda p: 10 + 30 * p / 100
    s.line(sx(-20), ey(ea(-20)), sx(20), ey(ea(20)), color="blue", sw=2.2)
    s.line(sx(-20), ey(eb(-20)), sx(20), ey(eb(20)), color="orange", sw=2.2)
    for p in (-10, 10):
        s.circle(sx(p), ey(ea(p)), 3.5, tone="solid_blue")
        s.circle(sx(p), ey(eb(p)), 3.5, tone="solid_orange")
    s.text(478, 200, "+10% sales: A +70%, B +30%", size=10, anchor="start", bold=True)
    s.text(478, 215, "−10% sales: A −70%, B −30%", size=10, anchor="start", bold=True)
    zx = sx(-100 / 7)
    s.circle(zx, ey(0), 4, tone="solid_red")
    s.text(zx + 9, ey(0) + 16, "A's EBIT hits 0 after a 14% fall;", size=10, color="red", bold=True, anchor="start")
    s.text(zx + 9, ey(0) + 29, "B's only after a 33% fall", size=10, color="red", bold=True, anchor="start")
    return s.render()


def mini_dol():
    s = Svg(200, 110, "A lever on a fulcrum near the left end: a small push on sales moves EBIT a lot at the long end.")
    x1, y1, x2, y2 = 14, 76, 188, 36
    fx = 50
    fy = y1 + (y2 - y1) * (fx - x1) / (x2 - x1)
    s.line(x1, y1, x2, y2, color="fg", sw=3)
    s.polygon([(fx - 9, fy + 16), (fx + 9, fy + 16), (fx, fy + 1)], fill="blue", stroke="blue")
    s.arrow(22, 50, 22, 68, color="orange", sw=2)
    s.text(8, 44, "sales −1%", size=9.5, color="orange", bold=True, anchor="start")
    s.arrow(180, 30, 180, 4, color="red", sw=2.4)
    s.text(172, 22, "EBIT ±7%", size=9.5, color="red", bold=True, anchor="end")
    s.text(fx, fy + 28, "fixed costs", size=9, color="blue", bold=True)
    s.text(140, 92, "long lever =", size=9.5, color="fg")
    s.text(140, 105, "high DOL", size=9.5, color="fg", bold=True)
    return s.render()


# ------------------------------------------------------------------ 5.4 payback, NPV, IRR
CF = [-10, 3, 3.5, 4, 4, 4]


def npv(r):
    return sum(c / (1 + r) ** t for t, c in enumerate(CF))


def fig_npv():
    s = Svg(640, 330, "Left: cash flows of a 10 million euro investment, their present value at 10 percent and cumulative cash crossing zero at 2.9 years. "
                      "Right: NPV against the discount rate, 3.8 million at 10 percent and zero at the IRR of about 23 percent.")
    Z, K = 170, 12

    def cy(v):
        return Z - v * K

    xs = [78 + i * 50 for i in range(6)]
    s.line(52, Z, 352, Z, color="muted")
    for v in (-10, -5, 5, 10):
        s.text(46, cy(v) + 4, "%d" % v, size=10, color="muted", anchor="end")
    s.text(46, Z + 4, "0", size=10, color="muted", anchor="end")
    s.vtext(16, 170, "€m", size=10.5)
    s.text(46, 317, "today:", size=9.5, color="blue", anchor="end")
    for i, c in enumerate(CF):
        pv = c / 1.1 ** i
        x = xs[i]
        if i == 0:
            s.rect(x - 12, Z, 24, -c * K, fill="red", stroke="red", rx=2, opacity=0.85)
            s.text(x, Z + 16, "−10", size=10, bold=True, color="white")
        else:
            s.rect(x - 19, cy(c), 18, c * K, fill="blue", stroke="blue", rx=2, opacity=0.85)
            s.rect(x + 1, cy(pv), 18, pv * K, fill="blue_s", stroke="blue", rx=2, dash="3 2")
            s.text(x - 10, cy(c) + 12, ("%.1f" % c), size=9, bold=True, color="white")
        s.text(x, 302, "year %d" % i, size=10, color="muted")
        s.text(x, 317, "−10" if i == 0 else "%.2f" % pv, size=9.5, color="blue")
    cum, pts = 0, []
    for i, c in enumerate(CF):
        cum += c
        pts.append((xs[i] + 25, cy(cum)))
    s.path("M" + " L".join("%.1f,%.1f" % p for p in pts), color="white", sw=6)
    s.path("M" + " L".join("%.1f,%.1f" % p for p in pts), color="orange", sw=2)
    for x, y in pts:
        s.circle(x, y, 3.2, tone="solid_orange")
    s.text(pts[5][0] - 8, pts[5][1] - 4, "cumulative +8.5", size=10, color="orange", bold=True, anchor="end")
    pbx = xs[2] + 25 + 0.875 * 50
    s.circle(pbx, Z, 4.5, tone="solid_dark")
    s.arrow(pbx + 40, Z + 46, pbx + 5, Z + 5, color="fg", sw=1.2)
    s.text(pbx + 42, Z + 60, "payback 2.9 years", size=10.5, bold=True, anchor="start")
    s.legend(56, 22, [("solid_blue", "cash flow"), ("blue", "value today at 10%"), ("orange", "cumulative")], size=10)
    # NPV profile
    X0, X1, Y0, Y1 = 412, 622, 290, 50
    rx = lambda r: X0 + r / 0.30 * (X1 - X0)
    ny = lambda v: Y0 - (v + 3) / 12 * (Y0 - Y1)
    s.text((X0 + X1) / 2, 22, "NPV against the discount rate", size=11.5, bold=True)
    s.line(X0, Y0, X1, Y0, color="muted")
    s.line(X0, Y1, X0, Y0, color="muted")
    s.line(X0, ny(0), X1, ny(0), color="muted", dash="4 3")
    for v in (0, 4, 8):
        s.text(X0 - 6, ny(v) + 4, "%d" % v, size=10, color="muted", anchor="end")
    for r in (0, 0.1, 0.2, 0.3):
        s.text(rx(r), Y0 + 14, "%d%%" % round(r * 100), size=10, color="muted")
    s.text((X0 + X1) / 2, 322, "Discount rate", size=10.5, bold=True)
    pts = [(rx(k / 100), ny(npv(k / 100))) for k in range(0, 31)]
    s.path("M" + " L".join("%.1f,%.1f" % p for p in pts), color="blue", sw=2.2)
    p10 = (rx(0.10), ny(npv(0.10)))
    s.circle(p10[0], p10[1], 4.5, tone="solid_green")
    s.text(p10[0] + 8, p10[1] - 8, "NPV €3.8m at 10%", size=10.5, color="green", bold=True, anchor="start")
    s.line(p10[0], p10[1] + 5, p10[0], ny(0), color="green", sw=1, dash="3 3")
    irr = 0.2332
    s.circle(rx(irr), ny(0), 4.5, tone="solid_red")
    s.text(rx(irr) - 4, ny(0) + 20, "IRR ≈ 23%", size=10.5, color="red", bold=True, anchor="middle")
    return s.render()


def mini_npv():
    s = Svg(200, 110, "Five coins shrinking over five years: one euro later is worth less today at a 10 percent discount rate.")
    vals = [1 / 1.1 ** t for t in range(5)]
    x = 20
    for t, v in enumerate(vals):
        r = 17 * v
        s.circle(x, 52, r, tone="blue" if t else "solid_blue", text="%.2f" % v, size=9, bold=True)
        s.text(x, 86, "today" if t == 0 else "yr %d" % t, size=9, color="muted")
        x += 2 * r + 9 if t < 4 else 0
    s.text(100, 14, "€1 later is worth less today", size=9.5, bold=True)
    s.text(100, 104, "÷ (1 + 10%) each year", size=9.5, color="blue", bold=True)
    return s.render()


# ------------------------------------------------------------------ 5.5 unit economics
def fig_unit_economics():
    s = Svg(640, 316, "Left: a cohort of 1,000 subscribers decaying at 5 percent a month; the area under the curve is 20 months of average life. "
                      "Right: monthly margin times life gives an LTV of 360 euros against a CAC of 120.")
    X0, X1, Y0, Y1 = 60, 330, 270, 60
    tx = lambda t: X0 + t * (X1 - X0) / 36
    ny = lambda n: Y0 - n * (Y0 - Y1) / 1000
    pts = [(tx(t), ny(1000 * 0.95 ** t)) for t in range(37)]
    s.polygon(pts + [(tx(36), Y0), (tx(0), Y0)], fill="blue_s", stroke="none", sw=0)
    s.path("M" + " L".join("%.1f,%.1f" % p for p in pts), color="blue", sw=2.2)
    s.line(X0, Y0, X1, Y0, color="muted")
    s.line(X0, Y1, X0, Y0, color="muted")
    for t in (0, 12, 24, 36):
        s.text(tx(t), Y0 + 14, "%d" % t, size=10, color="muted")
    for n, lab in [(0, "0"), (500, "500"), (1000, "1,000")]:
        s.text(X0 - 6, ny(n) + 4, lab, size=10, color="muted", anchor="end")
    s.text((X0 + X1) / 2, 302, "Months since joining", size=10.5, bold=True)
    s.vtext(20, 165, "Customers still active", size=10.5)
    s.text((X0 + X1) / 2, 30, "Cohort of 1,000 customers, churn 5% a month", size=11, bold=True)
    for t, lab, dy in [(12, "540 left after a year", -10), (24, "292 after\ntwo years", -22)]:
        x, y = tx(t), ny(1000 * 0.95 ** t)
        s.circle(x, y, 3.5, tone="solid_blue")
        s.text(x + 5, y + dy, lab, size=10, bold=True, anchor="start")
    s.text(72, 236, "area under the curve = average life", size=10, color="blue", bold=True, anchor="start")
    s.text(72, 251, "= 1 / 5% = 20 months", size=10, color="blue", bold=True, anchor="start")
    # right panel
    s.box(372, 22, 124, 48, "€30 × 60% = **€18**", title="Monthly margin", tone="blue", size=10.5, title_size=11)
    s.box(506, 22, 124, 48, "1 / 5% = **20 months**", title="Average life", tone="blue", size=10.5, title_size=11)
    s.arrow(440, 71, 440, 93, color="blue", sw=1.4)
    s.arrow(562, 71, 562, 93, color="blue", sw=1.4)
    s.text(501, 87, "×", size=13, bold=True, color="blue")
    s.box(410, 94, 182, 44, "€18 × 20 = **€360**", title="Lifetime value (LTV)", tone="green", size=10.5, title_size=11)
    for i, (lab, v, c) in enumerate([("CAC", 120, "red"), ("LTV", 360, "green")]):
        y = 154 + i * 26
        s.text(410, y + 13, lab, size=10.5, bold=True, anchor="end")
        s.rect(416, y, v * 0.5, 18, fill=c, stroke=c, rx=3, opacity=0.85)
        s.text(416 + v * 0.5 + 5, y + 13, "€%d" % v, size=10.5, bold=True, anchor="start")
    s.text(372, 222, "LTV / CAC = 360 / 120 = **3.0**", size=10.5, anchor="start")
    s.text(372, 240, "CAC paid back in 120 / 18 = **6.7 months**", size=10.5, anchor="start")
    s.box(372, 252, 258, 46, "If churn falls to 4%: life 25 months, LTV €450, LTV / CAC = **3.75**", tone="green", size=10.5)
    return s.render()


def mini_unit_economics():
    s = Svg(200, 110, "A leaky bucket: acquisition pours customers in at a cost, churn leaks them out at the bottom.")
    s.polygon([(62, 30), (138, 30), (128, 92), (72, 92)], fill="white", stroke="fg", sw=1.6)
    s.polygon([(66, 52), (134, 52), (128, 92), (72, 92)], fill="blue_s", stroke="none", sw=0)
    s.arrow(30, 8, 86, 29, color="green", sw=1.6, curve=-12)
    s.text(4, 18, "CAC", size=10, color="green", bold=True, anchor="start")
    s.arrow(118, 93, 150, 106, color="red", sw=1.6)
    s.text(154, 100, "churn", size=10, color="red", bold=True, anchor="start")
    s.text(100, 76, "LTV", size=10, color="blue", bold=True)
    s.text(168, 40, "LTV / CAC", size=9.5, bold=True)
    s.text(168, 54, "> 3", size=10, bold=True, color="green")
    return s.render()


# ------------------------------------------------------------------ 5.6 KPIs
WF = [  # label, start, end, kind
    ("Revenue", 0, 500, "tot"), ("COGS", 500, 200, "neg"), ("Gross\nprofit", 0, 200, "tot"), ("Opex", 200, 75, "neg"),
    ("EBITDA", 0, 75, "tot"), ("D&A", 75, 50, "neg"), ("EBIT", 0, 50, "tot"), ("Interest\n+ tax", 50, 30, "neg"), ("Net\nincome", 0, 30, "tot"),
]


def fig_kpis():
    s = Svg(640, 340, "P&L waterfall from 500 of revenue to 30 of net income with gross, EBITDA, EBIT and net margins; DuPont tree for a 15 percent ROE.")
    base, k, X0, step, bw = 268, 0.44, 40, 42, 30
    y = lambda v: base - v * k
    s.text(215, 18, "P&L of a fictional manufacturer (€m)", size=11.5, bold=True)
    margins = {"Gross\nprofit": "40%", "EBITDA": "15%", "EBIT": "10%", "Net\nincome": "6%"}
    for i, (lab, a, b, kind) in enumerate(WF):
        x = X0 + i * step
        top, bot = y(max(a, b)), y(min(a, b))
        f, st = ("blue", "blue") if kind == "tot" else ("red_s", "red")
        s.rect(x, top, bw, bot - top, fill=f, stroke=st, rx=2, opacity=0.85 if kind == "tot" else None)
        val = ("%d" % b) if kind == "tot" else ("−%d" % (a - b))
        s.text(x + bw / 2, top - 5, val, size=10, bold=True, color="fg" if kind == "tot" else "red")
        s.text(x + bw / 2, base + 14, lab, size=9.5, color="muted")
        if i < len(WF) - 1:
            lvl = b
            s.line(x + bw, y(lvl), x + step, y(lvl), color="muted", sw=1, dash="2 2")
        if lab in margins:
            s.text(x + bw / 2, 320, margins[lab], size=10.5, bold=True, color="green")
    s.line(X0 - 4, base, X0 + 8 * step + bw + 4, base, color="muted")
    s.text(X0 + bw / 2, 320, "margin", size=10, color="green", italic=True)
    s.text(215, 336, "each subtotal / revenue", size=9.5, color="muted", italic=True)
    # DuPont
    s.box(470, 28, 120, 46, "30 / 200 of equity", title="ROE 15%", tone="solid_blue", size=10, title_size=12)
    subs = [(430, "Net margin", "6%\n30 / 500"), (501, "Asset turnover", "1.25×\n500 / 400"), (572, "Leverage", "2.0×\n400 / 200")]
    for x, t, b in subs:
        s.line(530, 74, x + 29, 108, color="muted")
        s.box(x, 108, 58, 74, b, title=t, tone="blue", size=10, title_size=10, pad=3)
    s.text(494.5, 150, "×", size=13, bold=True)
    s.text(565.5, 150, "×", size=13, bold=True)
    s.box(430, 194, 200, 36, "ROA (rentabilidad económica) = 30 / 400 = **7.5%**", tone="grey", size=10)
    s.box(430, 238, 200, 44, "ROI of a project = (gain − cost) / cost: (€13m − €10m) / €10m = **30%**", tone="grey", size=10)
    s.box(430, 290, 200, 40, "Valued at 8 × EBITDA = 8 × 75 = **€600m**", tone="grey", size=10)
    return s.render()


def fig2_kpis():
    s = Svg(640, 240, "OEE of one production line: planned time, then availability, performance and quality losses, leaving 73.4 percent good output.")
    s.text(320, 18, "One production line: where the theoretical output goes", size=11.5, bold=True)
    BX, BW = 168, 320
    rows = [
        ("Planned time", 1.0, 0, "grey", "100%", ""),
        ("Running", 0.90, 0.10, "blue", "× 90% availability", "breakdowns, changeovers"),
        ("At rated speed", 0.765, 0.135, "blue", "× 85% performance", "slow cycles, small stops"),
        ("Good units", 0.7344, 0.0306, "green", "73.4% = OEE", "scrap and rework"),
    ]
    for i, (lab, keep, loss, c, inside, why) in enumerate(rows):
        y = 32 + i * 40
        s.text(BX - 8, y + 19, lab, size=10.5, bold=True, anchor="end")
        if c == "grey":
            s.rect(BX, y, BW, 28, fill="light", stroke="line", rx=3)
            s.text(BX + BW / 2, y + 18, inside, size=10.5, bold=True)
            continue
        s.rect(BX, y, BW * keep, 28, fill=c, stroke=c, rx=3, opacity=0.85)
        s.rect(BX + BW * keep, y, BW * loss, 28, fill="red_s", stroke="red", rx=0, dash="3 2")
        s.text(BX + 10, y + 18, inside, size=10.5, bold=True, color="white", anchor="start")
        s.text(BX + BW + 10, y + 12, "−%s pts" % ("%.1f" % (loss * 100)).replace(".0", ""), size=10, bold=True, color="red", anchor="start")
        s.text(BX + BW + 10, y + 25, why, size=10, color="muted", anchor="start")
    s.text(320, 206, "OEE = 0.90 × 0.85 × 0.96 = 73.4%: a line rated at 1.0m units a year makes 734,000 good units.", size=10.5)
    s.text(320, 224, "At 80% OEE it would make 800,000 (+66,000, +9%) with no new capex.", size=10.5, bold=True, color="green")
    return s.render()


def mini_kpis():
    s = Svg(200, 110, "DuPont as three circles: margin times asset turnover times leverage equals ROE.")
    items = [(26, "margin", "6%"), (82, "asset\nturns", "1.25×"), (138, "lever-\nage", "2.0×")]
    for x, t, v in items:
        s.circle(x, 44, 21, tone="blue", text=t, size=9, bold=True)
        s.text(x, 84, v, size=10, bold=True, color="blue")
    s.text(54, 48, "×", size=12, bold=True)
    s.text(110, 48, "×", size=12, bold=True)
    s.text(176, 40, "=", size=12, bold=True)
    s.text(178, 58, "ROE", size=10, bold=True, color="green")
    s.text(178, 84, "15%", size=10, bold=True, color="green")
    s.text(100, 104, "which lever moved the return?", size=9.5, color="fg")
    return s.render()


# ------------------------------------------------------------------ backup slides (calculations)
def calc_profit_tree():
    s = Svg(640, 268, "Café Brisa's profit worked line by line in thousands of euros for 2025 and 2026, and a bridge from 3,575 to 2,000: "
                      "2,250 of lost revenue minus 675 of saved variable cost.")
    cols = [(272, "2025"), (338, "2026"), (404, "change")]
    s.text(20, 26, "€ thousand", size=10.5, color="muted", bold=True, anchor="start")
    for x, t in cols:
        s.text(x, 26, t, size=10.5, color="muted", bold=True, anchor="end")
    rows = [
        ("Visits (thousand)", "250k customers × 26, then × 24", 6500, 6000),
        ("Revenue", "visits × €4.50 ticket", 29250, 27000),
        ("Variable costs", "visits × €1.35", -8775, -8100),
        ("Fixed costs", "rent, staff, overheads", -16900, -16900),
        ("Profit", "revenue − variable − fixed", 3575, 2000),
    ]
    for i, (lab, f, a, b) in enumerate(rows):
        y0 = 34 + i * 34
        last = i == len(rows) - 1
        if last:
            s.rect(14, y0 + 1, 398, 32, fill="orange_s", stroke="orange", rx=4)
        elif i:
            s.line(14, y0, 412, y0, color="light", sw=1)
        s.text(20, y0 + 15, lab, size=10.5, bold=True, anchor="start", color="orange" if last else "fg")
        s.text(20, y0 + 28, f, size=9.5, color="muted", anchor="start")
        d = b - a
        for (x, _), v in zip(cols, (a, b, d)):
            s.text(x, y0 + 21, _m(v, 0, x == 404) if v else "0", size=10.5, anchor="end", bold=last or x == 404,
                   color=("red" if v < 0 else "green") if x == 404 and v else "fg")
    s.text(20, 222, "Check: −500k visits × €3.15 contribution = −€1,575k, the whole drop", size=10.5, bold=True, color="orange", anchor="start")
    s.text(20, 242, "Lever: +1 visit per customer a year = 250k × €3.15 = +€788k", size=10.5, bold=True, color="green", anchor="start")
    s.text(536, 26, "Profit bridge (€k)", size=10.5, color="muted", bold=True)
    _bridge(s, 448, 220, 150 / 3575, [("2025", 3575, "tot"), ("revenue", -2250, "delta"), ("var. cost", 675, "delta"), ("2026", 2000, "tot")],
            step=48, bw=34)
    return s.render()


def calc_gym_bridge():
    s = Svg(640, 268, "A fictional gym chain: members fell from 40,000 to 38,000 and fixed costs rose by 0.4 million; "
                      "the bridge takes profit from 4.0 to 2.76 million euros.")
    s.text(20, 22, "Which leaves moved, 2025 → 2026", size=11, bold=True, anchor="start")
    leaves = [("Members", "40,000 → 38,000", "red", "−2,000 × (€40 − €5) × 12 = **−€0.84m**"),
              ("Fee", "€40 → €40 a month", "white", "no effect"),
              ("Variable cost", "€5 → €5 a member a month", "white", "no effect"),
              ("Fixed costs", "€12.8m → €13.2m", "red", "+€0.40m of cost = **−€0.40m**")]
    for i, (t, b, tone, eff) in enumerate(leaves):
        y = 34 + i * 48
        s.box(20, y, 158, 40, b, title=t, tone=tone, size=10, title_size=10.5)
        s.text(190, y + 24, eff, size=10.5, anchor="start", color="fg" if tone == "red" else "muted")
    s.text(544, 22, "Profit bridge (€m)", size=10.5, color="muted", bold=True)
    _bridge(s, 456, 206, 150 / 4.0, [("2025", 4.0, "tot"), ("members", -0.84, "delta"), ("fixed", -0.40, "delta"), ("2026", 2.76, "tot")],
            step=48, bw=34, dec=2)
    s.text(320, 250, "Drop €1.24m = members 68% + fixed costs 32%: win members back first, then freeze fixed costs",
           size=10.5, bold=True, color="orange")
    return s.render()


def calc_price_cut():
    s = Svg(640, 292, "A 10 percent price cut at the new store: contribution falls from 3.15 to 2.70 euros a visit, break-even rises from 365 to 426 "
                      "visits a day and keeping the 97 thousand euro profit needs 525 visits a day instead of 450.")
    s.text(20, 20, "One visit: what is left to cover fixed costs", size=11, bold=True, anchor="start")
    K, X = 52, 96
    for i, (lab, p) in enumerate([("Today\n€4.50", 4.50), ("−10%\n€4.05", 4.05)]):
        y = 30 + i * 34
        s.text(20, y + 12, lab, size=10.5, bold=True, anchor="start", valign="middle")
        s.rect(X, y, 1.35 * K, 26, fill="red_s", stroke="red", rx=3)
        s.text(X + 1.35 * K / 2, y + 17, "var. €1.35", size=10, bold=True, color="red")
        cw = (p - 1.35) * K
        s.rect(X + 1.35 * K, y, cw, 26, fill="green", stroke="green", rx=3, opacity=0.85)
        s.text(X + 1.35 * K + cw / 2, y + 17, "contribution €%.2f" % (p - 1.35), size=10, bold=True, color="white")
    s.text(20, 120, "Visits a day needed", size=11, bold=True, anchor="start")
    k = 0.42
    for g, (lab, a, b) in enumerate([("Break-even", 365, 426), ("Keep €97k", 450, 525)]):
        y = 130 + g * 46
        s.text(20, y + 17, lab, size=10.5, bold=True, anchor="start", valign="middle")
        for j, (v, c) in enumerate([(a, "line"), (b, "orange")]):
            yy = y + j * 18
            s.rect(X, yy, v * k, 15, fill=C["light"] if j == 0 else C["orange"], stroke=C["line"] if j == 0 else C["orange"], rx=2,
                   opacity=None if j == 0 else 0.85)
            s.text(X + v * k + 5, yy + 12, "%d" % v, size=10, bold=True, anchor="start", color="fg" if j == 0 else "orange")
    s.legend(X, 236, [("grey", "at €4.50"), ("solid_orange", "at €4.05")], size=10)
    _calc(s, 372, 28, 258, [
        ("New contribution", "€4.05 − €1.35 = **€2.70** (was €3.15)"),
        ("New break-even", "€420k / €2.70 = 155,556 = **426 a day**"),
        ("Profit to defend", "164,250 × €3.15 − €420k = **€97k**"),
        ("Visits to keep it", "(€420k + €97k) / €2.70 = **525 a day**"),
        ("The rule", "3.15 / 2.70 − 1 = **+17%** traffic to stand still"),
    ], tone="orange", size=10.5)
    s.text(320, 278, "A 10% price cut needs 17% more visits just to keep the same profit", size=10.5, bold=True, color="orange")
    return s.render()


def calc_subsidiary():
    s = Svg(640, 300, "Profit against volume for a new subsidiary: an own plant with 3 million of fixed costs breaks even at 5,000 units, contract "
                      "assembly with 1 million breaks even at 2,500; the lines cross at 10,000 units.")
    X0, X1, Y0, Y1 = 60, 330, 250, 58
    qx = lambda q: X0 + q / 12000 * (X1 - X0)
    py = lambda v: Y0 - (v + 3.5) / 8 * (Y0 - Y1)
    s.line(X0 + 70, 22, X0 + 92, 22, color="blue", sw=2.4)
    s.text(X0 + 98, 26, "own plant: €3m fixed, €600 a unit", size=10, color="blue", bold=True, anchor="start")
    s.line(X0 + 70, 40, X0 + 92, 40, color="orange", sw=2.4)
    s.text(X0 + 98, 44, "contract: €1m fixed, €400 a unit", size=10, color="orange", bold=True, anchor="start")
    for v in (-3, 0, 3):
        s.line(X0, py(v), X1, py(v), color="muted" if v == 0 else "light", sw=1, dash="4 3" if v == 0 else False)
        s.text(X0 - 6, py(v) + 4, ("%+d" % v) if v else "0", size=10, color="muted", anchor="end")
    s.line(X0, Y0, X1, Y0, color="muted")
    s.line(X0, Y1, X0, Y0, color="muted")
    s.vtext(24, (Y0 + Y1) / 2, "profit (€m a year)", size=10.5)
    s.line(qx(0), py(-3), qx(12000), py(4.2), color="blue", sw=2.2)
    s.line(qx(0), py(-1), qx(12000), py(3.8), color="orange", sw=2.2)
    for q, lab, sh in [(2500, "2,500", "12.5%"), (5000, "5,000", "25%"), (10000, "10,000", "50%")]:
        v = 0 if q < 10000 else 3
        s.line(qx(q), py(v) + 5, qx(q), Y0, color="fg", sw=1, dash="3 3")
        s.circle(qx(q), py(v), 4.5, tone="solid_dark" if q < 10000 else "solid_green")
        s.text(qx(q), Y0 + 14, lab, size=10, bold=True)
        s.text(qx(q), Y0 + 27, sh, size=9.5, color="muted")
    s.text(X0 - 6, Y0 + 27, "share", size=9.5, color="muted", anchor="end")
    s.text(qx(10000) - 8, py(3) - 12, "same profit: €3m", size=10, bold=True, color="green", anchor="end")
    s.text((X0 + X1) / 2, 294, "Units a year (local market: 20,000)", size=10.5, bold=True)
    _calc(s, 356, 26, 274, [
        ("Own plant", "€3m / €600 = **5,000 units**: 25% share"),
        ("Contract assembly", "€1m / €400 = **2,500 units**: 12.5% share"),
        ("Where the lines cross", "600Q − 3m = 400Q − 1m → **Q = 10,000**"),
        ("Decision", "contract first; own plant only above **10,000**"),
    ], size=10.5)
    s.box(356, 196, 274, 62, "The assembler's €200 a unit turns €2m of fixed cost into variable cost: a lower DOL (5.3.1) while volume is unknown.",
          tone="grey", size=10)
    return s.render()


def calc_hotel():
    s = Svg(640, 284, "Hotel P&L before and after a 12 percent fall in sales: contribution 40, EBIT 8 and DOL 5; after the fall EBIT is 3.2 million, "
                      "60 percent lower.")
    s.text(150, 20, "Hotel P&L (€m)", size=11, bold=True)
    base, k = 236, 3.9
    for x, sales, var, lab in [(46, 50, 10, "before\nsales 50"), (186, 44, 8.8, "sales −12%\nsales 44")]:
        y = base
        ebit = sales - var - 32
        for v, t, f, st in [(var, "variable %g" % var, "orange_s", "orange"), (32, "fixed 32", "blue_s", "blue"), (ebit, "EBIT %g" % ebit, "green", "green")]:
            h = v * k
            s.rect(x, y - h, 62, h, fill=f, stroke=st, rx=0, opacity=0.85 if f == "green" else None)
            s.text(x + 70, y - h / 2 + 4, t, size=10, bold=True, anchor="start", color="green" if f == "green" else "fg")
            y -= h
        s.text(x + 31, base + 14, lab, size=10, color="muted")
    _calc(s, 350, 26, 280, [
        ("Contribution and EBIT", "50 − 10 = 40; 40 − 32 = **€8m** EBIT"),
        ("Operating leverage", "DOL = 40 / 8 = **5**"),
        ("Sales fall 12%", "EBIT moves 5 × −12% = **−60%**"),
        ("Check with the P&L", "44 − 8.8 − 32 = **€3.2m** (8 × 0.4)"),
        ("Cushion", "EBIT reaches 0 after a fall of 1 / 5 = **20%**"),
    ], tone="blue")
    s.box(350, 230, 280, 40, "So: protect volume and turn some fixed costs into variable ones", tone="green", size=10.5)
    return s.render()


def calc_dol_curve():
    s = Svg(640, 284, "DOL of firm A (variable costs 30 percent of sales, fixed costs 60) against its sales: 21 at sales of 90, 7 at 100, 3.5 at 120 "
                      "and 2.3 at 150; it explodes near break-even at 85.7.")
    X0, X1, Y0, Y1 = 60, 340, 240, 40
    sx = lambda S: X0 + (S - 80) / 80 * (X1 - X0)
    dy = lambda d: Y0 - d / 24 * (Y0 - Y1)
    dol = lambda S: 0.7 * S / (0.7 * S - 60)
    for d in (0, 6, 12, 18, 24):
        s.line(X0, dy(d), X1, dy(d), color="light" if d else "muted", sw=1)
        s.text(X0 - 6, dy(d) + 4, "%d" % d, size=10, color="muted", anchor="end")
    s.line(X0, Y1, X0, Y0, color="muted")
    for S in (80, 100, 120, 140, 160):
        s.text(sx(S), Y0 + 14, "%d" % S, size=10, color="muted")
    s.text((X0 + X1) / 2, 274, "Sales (€m)", size=10.5, bold=True)
    s.vtext(24, (Y0 + Y1) / 2, "DOL", size=10.5)
    be = 60 / 0.7
    s.line(sx(be), Y1, sx(be), Y0, color="red", sw=1.2, dash="4 3")
    s.text(sx(be) + 5, Y0 - 8, "break-even 85.7", size=10, color="red", bold=True, anchor="start")
    pts = [(sx(S / 10), dy(dol(S / 10))) for S in range(895, 1601, 5)]
    s.path("M" + " L".join("%.1f,%.1f" % p for p in pts), color="blue", sw=2.2)
    for S, dx, ddy, anc in [(90, 8, 4, "start"), (100, 8, -6, "start"), (120, 6, -10, "start"), (150, 0, -12, "middle")]:
        x, y = sx(S), dy(dol(S))
        s.circle(x, y, 4, tone="solid_blue")
        s.text(x + dx, y + ddy, "%d: DOL %s" % (S, ("%.1f" % dol(S)).replace(".0", "")), size=10, bold=True, anchor=anc, color="blue")
    s.text(360, 22, "Firm A: variable costs 30% of sales, fixed 60", size=10.5, bold=True, anchor="start")
    hx = [(404, "Sales"), (474, "Contrib."), (534, "EBIT"), (600, "DOL")]
    for x, t in hx:
        s.text(x, 46, t, size=10, color="muted", bold=True, anchor="end")
    for i, S in enumerate((90, 100, 120, 150)):
        y = 70 + i * 24
        if S == 100:
            s.rect(360, y - 16, 252, 22, fill="blue_s", stroke="blue", rx=4)
        c = 0.7 * S
        for (x, _), v in zip(hx, ("%d" % S, "%g" % c, "%g" % (c - 60), "%.1f" % dol(S))):
            s.text(x, y, v, size=10.5, anchor="end", bold=x == 600)
    s.box(360, 172, 252, 76, "Same firm, same costs: near break-even a 1% move in sales swings EBIT by 21%; far above it, by 2.3%. "
                            "Always say at which sales level DOL was computed.", tone="grey", size=10)
    return s.render()


def calc_npv():
    s = Svg(640, 276, "NPV of the 10 million euro project worked by hand: cash flows, discount factors at 10 percent and values today; "
                      "then NPV at 20 and 25 percent and the IRR found by interpolation.")
    xs = [200 + t * 82 for t in range(6)]
    s.text(20, 26, "Year", size=10.5, bold=True, color="muted", anchor="start")
    for t, x in enumerate(xs):
        s.text(x, 26, "%d" % t, size=10.5, bold=True, color="muted")
    rows = [("Cash flow (€m)", ["−10", "3.0", "3.5", "4.0", "4.0", "4.0"], "fg", False),
            ("Factor 1 / 1.10 per year", ["%.3f" % (1 / 1.1 ** t) for t in range(6)], "muted", False),
            ("Value today (€m)", [_m(c / 1.1 ** t, 2) for t, c in enumerate(CF)], "blue", True)]
    for i, (lab, vals, c, b) in enumerate(rows):
        y = 52 + i * 26
        s.line(14, y - 17, 626, y - 17, color="light", sw=1)
        s.text(20, y, lab, size=10.5, bold=True, anchor="start", color=c if c != "muted" else "fg")
        for x, v in zip(xs, vals):
            s.text(x, y, v, size=10.5, color=c, bold=b)
    s.line(14, 117, 626, 117, color="light", sw=1)
    _calc(s, 20, 134, 290, [
        ("Add the values today", "2.73 + 2.89 + 3.01 + 2.73 + 2.48 = **13.84**"),
        ("NPV at 10%", "13.84 − 10 = **+€3.84m**: it creates value"),
        ("Payback", "cumulative −7, −3.5, +0.5: 2 + 3.5 / 4 = **2.9 years**"),
    ], tone="blue", size=10.5)
    _calc(s, 336, 134, 294, [
        ("Try higher rates", "NPV at 20% = **+0.78**; at 25% = **−0.36**"),
        ("Interpolate the IRR", "20% + 5% × 0.78 / 1.14 = **23.4%**"),
        ("Decide", "IRR ≈ 23% (exact 23.3%) > 10%: **accept**"),
    ], tone="green", size=10.5, start=4)
    return s.render()


def calc_payback_vs_npv():
    s = Svg(640, 272, "Cumulative cash of two 5 million euro projects: A pays back in 1.7 years but has an NPV of 0.2 million; B pays back in "
                      "2.7 years with an NPV of 3.7 million.")
    xs = [64 + t * 52 for t in range(6)]
    cy = lambda v: 150 - v * 12
    A, B = [-5, -2, 1], [-5, -4, -2, 1, 4, 7]
    for v in (-5, 0, 5):
        s.line(48, cy(v), 330, cy(v), color="muted" if v == 0 else "light", sw=1, dash="4 3" if v == 0 else False)
        s.text(42, cy(v) + 4, ("%+d" % v) if v else "0", size=10, color="muted", anchor="end")
    s.vtext(18, 150, "cumulative cash (€m)", size=10.5)
    for t, x in enumerate(xs):
        s.text(x, 240, "year %d" % t, size=10, color="muted")
    for vals, c in [(B, "blue"), (A, "orange")]:
        pts = [(xs[t], cy(v)) for t, v in enumerate(vals)]
        s.path("M" + " L".join("%.1f,%.1f" % p for p in pts), color=c, sw=2.2)
        for x, y in pts:
            s.circle(x, y, 3.2, tone="solid_" + c)
    pa, pb = xs[1] + 52 * 2 / 3, xs[2] + 52 * 2 / 3
    s.circle(pa, cy(0), 4.5, tone="solid_dark")
    s.circle(pb, cy(0), 4.5, tone="solid_dark")
    s.text(pa - 6, cy(0) - 18, "A: payback 1.7 years", size=10, bold=True, color="orange", anchor="end")
    s.text(pb + 8, cy(0) + 20, "B: payback 2.7 years", size=10, bold=True, color="blue", anchor="start")
    s.text(xs[5] - 8, cy(7) - 2, "+7", size=10, bold=True, color="blue", anchor="end")
    s.text(xs[2], cy(1) - 9, "+1", size=10, bold=True, color="orange")
    s.legend(56, 22, [("solid_orange", "A: 3, 3"), ("solid_blue", "B: 1, 2, 3, 3, 3")], size=10)
    _calc(s, 356, 24, 274, [
        ("Payback", "A: 1 + 2 / 3 = **1.7**; B: 2 + 2 / 3 = **2.7 years**"),
        ("NPV of A at 10%", "2.73 + 2.48 − 5 = **€0.2m**"),
        ("NPV of B at 10%", "0.91 + 1.65 + 2.25 + 2.05 + 1.86 − 5 = **€3.7m**"),
        ("Decision", "choose **B**: about 18 times the value of A"),
    ], tone="blue", size=10)
    for i, (lab, v, c) in enumerate([("A", 0.21, "orange"), ("B", 3.73, "blue")]):
        y = 200 + i * 26
        s.text(370, y + 13, lab, size=10.5, bold=True, anchor="end", color=c)
        s.rect(378, y, max(v * 44, 2), 18, fill=c, stroke=c, rx=3, opacity=0.85)
        s.text(378 + v * 44 + 5, y + 13, "NPV €%.1fm" % v, size=10, bold=True, anchor="start")
    return s.render()


def calc_ltv_levers():
    s = Svg(640, 300, "LTV to CAC ratio of the meal-kit subscription under four changes: baseline 3.0, churn down to 4 percent 3.75, price up 10 percent 3.5, "
                      "CAC down to 100 euros 3.6, and growth bought with discounts 1.3.")
    s.text(20, 22, "Baseline: €30 × 60% = €18 margin a month; churn 5%; CAC €120", size=10.5, bold=True, anchor="start")
    X, K = 384, 55
    s.text(X, 44, "LTV / CAC", size=10, color="muted", bold=True, anchor="start")
    rows = [("Baseline", "LTV = 18 / 0.05 = €360; 360 / 120", 18 / 0.05 / 120, "blue", "3.0"),
            ("Cut churn 5% → 4%", "LTV = 18 / 0.04 = €450; 450 / 120", 18 / 0.04 / 120, "green", "3.75"),
            ("Raise the price 10%", "margin 33 − 12 = €21; LTV €420; 420 / 120", 21 / 0.05 / 120, "green", "3.5"),
            ("Cut CAC to €100", "LTV stays €360; 360 / 100", 18 / 0.05 / 100, "green", "3.6"),
            ("Growth bought with discounts", "CAC €200, churn 7%: LTV €257; 257 / 200", 18 / 0.07 / 200, "red", "1.3")]
    for i, (lab, f, v, c, vt) in enumerate(rows):
        y = 54 + i * 44
        if i:
            s.line(14, y - 4, 626, y - 4, color="light", sw=1)
        s.text(20, y + 14, lab, size=10.5, bold=True, anchor="start", color=c)
        s.text(20, y + 30, f, size=10.5, anchor="start")
        s.rect(X, y + 8, v * K, 20, fill=c, stroke=c, rx=3, opacity=0.85)
        s.text(X + v * K + 5, y + 22, vt, size=10.5, bold=True, anchor="start")
    tx = X + 3 * K
    s.line(tx, 50, tx, 272, color="fg", sw=1, dash="4 3")
    s.text(tx, 44, "bar: 3", size=10, bold=True)
    s.text(320, 290, "One point less churn beats a 10% price rise and a 17% cheaper CAC", size=10.5, bold=True, color="green")
    return s.render()


def calc_dupont_two():
    s = Svg(640, 272, "Two retailers with the same 15 percent ROE: A with a 4 percent margin, 2.5 asset turnover and 1.5 leverage; B with a 10 percent "
                      "margin, 0.75 turnover and 2.0 leverage.")
    panels = [(20, "Retailer A", [("Net margin", "4%"), ("Asset turnover", "2.5×"), ("Leverage", "1.5×")], "4% × 2.5 × 1.5",
               "Thin margin, fast-turning assets, little debt: a cost-leadership model (6.1.1)", "blue"),
              (336, "Retailer B", [("Net margin", "10%"), ("Asset turnover", "0.75×"), ("Leverage", "2.0×")], "10% × 0.75 × 2.0",
               "High margin, slow-turning assets, more debt: differentiated, asset-heavy, riskier", "orange")]
    for px, name, facs, f, read, tone in panels:
        cx = px + 142
        s.text(cx, 20, name, size=11.5, bold=True)
        s.box(cx - 75, 30, 150, 44, f, title="ROE 15%", tone="solid_blue", size=10.5, title_size=12)
        for j, (t, v) in enumerate(facs):
            bx = px + j * 101
            s.line(cx, 74, bx + 41, 104, color="muted")
            s.box(bx, 104, 82, 58, v, title=t, tone="blue", size=12, title_size=10, pad=4, bold=True)
            if j:
                s.text(bx - 9.5, 138, "×", size=13, bold=True)
        s.box(px, 178, 284, 52, read, tone=tone, size=10.5)
    s.text(320, 258, "Same ROE, different strategies and risks: DuPont shows which lever carries the return", size=10.5, bold=True)
    return s.render()


# ------------------------------------------------------------------ chapters
CHAPTERS = [
    dict(
        title="The profit tree",
        lead="Break profit into revenue and costs, and revenue into customers, frequency and ticket, until one leaf explains the change.",
        mini=mini_profit_tree(),
        gl="Profit = customers × frequency × ticket − fixed − variable costs; follow the branch that moved.",
        steps=[dict(
            id="u5-profit-tree",
            title="Where did the profit go? Drilling down Café Brisa's tree",
            kp="The <b>profit tree</b> (árbol de rentabilidad) splits profit into <b>revenue</b> and <b>costs</b>; revenue into <b>number of customers × "
               "purchase frequency × spend per purchase</b>; costs into <b>fixed</b> (rent, salaries, insurance, depreciation) and <b>variable</b> "
               "(materials, packaging, distribution, commissions, energy). Compare each node with last year, the plan or a rival, and follow the branch "
               "that moved until a single driver explains the change.",
            fig=fig_profit_tree(),
            ft="Café Brisa's profit tree: one leaf explains the drop",
            side=["Read left to right: profit splits into revenue and costs, then into leaves. Only the red leaf moved, so the search stops there.",
                  "Each leaf's levers on the right become the recommendation; the template for a profitability case is in 12.3.1.",
                  "Fewer customers points to the five forces (3.3.1); higher costs point to the value chain (4.2.1)."],
            figs=[dict(t="The calculation: Café Brisa's profit, line by line", fig=calc_profit_tree(),
                       cap="Café Brisa in € thousand: visits, revenue, variable and fixed costs for both years; the bridge nets the lost revenue "
                           "against the variable cost saved.",
                       side=["Work in one unit (€k) with one column per year; the change column shows which line moved.",
                             "Lost revenue minus saved variable cost = lost visits × contribution: the break-even logic of 5.2.1.",
                             "End with the lever priced in euros: one more visit per customer a year recovers half the loss."]),
                  dict(t="Two leaves moved: the gym chain's profit bridge", fig=calc_gym_bridge(),
                       cap="A fictional gym chain: fewer members and higher fixed costs, each priced separately, add up to the €1.24m drop.",
                       side=["When two leaves move, price each one and give its share of the drop: members 68%, fixed costs 32%.",
                             "Lost members is a customer problem: look for a new rival or substitute with the five forces (3.3.1).",
                             "Full working in the worked examples of this unit (5.7.1), case 1."])],
            cap="Café Brisa, a fictional chain of 40 coffee shops, 2025 → 2026. Profit fell by €1.6m; customers, ticket and fixed costs did not move, "
                "visits per customer did. Right: the levers your framework lists for each leaf.",
            how=[
                "Start with “profit fell”: is it revenue or costs? Café Brisa's revenue fell from €29.3m (250,000 × 26 × €4.50) to €27.0m (250,000 × 24 "
                "× €4.50) while costs only fell from €25.7m to €25.0m, so revenue is the problem. Inside revenue, customers and ticket are flat; visits per "
                "customer fell from 26 to 24 a year. That is 0.5m lost visits, each with a contribution of €4.50 − €1.35 = €3.15: 0.5m × €3.15 = "
                "€1.6m, the whole drop (€3.6m → €2.0m).",
                "Then ask why the leaf moved, and take the levers from your framework. Frequency is about loyalty and habit: a loyalty scheme that ended, "
                "a rival opening next door, a format that no longer fits. Levers: a loyalty or subscription programme, seasonal products, a morning and "
                "afternoon offer. Each leaf has its own: customers (new segments, channels, more stores, conversion), ticket (cross-selling, up-selling, "
                "bundles, premium), variable cost (purchasing, waste, packaging), fixed cost (rent, staffing to traffic).",
                "In the exam the tree is the structure of a profitability answer (Unit 12 has the template): say which branch moved, with numbers; explain "
                "why with case evidence; recommend the lever with its value. “Winning back one visit per customer a year adds 250,000 × €3.15 = €0.8m "
                "of profit: half of what was lost.” It also points to the course tool: fewer customers sends you to the five forces (a new rival); higher "
                "fixed costs to the value chain (4.2.1).",
            ],
            trap="Keep the tree MECE (mutually exclusive, collectively exhaustive): price and ticket are not separate branches if the ticket already "
                 "includes the price, and “marketing” is a lever, not a driver. Mixing levels counts the same effect twice.",
            more='<div class="tbl"><table><thead><tr><th>Leaf</th><th>Typical cause in a case</th><th>Lever</th><th>Course tool</th></tr></thead><tbody>'
                 "<tr><td>Customers</td><td>New rival, substitute, lost channel</td><td>New segments, channels, stores, conversion</td><td>Five forces, Ansoff</td></tr>"
                 "<tr><td>Frequency</td><td>Loyalty lost, seasonality, habit change</td><td>Loyalty scheme, subscription, seasonal range</td><td>Value proposition, BMC</td></tr>"
                 "<tr><td>Ticket</td><td>Price pressure, mix shifting to cheap items</td><td>Up-selling, cross-selling, bundles, premium</td><td>Generic strategies, Bowman</td></tr>"
                 "<tr><td>Variable cost</td><td>Input prices, waste, logistics</td><td>Purchasing, lean, packaging, routing</td><td>Value chain, suppliers' power</td></tr>"
                 "<tr><td>Fixed cost</td><td>New capacity, overheads, rent</td><td>Renegotiate, share services, close or sublet</td><td>Value chain, restructuring</td></tr>"
                 "</tbody></table></div>",
            sm=["Profit = customers × frequency × ticket − fixed − variable; compare each node with last year or the plan.",
                "Café Brisa: visits 26 → 24 × 250,000 customers × €3.15 contribution = −€1.6m.",
                "End with the lever and its value in euros."],
            rule="Follow the branch that moved, down to one driver, and put a price on the fix.",
        )],
    ),
    dict(
        title="Fixed and variable costs, break-even",
        lead="Contribution per unit, fixed costs and the volume that covers them: the first test of any plan, store or price change.",
        mini=mini_breakeven(),
        gl="Break-even = fixed costs / (price − variable cost); compare it with the expected volume: that is the margin of safety.",
        steps=[dict(
            id="u5-breakeven",
            title="Break-even for a new store",
            kp="Costs are <b>fixed</b> (costes fijos: they do not change with volume in the short run) or <b>variable</b> (costes variables: they rise "
               "with every unit). Each unit sold brings a <b>contribution margin</b> (margen de contribución) = price − variable cost, which first covers "
               "the fixed costs and then becomes profit. The <b>break-even point</b> (punto muerto) is the volume at which revenue equals total cost: "
               "fixed costs ÷ unit contribution. The <b>margin of safety</b> is how far the expected volume sits above it.",
            fig=fig_breakeven(),
            ft="The break-even chart: where revenue meets total cost",
            side=["Revenue (green) starts at zero; total cost (red) starts at the fixed costs. They cross at break-even: 365 visits a day.",
                  "Right of the crossing each visit adds €3.15 of profit; the gap to the expected 450 is the margin of safety.",
                  "The same contribution logic explains why price wars hurt high fixed-cost industries (3.3.1, 5.3.1)."],
            figs=[dict(t="The calculation: what a 10% price cut does to break-even", fig=calc_price_cut(),
                       cap="The new store at €4.05 instead of €4.50: the variable cost stays, the contribution shrinks and every volume target rises by 17%.",
                       side=["A price cut lowers the contribution, so every volume target rises by the same ratio: 3.15 / 2.70 = 1.17.",
                             "Use it when a case proposes matching a rival's discount: ask whether traffic can really grow 17%.",
                             "This is the arithmetic behind the cost-leadership trap and Bowman's price routes (6.3.1, 6.4.1)."]),
                  dict(t="The calculation: own plant or contract assembly?", fig=calc_subsidiary(),
                       cap="A new subsidiary in a 20,000-unit market (illustrative figures): contract assembly breaks even at half the volume; "
                           "the own plant only wins above 10,000 units.",
                       side=["Two cost structures, two break-evens: contract assembly needs half the volume of the own plant.",
                             "Set the break-even against the market: a 25% share from zero is a hard ask for a new entrant.",
                             "Links to entry modes (9.3.1) and make or buy (7.2.1): fixed costs are a bet on volume."])],
            cap="A new Café Brisa store: €420k of fixed costs a year, a €4.50 ticket and €1.35 of variable cost per visit. Revenue and total cost cross "
                "at 365 visits a day (€600k a year); at the expected 450 the store makes €97k.",
            how=[
                "Calculate in three lines. Contribution = 4.50 − 1.35 = €3.15 a visit (70% of the ticket). Break-even = 420,000 / 3.15 = 133,333 "
                "visits a year, 365 a day. Break-even revenue = 420,000 / 0.70 = €600k. Expected traffic of 450 a day = 164,250 visits, so profit = "
                "(164,250 − 133,333) × 3.15 = €97k and the margin of safety = (450 − 365) / 450 = 19%.",
                "Use it to test a price move. A 10% price cut to €4.05 lowers the contribution to €2.70 and lifts break-even to 420,000 / 2.70 = "
                "155,556 visits (426 a day, +17%). The cut only pays if traffic rises by more than 3.15 / 2.70 − 1 = 17%. That is the number behind "
                "“price wars destroy margin” in the five forces and behind the cost-leadership trap (Unit 6).",
                "In a case, break-even answers “is the plan realistic?”: compare the break-even volume with the market or the plan. Example: a new "
                "subsidiary with €3m of fixed costs whose units contribute €600 each must sell 3,000,000 / 600 = 5,000 units a year to break even; if "
                "the whole local market is 20,000 units, it needs a 25% share in a market where it starts from zero. So the entry mode (Unit 9) or the "
                "cost base must change: a distributor or contract assembly turns fixed costs into variable ones.",
            ],
            trap="Fixed costs are fixed only within a range and a period: a second shift, a new store or a new plant is a step up in fixed costs. And "
                 "leave depreciation out when you compute a cash break-even.",
            sm=["Contribution = price − variable cost; break-even = fixed costs / contribution; in revenue, fixed costs / contribution ratio.",
                "Margin of safety = (expected − break-even) / expected: Café Brisa 19%.",
                "A price cut needs volume to grow by old contribution / new contribution − 1 just to stand still (+17% for a 10% cut)."],
            rule="Break-even = fixed / (price − variable), always set against the realistic volume.",
        )],
    ),
    dict(
        title="Operating leverage",
        lead="The mix of fixed and variable costs decides how violently profit reacts when sales move.",
        mini=mini_dol(),
        gl="DOL = contribution / EBIT: with a DOL of 7, a 10% fall in sales cuts EBIT by 70%.",
        steps=[dict(
            id="u5-dol",
            title="Same sales, same profit, different risk",
            kp="The <b>degree of operating leverage</b> (DOL, grado de apalancamiento operativo) = <b>contribution margin / EBIT</b> = % change in EBIT / "
               "% change in sales. A business with high fixed and low variable costs (airline, hotel, steel, telecoms, software) has a high DOL: profit "
               "jumps when sales rise and collapses when they fall. Its inverse, EBIT / contribution, is how far sales can fall before EBIT reaches zero.",
            fig=fig_dol(),
            ft="Two cost structures, same profit, different risk",
            side=["Left: same sales and EBIT, different cost mix. Right: the steeper blue line is the fixed-heavy firm, DOL 7.",
                  "The red dot marks where EBIT hits zero: after a fall of 1 / DOL, 14% for A and 33% for B.",
                  "High-DOL industries (airlines, 11.1.1) push volume with yield management and fear downturns."],
            figs=[dict(t="The calculation: a 12% fall in sales at a hotel", fig=calc_hotel(),
                       cap="A hotel with €50m of sales and €32m of fixed costs (worked example 3): DOL 5 turns a 12% fall in sales into a 60% fall in EBIT.",
                       side=["Compute DOL from the P&amp;L, apply it to the change in sales, then check with the new P&amp;L: both give €3.2m.",
                             "1 / DOL is the cushion: this hotel can lose 20% of its sales before EBIT turns negative.",
                             "The recommendation follows from the number: protect volume, make costs variable (outsourcing, flexible staff)."]),
                  dict(t="DOL changes with the distance to break-even", fig=calc_dol_curve(),
                       cap="Firm A of the main figure at four sales levels: the same cost structure gives a DOL of 21 just above break-even and 2.3 far above it.",
                       side=["DOL is a point on this curve, not a constant: it explodes near break-even and falls towards 1 far above it.",
                             "Just above break-even (sales 90) each 1% of sales moves EBIT by 21%: the most fragile position.",
                             "Same message as the margin of safety (5.2.1): the closer to break-even, the riskier."])],
            cap="Two companies with €100m of sales and €10m of EBIT. A (fixed-heavy) has a DOL of 7; B (variable-heavy) a DOL of 3. Right: EBIT as sales "
                "move ±20%; A's EBIT reaches zero after a 14% fall in sales, B's only after a 33% fall.",
            how=[
                "Compute it from a P&amp;L split into fixed and variable costs. A: sales 100, variable 30, fixed 60 → contribution 70, EBIT 10, DOL = 70 / 10 "
                "= 7. B: variable 70, fixed 20 → contribution 30, EBIT 10, DOL = 3. Sales +10% → A's EBIT +70% (to 17), B's +30% (to 13). Sales −10% → "
                "A's EBIT falls to 3, B's to 7. A loses money if sales fall more than 1 / 7 = 14%; B can take a 1 / 3 = 33% fall.",
                "Read it as strategy. A high DOL rewards volume: fill the plane, the hotel, the plant; so yield management, loyalty schemes and aggressive "
                "pricing of the last seat make sense. It also explains price wars in industries with high fixed costs and spare capacity (rivalry in the "
                "five forces). Your industry sheet puts airlines at about 70% fixed costs: “very high operational leverage” is both an entry barrier and "
                "their weak spot in a downturn.",
                "Use it in recommendations about the cost structure. Turning fixed costs into variable ones (outsourcing, franchising, leasing, paying "
                "part of the sales force on commission) lowers DOL and risk at the price of a smaller upside. Example answer: “Termoibérica's subsidiaries "
                "lose money on small volumes; before adding fixed costs (its own plant in Mexico) it should keep costs variable (contract assembly) until "
                "volume is safely above break-even”.",
            ],
            trap="DOL is not a fixed property of a company: it depends on how close it is to break-even. Near break-even EBIT is tiny and DOL explodes; "
                 "the same company far above break-even has a low DOL. Always say at which sales level you computed it.",
            sm=["DOL = contribution / EBIT = %ΔEBIT / %Δsales.",
                "High fixed costs → high DOL → volume strategy, price wars, deep losses in a downturn; EBIT hits zero after a fall of 1 / DOL.",
                "To lower the risk, turn fixed into variable costs (outsourcing, franchising, leasing)."],
            rule="DOL = contribution / EBIT; a high DOL means fill the capacity and fear the downturn.",
        )],
    ),
    dict(
        title="Payback, NPV and IRR",
        lead="Three ways to judge an investment: how fast the money comes back, how much value it creates and what return it earns.",
        mini=mini_npv(),
        gl="NPV above 0 at the cost of capital creates value; IRR is the rate that makes NPV zero; payback measures risk, not value.",
        steps=[dict(
            id="u5-npv",
            title="Judging a €10m investment",
            kp="<b>Payback</b> (plazo de recuperación) is the time until cumulative cash flows repay the investment. <b>NPV</b> (VAN, valor actual neto) "
               "discounts each year's cash flow at the cost of capital r: NPV = Σ CF<sub>t</sub> / (1 + r)<sup>t</sup> − I<sub>0</sub>; a positive NPV "
               "creates value. <b>IRR</b> (TIR, tasa interna de rentabilidad) is the discount rate that makes NPV zero; accept the project if the IRR is "
               "above the cost of capital.",
            fig=fig_npv(),
            ft="Payback, NPV and IRR of a €10m investment",
            side=["Left: dark bars are cash, pale bars their value today at 10%; the orange line is cumulative cash, crossing zero at 2.9 years.",
                  "Right: NPV falls as the discount rate rises; where it crosses zero is the IRR, about 23%.",
                  "A riskier country means a higher rate (CAGE, 9.4.1): at 14% the NPV is still €2.5m."],
            figs=[dict(t="The calculation: NPV by hand and IRR by trial", fig=calc_npv(),
                       cap="The same €10m project worked as in the exam: discount factors, values today, NPV, payback, and the IRR found between 20% and 25%.",
                       side=["Discount each year with 1 / 1.1 to the power t, add the values, subtract the investment: that is the NPV.",
                             "IRR by hand: find one rate with a positive NPV and one with a negative NPV, then interpolate between them.",
                             "Payback uses cash as it comes; NPV and IRR use the time value of money."]),
                  dict(t="Shorter payback, lower value: projects A and B", fig=calc_payback_vs_npv(),
                       cap="Two €5m projects (worked example 4): A pays back first but stops after year 2; B pays back later and creates about 18 times the value.",
                       side=["A is faster but ends after year 2; B keeps paying. Payback ignores everything after the payback year.",
                             "Choose by NPV; cite payback only as a risk signal (short of cash, a very uncertain market).",
                             "An M&amp;A premium is judged the same way: the NPV of the synergies against the price (7.5.1)."])],
            cap="A €10m investment with cash flows of €3m, €3.5m and then €4m a year, five years in all. Left: each cash flow, its value today at 10% and "
                "cumulative cash (payback 2.9 years). Right: NPV against the discount rate: €3.8m at 10%, zero at an IRR of about 23%.",
            how=[
                "Payback: cumulative cash is −7, −3.5 and +0.5 after one, two and three years, so payback = 2 + 3.5 / 4 = 2.9 years. NPV at 10%: "
                "3 / 1.1 + 3.5 / 1.1² + 4 / 1.1³ + 4 / 1.1⁴ + 4 / 1.1⁵ = 2.73 + 2.89 + 3.01 + 2.73 + 2.48 = 13.84, so NPV = 13.84 − 10 = €3.8m. "
                "IRR ≈ 23%, well above the 10% cost of capital.",
                "The discount rate carries the risk. The same project in a riskier country, discounted at 14%, still has an NPV of €2.5m. At 10%, the cash "
                "flows can fall by 3.84 / 13.84 = 28% before NPV turns negative: that sensitivity is what a board wants to hear, together with the "
                "assumption it hangs on (“it needs a 25% share by year 2”).",
                "In the exam, use NPV to answer “is the investment worth it?” and add what the numbers miss: the options it opens (a first plant in a "
                "region), the risks it adds (a partner, an integration such as Termoibérica's €11m purchase of Climas del Norte), and what happens if you "
                "do not invest (rivals take the market). Payback is useful for speed and risk in uncertain markets, but it ignores everything after the "
                "payback year and the time value of money.",
            ],
            trap="Do not pick the project with the shorter payback when NPVs differ: a project that pays back in 1.7 years with an NPV of €0.2m loses to "
                 "one that pays back in 2.7 years with an NPV of €3.7m (see the worked examples). And discount cash flows, not accounting profits.",
            more='<div class="tbl"><table><thead><tr><th>Year</th><th class="num">0</th><th class="num">1</th><th class="num">2</th><th class="num">3</th>'
                 '<th class="num">4</th><th class="num">5</th></tr></thead><tbody>'
                 '<tr><td>Cash flow (€m)</td><td class="num">−10</td><td class="num">3.0</td><td class="num">3.5</td><td class="num">4.0</td><td class="num">4.0</td><td class="num">4.0</td></tr>'
                 '<tr><td>Discount factor at 10%</td><td class="num">1.000</td><td class="num">0.909</td><td class="num">0.826</td><td class="num">0.751</td><td class="num">0.683</td><td class="num">0.621</td></tr>'
                 '<tr><td>Value today (€m)</td><td class="num">−10</td><td class="num">2.73</td><td class="num">2.89</td><td class="num">3.01</td><td class="num">2.73</td><td class="num">2.48</td></tr>'
                 '<tr><td>Cumulative cash (€m)</td><td class="num">−10</td><td class="num">−7.0</td><td class="num">−3.5</td><td class="num">0.5</td><td class="num">4.5</td><td class="num">8.5</td></tr>'
                 "</tbody></table></div>",
            sm=["Payback = years until cumulative cash turns positive (2.9 years); ignores the time value of money and later years.",
                "NPV = Σ CF / (1 + r)<sup>t</sup> − investment: €3.8m at 10%, €2.5m at 14%; positive creates value.",
                "IRR ≈ 23% against a 10% cost of capital; add the strategic options and risks the numbers miss."],
            rule="A positive NPV at the right discount rate decides; payback and IRR add speed and return.",
        )],
    ),
    dict(
        title="Unit economics: CAC, LTV and churn",
        lead="In subscription, platform and online businesses profit is decided customer by customer: what it costs to win one and what it brings before it leaves.",
        mini=mini_unit_economics(),
        gl="LTV = monthly margin / churn; LTV / CAC above 3 and CAC paid back within a year are the usual bars.",
        steps=[dict(
            id="u5-unit-economics",
            title="A subscription box: is growth creating value?",
            kp="<b>CAC</b> (customer acquisition cost) = marketing and sales spend / new customers won. <b>Churn</b> (tasa de abandono) = share of "
               "customers lost per period; the average life is 1 / churn. <b>LTV</b> (lifetime value) = margin per customer per period × average life "
               "= monthly margin / monthly churn. Growth creates value only if <b>LTV / CAC</b> is well above 1 (the usual bar is 3) and the CAC comes "
               "back quickly.",
            fig=fig_unit_economics(),
            ft="A subscriber cohort and the LTV / CAC test",
            side=["Left: a cohort shrinks 5% a month; the shaded area is the average life, 1 / churn = 20 months.",
                  "Right: monthly margin × life = LTV; set it against CAC and aim for a ratio above 3 and a payback within a year.",
                  "Subscription models such as Netflix's are in 8.2.1; retention is their main lever."],
            figs=[dict(t="The calculation: which lever lifts LTV / CAC most?", fig=calc_ltv_levers(),
                       cap="The meal-kit subscription with one input changed at a time; the dashed line is the usual bar of 3.",
                       side=["Change one input at a time and recompute the ratio: the longest bar is the lever to recommend.",
                             "Churn sits in the denominator of LTV, so one point less churn adds 25% to the value of a customer.",
                             "Discount-driven growth raises CAC and churn together: the ratio falls to 1.3, below the bar."])],
            cap="A fictional meal-kit subscription: €30 a month, 60% gross margin, 5% monthly churn and €120 to win a customer. Left: a cohort of 1,000 "
                "falls to 540 after a year; the area under the curve is 20 months of average life. Right: LTV €360 against a CAC of €120.",
            how=[
                "Compute: monthly margin = 30 × 60% = €18. Average life = 1 / 5% = 20 months. LTV = 18 × 20 = €360. LTV / CAC = 360 / 120 = 3.0. "
                "CAC payback = 120 / 18 = 6.7 months: the business earns money on each customer, but only from the seventh month.",
                "Then find the lever with the biggest effect. Cutting churn from 5% to 4% stretches life to 25 months and lifts LTV to €450 (+25%). A "
                "10% price rise with no extra churn lifts the monthly margin to 33 − 12 = €21 (the €12 variable cost stays) and LTV to €420 (+17%). "
                "Cutting CAC to €100 lifts the ratio to 3.6 but leaves LTV unchanged. Churn is often the cheapest lever: onboarding, the option to "
                "pause, a better product.",
                "In a case, unit economics links to the course's digital business models (Unit 8): Netflix lives on subscriptions, so retention decides "
                "what each subscriber is worth; a delivery platform such as Glovo lives on the margin per order after paying the courier. Example answer: "
                "“growth bought with discounts raises CAC and brings customers who leave fast: with a CAC of €200 and churn of 7%, LTV = 18 / 0.07 = "
                "€257 and LTV / CAC = 1.3, so every new customer barely pays for itself; slow down marketing and fix retention first”.",
            ],
            trap="Use margin, not revenue, in LTV: €30 × 20 months = €600 overstates the value of a customer by two thirds. And the CAC must include all "
                 "acquisition spend (discounts, sales staff, app-install campaigns), not just advertising.",
            sm=["CAC = acquisition spend / new customers; life = 1 / churn; LTV = monthly margin / churn.",
                "Meal kit: LTV €360, CAC €120, ratio 3.0, payback 6.7 months; churn 5% → 4% lifts LTV 25%.",
                "Below a ratio of about 3, fix retention or acquisition cost before scaling marketing."],
            rule="LTV = monthly margin / churn; grow only while LTV / CAC stays above 3.",
        )],
    ),
    dict(
        title="Margins, returns and the KPIs in the exhibits",
        lead="Read the P&amp;L from revenue to net income, the returns that say whether capital is well used, and OEE on the shop floor.",
        mini=mini_kpis(),
        gl="Gross → EBITDA → EBIT → net margin; ROE = net margin × asset turnover × leverage; OEE = A × P × Q.",
        steps=[dict(
            id="u5-kpis",
            title="From the P&amp;L to ROE, and OEE on the shop floor",
            kp="The P&amp;L narrows from revenue to <b>gross profit</b> (after the cost of goods sold), <b>EBITDA</b> (after operating expenses, before "
               "depreciation and amortisation), <b>EBIT</b> (operating profit) and <b>net income</b>; each over revenue is a margin. Returns set profit "
               "against capital: <b>ROA</b> (rentabilidad económica) = profit / assets, <b>ROE</b> (rentabilidad financiera) = net income / equity, and "
               "the <b>ROI</b> of a project = (gain − cost) / cost. In operations, <b>OEE</b> (overall equipment effectiveness) = availability × "
               "performance × quality.",
            fig=fig_kpis(),
            ft="From revenue to net income, and ROE split with DuPont",
            side=["Left: each blue bar is a subtotal and the green % under it is that subtotal over revenue; red bars are the costs removed.",
                  "Right: DuPont splits ROE into margin × asset turnover × leverage; ROA leaves the leverage out.",
                  "Compare each margin step with a rival (benchmarking, 4.4.1) to find where the gap opens."],
            cap="A fictional manufacturer with €500m of sales: the P&amp;L as a waterfall with each margin, and a 15% ROE split with DuPont into net margin, "
                "asset turnover and leverage.",
            fig2=fig2_kpis(),
            ft2="OEE: where a production line's output goes",
            side2=["Each bar keeps what survives one loss: availability, then performance, then quality. OEE is their product.",
                   "Hidden capacity: lifting OEE from 73% to 80% adds 9% of output with no new line (12.6.1)."],
            figs=[dict(t="Same ROE, two business models: DuPont side by side", fig=calc_dupont_two(),
                       cap="Two retailers with a 15% ROE (worked example 6): one earns it with asset turnover, the other with margin and debt.",
                       side=["Same ROE: read the three factors. A earns it with turnover, B with margin and more debt.",
                             "Turnover-driven returns fit cost leadership, margin-driven returns fit differentiation (6.1.1).",
                             "More leverage lifts ROE and risk together: say so when comparing the two."])],
            cap2="OEE of one production line: 90% availability × 85% performance × 96% quality = 73.4% of the theoretical output comes out as good "
                 "units. Each loss is a lever to pull before buying new capacity.",
            how=[
                "Read the margins as a ladder: a 40% gross margin (200 / 500) reflects pricing and production cost; the 15% EBITDA margin (75 / 500) adds "
                "overheads and selling costs; the 10% EBIT margin comes after €25m of depreciation; the 6% net margin after interest and tax. Comparing each "
                "step with a rival shows where the gap is: the same gross margin but a lower EBITDA margin points at overheads, not at the factory.",
                "ROE says whether the shareholders' capital is well used, and DuPont says why: ROE = net margin × asset turnover × leverage = 6% × "
                "(500 / 400) × (400 / 200) = 6% × 1.25 × 2.0 = 15%. A company lifts ROE by earning more per euro of sales (differentiation), by turning "
                "its assets faster (little stock, an asset-light model) or by borrowing more (more risk). ROA = 30 / 400 = 7.5%.",
                "OEE is the production KPI in your framework's value chain: availability (time the line runs / planned time) × performance (actual speed "
                "/ rated speed) × quality (good units / units made). At 0.90 × 0.85 × 0.96 = 73.4%, a line rated at 1.0m units a year makes 734,000 good "
                "ones; at 80% it would make 800,000, +66,000 units (+9%) with no capex. When a case says the plant is “at full capacity”, that is the "
                "first answer, before building a new line (Unit 12).",
                "EBITDA is popular because it approximates operating cash generation and lets you compare firms with different depreciation and debt; it "
                "is also the base of valuation multiples (at 8 × EBITDA this firm is worth 8 × 75 = €600m). But it ignores capex: an asset-heavy business "
                "with a high EBITDA can still burn cash.",
            ],
            trap="Do not compare the ROE of a company with little debt and a heavily indebted one without DuPont: leverage alone can double ROE. And "
                 "margins are percentages of revenue while returns are percentages of capital: do not mix them.",
            more='<div class="tbl"><table><thead><tr><th>KPI</th><th>Formula</th><th>Example</th><th>What it tells you</th></tr></thead><tbody>'
                 "<tr><td>Gross margin</td><td>(revenue − COGS) / revenue</td><td>200 / 500 = 40%</td><td>Pricing power and production cost</td></tr>"
                 "<tr><td>EBITDA margin</td><td>EBITDA / revenue</td><td>75 / 500 = 15%</td><td>Operating profitability before depreciation</td></tr>"
                 "<tr><td>EBIT margin</td><td>EBIT / revenue</td><td>50 / 500 = 10%</td><td>Operating profit after depreciation</td></tr>"
                 "<tr><td>Net margin</td><td>net income / revenue</td><td>30 / 500 = 6%</td><td>What is left for shareholders</td></tr>"
                 "<tr><td>ROA</td><td>net income / assets</td><td>30 / 400 = 7.5%</td><td>How well all the assets are used</td></tr>"
                 "<tr><td>ROE</td><td>net income / equity</td><td>30 / 200 = 15%</td><td>Return on the shareholders' money</td></tr>"
                 "<tr><td>ROI</td><td>(gain − cost) / cost</td><td>(13 − 10) / 10 = 30%</td><td>Return of one project or campaign</td></tr>"
                 "<tr><td>OEE</td><td>availability × performance × quality</td><td>0.90 × 0.85 × 0.96 = 73.4%</td><td>Hidden capacity in a plant</td></tr>"
                 "</tbody></table></div>",
            sm=["Margins: gross 40% → EBITDA 15% → EBIT 10% → net 6%; compare each step with a rival to find the gap.",
                "ROE 15% = 6% net margin × 1.25 asset turnover × 2.0 leverage (DuPont).",
                "OEE = 0.90 × 0.85 × 0.96 = 73.4%; reaching 80% gives +9% output with no capex."],
            rule="Margin = profit / revenue; return = profit / capital; DuPont tells you which lever moved ROE.",
        )],
    ),
]

EXS = [
    ("A chain of gyms (fictional) earned €4.0m in 2025 and €2.6m in 2026. Members fell from 40,000 to 38,000; the fee stayed at €40 a month; "
     "variable cost is €5 per member a month; fixed costs rose from €12.8m to €13.2m. Where did the profit go?",
     "<p>2025: revenue 40,000 × 40 × 12 = €19.2m; variable 40,000 × 5 × 12 = €2.4m; profit = 19.2 − 2.4 − 12.8 = <b>€4.0m</b>.</p>"
     "<p>2026: revenue 38,000 × 480 = €18.24m; variable €2.28m; profit = 18.24 − 2.28 − 13.2 = <b>€2.76m</b>. Drop: €1.24m.</p>"
     "<p>Members: −2,000 × (40 − 5) × 12 = <b>−€0.84m</b> (68% of the drop). Fixed costs: <b>−€0.4m</b> (32%). Fee and unit cost did not move.</p>"
     "<p>So the main problem is churn or acquisition (why did 2,000 members leave? a low-cost rival nearby? five forces), and the second is cost "
     "creep. Recommendation: a retention plan with a target of members back to 40,000, and a freeze on fixed costs.</p>"),
    ("A product sells at €80 with a variable cost of €50; fixed costs are €1.2m a year and the firm expects to sell 50,000 units. (a) Break-even "
     "and margin of safety. (b) A rival cuts prices; your sales director wants a 10% cut. How many units must you sell to keep the same profit?",
     "<p>(a) Contribution = 80 − 50 = €30. Break-even = 1,200,000 / 30 = <b>40,000 units</b>. Margin of safety = (50,000 − 40,000) / 50,000 = "
     "<b>20%</b>. Profit = 10,000 × 30 = €300k.</p>"
     "<p>(b) At €72 the contribution is €22. Break-even rises to 1,200,000 / 22 = 54,545 units. To keep €300k of profit: (1,200,000 + 300,000) / 22 "
     "= <b>68,182 units, +36%</b>.</p>"
     "<p>A 10% cut needs 36% more volume. Unless demand is very price-elastic, do not follow the cut: defend with differentiation or service "
     "(Unit 6).</p>"),
    ("A hotel has sales of €50m, variable costs of €10m and fixed costs of €32m. Tourism is expected to fall 12% next year. What happens to EBIT, "
     "and what would you recommend?",
     "<p>Contribution = 50 − 10 = €40m; EBIT = 40 − 32 = €8m; <b>DOL = 40 / 8 = 5</b>.</p>"
     "<p>Sales −12% → EBIT −5 × 12% = <b>−60%</b>. Check: sales 44, variable 8.8, fixed 32 → EBIT €3.2m. EBIT reaches zero if sales fall 1 / 5 = 20%.</p>"
     "<p>Recommendation: protect volume (corporate and group contracts, yield management that fills rooms at a lower price as long as it covers the "
     "variable cost) and turn some fixed costs into variable ones (outsourced laundry, flexible staffing) before the downturn.</p>"),
    ("Two projects cost €5m each. A returns €3m in each of years 1 and 2. B returns €1m, €2m and then €3m a year in years 3 to 5. The cost of "
     "capital is 10%. Compare payback and NPV and choose.",
     "<p>Payback: A = 1 + 2 / 3 = <b>1.7 years</b>; B: cumulative −4, −2, +1, so 2 + 2 / 3 = <b>2.7 years</b>.</p>"
     "<p>NPV A = 3 / 1.1 + 3 / 1.21 − 5 = 2.73 + 2.48 − 5 = <b>€0.2m</b>. NPV B = 0.91 + 1.65 + 2.25 + 2.05 + 1.86 − 5 = <b>€3.7m</b>.</p>"
     "<p>Choose <b>B</b>: it creates far more value. A only wins if the company is short of cash or the market is so uncertain that cash after "
     "year 2 is unlikely; say so explicitly if the case hints at it.</p>"),
    ("A language-learning app charges €12 a month; variable cost is €3 a month (payment fees, servers, content royalties); monthly churn is 8% and "
     "CAC is €90. Should it double its marketing budget?",
     "<p>Monthly margin = 12 − 3 = €9. Life = 1 / 8% = 12.5 months. LTV = 9 / 0.08 = <b>€112.5</b>. LTV / CAC = 112.5 / 90 = <b>1.25</b>; CAC "
     "payback = 90 / 9 = 10 months.</p>"
     "<p>Not yet: each customer barely repays its cost. Fix retention first: at 5% churn LTV = 9 / 0.05 = €180 (ratio 2.0); with cheaper "
     "acquisition through referrals (CAC €60) the ratio reaches 180 / 60 = <b>3.0</b>. Then scale marketing.</p>"),
    ("Two retailers both have an ROE of 15%. A: net margin 4%, asset turnover 2.5, assets / equity 1.5. B: net margin 10%, asset turnover 0.75, "
     "assets / equity 2.0. Are they equally good businesses?",
     "<p>A: 4% × 2.5 × 1.5 = <b>15%</b>. B: 10% × 0.75 × 2.0 = <b>15%</b>.</p>"
     "<p>Same ROE, different strategies. A earns thin margins on fast-turning assets with little debt: a cost-leadership model (low prices, high "
     "volume). B earns high margins on slow-turning assets and uses more debt: a differentiated, asset-heavy model with more financial risk. The "
     "question for the case is which model the market rewards and which risk the company can carry; ROE alone does not say.</p>"),
]
