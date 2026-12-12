"""Unit 6: how to compete. Generic strategies, value-chain sources, five forces and risks, Bowman's clock, blue ocean, life cycle."""
import math

from svg import Svg, C, text_width

N = 6
TITLE = "How to compete: cost, differentiation and blue ocean (M4, Starbucks)"
SHORT = "Competitive strategy"

INTRO = [
    "Unit 6 answers the competitive question of the case: <b>how does this business win against its rivals?</b> The course calls it "
    "competitive strategy (estrategia competitiva). The tools are Porter's generic strategies (cost leadership, differentiation and focus), "
    "the value chain to find where the low cost or the uniqueness comes from, the five forces to test whether the advantage protects the "
    "margin, Bowman's clock, the blue ocean canvas and the industry life cycle.",
    "The course case is <b>Starbucks</b> (module 4): a broad differentiator that sells an experience, the café as a “third place” between "
    "home and work, at a premium price. It tests the whole unit: where the premium comes from in the value chain, what happens when cheaper "
    "rivals copy the espresso drinks, and what changes when the market matures.",
    "In the exam this unit answers questions such as “which competitive strategy does the company follow?”, “is its advantage sustainable?”, "
    "“propose a way out of the price war” or “the industry is in decline: what should it do?”. Always name the strategy, prove it with price "
    "and cost against rivals, and conclude on whether it will last.",
]

