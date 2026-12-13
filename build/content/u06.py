"""Unit 6: how to compete. Generic strategies, value-chain sources, five forces and risks, Bowman's clock, blue ocean, life cycle."""
import math

from svg import Svg, C, text_width
import bilingual.u06 as B

N = 6
TITLE = "How to compete: cost, differentiation and blue ocean (M4, Starbucks)"
SHORT = "Competitive strategy"

INTRO = [
    "Unit 6 answers how the business wins against its rivals: Porter's generic strategies, value-chain sources of cost and uniqueness, the five forces as a test, Bowman's clock, the blue ocean canvas and the industry life cycle.",
    'The case is Starbucks, a broad differentiator selling an experience at a premium price.',
    'In the exam: name the strategy, prove it with price and cost against rivals, test whether it lasts and say what changes as the industry matures.',
]

KEYWORDS = [
    ("Competitive advantage", "a feature that lets the firm earn a persistently higher profit rate than its rivals; it must matter to customers and last."),
    ("Cost leadership", "being the lowest-cost producer in the industry, so the firm can match rivals' prices and still earn more."),
    ("Differentiation", "offering something unique and valuable that customers pay a premium for, larger than the extra cost of providing it."),
    ("Focus", "applying low cost or differentiation to a narrow segment, niche or region instead of the whole market."),
    ("Stuck in the middle", "neither a cost lead nor a price premium: the lowest profitability in the industry."),
    ("Bowman's clock", "eight routes defined by price and perceived added value; three of them usually fail."),
    ("Blue ocean", "new market space created by value innovation: lower cost and higher buyer value at the same time, built with ERRC."),
    ("Industry life cycle", "emerging, growth, maturity and decline; the right strategy changes with the stage."),
]

SM_BIG = dict(
    title="Answering “how should it compete?”",
    sm=[
        "<b>Name</b> the generic strategy and prove it: price against rivals and cost against rivals (6.1.1).",
        "<b>Locate</b> the advantage in the value chain: which activities create the cost gap or the uniqueness (6.2.1).",
        "<b>Test</b> it against the five forces and its typical risks: can it be copied, eroded or overpriced? (6.3.1)",
        "<b>Place</b> the company and each rival on Bowman's clock; routes 6, 7 and 8 lose share (6.4.1).",
        "<b>Escape</b> a price war with a blue ocean, canvas plus ERRC (6.5.1), and <b>adjust</b> to the life-cycle stage (6.6.1).",
    ],
    rule="Strategy → source in the value chain → defence against the forces → does it last?",
)


# ------------------------------------------------------------------ 6.1 generic strategies
def fig_generic():
    s = Svg(640, 310, "Left: Porter's generic strategies grid, source of advantage against competitive scope. Right: price, cost and margin per cup for the industry average, a cost leader, a differentiator and a firm stuck in the middle.")
    s.text(225, 18, "Porter's generic strategies", size=11.5, bold=True)
    s.matrix(100, 34, 250, 200, 2, 2,
             [["McDonald's, Primark, Ryanair: the lowest cost in the industry", "Apple, Crocs, Starbucks: something unique that buyers pay more for"],
              ["Ikea: style at a low price for young, price-aware homes", "Rolls-Royce: luxury for a very small, very rich segment"]],
             titles=[["Cost leadership", "Differentiation"], ["Cost focus", "Differentiation focus"]],
             tones=[["blue", "purple"], ["blue", "purple"]], size=10,
             xticks=["Lower cost", "Uniqueness"], yticks=["Broad", "Narrow"],
             xlabel="Source of advantage", ylabel="Competitive scope")
    # right: price = cost + margin
    s.text(512, 18, "Two routes to a higher margin (€ per cup)", size=11.5, bold=True)
    s.text(512, 34, "bar = price; grey = unit cost; top = margin", size=10, color="muted")
    bars = [("Industry\naverage", 2.50, 2.10, "green"), ("Cost\nleader", 2.30, 1.70, "green"),
            ("Differen-\ntiator", 3.50, 2.80, "green"), ("Stuck in\nthe middle", 2.50, 2.30, "red")]
    base, k = 236, 48
    for i, (lab, p, c, tone) in enumerate(bars):
        bx = 404 + i * 56
        ch, mh = c * k, (p - c) * k
        s.rect(bx, base - ch, 38, ch, fill="light", stroke="line", rx=2)
        col = C["red"] if tone == "red" else C["green"]
        s.rect(bx, base - ch - mh, 38, mh, fill=col, stroke=col, rx=2, opacity=0.85)
        s.text(bx + 19, base - ch - mh - 5, "€%.2f" % p, size=10.5, bold=True)
        s.text(bx + 19, base - ch / 2, "cost\n%.2f" % c, size=10, color="muted", valign="middle")
        s.text(bx + 19, base + 13, lab, size=10, color="fg")
        m = p - c
        s.text(bx + 19, base + 44, "€%.2f" % m, size=10.5, bold=True, color="red" if tone == "red" else "green")
        s.text(bx + 19, base + 57, "%d%%" % round(100 * m / p), size=10, color="muted")
    s.line(398, base, 626, base, color="muted")
    return s.render()


def mini_generic():
    s = Svg(200, 110, "Porter's U curve: profitability is high for focused firms and for cost leaders with a big share, and lowest in the middle.")
    s.line(20, 92, 192, 92, color="muted")
    s.line(20, 92, 20, 8, color="muted")
    s.vtext(11, 50, "return", size=9, color="muted", bold=False)
    s.path("M28,22 Q105,150 182,22", color="blue", sw=2)
    s.circle(28, 22, 3.5, tone="solid_blue")
    s.circle(182, 22, 3.5, tone="solid_blue")
    s.circle(105, 86, 4, tone="solid_red")
    s.text(34, 16, "focus", size=9.5, color="blue", bold=True, anchor="start")
    s.text(176, 16, "cost leader", size=9.5, color="blue", bold=True, anchor="end")
    s.text(86, 104, "stuck in the middle", size=9.5, color="red", bold=True)
    s.text(192, 104, "share →", size=9, color="muted", anchor="end")
    return s.render()


# ------------------------------------------------------------------ 6.2 sources in the value chain
def mini_sources():
    s = Svg(200, 110, "Experience curve: unit cost falls from 100 to 80, 64 and 51 as cumulative volume doubles from 1,000 to 8,000 units.")
    s.line(24, 92, 192, 92, color="muted")
    s.line(24, 92, 24, 6, color="muted")
    pts = [(40, 100), (80, 80), (120, 64), (160, 51)]
    xy = [(x, 92 - c * 0.75) for x, c in pts]
    s.path("M40,17 C60,25 66,30 80,32 C100,36 104,42 120,44 C140,47 146,51 160,53.8", color="blue", sw=2)
    for (x, c), (_, y) in zip(pts, xy):
        s.circle(x, y, 3.2, tone="solid_blue")
        s.text(x, y - 6, "%d" % c, size=9, bold=True)
    for x, lab in zip([40, 80, 120, 160], ["1k", "2k", "4k", "8k"]):
        s.text(x, 103, lab, size=9, color="muted")
    s.text(192, 14, "−20% per doubling", size=9.5, color="blue", bold=True, anchor="end")
    return s.render()


# ------------------------------------------------------------------ 6.3 five forces and risks
def mini_risks():
    s = Svg(200, 110, "The advantage in the centre, with arrows from rivals, entrants, buyers, suppliers and substitutes stopped by short green shields.")
    s.box(70, 39, 60, 36, "cost or\nuniqueness", tone="solid_blue", size=9, rx=6, pad=2)
    g = C["green"]
    # top: rivals
    s.text(100, 11, "rivals", size=9.5)
    s.arrow(100, 15, 100, 32, color="red", sw=1.2)
    s.line(88, 36, 112, 36, color=g, sw=3)
    # bottom: substitutes
    s.text(100, 107, "substitutes", size=9.5)
    s.arrow(100, 97, 100, 82, color="red", sw=1.2)
    s.line(88, 78, 112, 78, color=g, sw=3)
    # left: entrants, buyers
    for y, lab in [(48, "entrants"), (66, "buyers")]:
        s.text(2, y + 3, lab, size=9.5, anchor="start")
        s.arrow(48, y, 62, y, color="red", sw=1.2)
        s.line(67, y - 7, 67, y + 7, color=g, sw=3)
    # right: suppliers
    s.text(196, 60, "suppliers", size=9.5, anchor="end")
    s.arrow(152, 57, 137, 57, color="red", sw=1.2)
    s.line(133, 50, 133, 64, color=g, sw=3)
    return s.render()