KEYWORDS = [
    ("Competitive advantage (ventaja competitiva)", "a feature that lets the firm earn a persistently higher profit rate than its rivals; it must matter to customers and last."),
    ("Cost leadership (liderazgo en costes)", "being the lowest-cost producer in the industry, so the firm can match rivals' prices and still earn more."),
    ("Differentiation (diferenciación)", "offering something unique and valuable that customers pay a premium for, larger than the extra cost of providing it."),
    ("Focus (segmentación o enfoque)", "applying low cost or differentiation to a narrow segment, niche or region instead of the whole market."),
    ("Stuck in the middle", "neither a cost lead nor a price premium: the lowest profitability in the industry."),
    ("Bowman's clock (reloj estratégico)", "eight routes defined by price and perceived added value; three of them usually fail."),
    ("Blue ocean (océano azul)", "new market space created by value innovation: lower cost and higher buyer value at the same time, built with ERRC."),
    ("Industry life cycle (ciclo de vida de la industria)", "emerging, growth, maturity and decline; the right strategy changes with the stage."),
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


def _pts(points):
    return " ".join(("M" if i == 0 else "L") + "%.1f,%.1f" % p for i, p in enumerate(points))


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
def fig_sources():
    s = Svg(640, 362, "Value chain primary activities as chevrons; above each, how a cost leader lowers cost; below, how a differentiator adds uniqueness; then what Starbucks does in each activity; support activities at the bottom.")
    acts = ["Inbound\nlogistics", "Operations", "Outbound\nlogistics", "Marketing\nand sales", "After-sales\nservice"]
    cost = ["Stable suppliers pass on savings; cheaper components",
            "Scale economies and the experience curve; new process technology",
            "Computer-planned routes; bulk shipments",
            "Broad campaigns buy media at scale; online sales cut intermediaries",
            "Preventive maintenance avoids repeat repairs"]
    diff = ["Better materials raise the quality of the end product",
            "Few defects; innovative features that beat rivals",
            "Careful distribution avoids damage; fast delivery",
            "Impactful ads build image; clear technical information",
            "Quality spare parts; expert after-sales"]
    sbux = ["only high-quality arabica, ethical sourcing rules",
            "roasts its own beans; drinks made to order",
            "company-operated stores in prime locations",
            "the store is the advert; Rewards app",
            "trained baristas; drinks customised"]
    for i in range(5):
        x, w = 20 + i * 120, 116
        s.box(x, 22, w, 62, cost[i], tone="blue", size=10)
        s.arrow(x + w / 2, 85, x + w / 2, 99, color="blue", sw=1.2)
        y, h = 102, 40
        pts = [(x, y), (x + w - 10, y), (x + w + 2, y + h / 2), (x + w - 10, y + h), (x, y + h)]
        if i:
            pts.append((x + 12, y + h / 2))
        s.polygon(pts, fill="fg", stroke="fg")
        s.text(x + w / 2 + 3, y + h / 2, acts[i], size=10.5, color="white", bold=True, valign="middle")
        s.arrow(x + w / 2, 143, x + w / 2, 157, color="purple", sw=1.2)
        s.box(x, 159, w, 62, diff[i], tone="purple", size=10)
        s.box(x, 229, w, 46, sbux[i], tone="orange", size=10)
    s.box(20, 285, 296, 50, "flat structure, simple IT, low staff turnover, training that avoids waste",
          title="Support activities that lower cost", tone="blue", size=10, title_size=10.5)
    s.box(324, 285, 296, 50, "R&D, quality incentives, training, a customer database, a strong employer brand",
          title="Support activities that add uniqueness", tone="purple", size=10, title_size=10.5)
    s.legend(20, 354, [("blue", "lowers cost (cost leadership)"), ("purple", "adds uniqueness (differentiation)"),
                       ("orange", "what Starbucks does")])
    return s.render()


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
def fig_risks():
    s = Svg(640, 358, "Grid: how cost leadership, differentiation and focus each protect against the five forces, with each strategy's main risks in the bottom row.")
    heads = [("Cost leadership", "blue"), ("Differentiation", "purple"), ("Focus", "green")]
    xs = [136, 300, 464]
    for (h, tone), x in zip(heads, xs):
        s.box(x, 6, 158, 30, h, tone=tone, bold=True, size=11.5)
    rows = [
        ("Rivalry", ["Survives a price war that leaves rivals at a loss", "Loyal buyers care less about rivals' prices", "Serves its niche better than broad rivals"]),
        ("New entrants", ["Scale and experience are a cost barrier", "Brand loyalty is a barrier to entry", "Niche know-how, in cost or uniqueness, deters entry"]),
        ("Buyer power", ["Buyers can push price only to the next rival's cost", "No equivalent offer, so buyers have less power", "A specialised offer leaves few alternatives"]),
        ("Supplier power", ["Low cost leaves room to absorb input price rises", "High margins absorb or pass on input rises", "Margins help, but small volumes buy less"]),
        ("Substitutes", ["Low price makes switching less attractive", "Loyalty weakens the pull of substitutes", "Narrow niches are less exposed to substitutes"]),
    ]
    for i, (force, cells) in enumerate(rows):
        y = 42 + i * 44
        s.box(20, y, 110, 40, force, tone="grey", bold=True, size=10.5)
        for x, c in zip(xs, cells):
            s.box(x, y, 158, 40, c, tone="white", size=10)
    risks = ["Inputs it depends on get dearer; easy to copy; new technology makes its experience useless; too rigid to see demand change",
             "Uniqueness buyers do not value; too much of it; premium too high; copies and fakes; brand diluted by line extensions",
             "Cost edge erodes in a small segment; entrants and broad rivals imitate; niche too narrow to keep paying"]
    s.box(20, 266, 110, 84, "Main risks", tone="solid_red", bold=True, size=11)
    for x, r in zip(xs, risks):
        s.box(x, 266, 158, 84, r, tone="red", size=10)
    return s.render()


def mini_risks():
    s = Svg(200, 110, "The advantage in the centre, with arrows from rivals, entrants, buyers, suppliers and substitutes stopped by short green shields.")
    s.box(70, 34, 60, 46, "cost or\nuniqueness", tone="solid_blue", size=9, rx=6, pad=2)
    g = C["green"]
    # top: rivals
    s.text(100, 11, "rivals", size=9.5)
    s.arrow(100, 15, 100, 27, color="red", sw=1.2)
    s.line(88, 30, 112, 30, color=g, sw=3)
    # bottom: substitutes
    s.text(100, 106, "substitutes", size=9.5)
    s.arrow(100, 96, 100, 87, color="red", sw=1.2)
    s.line(88, 84, 112, 84, color=g, sw=3)
    # left: entrants, buyers
    for y, lab in [(46, "entrants"), (68, "buyers")]:
        s.text(4, y + 3, lab, size=9.5, anchor="start")
        s.arrow(48, y, 60, y, color="red", sw=1.2)
        s.line(65, y - 7, 65, y + 7, color=g, sw=3)
    # right: suppliers
    s.text(196, 60, "suppliers", size=9.5, anchor="end")
    s.arrow(150, 57, 140, 57, color="red", sw=1.2)
    s.line(135, 50, 135, 64, color=g, sw=3)
    return s.render()


# ------------------------------------------------------------------ 6.4 Bowman's clock
def fig_bowman():
    s = Svg(640, 330, "Bowman's strategy clock: eight numbered routes radiate from the market average at the centre, with price increasing to the right "
                      "and perceived added value upwards; routes 6 to 8 sit in the shaded quarter of likely failure. The list on the right names each "
                      "route with an example.")
    cx, cy, R = 190, 162, 90
    s.path("M%d,%d L%d,%d A%d,%d 0 0 1 %d,%d Z" % (cx, cy, cx + R, cy, R, R, cx, cy + R), color="red_s", fill="red_s", sw=0.5)
    s.path("M%d,%d A%d,%d 0 1 1 %d,%d A%d,%d 0 1 1 %d,%d" % (cx - R, cy, R, R, cx + R, cy, R, R, cx - R, cy), color="line", sw=1, dash="4 3")
    s.text(cx + 68, cy + 27, "likely failure", size=9.5, color="red", italic=True, bold=True)
    s.arrow(30, 300, 352, 300, color="muted", sw=1.2)
    s.arrow(30, 300, 30, 30, color="muted", sw=1.2)
    s.text(352, 316, "price", size=10.5, color="fg", bold=True, anchor="end")
    s.vtext(18, 165, "perceived added value", size=10.5)
    s.line(cx, 296, cx, 304, color="muted")
    s.line(26, cy, 34, cy, color="muted")
    s.text(cx, 316, "market average", size=10, color="muted")
    s.circle(cx, cy, 4, tone="solid_dark")
    routes = [
        (1, 225, "blue", "No frills", "end"), (2, 180, "blue", "Low price", "top"), (3, 135, "green", "Hybrid", "end"),
        (4, 90, "purple", "Differentiation", "top"), (5, 45, "purple", "Focused\ndifferentiation", "start"),
        (6, 0, "red", "Price up,\nsame value", "start"), (7, -45, "red", "Price up,\nvalue down", "start"),
        (8, -90, "red", "Less value, same price", "bottom"),
    ]
    for n, ang, tone, lab, pos in routes:
        a = math.radians(ang)
        ca, sa = math.cos(a), math.sin(a)
        x, y = cx + R * ca, cy - R * sa
        s.arrow(cx + 6 * ca, cy - 6 * sa, cx + (R - 13) * ca, cy - (R - 13) * sa, color=tone, sw=1.5)
        s.circle(x, y, 12, tone="solid_" + tone if tone != "purple" else "purple", text=str(n), size=11, bold=True)
        col_ = {"blue": "blue", "green": "green", "purple": "purple", "red": "red"}[tone]
        if pos == "top":
            s.text(x, y - 20, lab, size=10.5, anchor="middle", valign="middle", bold=True, color=col_)
        elif pos == "bottom":
            s.text(x, y + 26, lab, size=10.5, anchor="middle", valign="middle", bold=True, color=col_)
        else:
            s.text(x + (16 if pos == "start" else -16), y, lab, size=10.5, anchor=pos, valign="middle", bold=True, color=col_)
    # right list
    s.text(512, 18, "Eight routes, two criteria", size=11.5, bold=True)
    rows = [("No frills", "lowest price for a basic offer: Ryanair", "blue"),
            ("Low price", "standard value, lower price: own brands", "blue"),
            ("Hybrid", "more value at a lower price: Ikea", "green"),
            ("Differentiation", "more value at a similar or higher price: Starbucks", "purple"),
            ("Focused differentiation", "much more value for a premium: Rolls-Royce", "purple"),
            ("Price up, same value", "works only if rivals follow", "red"),
            ("Price up, value down", "only possible with a monopoly", "red"),
            ("Less value, same price", "loses share fast", "red")]
    for i, (t, d, tone) in enumerate(rows):
        y = 28 + i * 37
        s.circle(378, y + 15, 10, tone="solid_" + tone if tone != "purple" else "purple", text=str(i + 1), size=10, bold=True)
        s.box(394, y, 236, 31, d, title=t, tone=tone, size=9.5, title_size=10.5, align="start", pad=7)
    return s.render()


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


def fig_blue():
    s = Svg(640, 382, "Strategy canvas: rival consoles score high on price, graphics, film playback and hard-core games; the Wii scores low there and high on ease of use, motion control and family play. Below, the ERRC grid with the Wii's four actions.")
    s.text(345, 18, "Strategy canvas: Nintendo Wii (2006) against rival consoles, illustrative scores 0–5", size=11.5, bold=True)
    x0, x1, y0, k = 70, 620, 216, 32
    for lv in range(6):
        y = y0 - lv * k
        s.line(x0, y, x1, y, color="light" if lv else "muted", sw=1 if lv else 1.2)
        s.text(x0 - 8, y + 4, str(lv), size=10, color="muted", anchor="end")
    s.vtext(30, 136, "offering level", size=10.5, color="muted")
    step = (x1 - x0) / len(WII)
    rivals, wii = [], []
    for i, (lab, r, w, tone) in enumerate(WII):
        x = x0 + (i + 0.5) * step
        rivals.append((x, y0 - r * k))
        wii.append((x, y0 - w * k))
        s.text(x, y0 + 16, lab, size=10, bold=True, color=tone)
    s.path(_pts(rivals), color="red", sw=2, dash="6 4")
    s.path(_pts(wii), color="blue", sw=2.6)
    for (x, y) in rivals:
        s.circle(x, y, 4, tone="white", stroke="red", sw=1.6)
    for (x, y) in wii:
        s.circle(x, y, 4.5, tone="solid_blue")
    s.line(80, 38, 104, 38, color="red", sw=2, dash="6 4")
    s.text(110, 42, "PlayStation 3 and Xbox 360 (red ocean)", size=10.5, color="red", anchor="start", bold=True)
    s.line(380, 38, 404, 38, color="blue", sw=2.6)
    s.text(410, 42, "Wii (value innovation)", size=10.5, color="blue", anchor="start", bold=True)
    errc = [("Eliminate", "red", "film playback (DVD, Blu-ray) and the hard drive"),
            ("Reduce", "orange", "graphics power (no HD), depth for hard-core gamers, and price: about $250 against $300–600"),
            ("Raise", "green", "ease of use; play for the whole family and for groups"),
            ("Create", "blue", "the motion controller; games for people who never played (Wii Sports)")]
    for i, (t, tone, d) in enumerate(errc):
        s.box(20 + i * 152, 262, 146, 84, d, title=t, tone=tone, size=10, title_size=11.5)
    s.text(320, 370, "Eliminate + reduce = cost ↓; raise + create = buyer value ↑; both at once = value innovation",
           size=10.5, color="fg", bold=True)
    return s.render()


def mini_blue():
    s = Svg(200, 110, "ERRC grid: eliminate and reduce lower the cost; raise and create add buyer value.")
    cells = [(6, 6, "Eliminate", "red", "cost ↓"), (102, 6, "Raise", "green", "value ↑"),
             (6, 58, "Reduce", "orange", "cost ↓"), (102, 58, "Create", "blue", "value ↑")]
    for x, y, t, tone, d in cells:
        s.box(x, y, 92, 46, d, title=t, tone=tone, size=9.5, title_size=10.5, rx=6, pad=3)
    return s.render()


# ------------------------------------------------------------------ 6.6 life cycle
def fig_life():
    s = Svg(640, 388, "Industry sales curve through four stages, emerging, growth, maturity and decline; under each stage its features, its strategy and an example.")
    xs = [20, 169, 318, 467, 610]
    s.path("M20,150 L20,146 C90,144 130,138 166,126 C226,100 270,62 315,55 C365,45 420,42 464,55 C515,70 565,96 610,118 L610,150 Z",
           color="blue_s", fill="blue_s", sw=0.5)
    s.path("M20,146 C90,144 130,138 166,126 C226,100 270,62 315,55 C365,45 420,42 464,55 C515,70 565,96 610,118",
           color="blue", sw=2.4)
    s.line(20, 150, 616, 150, color="muted")
    for x in (166, 315, 464):
        s.line(x, 14, x, 150, color="line", dash="4 3")
    names = ["Emerging", "Growth", "Maturity", "Decline"]
    for i, nm in enumerate(names):
        s.text((xs[i] + xs[i + 1] - 6) / 2 + 3, 24, nm, size=12, bold=True)
    s.text(28, 128, "industry\nsales", size=10, color="blue", anchor="start", italic=True)
    s.text(616, 164, "time →", size=10, color="muted", anchor="end")
    feats = ["high start-up costs, slow demand, technological and strategic uncertainty, high risk",
             "sales grow fast; new rivals are attracted; the moment to build a brand",
             "excess capacity, few new products, international rivals, strong distributors, price-sensitive buyers",
             "sales and profits fall for good: substitutes, new needs, demographics; price wars, consolidation"]
    strat = ["shape the industry's standards; choose when to enter (first mover or follower); tight finances, stay flexible",
             "branded, differentiated products; stimulate demand for your brand; fund the value chain",
             "win on cost, service or a profitable segment, or redirect: diversify, buy rivals, go abroad",
             "leadership, niche, harvest or quick exit, using the decline matrix (second figure)"]
    ex = ["Netflix streams, 2007", "Netflix originals, 2013", "consoles: Wii, Switch", "DVD by mail, photo film"]
    for i in range(4):
        x = xs[i]
        s.box(x, 174, 143, 80, feats[i], tone="grey", size=10)
        s.box(x, 262, 143, 92, strat[i], title="Strategy", tone="blue", size=10, title_size=10.5)
        s.box(x, 362, 143, 22, ex[i], tone="orange", size=10)
    return s.render()


def fig_decline():
    s = Svg(640, 282, "Decline matrix: industry structure (favourable or unfavourable decline) against the company's strengths to stay; right, a worked comparison of harvesting against selling now.")
    s.text(290, 22, "Strategies in decline", size=11.5, bold=True)
    s.matrix(130, 34, 300, 180, 2, 2,
             [["invest to dominate what is left, or keep the best segment", "take the cash, or sell while buyers still pay"],
              ["defend a protected segment, or milk it", "sell early, before the decline is obvious"]],
             titles=[["Leadership or niche", "Harvest or quick divestment"], ["Niche or harvest", "Quick divestment"]],
             tones=[["green", "orange"], ["orange", "red"]], size=10,
             xticks=["Has strengths to stay", "Lacks strengths to stay"], yticks=["Favourable\ndecline", "Unfavourable\ndecline"],
             xlabel="Company's competitive position")
    s.vtext(26, 124, "Industry structure", size=11, color="fg")
    s.arrow(40, 214, 40, 34, color="muted", sw=1.2)
    # right: harvest vs sell
    rx = 458
    s.text(rx + 82, 22, "Harvest or sell now? (€m, 10%)", size=11, bold=True)
    items = [("Harvest: cash 6, 5, 4, 3", 14.6, "green", "PV 5.5 + 4.1 + 3.0 + 2.0"),
             ("Sell now: offer", 14.0, "blue", "cash today"),
             ("Faster decline: 6, 4, 2, 0", 10.3, "red", "PV 5.5 + 3.3 + 1.5")]
    for i, (lab, v, tone, sub) in enumerate(items):
        y = 44 + i * 56
        s.text(rx, y, lab, size=10, bold=True, anchor="start")
        col = C[tone]
        s.rect(rx, y + 6, v * 8, 16, fill=col, stroke=col, rx=3, opacity=0.85)
        s.text(rx + v * 8 + 5, y + 18, "%.1f" % v, size=10.5, bold=True, anchor="start")
        s.text(rx, y + 36, sub, size=9.5, color="muted", anchor="start")
    s.box(rx, 214, 166, 50, "14.6 > 14.0: harvest, but only if the decline is slow; if it speeds up, sell now",
          tone="grey", size=10)
    return s.render()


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


def calc_premium():
    s = Svg(640, 262, "A café adds 0.60 euros of cost per cup for better beans, baristas and store and raises the price from 2.00 to 3.20 euros; "
                      "with 15 percent fewer cups daily profit rises from 800 to 1,190 euros.")
    s.text(150, 20, "One cup (€)", size=11, bold=True)
    base, k = 220, 52
    bars = [(48, "today\n1,000 cups", [(1.20, "cost 1.20", "light", "line"), (0.80, "margin 0.80", "green", "green")]),
            (178, "differentiated\n850 cups", [(1.20, "cost 1.20", "light", "line"), (0.60, "extra 0.60", "orange_s", "orange"),
                                               (1.40, "margin 1.40", "green", "green")])]
    for x, lab, segs in bars:
        y = base
        for v, t, f, st in segs:
            h = v * k
            s.rect(x, y - h, 56, h, fill=f, stroke=st, rx=0, opacity=0.85 if f == "green" else None)
            s.text(x + 63, y - h / 2 + 4, t, size=10, bold=True, anchor="start", color="green" if f == "green" else "fg")
            y -= h
        s.text(x + 28, y - 6, "€%.2f" % sum(v for v, *_ in segs), size=10.5, bold=True)
        s.text(x + 28, base + 14, lab, size=10, color="muted")
    _calc(s, 352, 26, 278, [
        ("Today", "(2.00 − 1.20) × 1,000 = **€800 a day**"),
        ("Better beans, baristas, store", "cost 1.20 + 0.60 = 1.80; margin **€1.40**"),
        ("With 15% fewer cups", "1.40 × 850 = **€1,190 a day** (+49%)"),
        ("How much volume can it lose?", "800 / 1.40 = 571 cups: up to **−43%**"),
        ("Then check perception", "route 4, not route 6, on Bowman's clock"),
    ], size=10.5, tone="purple")
    return s.render()


def calc_squeeze():
    s = Svg(640, 292, "Strong buyers push the price of a cup from 2.50 to 2.20 euros: the firm stuck in the middle with a cost of 2.30 loses 0.10, "
                      "the average firm keeps 0.10 and the cost leader keeps 0.50.")
    py = lambda v: 240 - (v - 1.5) * 150
    s.text(20, 20, "Price and unit cost per cup (€)", size=11, bold=True, anchor="start")
    s.line(84, py(2.50), 304, py(2.50), color="muted", sw=1.4, dash="5 3")
    s.text(78, py(2.50) + 4, "before €2.50", size=10, bold=True, color="muted", anchor="end")
    s.line(84, py(2.20), 304, py(2.20), color="red", sw=1.8)
    s.text(78, py(2.20) + 4, "after €2.20", size=10, bold=True, color="red", anchor="end")
    s.arrow(318, py(2.50) + 2, 318, py(2.20) - 2, color="red", sw=1.6)
    s.line(84, 240, 304, 240, color="muted")
    for x, lab, c, was in [(124, "stuck", 2.30, 0.20), (204, "average", 2.10, 0.40), (284, "leader", 1.70, 0.80)]:
        s.rect(x - 22, py(c), 44, 240 - py(c), fill="light", stroke="line", rx=0)
        m = 2.20 - c
        top, bot = min(py(c), py(2.20)), max(py(c), py(2.20))
        tone = "green" if m > 0 else "red"
        s.rect(x - 22, top, 44, bot - top, fill=tone, stroke=tone, rx=0, opacity=0.85)
        s.text(x, py(2.20) - 25, ("+€%.2f" % m) if m > 0 else "−€%.2f" % -m, size=10.5, bold=True, color=tone)
        s.text(x, 254, lab, size=10, bold=True)
        s.text(x, 267, "cost €%.2f" % c, size=10, color="muted")
        s.text(x, 280, "was +€%.2f" % was, size=10, color="muted")
    _calc(s, 352, 26, 278, [
        ("Buyers push the price", "€2.50 → **€2.20** (−12%)"),
        ("Average firm, cost €2.10", "€0.40 → **€0.10** a cup"),
        ("Stuck in the middle, cost €2.30", "€0.20 → **−€0.10**: loses money"),
        ("Cost leader, cost €1.70", "€0.80 → **€0.50**: still profitable"),
        ("Differentiator, beans +€0.20", "€0.70 → **€0.50**, or it passes it on"),
    ], size=10.5)
    return s.render()


def fig_sbux_forces():
    s = Svg(640, 318, "Starbucks in the centre with the five forces around it: new entrants, suppliers and buyers held back by brand, margin and "
                      "loyalty; rivalry and substitutes put the premium under pressure.")
    s.legend(14, 22, [("green", "held back")], size=10)
    s.legend(14, 40, [("orange", "under pressure")], size=10)
    s.box(230, 106, 180, 76, "a premium price for the experience: the third place", title="Starbucks", tone="solid_blue", size=10.5, title_size=12)
    boxes = [
        (200, 8, 240, 62, "Rivalry", "orange", "McDonald's McCafé and other chains copied espresso drinks at lower prices"),
        (14, 100, 186, 88, "Suppliers", "green", "premium arabica; the high margin absorbs or passes on bean price rises"),
        (440, 100, 186, 88, "Buyers", "green", "loyalty and the Rewards app: few equivalent alternatives, little price pressure"),
        (40, 222, 250, 62, "New entrants", "green", "the brand and company-operated stores in prime locations are a barrier"),
        (350, 222, 250, 62, "Substitutes", "orange", "coffee at home or capsules: only the experience defends the premium"),
    ]
    for x, y, w, h, t, tone, d in boxes:
        s.box(x, y, w, h, d, title=t, tone=tone, size=10, title_size=11)
    s.arrow(320, 71, 320, 105, color="orange", sw=1.5)
    s.arrow(201, 144, 229, 144, color="green", sw=1.5)
    s.arrow(439, 144, 411, 144, color="green", sw=1.5)
    s.arrow(260, 221, 260, 183, color="green", sw=1.5)
    s.arrow(380, 221, 380, 183, color="orange", sw=1.5)
    s.text(320, 306, "2008: US stores closed for three hours to retrain baristas, defending the source of the premium",
           size=10.5, bold=True, color="blue")
    return s.render()


def calc_value_for_money():
    s = Svg(640, 292, "Four rivals placed by price index and perceived value index, market average 100: Beta 1.17, Gamma 1.04 and Alfa 1.00 sit on or "
                      "above the diagonal where value equals price; Delta at 0.88 sits below it and loses share.")
    X0, X1, Y0, Y1 = 64, 330, 250, 50
    px = lambda v: X0 + (v - 70) / 60 * (X1 - X0)
    py = lambda v: Y0 - (v - 70) / 60 * (Y0 - Y1)
    s.path("M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f Z" % (X0, Y0, X1, Y0, X1, Y1), color="red_s", fill="red_s", sw=0)
    s.path("M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f Z" % (X0, Y0, X0, Y1, X1, Y1), color="green_s", fill="green_s", sw=0)
    s.line(X0, Y0, X1, Y1, color="fg", sw=1.2, dash="5 3")
    s.line(X0, Y0, X1, Y0, color="muted")
    s.line(X0, Y1, X0, Y0, color="muted")
    for v in (70, 100, 130):
        s.text(px(v), Y0 + 14, "%d" % v, size=10, color="muted")
        s.text(X0 - 6, py(v) + 4, "%d" % v, size=10, color="muted", anchor="end")
    s.text((X0 + X1) / 2, 284, "Price index (market = 100)", size=10.5, bold=True)
    s.vtext(22, (Y0 + Y1) / 2, "perceived value index", size=10.5)
    s.text(X0 + 6, 92, "better value: gains share", size=10, bold=True, color="green", anchor="start")
    s.text(X1 - 4, 204, "worse value: loses share", size=10, bold=True, color="red", anchor="end")
    s.circle(px(100), py(100), 3.5, tone="solid_dark")
    s.text(px(100) + 7, py(100) + 15, "market", size=9.5, color="muted", anchor="start")
    pts = [("Alfa: 1.00", 80, 80, "blue", 8, 16, "start"), ("Beta: 1.17", 92, 108, "green", -9, 4, "end"),
           ("Gamma: 1.04", 120, 125, "purple", -9, 4, "end"), ("Delta: 0.88", 112, 98, "red", 9, 4, "start")]
    for lab, p, v, c, dx, dy, anc in pts:
        x, y = px(p), py(v)
        s.circle(x, y, 5, tone="solid_" + c if c != "purple" else "purple")
        s.text(x + dx, y + dy, lab, size=10, bold=True, color=c, anchor=anc)
    _calc(s, 352, 26, 278, [
        ("Value for money", "perceived value index / price index"),
        ("Beta: 108 / 92", "= **1.17**: hybrid (route 3), gains share"),
        ("Gamma: 125 / 120", "= **1.04**: differentiation that pays"),
        ("Alfa: 80 / 80", "= **1.00**: no frills, needs the lowest cost"),
        ("Delta: 98 / 112", "= **0.88**: failure zone (6 to 7), loses share"),
    ], size=10.5)
    s.box(352, 236, 278, 40, "Delta must cut its price or raise perceived value", tone="red", size=10.5)
    return s.render()


def calc_gym_errc():
    s = Svg(640, 262, "Cost per member a month of a fictional gym: 45 euros, minus 18 for eliminating the pool and classes, minus 12 for reducing staff "
                      "and reception, plus 4 for 24-hour app access, gives 19; at 29 euros the margin is 34 percent against 25 percent at 60 euros.")
    s.text(176, 20, "Cost per member a month (€)", size=11, bold=True)
    base, k, X, step, bw = 212, 3.3, 36, 68, 42
    items = [("old\ncost", 45, "tot", "grey"), ("eliminate\npool, classes", -18, "d", "red"), ("reduce\nstaff, desk", -12, "d", "orange"),
             ("create\n24h app", 4, "d", "blue"), ("new\ncost", 19, "tot", "green")]
    level = 0
    for i, (lab, v, kind, c) in enumerate(items):
        bx = X + i * step
        a, b = (0, v) if kind == "tot" else (level, level + v)
        level = b
        top, bot = base - max(a, b) * k, base - min(a, b) * k
        fill = C["muted"] if c == "grey" else C[c]
        s.rect(bx, top, bw, bot - top, fill=fill, stroke=fill, rx=2, opacity=0.85)
        s.text(bx + bw / 2, top - 5, ("%d" % v) if kind == "tot" else ("%+d" % v).replace("-", "−"), size=10.5, bold=True,
               color="fg" if kind == "tot" else c)
        s.text(bx + bw / 2, base + 14, lab, size=9.5, color="muted")
        if i < len(items) - 1:
            s.line(bx + bw, base - level * k, bx + step, base - level * k, color="muted", sw=1, dash="2 2")
    s.line(X - 6, base, X + 4 * step + bw + 6, base, color="muted")
    s.text(500, 20, "Price, cost and margin a month (€)", size=11, bold=True)
    K = 3.3
    for i, (lab, p, c) in enumerate([("old\n€60", 60, 45), ("new\n€29", 29, 19)]):
        y = 32 + i * 36
        s.text(372, y + 13, lab, size=10.5, bold=True, anchor="start", valign="middle")
        s.rect(414, y, c * K, 26, fill="light", stroke="line", rx=2)
        s.text(414 + c * K / 2, y + 17, "cost %d" % c, size=10, bold=True)
        s.rect(414 + c * K, y, (p - c) * K, 26, fill="green", stroke="green", rx=2, opacity=0.85)
        s.text(414 + c * K + (p - c) * K / 2, y + 17, "%d" % (p - c), size=10, bold=True, color="white")
    _calc(s, 372, 116, 258, [
        ("New cost", "45 − 18 − 12 + 4 = **€19**"),
        ("Margin", "15 / 60 = 25% before; 10 / 29 = **34%**"),
        ("New demand", "at €29: people who never joined a gym"),
    ], size=10.5, tone="green")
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
            kp="A firm has a <b>competitive advantage</b> (ventaja competitiva) when it earns a persistently higher profit rate than its rivals. "
               "Porter's generic strategies (estrategias competitivas genéricas) are the ways to get it: <b>cost leadership</b>, <b>differentiation</b> "
               "and <b>focus</b>, which applies either of the first two to a narrow segment. The course insists on choosing: a firm must define itself "
               "by cost or by differentiation.",
            fig=fig_generic(),
            ft="Porter's generic strategies and the margin per cup",
            side=["Left: two sources of advantage × two scopes. Right: the same idea in euros, margin = price − unit cost.",
                  "The cost leader wins with the grey part of the bar (cost), the differentiator with its height (price).",
                  "Stuck in the middle earns the least: no cost lead and no premium. On Bowman's clock it drifts to route 6 (6.4.1)."],
            figs=[dict(t="The calculation: a 12% price cut hits three chains", fig=calc_price_war(),
                       cap="The three chains of the main figure when a supermarket's coffee corners force a 12% price cut (worked example 1).",
                       side=["Apply the same % cut to each price and recompute the margin: only the chain stuck in the middle falls below zero.",
                             "The differentiator keeps its price only if buyers see no equivalent: test that with buyer power (3.3.1).",
                             "Full working in the worked examples of this unit (6.7.1), case 1."])],
            cap="Left: the generic strategies with the course examples. Right: margin = price − unit cost; the cost leader wins on cost, the "
                "differentiator on price, and the firm stuck in the middle on neither (illustrative figures per cup).",
            how=[
                "Margin = price − unit cost, so there are only two levers. In the figure the industry average sells a cup at €2.50 with a €2.10 cost "
                "(margin 0.40 / 2.50 = 16%). The cost leader prices slightly lower, €2.30, but its cost is €1.70: 26%. The differentiator charges €3.50 "
                "for an experience that costs €2.80: 20%, earned with the price, not the cost. The firm stuck in the middle charges the average price "
                "with a cost close to it: 8%.",
                "The advantage comes from resources and capabilities (Unit 4) turned into four generic building blocks: <b>efficiency</b> and "
                "<b>quality</b> lower cost, <b>innovation</b> and <b>customer responsiveness</b> create differentiation. To count, the feature must be "
                "linked to a key success factor of the industry, be large enough to matter and be sustainable over time.",
                "In the case, name the strategy and prove it with two comparisons: price against rivals and cost against rivals. Starbucks is a "
                "<b>broad differentiator</b>: its coffee costs well above a bar or a fast-food chain, and it earns that premium with the product, the "
                "store and the service. The course gives McDonald's and Primark as cost leaders, Apple and Crocs as differentiators, and Ikea and "
                "Rolls-Royce as focused firms (low cost and luxury in a segment).",
            ],
            trap="Focus is not a third way to make money: inside the niche you still need lower cost or uniqueness. And a high price alone is not "
                 "differentiation: if customers do not perceive the extra value, the firm is on Bowman's route 6 (6.4.1), not differentiating.",
            more='<div class="tbl"><table><thead><tr><th>Strategy</th><th>How it earns more</th><th>What it needs</th><th>Course examples</th></tr></thead><tbody>'
                 "<tr><td>Cost leadership</td><td>Same or slightly lower price, much lower cost</td><td>Scale, experience, process efficiency, tight cost control across the whole value chain</td><td>McDonald's, Primark</td></tr>"
                 "<tr><td>Differentiation</td><td>Premium price above the extra cost of uniqueness</td><td>Brand, technology, innovation, performance, service, dealer network</td><td>Apple, Crocs, Starbucks</td></tr>"
                 "<tr><td>Focus (cost or differentiation)</td><td>Serves one segment better than broad rivals</td><td>A narrow product range, a buyer niche or a region; cost or uniqueness inside it</td><td>Ikea, Rolls-Royce</td></tr>"
                 "<tr><td>Stuck in the middle</td><td>Neither</td><td>A choice: cut cost or justify a premium</td><td>Firms that copy both without leading either</td></tr>"
                 "</tbody></table></div>",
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
            kp="Each activity of the value chain (cadena de valor, Unit 4) can be run to <b>lower cost</b> or to <b>add uniqueness</b>. A cost leader "
               "manages the whole chain for low cost (scale, the experience curve, cheap locations, simple designs); a differentiator spends where "
               "the customer notices it (better inputs, fewer defects, image, service) and controls cost everywhere else.",
            fig=fig_sources(),
            ft="Cost and uniqueness drivers in each activity",
            side=["Read each column down: how a cost leader runs the activity (blue), how a differentiator runs it (purple), what Starbucks does.",
                  "The value chain itself, primary and support activities, is in 4.2.1.",
                  "A differentiator still controls cost in the activities customers do not see."],
            figs=[dict(t="The calculation: the 80% experience curve", fig=calc_experience(),
                       cap="Our firm at 10,000 units and a rival at 40,000 on the same 80% curve (worked example 3): each doubling of output cuts unit cost by 20%.",
                       side=["Each step to the right doubles cumulative output; each step down is −20% of unit cost on an 80% curve.",
                             "Volume is the cost driver: the leader's advantage grows as long as it keeps the larger share.",
                             "Same logic as the BCG matrix (4.5.1), where relative share stands in for relative cost."]),
                  dict(t="The calculation: does the premium pay for itself?", fig=calc_premium(),
                       cap="A café spends €0.60 more per cup on beans, baristas and store and charges €1.20 more (worked example 2).",
                       side=["The premium must exceed the extra cost of uniqueness: here €1.20 against €0.60 a cup.",
                             "The break-even volume is the cushion: profit holds even if 43% of the cups are lost (break-even, 5.2.1).",
                             "Then check perception: if buyers see only a higher price, the café is on Bowman's route 6 (6.4.1)."])],
            cap="For each primary activity: how a cost leader lowers cost (blue, top), how a differentiator adds uniqueness (purple) and what "
                "Starbucks does (orange). Support activities feed both strategies.",
            how=[
                "Read the figure top to bottom: for each primary activity the blue box is how a cost leader cuts cost and the purple box is how a "
                "differentiator adds value. Support activities matter too: a flat structure and simple information systems cut overheads; R&D, "
                "quality incentives and training feed uniqueness.",
                "The strongest cost driver in manufacturing is the <b>experience curve</b> (efecto experiencia, mini figure): with an 80% curve each "
                "doubling of cumulative volume cuts unit cost by 20%. If the cost is €100 at 1,000 units, it is €80 at 2,000, €64 at 4,000 and €51 at "
                "8,000. The firm with the most volume has the lowest cost, which is why cost leaders chase share, and why overdoing it is a risk "
                "(growth for share's sake, rigid standard products, blindness to changes in demand).",
                "Digital technology adds levers to the three strategies. Cost: lower transaction costs (no paper, no sales calls) and "
                "disintermediation (no intermediaries, no permanent shop). Differentiation: mass customisation and customers who take part in "
                "the design. Focus: a small firm can reach a scattered niche online and react quickly through social media.",
                "In the case, answer “where does the advantage come from?” activity by activity with case evidence. Starbucks: only arabica "
                "beans (inbound), its own roasting and drinks made to order (operations), company-operated stores in busy locations (outbound), "
                "the store and the Rewards app as its marketing, and trained baristas (service). Then check that the premium pays: if better beans "
                "and baristas add €0.60 per cup and the price rises €1.20, the strategy works only if volume does not fall too much (worked example 2).",
            ],
            trap="Do not recite the value chain in general: tie each activity to the strategy with a case fact. A differentiator still has to "
                 "control cost in the activities customers do not see, and a cost leader cannot cut quality below what customers accept.",
            more='<div class="tbl"><table><thead><tr><th>Generic strategy</th><th>Digital lever</th><th>Example of the logic</th></tr></thead><tbody>'
                 "<tr><td>Cost leadership</td><td>Lower transaction costs; disintermediation; lower search costs</td><td>Selling online without shops or sales calls</td></tr>"
                 "<tr><td>Differentiation</td><td>Mass customisation; customers co-design; cost parity with a unique experience</td><td>Configuring your own product online</td></tr>"
                 "<tr><td>Focus</td><td>Reach a scattered niche; social media to hear and answer customers fast</td><td>A small brand selling worldwide to one community</td></tr>"
                 "</tbody></table></div>",
            sm=["Cost drivers: scale, the experience curve (−20% per doubling on an 80% curve), location, simple design, lean overheads, disintermediation.",
                "Uniqueness drivers: better inputs, few defects, innovation, image, service, mass customisation. Starbucks: arabica, own roasting, stores, baristas, app."],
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
            kp="The test of a generic strategy is whether it protects the margin from Porter's <b>five forces</b> (5 fuerzas, Unit 3). Cost leadership "
               "protects through <b>price</b>: it survives price wars and resists strong buyers. Differentiation protects through <b>loyalty</b>: "
               "fewer real alternatives, higher entry barriers, room in the margin. Focus borrows either defence inside its niche. Each also has "
               "its own risks (desventajas).",
            fig=fig_risks(),
            ft="Each generic strategy against the five forces",
            side=["Read across a row: how each strategy defends against one force. The red row is how each strategy typically fails.",
                  "The forces and what drives each one are in 3.3.1.",
                  "In the exam: one sentence per force, then the main risk with a case fact."],
            figs=[dict(t="The calculation: buyers squeeze the price of a cup", fig=calc_squeeze(),
                       cap="Buyers push the price from €2.50 to €2.20: green is the margin left, red a loss. Cost figures are illustrative.",
                       side=["Buyers can push the price only to what the most efficient rivals can bear; the cost leader stays above water.",
                             "Stuck in the middle is the first to lose money when any force tightens.",
                             "The differentiator's margin absorbs a supplier shock, or loyal buyers accept the pass-through."]),
                  dict(t="Starbucks against the five forces", fig=fig_sbux_forces(),
                       cap="The course case of module 4: the experience holds back entrants, suppliers and buyers; imitation and substitutes press on the premium.",
                       side=["Green: forces the differentiation holds back. Orange: forces that put the premium under pressure.",
                             "The weak spots, imitation and substitutes, are exactly the differentiation risks in the red row of the main grid.",
                             "Same method as the five forces of the McDonald's case (3.3.1), applied to one firm's strategy."])],
            cap="How each generic strategy defends against each force (white cells) and how each typically fails (red row).",
            how=[
                "Work force by force with numbers. Suppose strong buyers push the price of a cup from €2.50 to €2.20. The average firm (cost €2.10) "
                "keeps €0.10, the cost leader (cost €1.70) keeps €0.50 and still earns money when rivals cannot. Buyers can only push the price down "
                "to the cost of the next most efficient rival, which protects the leader.",
                "A differentiator with a €0.70 margin can absorb a €0.20 rise in the price of coffee beans and still earn €0.50, or pass it on, "
                "because loyal customers have no equivalent alternative. Loyalty is also a barrier to entry and weakens substitutes.",
                "The bottom row is where strategies fail. Cost leadership: dependence on one input or one activity, easy imitation, a technology "
                "that makes the accumulated experience worthless, rigidity from standardisation. Differentiation: uniqueness customers do not value, "
                "too much of it, a premium that is too high, copies and fakes, a brand diluted by line extensions, or a gap between how buyers and "
                "sellers see the difference. Focus: the cost edge erodes in a small segment, rivals imitate, or the niche is too narrow.",
                "In the exam, after naming the strategy, test it in one sentence per force and finish with the main risk. Starbucks shows both "
                "sides: its experience creates loyalty and a premium, but fast-food chains copied espresso drinks at lower prices (McDonald's McCafé), "
                "and in 2008 Starbucks closed its US stores for three hours to retrain baristas, defending the experience that justifies the premium.",
            ],
            trap="Do not say a strategy is good in general: it is good against specific forces. And a cost advantage built on one cheap input "
                 "(energy, labour in one country) is fragile: if that input rises, the advantage disappears.",
            sm=["<b>Cost</b> defends through price: survives price wars, resists buyers, scale is an entry barrier. <b>Differentiation</b> through "
                "loyalty: fewer alternatives, room in the margin.",
                "Risks: imitation, dearer inputs, obsolete experience (cost); premium too high, uniqueness not valued, brand dilution (differentiation); niche too small (focus)."],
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
            kp="Bowman's strategy clock (reloj estratégico) places each strategy by the <b>price</b> the customer pays and the <b>added value</b> "
               "the customer perceives. Routes 1 and 2 are price-based, route 3 (hybrid) gives more value for less, routes 4 and 5 are "
               "differentiation, and routes 6, 7 and 8, a higher price or a lower value with nothing in return, usually fail.",
            fig=fig_bowman(),
            ft="Bowman's clock: eight routes from price and value",
            side=["Arrows leave the centre, the market average: up means more perceived value, right means a higher price.",
                  "Routes 1 to 5 can work; the shaded quarter (6, 7, 8) charges more or gives less with nothing in return.",
                  "Porter's grid (6.1.1) starts from the firm's cost; the clock looks through the customer's eyes."],
            figs=[dict(t="The calculation: value for money of four rivals", fig=calc_value_for_money(),
                       cap="Four rivals placed with price and perceived-value indices, market = 100 (worked example 4); the ratio says who gains share.",
                       side=["Divide the perceived value index by the price index: above 1 the customer gets more than they pay for.",
                             "Points above the dashed diagonal gain share; points below it lose share.",
                             "Full working in worked example 4 (6.7.1)."])],
            cap="The clock: price on the horizontal axis, perceived added value on the vertical one; the shaded quarter holds the routes that "
                "usually fail. Right: each route with an example.",
            how=[
                "The clock looks at Porter's grid from the customer's side: what matters is not your cost but price relative to perceived value. "
                "With indices where the market average is 100 on both, a hybrid at price 90 and value 110 is clearly better value (ratio 1.22); a firm "
                "at price 115 and value 100 (route 6) loses share unless rivals raise prices too (ratio 0.87).",
                "The hybrid route is the combination Porter warned against, but it works when the low cost comes from scale or a smart business "
                "model: Ikea offers design at a low price because customers pick, carry and assemble the furniture themselves.",
                "In the exam, place the company and its rivals on the clock with case data (price index, quality ratings, reviews, market share "
                "trend) and argue the move. A premium brand losing share to cheaper copies is drifting from route 4 towards route 6 if its perceived "
                "value does not keep up. Starbucks sits on route 4: a higher price justified by a better perceived product and experience.",
            ],
            trap="Bowman uses <b>perceived</b> value, not real quality or cost: a product can be better made and still sit on route 8 if customers "
                 "do not notice. And route 1 (no frills) is a valid strategy for price-sensitive buyers, not a failure.",
            sm=["Two axes: price and perceived added value. Routes 1–2 price, 3 hybrid, 4–5 differentiation; 6, 7 and 8 fail.",
                "Place the company and each rival with indices (market = 100) and say which way it is drifting."],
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
            kp="A red ocean is an existing market where firms fight for share on the same factors. A <b>blue ocean</b> (océano azul, Kim and "
               "Mauborgne) creates new demand through <b>value innovation</b>: lower cost and higher buyer value at the same time. The tools are the "
               "<b>strategy canvas</b> (lienzo estratégico: each player's value curve across the factors the industry competes on) and the "
               "<b>four actions</b>: eliminate, reduce, raise, create (ERRC).",
            fig=fig_blue(),
            ft="Strategy canvas and ERRC: the Nintendo Wii",
            side=["Two value curves: rivals (red, dashed) invest in the same factors; the Wii (blue) diverges.",
                  "ERRC turns the canvas into actions: what is eliminated and reduced pays for what is raised and created.",
                  "A new curve aimed at non-customers is also a new business model: map it on the canvas of 2.6.1."],
            figs=[dict(t="The calculation: the gym's new value curve", fig=calc_gym_errc(),
                       cap="A fictional gym redrawn with ERRC: cost per member falls from €45 to €19, so a €29 price earns a higher margin than €60 did.",
                       side=["The eliminate and reduce bars pay for what is created, so cost falls while value for the target buyer rises.",
                             "The margin % rises even at half the price: that is value innovation, not a discount.",
                             "The hotel version of the same calculation is worked example 5 (6.7.1)."])],
            cap="The Wii's value curve diverges from its rivals': it falls where they invest (price, power, film playback) and rises where "
                "nobody offered anything (ease of use, motion, family play). Scores are illustrative.",
            how=[
                "Draw the canvas: list the factors the industry competes on along the x-axis, score each player from 0 to 5 and join the dots. When "
                "all value curves look alike, the industry is a red ocean. A good new curve has <b>focus</b> (it does not invest in every factor), "
                "<b>divergence</b> (its shape is unlike rivals') and a clear tagline.",
                "Nintendo's Wii (2006), a course example, shows the logic. Sony and Microsoft competed on graphics power and features for hard-core "
                "gamers. The Wii eliminated film playback and the hard drive, reduced graphics power and price (about $250 against $300–600 for its "
                "rivals), raised ease of use and family play, and created motion control. It brought in people who had never played and sold more "
                "than 100 million consoles.",
                "Value innovation must show in the numbers: what you eliminate and reduce pays for what you raise and create. In a fictional gym, "
                "eliminating the pool and the classes saves €18 per member per month, reducing staff and reception saves €12, and 24-hour access "
                "by app (create) costs €4: cost per member falls from €45 to 45 − 18 − 12 + 4 = €19. At €29 instead of €60 the margin is €10 per "
                "member (34%, against 15 / 60 = 25% before) and the low price attracts people who never joined a gym.",
                "In the exam, a blue ocean question asks you to propose a new curve: draw a small canvas with the company and two rivals, fill the "
                "ERRC grid with case items, check that cost falls, and name the new customers. Look for them among three tiers of non-customers: "
                "those about to leave the industry, those who refuse it and those it has never considered. Starbucks is often cited for turning a "
                "commodity, coffee, into an experience, the third place, that people pay more for.",
            ],
            trap="A blue ocean is not plain differentiation: if you only raise and create, cost rises and you are a differentiator in the same red "
                 "ocean. And blue oceans get copied: in 2010 Sony and Microsoft launched their own motion controllers, and the water turned red again.",
            more='<div class="tbl"><table><thead><tr><th>Action</th><th>Question to ask</th><th>Effect</th></tr></thead><tbody>'
                 "<tr><td>Eliminate</td><td>Which factors the industry takes for granted should go?</td><td>Cost ↓</td></tr>"
                 "<tr><td>Reduce</td><td>Which factors should fall well below the industry standard?</td><td>Cost ↓</td></tr>"
                 "<tr><td>Raise</td><td>Which factors should rise well above the industry standard?</td><td>Value ↑</td></tr>"
                 "<tr><td>Create</td><td>Which factors has the industry never offered?</td><td>Value ↑, new demand</td></tr>"
                 "</tbody></table></div>",
            sm=["Strategy canvas: factors × score for each player; curves that look alike = red ocean.",
                "ERRC: eliminate + reduce lower cost, raise + create add value; value innovation needs both. Wii: no film playback, less power, $250, motion control, families."],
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
            kp="Industries go through four stages of the life cycle (ciclo de vida de la industria): <b>emerging</b>, <b>growth</b>, <b>maturity</b> "
               "and <b>decline</b>. Generic strategies, the activities that create value and the objectives all change with the stage. In decline "
               "the choice depends on two things: how favourable the industry's decline is and whether the firm has the strengths to stay.",
            fig=fig_life(),
            ft="Four stages of the industry life cycle",
            side=["The curve is industry sales; dashed lines mark the stages. Under each: its features, the strategy and an example.",
                  "In maturity growth only comes from rivals' share: cost, service or a profitable segment, or diversify (7.3.1).",
                  "Netflix appears twice: streaming while it emerged, DVD by mail in decline."],
            cap="Industry sales over time, with the features and the strategy that fit each stage.",
            fig2=fig_decline(),
            ft2="Strategies in decline, and harvesting against selling",
            side2=["Left: industry structure × the firm's strengths to stay gives four decline strategies.",
                   "Right: harvest or sell is an NPV comparison (5.4.1): the value today of the remaining cash against the offer."],
            figs=[dict(t="The calculation: road maps, harvest or sell now?", fig=calc_road_maps(),
                       cap="A fictional maker of printed road maps losing 25% of sales a year to navigation apps, with a €9m offer on the table (worked example 6).",
                       side=["First place the firm in the matrix, then let the numbers confirm the cell.",
                             "Discount each year's cash at 10%, add the asset sale in the last year, and compare with the offer.",
                             "Full working in worked example 6 (6.7.1)."])],
            cap2="Left: the decline matrix. Right: harvesting is worth slightly more than a €14m offer if the decline is slow, and much less if it speeds up.",
            how=[
                "Emerging industries live with uncertainty: high start-up costs, slow demand and high risk. Three decisions: shape the industry "
                "(standards, prices) in your favour; choose when to enter, since the first mover gains image, learning, loyalty and the best inputs "
                "and channels but pays to create the technology and educate customers and may see its investment made obsolete; and manage risk "
                "(learn from early users, strict finances, flexibility).",
                "In growth, build a branded, differentiated product and the capacity to follow demand. In maturity, growth only comes from rivals' "
                "share: build a solid advantage (lower cost, service, the most profitable segment) or change the field: diversify (Unit 7), buy "
                "rivals or go abroad to extend the cycle. Nintendo renewed a mature console market with the Wii and the Switch; LEGO recovered from "
                "its early-2000s crisis with licensed themes (Star Wars, Harry Potter, Marvel), video games and films.",
                "In decline, use the matrix (second figure). Netflix harvested its DVD-by-mail business, running it with little investment until "
                "2023 while it built streaming. Fujifilm moved its film chemistry into healthcare and advanced materials, while Kodak stayed too "
                "long in film and filed for bankruptcy in 2012. IBM sold its PC business to Lenovo in 2005, an early exit from a commoditised "
                "market while it still fetched a good price.",
                "Harvest or sell is a calculation: if harvesting yields €6m, €5m, €4m and €3m over four years, at 10% its present value is "
                "5.5 + 4.1 + 3.0 + 2.0 = €14.6m, slightly better than a €14m offer today. If the decline speeds up (6, 4, 2, 0) it falls to €10.3m "
                "and selling now wins. That is why the course says a quick exit must be early: buyers pay before the decline is obvious.",
            ],
            trap="Maturity is not decline, and a recession is not decline either: decline is a permanent fall in demand caused by substitutes, new "
                 "needs or demographics. And harvesting can speed up the decline of the business and even of the whole industry.",
            more='<div class="tbl"><table><thead><tr><th>Decline strategy</th><th>What it means</th><th>Fits when</th><th>Risk</th></tr></thead><tbody>'
                 "<tr><td>Leadership</td><td>Gain a dominant position (often by buying rivals' capacity) and control how the industry evolves</td><td>Favourable decline, firm with strengths</td><td>Paying for capacity that keeps shrinking</td></tr>"
                 "<tr><td>Niche (segmentación)</td><td>Keep the most attractive segment with a future</td><td>A segment with stable demand that values you</td><td>The niche also declines</td></tr>"
                 "<tr><td>Harvest (cosecha)</td><td>Maximise cash flow, minimise investment</td><td>Loyal customers, slow decline</td><td>Hard to manage; accelerates the decline</td></tr>"
                 "<tr><td>Quick exit (retirada rápida)</td><td>Sell the business at the start of the decline to maximise the price</td><td>No strengths, unfavourable decline</td><td>Finding a buyer; spotting the decline early</td></tr>"
                 "</tbody></table></div>",
            sm=["Emerging: shape the industry, timing of entry, manage risk. Growth: brand and capacity. Maturity: cost, service, segment, or "
                "redirect (diversify, acquire, go abroad).",
                "Decline matrix: favourable + strengths → leadership or niche; unfavourable + no strengths → quick divestment. Harvest vs sell = PV of the remaining cash vs the offer."],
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