# ------------------------------------------------------------------ 6.4 Bowman's clock
def mini_bowman():
    s = Svg(200, 110, "Value for money: points above the diagonal where value equals price gain share; points below lose share.")
    s.polygon([(22, 96), (186, 12), (192, 12), (192, 96)], fill="red_s", stroke="none", sw=0)
    s.line(22, 96, 192, 96, color="muted")
    s.line(22, 96, 22, 6, color="muted")
    s.line(22, 96, 186, 12, color="fg", dash="4 3")
    s.vtext(12, 52, "value", size=9, color="muted", bold=False)
    s.text(192, 107, "price →", size=9, color="muted", anchor="end")
    s.text(30, 16, "better value:", size=9.5, color="green", bold=True, anchor="start")
    s.text(30, 27, "gains share", size=9.5, color="green", bold=True, anchor="start")
    s.circle(112, 34, 4, tone="solid_green")
    s.text(188, 68, "worse value:", size=9.5, color="red", bold=True, anchor="end")
    s.text(188, 79, "loses share", size=9.5, color="red", bold=True, anchor="end")
    s.circle(120, 86, 4, tone="solid_red")
    return s.render()


# ------------------------------------------------------------------ 6.5 blue ocean
WII = [("Price", 4.5, 2, "orange"), ("Graphics\npower (HD)", 5, 2, "orange"), ("Film\nplayback", 4, 0, "red"),
       ("Hard-core\ngames", 5, 2.5, "orange"), ("Ease of\nuse", 2, 5, "green"), ("Motion\ncontrol", 0.3, 5, "blue"),
       ("Family and\ngroup play", 1.5, 4.5, "green")]


def mini_blue():
    s = Svg(200, 110, "ERRC grid: eliminate and reduce lower the cost; raise and create add buyer value.")
    cells = [(6, 6, "Eliminate", "red", "cost ↓"), (102, 6, "Raise", "green", "value ↑"),
             (6, 58, "Reduce", "orange", "cost ↓"), (102, 58, "Create", "blue", "value ↑")]
    for x, y, t, tone, d in cells:
        s.box(x, y, 92, 46, d, title=t, tone=tone, size=9.5, title_size=10.5, rx=6, pad=3)
    return s.render()


# ------------------------------------------------------------------ 6.6 life cycle
def mini_life():
    s = Svg(200, 110, "Sales and profit over the life cycle: profit is negative at first, peaks before sales and turns negative again in decline.")
    s.line(12, 80, 194, 80, color="muted", dash="3 3")
    for x in (54, 100, 150):
        s.line(x, 6, x, 94, color="light")
    s.path("M12,80 C40,79 60,50 100,26 C130,10 160,18 194,44", color="blue", sw=2)
    s.path("M12,80 C26,96 44,98 62,72 C78,46 92,36 108,40 C134,46 160,74 194,96", color="green", sw=2)
    s.text(46, 40, "sales", size=9.5, color="blue", bold=True, anchor="end")
    s.text(160, 56, "profit", size=9.5, color="green", bold=True, anchor="start")
    for x, lab in [(33, "intro"), (77, "growth"), (125, "maturity"), (172, "decline")]:
        s.text(x, 106, lab, size=9, color="muted")
    return s.render()


# ------------------------------------------------------------------ backup slides (calculations and the course case)
def _calc(s, x, y, w, rows, rh=40, tone="blue", size=10.5, start=1):
    """Numbered calculation rows: (heading, formula with **result**). Raises if a line would not fit."""
    for i, (h, f) in enumerate(rows):
        yy = y + i * rh
        if i:
            s.line(x, yy - 6, x + w, yy - 6, color="light", sw=1)
        if tone == "purple":
            s.circle(x + 9, yy + 8, 9, tone="solid_blue", fill="purple", stroke="purple", text=str(start + i), size=10, bold=True)
        else:
            s.circle(x + 9, yy + 8, 9, tone="solid_" + tone, text=str(start + i), size=10, bold=True)
        s.text(x + 25, yy + 12, h, size=size, bold=True, color=tone, anchor="start")
        s.text(x + 25, yy + 28, f, size=size, anchor="start")
        for t in (h, f):
            if text_width(t, size, True) > w - 28:
                raise ValueError("calc row too wide: " + t)
    return y + len(rows) * rh


def calc_price_war():
    s = Svg(640, 296, "Margin per cup before and after a 12 percent price cut: the cost leader falls from 0.60 to 0.32 euros, the chain stuck in the "
                      "middle from 0.20 to minus 0.10, the differentiator keeps 0.70 if its buyers stay loyal.")
    s.text(20, 20, "Margin per cup (€), before and after the cut", size=11, bold=True, anchor="start")
    base, k = 196, 190
    py = lambda v: base - v * k
    s.line(60, base, 330, base, color="muted")
    s.text(54, base + 4, "0", size=10, color="muted", anchor="end")
    groups = [(110, "A: cost\nleader", 0.60, 2.30 * 0.88 - 1.70, "blue"),
              (200, "C: stuck in\nthe middle", 0.20, 2.50 * 0.88 - 2.30, "red"),
              (290, "B: differen-\ntiator", 0.70, 0.70, "purple")]
    for x, lab, a, b, c in groups:
        for j, (v, f) in enumerate([(a, "light"), (b, c)]):
            bx = x - 30 + j * 32
            top, bot = min(py(v), base), max(py(v), base)
            s.rect(bx, top, 28, max(bot - top, 1), fill=C[f] if f == "light" else C[c], stroke=C["line"] if f == "light" else C[c], rx=2,
                   opacity=None if f == "light" else 0.85)
            ty = top - 5 if v >= 0 else bot + 13
            s.text(bx + 14, ty, ("%.2f" % v).replace("-", "−"), size=10, bold=True, color="fg" if j == 0 else c)
        s.text(x, 248, lab, size=10, color="muted")
    s.legend(64, 288, [("grey", "before")], size=10)
    s.text(130, 289, "coloured: after a 12% cut (B: if buyers stay loyal)", size=10, color="muted", anchor="start")
    _calc(s, 352, 26, 278, [
        ("A, cost leader", "2.30 × 0.88 = 2.02; − 1.70 = **€0.32** (16%)"),
        ("C, stuck in the middle", "2.50 × 0.88 = 2.20; − 2.30 = **−€0.10**"),
        ("B, differentiator", "loyal buyers: keeps €3.50 and **€0.70**"),
        ("If B had to follow", "3.50 × 0.88 = 3.08; − 2.80 = **€0.28**"),
        ("So", "C must choose: **cut cost or add value**"),
    ], size=10.5)
    return s.render()


def calc_experience():
    s = Svg(640, 286, "An 80 percent experience curve: unit cost falls from 120 euros at 10,000 units to 96, 76.80 and 61.44 euros at 20,000, 40,000 "
                      "and 80,000 units; the rival at 40,000 units is 36 percent cheaper.")
    xs = [84 + i * 76 for i in range(4)]
    py = lambda c: 240 - (c - 50) * 2.2
    for c in (60, 90, 120):
        s.line(64, py(c), 330, py(c), color="light", sw=1)
        s.text(58, py(c) + 4, "%d" % c, size=10, color="muted", anchor="end")
    s.line(64, 240, 330, 240, color="muted")
    s.line(64, 56, 64, 240, color="muted")
    s.vtext(22, 148, "unit cost (€)", size=10.5)
    costs = [120 * 0.8 ** i for i in range(4)]
    pts = [(x, py(c)) for x, c in zip(xs, costs)]
    s.path("M" + " L".join("%.1f,%.1f" % p for p in pts), color="blue", sw=2.2)
    for i, ((x, y), c) in enumerate(zip(pts, costs)):
        s.circle(x, y, 4.5, tone="solid_orange" if i in (0, 3) else ("solid_red" if i == 2 else "solid_blue"))
        s.text(x, 256, ["10k", "20k", "40k", "80k"][i], size=10, color="muted")
    s.text(pts[0][0] + 9, pts[0][1] - 6, "us today: €120", size=10, bold=True, color="orange", anchor="start")
    s.text(pts[1][0] + 9, pts[1][1] - 6, "€96", size=10, bold=True, color="blue", anchor="start")
    s.text(pts[2][0] + 9, pts[2][1] - 10, "rival today: €76.80", size=10, bold=True, color="red", anchor="start")
    s.text(pts[3][0] - 8, pts[3][1] + 20, "we reach €61.44 at 80k", size=10, bold=True, color="orange", anchor="end")
    s.text(197, 276, "Cumulative units (each step doubles)", size=10.5, bold=True)
    s.text(322, 70, "−20% per doubling", size=10, bold=True, color="blue", anchor="end")
    _calc(s, 352, 26, 278, [
        ("Each doubling", "unit cost × 0.8 on an 80% curve"),
        ("Rival at 40,000: two doublings", "120 × 0.8 × 0.8 = **€76.80** (−36%)"),
        ("Our target €61.44", "120 × 0.8³: three doublings = **80,000 units**"),
        ("By then", "the rival has moved further down the curve"),
        ("So", "we cannot win on cost: **differentiate or focus**"),
    ], size=10.5)
    return s.render()


def calc_road_maps():
    s = Svg(640, 272, "Harvest or sell for a fictional maker of printed road maps: harvesting yields 4, 3, 2 and 1.5 million euros over four years, "
                      "worth 8.6 million today at 10 percent, less than a 9 million offer.")
    xs = [220 + t * 62 for t in range(4)]
    s.text(20, 26, "Year", size=10.5, bold=True, color="muted", anchor="start")
    for t, x in enumerate(xs):
        s.text(x, 26, "%d" % (t + 1), size=10.5, bold=True, color="muted")
    rows = [("Harvest cash (€m)", ["4.0", "3.0", "2.0", "1 + 0.5"], "fg", False),
            ("Factor at 10%", ["%.3f" % (1 / 1.1 ** (t + 1)) for t in range(4)], "fg", False),
            ("Value today (€m)", ["%.2f" % (c / 1.1 ** (t + 1)) for t, c in enumerate([4, 3, 2, 1.5])], "green", True)]
    for i, (lab, vals, c, b) in enumerate(rows):
        y = 52 + i * 26
        s.line(14, y - 17, 440, y - 17, color="light", sw=1)
        s.text(20, y, lab, size=10.5, bold=True, anchor="start")
        for x, v in zip(xs, vals):
            s.text(x, y, v, size=10.5, color=c, bold=b)
    s.line(14, 117, 440, 117, color="light", sw=1)
    _calc(s, 20, 134, 420, [
        ("Diagnosis", "structural decline, unfavourable, no strengths: **quick divestment**"),
        ("Discount the harvest", "3.64 + 2.48 + 1.50 + 1.02 = **€8.6m** (assets sold in year 4)"),
        ("Compare", "€8.6m < €9.0m offer: **sell now**, while a consolidator still pays"),
    ], size=10.5, tone="green")
    s.text(552, 26, "€m today", size=10.5, bold=True, color="muted")
    base, k = 232, 20
    y = base
    for t, v in enumerate([4 / 1.1, 3 / 1.1 ** 2, 2 / 1.1 ** 3, 1.5 / 1.1 ** 4]):
        h = v * k
        s.rect(482, y - h, 56, h, fill="green" if t % 2 == 0 else "green_s", stroke="green", rx=0, opacity=0.85 if t % 2 == 0 else None)
        s.text(510, y - h / 2 + 4, "%.2f" % v, size=10, bold=True, color="white" if t % 2 == 0 else "green")
        y -= h
    s.text(510, y - 6, "8.6", size=11, bold=True, color="green")
    s.rect(562, base - 9 * k, 56, 9 * k, fill="blue", stroke="blue", rx=0, opacity=0.85)
    s.text(590, base - 9 * k - 6, "9.0", size=11, bold=True, color="blue")
    s.line(472, base, 628, base, color="muted")
    s.text(510, base + 14, "harvest", size=10, color="muted")
    s.text(590, base + 14, "offer", size=10, color="muted")
    return s.render()


# ------------------------------------------------------------------ chapters
CHAPTERS = [
    dict(
        title="Cost, differentiation or focus: Porter's generic strategies",
        lead="A business earns above the average in only two ways: a lower cost, or a higher price for something unique; across the market or in a niche.",
        mini=mini_generic(),
        gl="Two sources (low cost, uniqueness) × two scopes (broad, narrow); firms with neither are stuck in the middle.",
        steps=[dict(
            id="u6-generic",
            title="Two ways to earn more than the industry",
            kp="A firm has a <b>competitive advantage</b> when it earns a persistently higher profit rate than its rivals. "
               "Porter shows that there are only two ways to get one, a lower cost or a higher price for something unique, and that each can be "
               "pursued across the whole market or in a niche. Choosing among these <b>generic strategies</b> "
               "is the core of competitive strategy.",
            fig=B.fig_frame("en"),
            ft="The framework: two sources of advantage × two scopes",
            side=["The grid crosses the source of the advantage with how much of the market the firm serves; the bars show both routes act on margin = price − unit cost."],
            cap="Porter's generic strategies and the two levers of the margin they work on, drawn without figures: the case below puts numbers on them.",
            pts=[
                ("Why only two levers", "The margin on each unit is its price minus its unit cost, so a firm can only out-earn its rivals by having a "
                 "lower cost or by charging a higher price. Everything else in this unit is a way of building one of those two gaps (the value chain, "
                 "6.2.1) or of protecting it (the five forces, 6.3.1). The gap must also last: an advantage that rivals copy within a year is a head "
                 "start, not an advantage."),
                ("Cost leadership", "The cost leader aims to be the lowest-cost producer of the whole industry and to charge a price close to the average, "
                 "so its cost gap becomes a higher margin, and in a price war it can cut further than anyone and still earn money. The low cost comes "
                 "from scale, the experience curve and processes stripped of whatever the average buyer does not value, which is why the strategy chases "
                 "share and standard products. Its limit is the product: buyers must still accept it as comparable, or the leader has to discount "
                 "until the cost gap is gone."),
                ("Differentiation", "The differentiator offers something that buyers across the market value and cannot find elsewhere, and charges a "
                 "premium for it. Uniqueness always costs something, better inputs, service, brand, so the test is not that the price is high but "
                 "that the premium exceeds the extra cost of being unique. Because loyal buyers have fewer real alternatives, differentiation also "
                 "softens rivalry and buyer power, which is how it protects the margin."),
                ("Cost focus and differentiation focus", "Focus applies one of the two logics to a single segment, niche or region that broad rivals serve badly because their offer "
                 "is built for the average buyer. It is not a third source of profit: inside the niche the firm still needs a lower cost (cost focus) "
                 "or a uniqueness worth paying for (differentiation focus). Its strength is the fit with one segment, and its weakness is size: if the "
                 "niche shrinks or a broad rival adapts to it, the advantage goes."),
                ("Stuck in the middle", "A firm that tries to be both cheap and special without leading either ends up with an average price and an "
                 "above-average cost: the lowest margin in the industry and no defence when prices fall. Porter's U curve (the mini figure of this "
                 "chapter) shows profitability high at both ends and lowest in between. The way out is a choice, cut cost to the leader's level or "
                 "invest in a uniqueness buyers will pay for, and the course insists on making it."),
            ],
            how=["To use the framework in a case, name the strategy and prove it with the two comparisons it rests on: the firm's price against its "
                 "rivals' and its unit cost against theirs. Then trace where the gap is built in the value chain (6.2.1) and test whether it survives "
                 "the five forces (6.3.1)."],
            case=dict(name="Starbucks", ctx=[
                "Starbucks sells coffee as an experience: the café as a “third place” between home and work, arabica beans it roasts itself, drinks "
                "made to order by trained baristas, its own stores in busy locations and a loyalty app. Its rivals occupy the other squares of Porter's "
                "grid: McDonald's brought espresso drinks to fast-food prices with McCafé, supermarkets sell capsules for home, and specialty roasters "
                "serve connoisseurs. The case turns on one question, whether customers will keep paying the premium. Starbucks answered McCafé without "
                "cutting its own prices: it sold a cheaper second brand, Seattle's Best, through Burger King and Subway, and in 2008 it closed its US "
                "stores for an afternoon to retrain its baristas. The euros per cup below are illustrative, chosen to make each point of the theory visible."]),
            figs=[
                dict(case=True, t="Generic strategies: Starbucks is coffee's broad differentiator", fig=B.ex_tree("en"),
                     cap="Two questions, the source of the advantage and then the scope, place each player of the coffee market; positions read from the case, not market shares.",
                     side=["Starbucks answers uniqueness and the whole market. The mid-market chains answer neither, so they have no cost gap and no premium to fall back on."]),
                dict(case=True, t="Two levers: McCafé wins with its cost, Starbucks with its price", fig=B.ex_gaps("en"),
                     cap="Each player's price and unit cost measured from the average café's €2.50 and €2.10 (illustrative euros); the solid bar is the lever that pays.",
                     side=["McCafé's extra margin comes from its cost, €0.40 below the average; Starbucks' from its price, €1.00 above it. The mid-market chain only adds cost."]),
                dict(case=True, t="Cost leadership: McCafé charges less than the average café, earns more", fig=B.ex_cost("en"),
                     cap="Where McCafé's €0.40 cost gap per cup comes from (illustrative split).",
                     side=["Each saving is a cost driver of the value chain (6.2.1). A cost 19% below the average pays for a price 8% below it and still leaves more margin."]),
                dict(case=True, t="Differentiation: a €1.20 premium over a €1.10 cost of uniqueness", fig=B.ex_premium("en"),
                     cap="One cup at McCafé and at Starbucks: the extra cost of each source of uniqueness against the premium (illustrative).",
                     side=["The premium over the cost leader must exceed the extra cost of uniqueness. The cushion is thin, so Starbucks defends the experience, not the price."]),
                dict(case=True, t="Stuck in the middle: a 12% price cut sinks only the mid-market chain", fig=B.ex_price_war("en"),
                     cap="Margins per cup when McCafé and supermarket capsules force a 12% price cut (worked example 1 of this unit uses the same figures).",
                     side=["The leader's cost gap and the differentiator's loyal buyers absorb the cut; the chain in the middle has neither (buyer power, 3.3.1)."]),
            ],
            trap="Focus is not a third way to make money, and a high price is not differentiation: if buyers do not perceive the extra value, the firm "
                 "is on Bowman's route 6 (6.4.1), charging more for the same.",
            sm=["<b>Margin = price − cost</b>: cost leaders win on cost, differentiators on price; stuck in the middle wins on neither.",
                "Prove the strategy with two comparisons: price against rivals and cost against rivals. Starbucks = broad differentiation."],
            rule="Choose cost or differentiation, broad or narrow, and prove it with price and cost against rivals.",
        )],
    ),
    dict(
        title="Where the advantage comes from: the value chain, activity by activity",
        lead="Low cost and uniqueness are built in specific activities of the value chain; digital technology adds new levers to both.",
        mini=mini_sources(),
        gl="Each activity can lower cost (scale, experience, location) or add uniqueness (inputs, quality, image, service).",
        steps=[dict(
            id="u6-sources",
            title="Cost drivers and uniqueness drivers along the value chain",
            kp="A generic strategy says where the firm wants to stand; the <b>value chain</b> (4.2.1) shows where the advantage is "
               "actually built. Every activity can be run to <b>lower its cost</b> or to <b>add uniqueness</b> the buyer pays for, and the firm's cost "
               "gap or premium is the sum of those choices, activity by activity. Proving an advantage in a case means pointing to the activities "
               "that create it.",
            fig=B.fig_chain("en"),
            ft="Cost drivers and uniqueness drivers in each value-chain activity",
            side=["Each column is one primary activity: above it, how a cost leader lowers its cost; below, how a differentiator makes it unique. "
                  "The firm chooses column by column."],
            cap="Porter's value chain with the two kinds of driver in each primary activity and in the support activities, drawn without a company.",
            pts=[
                ("The chain locates the advantage", "The generic strategy (6.1.1) names the gap a firm wants, a lower cost or a higher price; the value "
                 "chain (4.2.1) shows where that gap is built. Each of the five primary and four support activities has a cost and can add something "
                 "the buyer values, and the margin is what buyers pay minus the cost of all of them. A cost gap or a premium is therefore the sum of "
                 "many small differences, activity by activity, which is how a claimed advantage is proved rather than asserted. It is also why a "
                 "well-built advantage is hard to copy: a rival must match a whole system of activities that fit together, not one trick (VRIO, 4.3.1)."),
                ("Cost drivers", "A cost driver is a structural factor that sets the cost of an activity: scale, which spreads fixed costs and buys on "
                 "better terms; capacity utilisation; location, near cheap inputs or in a dense network; the design of the product and the process, "
                 "with fewer parts, steps and options; and lean overheads. The cost leader runs every activity against these drivers, which is why it "
                 "accepts a narrower, more standard offer: each option it removes is a cost it no longer carries. A driver creates an advantage only if "
                 "rivals cannot reach it as easily; buying power that every large rival also has is parity, not leadership."),
                ("The experience curve", "The strongest cost driver in many industries is learning: workers, processes and suppliers improve with "
                 "cumulative output. On an 80% curve every doubling of cumulative volume cuts unit cost by 20%, so €100 at 1,000 units becomes €80 at "
                 "2,000, €64 at 4,000 and €51 at 8,000. The firm with the largest cumulative volume has the lowest cost, which is why cost leaders chase "
                 "share and why the BCG matrix (4.5.1) uses relative share as a proxy for relative cost. The curve stops protecting when technology "
                 "changes, because the new process starts a new curve and old experience is worth little, and when the race for volume makes the firm "
                 "too rigid to follow demand."),
                ("Uniqueness drivers", "A uniqueness driver is what makes an activity worth more to the buyer: better inputs, fewer defects, features "
                 "rivals lack, image, the right location, faster or more personal service. Together with efficiency, the cost side, they make up "
                 "the four building blocks of advantage: efficiency, quality, innovation and responsiveness to customers. A differentiator spends on the drivers the buyer "
                 "can see and will pay for, and the test is the one of 6.1.1: the premium they earn must exceed what they cost. Uniqueness built in "
                 "several activities that reinforce one another lasts longer than a single feature, which a rival can copy in a season."),
                ("Linkages and trade-offs", "Activities are linked, so a choice in one changes the cost or the value of another, and the same activity "
                 "can be run for low cost or for uniqueness but rarely for both. This is why a differentiator still controls cost, but only in the "
                 "activities the buyer does not notice, and why a cost leader cannot cut quality below what buyers accept as comparable. The dangerous "
                 "move is a saving in a visible activity: it lowers the unit cost but removes part of what justified the premium. It must be tested "
                 "like a price rise, against the share of buyers the firm can afford to lose (break-even, 5.2.1)."),
                ("Digital levers", "Digital technology adds levers to the three strategies. For cost, it cuts transaction costs, with orders and payments "
                 "that need no staff, and removes intermediaries. For differentiation, it allows mass customisation and personal offers built on customer "
                 "data. For focus, it lets a small firm reach a scattered niche online and answer it quickly. Because any rival can buy the same tools, a "
                 "digital lever rarely creates an advantage on its own: it creates one when it reinforces the activities the strategy already rests on, "
                 "and it can erode one when its speed crowds out the experience buyers paid for."),
            ],
            how=["In a case answer, do not recite the nine activities. Start from the strategy named in 6.1.1 and take the three or four activities "
                 "where the case gives evidence: say whether the firm lowers cost or adds uniqueness there, with the fact that shows it. Then look for a "
                 "linkage, a saving that touches what the buyer sees, and test it with numbers."],
            case=dict(name="Starbucks", ctx=[
                "Starbucks' premium is not one feature but a chain of choices. It buys only arabica beans under its own ethical-sourcing standards, "
                "roasts them in its own plants, has trained baristas make each drink to order, runs most of its US stores itself instead of franchising "
                "them, and has historically spent little on advertising, letting the stores, the cups and later its Rewards app carry the brand. All of "
                "this costs money, so the rest of the chain has to be run for cost. In February 2007 Howard Schultz warned in an internal memo that some "
                "efficiency moves, such as automatic espresso machines that hid the barista and sealed bags that kept the aroma of coffee out of the "
                "store, were turning the experience into a commodity; a year later, back as CEO, he closed the US stores for three hours to retrain the "
                "baristas. The euros per cup are illustrative and the same as in 6.1.1."]),
            figs=[
                dict(t="The calculation: the 80% experience curve", fig=calc_experience(),
                     cap="Our firm at 10,000 units and a rival at 40,000 on the same 80% curve (worked example 3): each doubling of output cuts unit cost by 20%.",
                     side=["Each step right doubles cumulative output and cuts unit cost by 20%; the rival with four times our volume is already 36% "
                           "cheaper (worked example 3)."]),
                dict(case=True, t="Uniqueness drivers: Starbucks spends where buyers look, saves out of sight",
                     fig=B.ex_sight("en"),
                     cap="Starbucks' activities split by what the buyer can see: the extra cost per cup over McCafé's plain cup above the line, the "
                         "savings below it (illustrative euros).",
                     side=["The €1.10 of uniqueness sits in the coffee, the store and the barista, which the buyer meets every visit; buying, roasting, "
                           "deliveries and advertising are run for cost."]),
                dict(case=True, t="Linkages: automatic machines cut cost but hid the barista",
                     fig=B.ex_linkage("en"),
                     cap="One change in operations with two opposite effects, from Howard Schultz's 2007 memo; the calculation is illustrative.",
                     side=["A saving the buyer can see is tested like a price rise: at a margin of €0.80 instead of €0.70, losing more than one cup in "
                           "eight leaves profit lower."]),
            ],
            trap="Do not recite the value chain in general: tie each activity to the strategy with a case fact. And a saving is not automatically "
                 "good news for a differentiator: a cut the buyer can see is a cut in the premium, just as a cost leader cannot cut quality below "
                 "what buyers accept.",
            sm=["Cost drivers: scale, the experience curve (−20% per doubling on an 80% curve), location, simple design, lean overheads. Uniqueness "
                "drivers: inputs, quality, innovation, image, service.",
                "Starbucks: €1.10 of extra cost a cup in beans, stores and baristas; a saving the buyer sees (automatic machines, 2007) is tested like a price rise."],
            rule="Every claimed advantage must point to an activity of the value chain and a case fact.",
        )],
    ),
    dict(
        title="Does the advantage protect the margin? Each strategy against the five forces",
        lead="A good generic strategy shields the margin from all five forces; each one also fails in typical ways.",
        mini=mini_risks(),
        gl="Low cost and uniqueness both shield the margin from the five forces, until they are copied or eroded.",
        steps=[dict(
            id="u6-risks",
            title="How each generic strategy defends, and how it fails",
            kp="A generic strategy is an advantage only if it protects the margin from Porter's <b>five forces</b> (3.3.1): rivals, "
               "entrants, buyers, suppliers and substitutes each try to take part of it. Cost leadership defends through <b>price</b>, "
               "differentiation through <b>loyalty</b>, and focus through its fit with one segment. Testing the strategy force by force, and naming "
               "the way it typically fails (its desventajas), is how you judge whether the advantage will last.",
            fig=B.fig_shields("en"),
            ft="Each generic strategy against the five forces, and how it fails",
            side=["Read a row to see how each strategy defends against one force; the red row shows how each one typically fails, usually through "
                  "the force it defends worst."],
            cap="How cost leadership, differentiation and focus defend the margin against each force (white cells), and their typical risks (red row).",
            pts=[
                ("Cost leadership defends through price", "The cost leader can set its price at a level where rivals stop making money and still earn "
                 "a margin, so a price war hurts the others first. Buyers can push its price down only to the cost of the next most efficient rival, "
                 "which leaves the leader's gap intact; scale and experience are a cost barrier entrants must climb before they earn anything; and a "
                 "low cost leaves room to absorb a rise in input prices. Substitutes pull less because its price is already low. Every one of these "
                 "defences lasts exactly as long as the cost gap does."),
                ("Differentiation defends through loyalty", "Buyers who value something unique have fewer real alternatives, so they compare prices "
                 "less, which softens rivalry and buyer power at once. Brand loyalty is a barrier that entrants must pay to overcome, and the higher "
                 "margin leaves room to absorb a supplier's price rise or to pass it on. The defence lives in the buyer's perception: it holds only "
                 "while buyers see the difference, which is why a differentiator under attack defends the experience rather than cutting its price."),
                ("Focus defends through fit", "A focused firm serves one segment better than broad rivals because its whole value chain is built for "
                 "that buyer. Inside the niche it borrows one of the two defences, a lower cost or a uniqueness the segment pays for, and its "
                 "specialised knowledge deters entrants. Its weak spot is size: small volumes buy on worse terms from suppliers, so the margin must "
                 "come from the fit, not from scale."),
                ("Risks of cost leadership", "A cost lead fails in typical ways: rivals copy the process or reach the same scale; the input it depends "
                 "on gets dearer, such as energy or labour in one country; a new technology starts a new experience curve and makes the old one "
                 "worthless; and the drive for volume and standard products makes the firm too rigid to see that buyers now want something else. A "
                 "lead built on one cheap input is the most fragile of all."),
                ("Risks of differentiation", "Uniqueness fails when buyers stop valuing it or get more of it than they want, when the premium grows "
                 "larger than the difference they perceive (a recession makes this sudden), when rivals copy the visible features at a lower price, "
                 "and when line extensions or rapid growth dilute the brand. Imitation and substitutes usually breach the defence first, because they "
                 "give the buyer most of the value for less. Then the test of 6.1.1 fails: the premium shrinks below the extra cost of uniqueness, and "
                 "the differentiator earns less per unit than the cost leader."),
                ("Risks of focus", "A focused firm loses when its cost edge erodes because the segment is too small to give scale, when broad rivals "
                 "adapt their offer to the niche, when new focused entrants split the segment further, or when the niche itself shrinks. Its defence is "
                 "narrower than a broad strategy's and must be renewed as the segment changes."),
            ],
            how=["In a case, take the strategy named in 6.1.1 and write one sentence per force: does the strategy hold it back, and with which fact? "
                 "Then name the main risk, the force most likely to breach the defence, and put a number on it: how much margin is lost if that force tightens."],
            case=dict(name="Starbucks", ctx=[
                "Every force has tested Starbucks' differentiation. Rivals copied the core product: Dunkin' added espresso drinks in the 2000s and "
                "McDonald's rolled out McCafé espresso drinks across the US in 2008 and 2009, at lower prices. Substitutes grew at home with capsule and "
                "pod machines, and Starbucks answered by selling its own coffee for home: VIA instant coffee from 2009 and K-Cup pods from 2011. The 2008 "
                "recession then made the premium look too high, just when fast growth had stretched the brand. Entrants, buyers and suppliers, by "
                "contrast, have rarely squeezed it: the brand and the store network are hard to match, millions of individual customers have little "
                "power, and the margin absorbs rises in the price of arabica. The euros per cup are illustrative and the same as in 6.1.1."]),
            figs=[
                dict(case=True, t="Differentiation defends through loyalty: rivals and substitutes got through",
                     fig=B.ex_pressure("en"),
                     cap="The five forces pressing on Starbucks' premium, each with a fact from the case: loyalty stops three of them at the ring.",
                     side=["Rivals and substitutes got through because they gave buyers most of the value for less: imitation and substitutes, "
                           "the two risks a differentiator must watch."]),
                dict(case=True, t="Risks of differentiation: below a €1.10 premium, McCafé earns more a cup",
                     fig=B.ex_imitation("en"),
                     cap="Starbucks' margin per cup against the premium it can charge over McCafé, with the per-cup figures of 6.1.1 (illustrative).",
                     side=["Each 10 cents of premium lost is a seventh of Starbucks' margin. That is why it answered McCafé by retraining baristas, "
                           "not by cutting its price."]),
            ],
            trap="Do not call a strategy good in general: it is good against specific forces, and the risk to name is the force most likely to "
                 "breach it. A cost lead built on one cheap input, or a premium that rests on features rivals can copy, is fragile.",
            sm=["<b>Cost</b> defends through price (survives price wars, resists buyers, scale deters entry); <b>differentiation</b> through loyalty "
                "(fewer alternatives, room in the margin); <b>focus</b> through fit.",
                "Risks: imitation, dearer inputs, obsolete experience (cost); premium too high, copies, dilution (differentiation); niche too small "
                "(focus). Starbucks: a premium under €1.10 over McCafé no longer pays."],
            rule="Test the strategy force by force, then name its main risk with a case fact.",
        )],
    ),
    dict(
        title="Bowman's clock: price against perceived value",
        lead="Customers compare two things, price and perceived value; the strategy clock turns them into eight routes, three of which fail.",
        mini=mini_bowman(),
        gl="Eight routes from price and perceived value: price, hybrid and differentiation routes work; price up without value fails.",
        steps=[dict(
            id="u6-bowman",
            title="Eight routes on the strategy clock",
            kp="Bowman's strategy clock looks at competitive strategy through the buyer's eyes. Buyers compare two things, the "
               "<b>price</b> they pay and the <b>added value</b> they perceive, against the market average, and the eight directions in which a firm "
               "can move away from that average are eight routes: price-based, hybrid, differentiation and three that usually fail. Where Porter's "
               "grid (6.1.1) starts from the firm's cost, the clock starts from the buyer's perception.",
            fig=B.fig_clock("en"),
            ft="Bowman's clock: eight routes from price and perceived value",
            side=["Each route is a direction away from the market average: up is more perceived value, right a higher price. Routes 6, 7 and 8 "
                  "charge more or give less for nothing."],
            cap="The strategy clock: price on the horizontal axis, perceived added value on the vertical one; the shaded quarter holds the routes "
                "that usually fail.",
            pts=[
                ("Two axes, judged by the buyer", "The clock measures price and perceived added value relative to the market average, as the buyer "
                 "sees them. Perceived value is what the buyer believes it gets, quality, image, service, convenience, and it can differ from the real "
                 "quality or from the cost of providing it. A route is a direction of movement away from the average, and a position lasts only while "
                 "rivals stay where they are: when they move, the average moves with them."),
                ("Price-based routes (1 and 2)", "Route 1, no frills, offers a basic product at the lowest price to the buyers who decide on price "
                 "alone; route 2 offers about the same perceived value as rivals at a lower price. Both need a cost structure that pays for the low "
                 "price, so they rest on cost leadership (6.1.1): a firm on route 2 without the lowest cost starts a price war it cannot win, because "
                 "rivals can follow and nothing in the value keeps buyers loyal."),
                ("The hybrid route (3)", "Route 3 offers more perceived value at a lower price, the combination Porter warned against. It works when "
                 "the business model delivers both at once, so that the low cost and the extra value come from the same choices, for instance buyers "
                 "doing part of the work, or scale concentrated on the few things buyers value most. It is the route of the challengers that gain "
                 "share fastest, and the hardest for incumbents to answer."),
                ("Differentiation routes (4 and 5)", "Route 4 offers more perceived value at a similar or higher price to the broad market; route 5 "
                 "offers much more value to one segment at a clear premium, the differentiation focus of 6.1.1. Both work only while the value gap "
                 "the buyer perceives is at least as large as the price gap. The firm must keep renewing what makes it different: when rivals copy it, "
                 "or the firm itself dilutes it, it slides towards route 6 without touching its price."),
                ("Failure routes (6, 7 and 8)", "Route 6 raises the price with no extra value, which works only if rivals raise theirs too; route 7 "
                 "raises the price and lowers the value, which only a monopoly can sustain; route 8 cuts the value at the same price and loses share "
                 "as soon as buyers notice. Firms rarely choose these routes. They drift into them when their perceived value falls behind, through "
                 "imitation, a diluted brand or neglected quality, which is why the clock is read over time, not once."),
                ("Value for money", "To place firms with numbers, build indices with the market average at 100 for both price and perceived value, "
                 "and divide value by price. Above 1 the buyer gets more than it pays for and the firm should gain share; below 1 it is in or near the "
                 "failure zone. The ratio links the clock to Porter's test: a differentiator's price index can be well above 100 as long as its value "
                 "index is higher still."),
            ],
            how=["In a case, place the company and two or three rivals on the clock with indices built from case data (price lists, ratings, reviews, "
                 "share trends), compute value for money for each, and say which way each one is drifting. A firm losing share at an unchanged price "
                 "is usually sliding towards route 6 or 8: the remedy is to restore perceived value or to cut the price."],
            case=dict(name="Starbucks", ctx=[
                "Seen from the customer's side, the coffee market spreads around the clock. Supermarket capsules give the cheapest cup at home, "
                "McDonald's sells espresso drinks under the McCafé brand at fast-food prices, mid-market chains charge about the average price for an "
                "ordinary experience, Starbucks charges a clear premium for its experience, and specialty roasters charge more again for single-origin "
                "coffee. In 2007 and 2008 Starbucks' own position moved: Howard Schultz warned that the experience was being diluted, McCafé narrowed "
                "the gap at a lower price, and in the recession Starbucks' US comparable sales fell. Prices come from 6.1.1, with the average café's "
                "€2.50 as 100; the perceived-value scores are illustrative."]),
            figs=[
                dict(case=True, t="Price and value: Starbucks gives more than it charges, mid-market less",
                     fig=B.ex_dumbbell("en"),
                     cap="Each player's price index and perceived value index, with the average café at 100; prices from the cups of the first chapter, "
                         "value scores illustrative.",
                     side=["Where the value dot sits right of the price dot, buyers get more than they pay for. The mid-market chain charges the "
                           "average price for less: route 8."]),
                dict(case=True, t="Failure routes: Starbucks' value for money fell from 1.07 to 0.93", fig=B.ex_vfm("en"),
                     cap="Price and perceived-value indices with the average café at 100; prices from 6.1.1, value scores illustrative (worked "
                         "example 4 uses the same method).",
                     side=["The price index did not move, the value index did: a differentiator can drift into the failure zone without touching "
                           "its price, so the remedy is to rebuild value."]),
            ],
            trap="Bowman uses <b>perceived</b> value, not real quality or cost: a better-made product sits on route 8 if buyers do not notice. And "
                 "route 1 is a valid strategy for price-sensitive buyers, not a failure; the failure routes are 6, 7 and 8.",
            sm=["Two axes, as the buyer sees them: price and perceived value. Routes 1–2 price, 3 hybrid, 4–5 differentiation; 6, 7 and 8 fail.",
                "Value for money = value index / price index (market = 100). Starbucks 150 / 140 = 1.07 on route 4; diluted to 130, 0.93, drifting to route 6."],
            rule="What counts is price relative to perceived value, as the customer sees it.",
        )],
    ),
    dict(
        title="Blue ocean: leaving the price war with a strategy canvas and ERRC",
        lead="Instead of beating rivals on their own factors, a blue ocean redraws the factors: eliminate and reduce some, raise and create others.",
        mini=mini_blue(),
        gl="ERRC: eliminate and reduce what costs but adds little value; raise and create what buyers value and nobody offers.",
        steps=[dict(
            id="u6-blue-ocean",
            title="The strategy canvas and the four actions (ERRC)",
            kp="A <b>red ocean</b> is an existing market where rivals fight for the same buyers on the same factors, so one firm's gain is another's "
               "loss. A <b>blue ocean</b> (Kim and Mauborgne) is new market space created by <b>value innovation</b>: a lower cost and a "
               "higher value for the buyer at the same time, which makes the competition irrelevant for a while. The tools are the <b>strategy "
               "canvas</b> and the <b>four actions</b>: eliminate, reduce, raise, create (ERRC).",
            fig=B.fig_canvas("en"),
            ft="The strategy canvas and the four actions (ERRC)",
            side=["The red curve is the industry's, where rivals look alike; the new curve drops what buyers value little and adds what nobody "
                  "offers, and ERRC lists those four moves."],
            cap="A schematic canvas, scores 0 to 5 on the factors an industry competes on, and the four actions that turn the industry's curve into a new one.",
            pts=[
                ("Red ocean and value innovation", "In a red ocean the factors of competition are given, so each firm trades more value at a higher "
                 "cost against a lower cost with less value, Porter's choice of 6.1.1, and every gain in share is a rival's loss. Value innovation "
                 "breaks the trade-off by changing the factors themselves: by dropping what buyers value little, the firm saves enough to pay for what "
                 "they value a lot. The aim is not to beat rivals on their curve but to draw a different one that brings in new demand and makes the "
                 "comparison with rivals irrelevant for a while."),
                ("The strategy canvas", "The canvas lists on its horizontal axis the factors the industry competes on, price included, and scores each "
                 "player's offer on each factor; joining the scores gives each player's value curve. When the main rivals' curves have the same shape, "
                 "the industry is a red ocean that competes on degree, not on kind. A strong new curve has focus, because it does not invest in every "
                 "factor, divergence, because its shape differs from rivals', and a tagline that sums it up in a few words."),
                ("Eliminate and reduce", "These two actions lower the cost structure. Eliminate asks which factors the industry takes for granted "
                 "should go altogether; reduce asks which should fall well below the industry standard. They target factors that rivals over-deliver "
                 "because they benchmark each other, not because buyers value them. Without these two actions the new curve is only a differentiation "
                 "that costs more, inside the same red ocean."),
                ("Raise and create", "These two actions raise buyer value. Raise asks which factors should rise well above the industry standard; "
                 "create asks which factors the industry has never offered. They aim at what buyers, and above all non-buyers, would value most and "
                 "nobody gives them, and they are what pulls new demand into the market. Without them the new curve is only a cheaper copy of the old "
                 "one, a price war by another name."),
                ("Non-customers and imitation", "New demand comes from non-customers: those about to leave the industry, those who refuse it, and "
                 "those it has never considered. Serving them is what makes the ocean blue, because the firm grows without taking share from rivals. "
                 "The advantage is temporary: once the new curve proves profitable, rivals copy it and the water turns red, so the firm must defend the "
                 "curve with the tools of 6.3.1 or redraw it again."),
            ],
            how=["In a case, draw a small canvas with the company and two rivals on five to eight factors, fill the ERRC grid with items from the "
                 "case, and prove value innovation with numbers: the cost per unit must fall while the value for the target buyer rises. Name the "
                 "non-customers the new curve brings in, and estimate how long rivals will take to copy it."],
            case=dict(name="Starbucks and Luckin in China", ctx=[
                "Starbucks entered China in 1999 and became the country's leading coffee chain by selling the same experience as in the US, the café "
                "as a “third place”, at prices well above other drinks. Luckin Coffee, founded in 2017, did not try to beat it on that curve. It took "
                "orders only through its app, opened small pickup stores and delivery kitchens instead of large cafés, used app coupons to sell well "
                "below Starbucks' prices, and launched new flavoured drinks at a fast pace. By 2019 it had more stores in China than Starbucks, and in "
                "2023 its sales there overtook Starbucks'. The road was not smooth: in 2020 it admitted that part of its reported sales had been "
                "fabricated and was delisted from Nasdaq. The canvas scores and the euros per cup are illustrative; the Starbucks cup is the one of 6.1.1."]),
            figs=[
                dict(case=True, t="Strategy canvas: Luckin diverges where Starbucks invests most",
                     fig=B.ex_divergence("en"),
                     cap="The canvas read as gaps: Luckin's illustrative score minus Starbucks' on each factor, sorted, with Starbucks' own score on the left.",
                     side=["The deepest cuts sit where Starbucks scores highest, seats, large stores and baristas; the gains where it did little: "
                           "the app, pickup and delivery."]),
                dict(case=True, t="ERRC: dropping the café pays for the app, at a cost per cup 25% lower",
                     fig=B.ex_bridge("en"),
                     cap="Luckin's four actions as a bridge of cost per cup from Starbucks' €2.80 (illustrative, from the split of Starbucks' cost per cup).",
                     side=["The cost side is the proof: a curve that only cuts the price with coupons, below cost, is a price war, not value "
                           "innovation; Luckin lost money in its first years."]),
            ],
            trap="A blue ocean is not plain differentiation: if you only raise and create, cost rises and you are a differentiator in the same red "
                 "ocean; if you only cut the price, it is a price war. And blue oceans get copied: by 2023 new app-based chains copying Luckin's model "
                 "had started a price war of their own, and the water turned red again.",
            sm=["Strategy canvas: factors × scores, one value curve per player; curves alike = red ocean. A new curve needs focus, divergence and a tagline.",
                "ERRC: eliminate + reduce cut cost, raise + create add value; value innovation needs both. Luckin vs Starbucks in China: no seats, app "
                "only, cost per cup −25%."],
            rule="Blue ocean = a new value curve where cost falls and buyer value rises at once.",
        )],
    ),
    dict(
        title="The industry life cycle and what to do in decline",
        lead="The right strategy depends on the stage of the industry; decline needs its own decision: lead, niche, harvest or leave.",
        mini=mini_life(),
        gl="Emerging: shape it. Growth: build the brand. Maturity: cost or redirect. Decline: lead, niche, harvest or divest.",
        steps=[dict(
            id="u6-life-cycle",
            title="Four stages, four strategies, and the decline matrix",
            kp="Industries pass through four stages, <b>emerging</b>, <b>growth</b>, <b>maturity</b> and <b>decline</b>, and what wins changes with the stage: the key success factors, the generic strategy, the activities that create value "
               "and the financial objectives. In decline, the choice between leading, keeping a niche, harvesting and leaving depends on two things: "
               "how favourable the industry's decline is and whether the firm has the strengths to stay.",
            fig=B.fig_cycle("en"),
            ft="The industry life cycle: four stages, four strategies",
            side=["The curve is the sales of a whole industry; what wins changes from stage to stage. Decline has its own decision, the matrix of "
                  "the second figure."],
            cap="Sales of an industry through emerging, growth, maturity and decline, with the features and the strategy that fit each stage.",
            fig2=B.fig_decline_fw("en"),
            ft2="Strategies in decline: industry structure × strengths to stay",
            side2=["The rows ask how kind the decline is, the columns whether the firm can win what is left; the right column gives the signs of a "
                   "favourable or unfavourable decline."],
            cap2="The decline matrix and the signs that make a decline favourable or unfavourable; harvest or sell is decided with present values.",
            pts=[
                ("Emerging", "The industry is new: start-up costs are high, demand is slow, technology and standards are uncertain, and so is the very "
                 "shape the industry will take. The firm has three decisions: shape the industry in its favour (standards, prices, the way the product "
                 "is sold); choose when to enter, as first mover, which gains image, learning and the best inputs and channels but pays to educate "
                 "buyers, or as follower, which learns from the pioneer's mistakes; and manage risk with strict finances and flexibility."),
                ("Growth", "Sales grow fast and attract rivals, but there is room for all, so firms compete to win new buyers rather than to take them "
                 "from each other. It is the stage to build a branded, differentiated offer, to stimulate demand for one's own brand and to finance the "
                 "capacity and the value chain that follow demand. Share won now is cheap, and it becomes a cost advantage later through the "
                 "experience curve (6.2.1)."),
                ("Maturity", "Growth slows to the pace of the economy; capacity exceeds demand, products and processes become standard, buyers are "
                 "experienced and price-sensitive, and international rivals arrive. Growth now comes only from rivals' share, so profit depends on a "
                 "solid advantage, lower cost, better service or the most profitable segment, or on changing the field: going abroad, new products, "
                 "buying rivals or diversifying (Ansoff, 7.1.1). Maturity is the longest stage, and the ADL matrix (4.7.1) reads it together with the "
                 "firm's competitive position."),
                ("Decline", "Demand falls for good, because of substitutes, new needs or demographics, and the industry fills with excess capacity, "
                 "price wars and consolidation; a recession, which ends, is not decline. The matrix of the second figure crosses the structure of the "
                 "decline with the firm's strengths. A favourable decline, slow and predictable with pockets of steady demand and low exit barriers, "
                 "lets a strong firm lead what is left or keep a niche; an unfavourable one, fast and uncertain with rivals locked in by specialised "
                 "assets, calls for a quick divestment, early, while buyers still pay."),
                ("Harvest or sell", "Harvesting means cutting investment to the minimum and taking the cash while the business shrinks; selling means "
                 "taking a buyer's price today. The choice is a present-value comparison (5.4.1): discount the cash the harvest will still produce, add "
                 "what the assets fetch at the end, and compare the total with the offer. The faster the decline, the less the harvest is worth, and "
                 "harvesting itself can speed up the decline, because buyers notice the lack of investment."),
            ],
            how=["In a case, name the industry's stage first, with evidence (growth rate, number of rivals, price pressure, substitutes), then check "
                 "that the strategy fits it. If the industry, or one of the firm's formats, is in decline, place it in the decline matrix and confirm "
                 "the cell with numbers: the present value of harvesting against the price of selling now."],
            case=dict(name="Starbucks", ctx=[
                "Starbucks' history runs along the life cycle of the coffee-shop industry it helped create. It opened in 1971 in Seattle as a seller of "
                "coffee beans; Howard Schultz, inspired by the espresso bars of Milan, bought it in 1987 and turned it into a chain of cafés, listed on "
                "the stock market in 1992. It grew to about 15,000 stores by 2007 and opened outside North America from 1996. In the US the market then "
                "matured: in 2008 Starbucks closed about 600 underperforming stores and looked for growth in China, in coffee for home and in its app. "
                "One of its formats did decline: it bought the tea retailer Teavana in 2012 for $620 million and, as shopping-mall traffic kept "
                "falling, decided in 2017 to close all the Teavana stores, while keeping the brand for the teas sold in its cafés and in supermarkets."]),
            figs=[
                dict(t="The calculation: road maps, harvest or sell now?", fig=calc_road_maps(),
                     cap="A fictional maker of printed road maps losing 25% of sales a year to navigation apps, with a €9m offer on the table (worked example 6).",
                     side=["Place the firm in the matrix first, then let the numbers confirm the cell: €8.6m of discounted harvest cash is less than "
                           "the €9m offer."]),
                dict(case=True, t="Growth and maturity: Starbucks built the brand, then redirected in 2008",
                     fig=B.ex_timeline("en"),
                     cap="Starbucks' moves from 1971 to 2017, grouped by the stage of the US coffee-shop industry, with the move that fitted each stage.",
                     side=["Each stage asked for a different move: create the category, then grow faster than rivals, then defend the premium and "
                           "look for growth elsewhere."]),
                dict(case=True, t="Decline: quick divestment for Teavana's mall stores, the tea kept",
                     fig=B.ex_fork("en"),
                     cap="Teavana split into its mall stores and its tea brand, each tested on the two axes of the decline matrix with the evidence from the case.",
                     side=["A format losing its customers for good, with no edge for Starbucks, closes early; the part that fits the cafés stays. "
                           "The matrix judges each business, not the firm."]),
            ],
            trap="Maturity is not decline, and a recession is not decline either: decline is a permanent fall in demand caused by substitutes, new "
                 "needs or demographics. Starbucks' 2008 slump was a mature market in a recession, not a declining industry; Teavana's mall stores "
                 "were the real decline.",
            sm=["Emerging: shape the industry, time the entry, manage risk. Growth: brand and capacity. Maturity: cost, service, segment, or redirect "
                "(abroad, new products, acquisitions).",
                "Decline matrix: favourable + strengths → leadership or niche; unfavourable + no strengths → quick divestment (Teavana's mall stores). "
                "Harvest or sell = PV of the remaining cash vs the offer."],
            rule="Name the stage first; in decline, compare the PV of harvesting with the price of selling now.",
        )],
    ),
]

EXS = [
    ("Three coffee chains sell a standard coffee. A: price €2.30, unit cost €1.70. B: price €3.50, cost €2.80. C: price €2.50, cost €2.30. "
     "(a) Which generic strategy does each follow? (b) A supermarket chain opens coffee corners and the price of a standard coffee falls 12%. Who suffers most?",
     "<p>(a) A is the <b>cost leader</b>: margin 0.60 / 2.30 = 26%. B is a <b>differentiator</b>: 0.70 / 3.50 = 20%, earned through price. "
     "C is <b>stuck in the middle</b>: 0.20 / 2.50 = 8%.</p>"
     "<p>(b) If A and C must cut prices 12%: A goes to 2.30 × 0.88 = €2.02 and keeps €0.32 per cup (16%); C goes to 2.50 × 0.88 = €2.20, below its "
     "€2.30 cost: it loses €0.10 per cup. B is less affected if its customers do not see a supermarket coffee as equivalent: loyalty protects its €3.50.</p>"
     "<p>C has to choose: cut cost to become a cost leader, or add value to justify a premium. Staying in the middle is the worst position in a price war.</p>"),
    ("A café sells 1,000 coffees a day at €2.00 with a unit cost of €1.20. It considers better beans, trained baristas and a nicer store, adding "
     "€0.60 per cup, and raising the price to €3.20. It expects to lose 15% of its volume. Is the differentiation worth it?",
     "<p>Today: (2.00 − 1.20) × 1,000 = <b>€800 a day</b>.</p>"
     "<p>After: unit cost 1.20 + 0.60 = €1.80; margin 3.20 − 1.80 = €1.40 × 850 cups = <b>€1,190 a day</b>, +49%. The premium (€1.20) is twice the "
     "extra cost (€0.60).</p><p>Break-even volume: 800 / 1.40 = 571 cups, so it still pays if volume falls by up to 43%. The risk to check is "
     "6.3.1: do customers perceive the extra value (Bowman route 4) or only a higher price (route 6)?</p>"),
    ("Our firm has made 10,000 units so far and its unit cost is €120. A rival has made 40,000 units. Both follow the same 80% experience curve. "
     "(a) What is the rival's unit cost? (b) What cumulative output do we need to reach €61.44? (c) What does this mean for our strategy?",
     "<p>(a) 40,000 is two doublings of 10,000: 120 × 0.8 × 0.8 = <b>€76.80</b>. The rival is 36% cheaper per unit.</p>"
     "<p>(b) 61.44 = 120 × 0.8³, three doublings: <b>80,000 units</b>, by which time the rival will have moved further down the curve.</p>"
     "<p>(c) We cannot win on cost against the volume leader. We should differentiate (performance, service) or focus on a segment where our "
     "lower volume does not matter, and avoid a price war.</p>"),
    ("Price and perceived-value indices (market average = 100): Alfa 80 / 80, Beta 92 / 108, Gamma 120 / 125, Delta 112 / 98. Place each on "
     "Bowman's clock and say who is at risk.",
     "<p><b>Alfa</b>: low price, low value → route 1 (no frills); viable if its cost is the lowest. <b>Beta</b>: lower price and higher value → route 3 "
     "(hybrid), the best value for money; it will gain share. <b>Gamma</b>: higher price and higher value → route 4–5 (differentiation), viable while "
     "the value gap justifies the price gap. <b>Delta</b>: higher price, slightly lower value → route 6–7, the failure zone.</p>"
     "<p>Value / price: Beta 108 / 92 = 1.17, Gamma 125 / 120 = 1.04, Alfa 1.00, Delta 98 / 112 = 0.88. Delta will lose share to Beta unless it cuts "
     "its price or raises perceived value.</p>"),
    ("A fictional hotel chain sells rooms at €70 a night with a cost of €48 per occupied night and 70% occupancy, like its rivals. Build an ERRC "
     "grid with: restaurant and lounge (€9 per night), smaller rooms and simpler furniture (saves €6), better beds and soundproofing (+€3), app "
     "check-in and late check-out (+€1). If the new formula sells at €59 and fills 85% of rooms, is it a value innovation?",
     "<p><b>Eliminate</b> restaurant and lounge (−€9); <b>reduce</b> room size and furniture (−€6); <b>raise</b> bed quality and silence (+€3); "
     "<b>create</b> app check-in and late check-out (+€1).</p>"
     "<p>Cost per night = 48 − 9 − 6 + 3 + 1 = <b>€37</b>. Margin 59 − 37 = €22 (37%) against 70 − 48 = €22 (31%) before. Per available room: "
     "22 × 0.70 = €15.4 before, 22 × 0.85 = €18.7 after, <b>+21%</b>.</p>"
     "<p>Yes: a lower price, more of what this guest values (a good night's sleep) and a lower cost at the same time. The curve diverges from rivals' "
     "(no restaurant, more sleep quality), so it is a new value curve, not just a discount.</p>"),
    ("A fictional maker of printed road maps sees sales fall 25% a year as navigation apps spread. It is number 2 of 3, with no special niche. "
     "A rival consolidating the industry offers €9m. Harvesting would yield €4m, €3m, €2m and €1m over four years, plus €0.5m from selling the "
     "assets at the end. With a 10% discount rate, what should it do?",
     "<p><b>Diagnosis</b>: the decline is structural (a substitute), the structure is unfavourable (price war, consolidation) and the firm has no "
     "strengths to stay: the <b>quick divestment</b> cell.</p>"
     "<p><b>Numbers</b>: PV of harvesting = 4 / 1.1 + 3 / 1.1² + 2 / 1.1³ + (1 + 0.5) / 1.1⁴ = 3.64 + 2.48 + 1.50 + 1.02 = <b>€8.6m</b> &lt; €9m.</p>"
     "<p><b>Recommendation</b>: sell now, while a consolidator still pays for the market share; every year of waiting lowers the price.</p>"),
]


# The visible claim of each step (the first paragraph is replaced by it); the rest of the text sits behind the folds.
LEADS = {
    'u6-generic': 'A competitive advantage is a persistently higher profit rate than rivals. Porter finds two ways to get it, lower cost or a higher price for something unique, each pursued broadly or in a niche: the generic strategies.',
    'u6-sources': 'The value chain shows where the advantage is built: each activity can lower cost or add uniqueness the buyer pays for, and the cost gap or premium is their sum. Prove an advantage by pointing to the activities behind it.',
    'u6-risks': 'A generic strategy is an advantage only if it protects the margin against the five forces: cost leadership defends through price, differentiation through loyalty, focus through fit with one segment. Test it force by force and name how it typically fails.',
    'u6-bowman': "Bowman's clock views strategy through the buyer: price paid against perceived added value, compared with the market average. Its eight routes are price-based, hybrid, differentiation and three that usually fail.",
    'u6-blue-ocean': 'A red ocean is an existing market where rivals fight on the same factors; a blue ocean is new space created by value innovation, lower cost and higher buyer value at once. The tools are the strategy canvas and ERRC: eliminate, reduce, raise, create.',
    'u6-life-cycle': 'Industries pass through emerging, growth, maturity and decline, and the key success factors, strategy and financial goals change with the stage. In decline, choose between leading, niche, harvest and exit by how favourable the decline is and whether the firm can stay strong.',
}
