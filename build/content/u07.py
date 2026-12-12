"""Unit 7: growth. Ansoff, vertical integration and transaction costs, diversification and parenting, build/ally/buy, M&A, restructuring and exit."""
from svg import Svg, C

N = 7
TITLE = "Growth: Ansoff, integration, diversification and M&A (M5, Disney)"
SHORT = "Corporate strategy"

INTRO = [
    "Unit 7 is corporate strategy (estrategia corporativa): <b>which businesses and markets should the company be in, and how does it get "
    "there?</b> It answers three questions in order: the direction of growth (Ansoff), the boundaries of the firm (vertical integration and "
    "diversification) and the method (internal growth, alliances, or mergers and acquisitions). It ends with the opposite move: restructuring and exit.",
    "The course case is <b>The Walt Disney Company</b> (module 5), a textbook of corporate strategy: related diversification around its "
    "characters (films, parks, consumer products, TV, streaming), market development abroad (Tokyo, Paris, Hong Kong, Shanghai) with different "
    "entry formulas, large acquisitions (Pixar, Marvel, Lucasfilm, 21st Century Fox) and forward integration into streaming with Disney+.",
    "In the exam it answers “how should the company grow?”, “should it buy its supplier?”, “build, ally or buy?”, “is this acquisition a good "
    "idea and how much should it pay?” and “what should it do with the loss-making division?”. Your consulting M&A framework (synergies, "
    "standalone value, risks) fits here and adds the numbers.",
]

KEYWORDS = [
    ("Corporate strategy (estrategia corporativa)", "decides which businesses the firm competes in and how they create more value together than apart (synergy)."),
    ("Ansoff matrix (matriz de Ansoff)", "four growth directions: market penetration, product development, market development and diversification."),
    ("Vertical integration (integración vertical)", "doing in-house what suppliers (backward) or customers (forward) did; it pays when transaction costs exceed administration costs."),
    ("Related diversification (diversificación relacionada)", "new businesses that share resources or activities with the current ones: economies of scope and market power."),
    ("Parenting", "how a corporate centre adds value to unrelated businesses: central functions, restructuring and portfolio management."),
    ("Merger and acquisition (fusión y adquisición)", "external growth by combining with or buying another firm, usually paying a premium above 30%."),
    ("Strategic alliance (alianza estratégica)", "cooperation between firms that keep their legal identity: contracts, franchise, licence, subcontracting, spin-off, consortium, joint venture."),
    ("Restructuring (reestructuración)", "redefining the firm's scope: restructuring assets, capital or management, or exiting by sale, harvest or liquidation."),
]

SM_BIG = dict(
    title="Answering “how should it grow?”",
    sm=[
        "<b>Direction</b>: place each option in the Ansoff matrix and size the growth gap each one closes (7.1.1).",
        "<b>Boundaries</b>: make or buy by comparing transaction and administration costs (7.2.1); related before unrelated diversification (7.3.1).",
        "<b>Method</b>: build, ally or buy, by speed, control, cost, integration risk and reversibility (7.4.1).",
        "<b>If buying</b>: premium below net synergies; list the risks; control at 50% and 80% (7.5.1).",
        "<b>What to drop</b>: fix assets, capital or management, or exit by sale, harvest or liquidation (7.6.1).",
    ],
    rule="Where to grow → where to draw the firm's boundary → build, ally or buy → what it is worth.",
)


# ------------------------------------------------------------------ 7.1 Ansoff
def fig_ansoff():
    s = Svg(640, 318, "Left: Ansoff matrix with Disney examples in each cell. Right: growth gap waterfall from €100m today to a €150m target: penetration +15, product development +12, market development +15, leaving a gap of 8.")
    s.text(255, 18, "Ansoff's product–market matrix (Disney)", size=11.5, bold=True)
    s.matrix(110, 32, 290, 214, 2, 2,
             [["more guests and more spending per guest in the existing parks", "new films and series; Disney+ (2019) for the same families"],
              ["the park formula abroad: Tokyo 1983, Paris 1992, Hong Kong 2005, Shanghai 2016", "Disney Cruise Line (1998), related through the characters"]],
             titles=[["1. Market penetration", "2. Product development"], ["3. Market development", "4. Diversification"]],
             tones=[["green", "blue"], ["blue", "orange"]], size=10,
             xticks=["Existing products", "New products"], yticks=["Existing\nmarkets", "New\nmarkets"])
    s.text(255, 286, "risk and the need for new capabilities rise from cell 1 to cell 4", size=10, color="orange", italic=True)
    s.arrow(112, 296, 398, 296, color="orange", sw=1.2)
    # growth gap
    s.text(528, 18, "Growth gap (€m, fictional)", size=11.5, bold=True)
    base, k = 252, 1.3
    data = [("Today", 0, 100, "grey"), ("1", 100, 15, "green"), ("2", 115, 12, "blue"), ("3", 127, 15, "blue"),
            ("Gap", 142, 8, "red"), ("Goal", 0, 150, "dark")]
    for i, (lab, start, v, tone) in enumerate(data):
        bx = 432 + i * 32
        col = {"grey": C["line"], "green": C["green"], "blue": C["blue"], "red": C["red"], "dark": C["fg"]}[tone]
        top = base - (start + v) * k
        s.rect(bx, top, 24, v * k, fill=col, stroke=col, rx=2, opacity=0.85 if tone != "red" else 0.55, dash="3 2" if tone == "red" else False)
        txt = ("%d" % v) if lab in ("Today", "Goal", "Gap") else "+%d" % v
        s.text(bx + 12, top - 5, txt, size=10, bold=True, color="red" if tone == "red" else "fg")
        s.text(bx + 12, base + 13, lab, size=10, color="muted")
        if i < len(data) - 1:
            s.line(bx + 24, top, bx + 32, top, color="muted", dash="2 2")
    s.line(428, base, 626, base, color="muted")
    s.text(528, 284, "100 + 15 + 12 + 15 = 142;", size=10, color="fg")
    s.text(528, 298, "gap 8 → diversify, acquire or lower the goal", size=10, color="red", bold=True)
    return s.render()


def mini_ansoff():
    s = Svg(200, 110, "Three rising steps: penetration, product or market development, diversification; risk rises with each step.")
    steps = [(6, 76, 60, 28, "Penetration", "green"), (70, 52, 60, 52, "Product or\nmarket dev.", "blue"), (134, 28, 60, 76, "Diversifi-\ncation", "orange")]
    for x, y, w, h, t, tone in steps:
        s.rect(x, y, w, h, fill=C[tone + "_s"], stroke=C[tone], rx=4)
        s.text(x + w / 2, y + 15, t, size=9, bold=True, color=tone, valign="top" if False else "baseline")
    s.arrow(14, 62, 124, 16, color="red", sw=1.4)
    s.text(46, 30, "risk ↑", size=10, color="red", bold=True)
    return s.render()


# ------------------------------------------------------------------ 7.2 vertical integration
def fig_integration():
    s = Svg(640, 322, "Left: what transaction costs and administration costs include. Right: cost of one part when bought or made in two scenarios; a standard part is cheaper to buy, a specific part is cheaper to make.")
    s.box(20, 26, 196, 104, "search · negotiation · contracting · monitoring · enforcement · investments specific to one partner (risk of hold-up)",
          title="Transaction costs (Ct)", tone="orange", size=10.5, title_size=11.5)
    s.box(20, 140, 196, 84, "coordination and overheads · weaker incentives of an in-house unit · capital tied up",
          title="Administration costs (Cadm)", tone="purple", size=10.5, title_size=11.5)
    s.box(20, 234, 196, 72, "asset specificity · uncertainty · frequency of the transaction",
          title="Ct rises with", tone="grey", size=10.5, title_size=11.5)
    s.text(438, 16, "Cost of one part (€): buy on the market or make in-house", size=11.5, bold=True)
    base, k = 262, 1.6
    scen = [(244, "A. Standard part, many suppliers", "(McDonald's and its beef)", 4, "Ct 4 < Cadm 10 → buy"),
            (436, "B. Specific part, few suppliers", "(a carmaker and its engines)", 18, "Ct 18 > Cadm 10 → make")]
    for x0, t1, t2, ct, verdict in scen:
        s.text(x0 + 92, 38, t1, size=10.5, bold=True)
        s.text(x0 + 92, 52, t2, size=10, color="muted")
        # buy bar
        bx = x0 + 40
        s.rect(bx, base - 96 * k, 46, 96 * k, fill="light", stroke="line", rx=2)
        s.text(bx + 23, base - 48 * k, "price\n96", size=10, color="muted", valign="middle")
        s.rect(bx, base - (96 + ct) * k, 46, ct * k, fill=C["orange"], stroke=C["orange"], rx=2, opacity=0.9)
        s.text(bx - 4, base - (96 + ct / 2) * k + 4, "Ct %d" % ct, size=10, color="orange", bold=True, anchor="end")
        s.text(bx + 23, base - (96 + ct) * k - 5, "%d" % (96 + ct), size=11, bold=True)
        s.text(bx + 23, base + 13, "Buy", size=10.5, bold=True)
        # make bar
        mx = x0 + 104
        s.rect(mx, base - 100 * k, 46, 100 * k, fill="light", stroke="line", rx=2)
        s.text(mx + 23, base - 50 * k, "own\ncost\n100", size=10, color="muted", valign="middle")
        s.rect(mx, base - 110 * k, 46, 10 * k, fill=C["purple"], stroke=C["purple"], rx=2, opacity=0.9)
        s.text(mx + 50, base - 105 * k + 4, "Cadm 10", size=10, color="purple", bold=True, anchor="start")
        s.text(mx + 23, base - 110 * k - 5, "110", size=11, bold=True)
        s.text(mx + 23, base + 13, "Make", size=10.5, bold=True)
        win = "Buy" if ct < 10 else "Make"
        s.box(x0 + 14, 282, 160, 26, verdict, tone="green", size=10.5, bold=True)
        _ = win
    s.line(236, base, 626, base, color="muted")
    return s.render()


def mini_integration():
    s = Svg(200, 110, "A supplier, the firm and a distributor in a row; an arrow back to the supplier is backward integration, an arrow on to the distributor is forward integration.")
    for x, t, tone in [(6, "Supplier", "grey"), (72, "Firm", "solid_blue"), (138, "Distributor", "grey")]:
        s.box(x, 42, 56, 26, t, tone=tone, size=9.5, rx=5, pad=2, bold=tone != "grey")
    s.arrow(92, 40, 36, 40, color="orange", curve=20, sw=1.5)
    s.text(64, 14, "backward", size=9.5, color="orange", bold=True)
    s.arrow(108, 70, 164, 70, color="green", curve=20, sw=1.5)
    s.text(136, 104, "forward", size=9.5, color="green", bold=True)
    return s.render()


# ------------------------------------------------------------------ 7.3 diversification
def fig_divers():
    s = Svg(640, 346, "Left: related diversification at Disney, one pool of characters feeding films, parks, consumer products, streaming and TV through horizontal links. Right: unrelated diversification, a corporate office above unrelated businesses adding value through parenting, restructuring and portfolio management. Bottom: the 1 + 1 > 2 test with numbers.")
    s.text(165, 16, "Related: horizontal links (Disney)", size=11.5, bold=True, color="blue")
    cx, cy = 165, 128
    s.box(cx - 62, cy - 28, 124, 56, "Disney, Pixar, Marvel, Star Wars", title="Characters and stories", tone="solid_blue", size=9.5, title_size=10.5)
    spokes = [(165, 44, "Films"), (266, 92, "Parks and cruises"), (266, 170, "Consumer products"),
              (64, 170, "Streaming and TV"), (64, 92, "Games and licensing")]
    for x, y, t in spokes:
        s.box(x - 48, y - 15, 96, 30, t, tone="blue", size=10)
        # two-way link
        dx, dy = cx - x, cy - y
        sx = x + dx * 0.36
        sy = y + dy * 0.36
        ex = x + dx * 0.62
        ey = y + dy * 0.62
        if y == 44:
            sy, ey = y + 16, cy - 30
            sx = ex = x
        s.arrow(sx, sy, ex, ey, color="blue", sw=1.2, head="both")
    s.box(14, 204, 148, 64, "shared competences and activities: brand, characters, marketing", title="Economies of scope", tone="green", size=10, title_size=10.5)
    s.box(168, 204, 148, 64, "joint bargaining power; vertical integration", title="Market power", tone="green", size=10, title_size=10.5)
    # unrelated
    s.text(480, 16, "Unrelated: vertical links (a conglomerate)", size=11.5, bold=True, color="purple")
    s.box(420, 28, 120, 32, "Corporate office", tone="solid_dark", size=11, bold=True)
    for i, t in enumerate(["Electronics", "Financial services", "Music"]):
        x = 340 + i * 97
        s.box(x, 100, 89, 34, t, tone="grey", size=10)
        s.arrow(480, 61, x + 44, 98, color="purple", sw=1.2)
    s.text(470, 86, "", size=1)
    roles = [("Parenting", "competent central functions, management know-how"),
             ("Restructuring", "of assets, capital and management"),
             ("Portfolio", "BCG matrix: cash from cows to stars and question marks")]
    for i, (t, d) in enumerate(roles):
        s.box(340 + i * 97, 148, 89, 120, d, title=t, tone="purple", size=10, title_size=10.5)
    s.box(14, 282, 612, 54, "Test 1 + 1 > 2: business A is worth €60m and B €40m on their own. Together, with a shared channel, they are worth €110m: "
          "synergy €10m (10%). If together they are only worth €100m, shareholders gain nothing they could not get by owning both shares.",
          tone="grey", size=10.5)
    return s.render()


def mini_divers():
    s = Svg(200, 110, "Inverted U: performance rises from a single business to related diversification and falls with unrelated diversification.")
    s.line(20, 90, 194, 90, color="muted")
    s.line(20, 90, 20, 6, color="muted")
    s.vtext(11, 48, "performance", size=9, color="muted", bold=False)
    s.path("M24,84 Q100,-10 186,70", color="blue", sw=2)
    s.circle(31.6, 75, 4, tone="solid_blue")
    s.circle(102.5, 33.5, 4.5, tone="solid_green")
    s.circle(177.4, 62.4, 4, tone="solid_orange")
    s.text(34, 103, "single", size=9.5, color="muted")
    s.text(102, 103, "related", size=9.5, color="green", bold=True)
    s.text(170, 103, "unrelated", size=9.5, color="orange", bold=True)
    return s.render()


# ------------------------------------------------------------------ 7.4 build, ally or buy
def fig_modes():
    s = Svg(640, 332, "Comparison of building, allying and buying on speed, control, cost, integration risk and reversibility, with green, orange and red ratings, and Disney's examples of each.")
    heads = [("Build", "internal development (desarrollo interno)", "blue"),
             ("Ally", "alliances and joint ventures (cooperación)", "purple"),
             ("Buy", "mergers and acquisitions (fusiones y adquisiciones)", "orange")]
    xs = [150, 310, 470]
    for (t, d, tone), x in zip(heads, xs):
        s.box(x, 6, 150, 48, d, title=t, tone=tone, size=9.5, title_size=12)
    rows = [
        ("Speed", [("slow: years to build capabilities", "red"), ("medium: uses the partner's assets", "orange"), ("fast: in business on day one", "green")]),
        ("Control", [("full", "green"), ("shared: needs trust", "orange"), ("full above 50% of the shares", "green")]),
        ("Cost and capital", [("spread over time, no premium", "green"), ("shared with the partner", "green"), ("price plus a premium, often > 30%", "red")]),
        ("Integration risk", [("none: one culture", "green"), ("partner conflicts, know-how leaks", "orange"), ("culture clash; most deals destroy value", "red")]),
        ("Reversibility", [("low: sunk investment", "orange"), ("high: unwind the agreement", "green"), ("low: costly to sell again", "red")]),
    ]
    for i, (lab, cells) in enumerate(rows):
        y = 62 + i * 40
        s.box(20, y, 122, 34, lab, tone="grey", bold=True, size=10.5)
        for x, (t, tone) in zip(xs, cells):
            s.box(x, y, 150, 34, t, tone=tone, size=10)
    s.box(20, 266, 122, 58, "Disney", tone="solid_orange", bold=True, size=11.5)
    ex = ["the US parks; Disney Cruise Line (1998)", "Tokyo Disneyland (licence); Hong Kong and Shanghai (joint ventures)",
          "Pixar 2006, Marvel 2009, Lucasfilm 2012, 21st Century Fox 2019"]
    for x, t in zip(xs, ex):
        s.box(x, 266, 150, 58, t, tone="white", size=10)
    return s.render()


def fig_alliances():
    s = Svg(640, 348, "Seven types of cooperation from looser to tighter: long-term contract, franchise, licence, subcontracting, spin-off, consortium and joint venture or UTE, each with a definition and an example.")
    s.text(330, 16, "Seven types of cooperation (alianzas), from looser to tighter", size=11.5, bold=True)
    s.arrow(24, 30, 24, 334, color="purple", sw=1.4)
    s.vtext(13, 182, "more shared assets and commitment", size=10, color="purple")
    rows = [
        ("Long-term contract", "two firms cooperate on one activity; no new company is created", "Eroski stores offering money transfers with Banesto and MoneyGram", "blue"),
        ("Franchise", "the franchisee sells the franchisor's product or format in an area, for fees (distribution, service, industrial)", "McDonald's: about 95% of its restaurants run by franchisees", "blue"),
        ("Licence", "the right to use patents, brands, designs or know-how, for a royalty", "Tokyo Disneyland; Nestlé selling Starbucks coffee in shops (2018)", "blue"),
        ("Subcontracting", "another firm makes part of the product to your specifications; you keep responsibility for the end product", "iPhone assembly by Foxconn", "blue"),
        ("Spin-off", "the firm backs employees to set up a new company, which then works for it as a supplier", "an in-house IT or maintenance team turned supplier", "green"),
        ("Consortium", "several firms do together what none could do alone", "Airbus, created as a European consortium in 1970", "purple"),
        ("Joint venture / UTE", "the partners create a third company for the shared activity; a UTE is a temporary one for a project", "Inditex and Tata's Trent in India; Hong Kong Disneyland", "purple"),
    ]
    for i, (t, d, ex, tone) in enumerate(rows):
        y = 28 + i * 45
        s.circle(46, y + 20, 11, tone="solid_" + tone if tone != "purple" else "purple", text=str(i + 1), size=10.5, bold=True)
        s.box(62, y, 128, 40, t, tone=tone, bold=True, size=10.5)
        s.box(196, y, 266, 40, d, tone="white", size=10, align="start")
        s.box(468, y, 156, 40, ex, tone="orange", size=9.5)
    return s.render()


def mini_modes():
    s = Svg(200, 110, "A growth need splits into three routes: build, ally or buy.")
    s.box(4, 40, 58, 30, "growth\nneed", tone="grey", size=9.5, rx=5, pad=2)
    for i, (t, sub, tone) in enumerate([("Build", "slow, own", "blue"), ("Ally", "shared", "purple"), ("Buy", "fast, premium", "orange")]):
        y = 4 + i * 36
        s.box(100, y, 96, 30, sub, title=t, tone=tone, size=9, title_size=10, rx=5, pad=2)
        s.arrow(63, 55, 98, y + 15, color="muted", sw=1.2)
    return s.render()


# ------------------------------------------------------------------ 7.5 M&A
def fig_ma():
    s = Svg(640, 356, "Synergy bridge: target standalone value 200, plus cost synergies 50 and revenue synergies 20, minus integration costs 15, gives 255 to the buyer, against a price of 270 with a 35% premium. Side boxes compute net synergies, premium and result. Bottom: control by stake, minority below 50%, majority 50 to 80%, absolute above 80%.")
    s.text(232, 18, "Is the deal worth the price? (€m, fictional)", size=11.5, bold=True)
    base, k = 252, 0.72
    bars = [("Target\nstandalone", 0, 200, "grey", "200"), ("+ Cost\nsynergies", 200, 50, "green", "+50"),
            ("+ Revenue\nsynergies", 250, 20, "green", "+20"), ("− Integration\ncosts", 255, 15, "red", "−15"),
            ("= Value to\nthe buyer", 0, 255, "blue", "255"), ("Price paid\n(35% premium)", 0, 270, "price", "270")]
    for i, (lab, start, v, tone, txt) in enumerate(bars):
        bx = 40 + i * 66 + 11
        if tone == "price":
            s.rect(bx, base - 200 * k, 44, 200 * k, fill=C["line"], stroke=C["line"], rx=2)
            s.rect(bx, base - 270 * k, 44, 70 * k, fill=C["orange"], stroke=C["orange"], rx=2, opacity=0.9)
            s.text(bx + 22, base - 235 * k + 4, "+70", size=10, color="white", bold=True)
            top = base - 270 * k
        else:
            col = {"grey": C["line"], "green": C["green"], "red": C["red"], "blue": C["blue"]}[tone]
            top = base - (start + v) * k
            s.rect(bx, top, 44, v * k, fill=col, stroke=col, rx=2, opacity=0.85)
        s.text(bx + 22, top - 5, txt, size=10.5, bold=True, color="red" if tone == "red" else "fg")
        s.text(bx + 22, base + 13, lab, size=9.5, color="muted")
        if 0 < i < 4:
            pass
        if i < 3:
            s.line(bx + 44, base - (start + v) * k, bx + 66, base - (start + v) * k, color="muted", dash="2 2")
    s.line(30, base, 438, base, color="muted")
    s.line(331, base - 255 * k, 425, base - 255 * k, color="red", dash="3 2")
    s.text(437, base - 262 * k + 3, "−15", size=10.5, color="red", bold=True, anchor="start")
    rx = 466
    s.box(rx, 34, 158, 52, "50 + 20 − 15 = €55m", title="Net synergies", tone="blue", size=10.5, title_size=11)
    s.box(rx, 92, 158, 52, "35% × 200 = €70m", title="Premium paid", tone="orange", size=10.5, title_size=11)
    s.box(rx, 150, 158, 52, "55 − 70 = **−€15m** for the buyer's shareholders", title="Result", tone="red", size=10.5, title_size=11)
    s.box(rx, 208, 158, 52, "55 / 200 = **27.5%**", title="Maximum premium", tone="green", size=10.5, title_size=11)
    # control strip
    s.text(20, 318, "Control by stake", size=10.5, bold=True, anchor="start")
    x0, w = 130, 490
    segs = [(0, 50, "minority control", "grey"), (50, 80, "majority control", "blue"), (80, 100, "absolute", "solid_blue")]
    for a, b, t, tone in segs:
        s.box(x0 + w * a / 100, 302, w * (b - a) / 100, 24, t, tone=tone, size=10, bold=True, rx=3)
    for v in (0, 50, 80, 100):
        s.text(x0 + w * v / 100, 342, "%d%%" % v, size=10, color="muted")
    return s.render()


def fig_ma_tree():
    s = Svg(640, 336, "The author's M&A framework: synergies on the left (cost, growth, other) and risks on the right (financial, legal, competitors, operational, culture, technology), on top of the standalone value.")
    s.box(20, 8, 290, 30, "Synergies: what the deal adds (+)", tone="solid_green", bold=True, size=11.5)
    syn = [("Cost: economies of scale", "staff, buildings, transport, distribution, production, R&D; IT and back office"),
           ("Growth: access", "patents, technology and new products; sales channels (sell both ranges in both shops); customers; talent; new countries"),
           ("Other", "reputation, stability, diversification, new capabilities")]
    for i, (t, d) in enumerate(syn):
        s.box(20, 48 + i * 76, 290, 68, d, title=t, tone="green", size=10, title_size=11)
    s.box(330, 8, 290, 30, "Risks: what can go wrong (−)", tone="solid_red", bold=True, size=11.5)
    risks = [("Financial", "price paid, funding, wrong cash-flow or synergy estimates, opportunity cost"),
             ("Legal", "competition authorities, permits in regulated markets, patents"),
             ("Competitors", "their reaction (price cuts, poaching clients); substitutes"),
             ("Operational", "integrating IT, production, logistics and R&D"),
             ("Culture and reputation", "motivation, pay, new hierarchy, leadership fights; clients who leave; brand"),
             ("Technology", "feasibility, scalability, risk of imitation or substitution")]
    for i, (t, d) in enumerate(risks):
        x = 330 + (i % 2) * 148
        y = 48 + (i // 2) * 76
        s.box(x, y, 142, 68, d, title=t, tone="red", size=9.5, title_size=10.5)
    s.box(20, 282, 600, 46, "**Standalone value first**: the market (stage, competitors, substitutes) and the company (share, recent performance, "
          "revenues and cost structure). Synergies are added to it; risks are discounted from it.", tone="grey", size=10.5)
    return s.render()


def mini_ma():
    s = Svg(200, 110, "Two bars: net synergies worth 27.5% of the target's value against a 35% premium paid; the gap destroys value.")
    base = 92
    for x, v, lab, tone in [(18, 27.5, "synergies", "green"), (78, 35, "premium", "orange")]:
        col = C[tone]
        s.rect(x, base - v * 2, 40, v * 2, fill=col, stroke=col, rx=3, opacity=0.85)
        s.text(x + 20, base - v * 2 - 4, ("%g%%" % v), size=9.5, bold=True)
        s.text(x + 20, base + 12, lab, size=9.5, color="muted")
    s.line(8, base, 126, base, color="muted")
    s.line(58, base - 55, 118, base - 55, color="red", dash="3 2")
    s.text(160, 36, "premium", size=9.5, color="red", bold=True)
    s.text(160, 48, "> synergies", size=9.5, color="red", bold=True)
    s.text(160, 64, "= value", size=9.5, color="red", bold=True)
    s.text(160, 76, "destroyed", size=9.5, color="red", bold=True)
    return s.render()


# ------------------------------------------------------------------ 7.6 restructuring and exit
def fig_restr():
    s = Svg(640, 334, "Triggers and causes on the left; first fix the business inside by restructuring assets, capital or management; if that fails, compare the three exits: sale 40, harvest present value 34.4, liquidation 25; sell. Bottom: Chevrolet's clearance discounts and IBM's sale to Lenovo.")
    s.box(20, 26, 160, 56, "losses; no synergies with the rest of the group", title="Triggers", tone="red", size=10, title_size=11)
    s.box(20, 90, 160, 154, "inefficient management · growth beyond capacity · wrong competitive strategy · high costs · new rivals · "
          "a structural fall in demand", title="Causes", tone="grey", size=10, title_size=11)
    s.arrow(182, 120, 206, 120, color="muted", sw=1.3)
    s.text(300, 18, "1. Fix it inside", size=11.5, bold=True, color="blue")
    fixes = [("Assets", "sell unproductive assets"), ("Capital", "change the debt–equity mix"),
             ("Management", "new team, structure and reporting lines (Disney, 2023)")]
    for i, (t, d) in enumerate(fixes):
        s.box(210, 26 + i * 74, 180, 66, d, title=t, tone="blue", size=10, title_size=11)
    s.arrow(392, 120, 414, 120, color="red", sw=1.3, label="if not", lsize=10, loff=(0, -8))
    s.text(520, 18, "2. Or exit: pick the highest value (€m)", size=11.5, bold=True, color="red")
    exits = [("Sale (IPO, trade sale, MBO)", 40.0, "green", "offer from a buyer"),
             ("Harvest", 34.4, "orange", "PV at 10% of 15, 12, 9, 6"),
             ("Liquidation", 25.0, "grey", "sell the assets one by one")]
    for i, (t, v, tone, sub) in enumerate(exits):
        y = 34 + i * 50
        s.text(420, y, t, size=10.5, bold=True, anchor="start")
        col = C["line"] if tone == "grey" else C[tone]
        s.rect(420, y + 6, v * 4, 16, fill=col, stroke=col, rx=3, opacity=0.9)
        s.text(420 + v * 4 + 5, y + 18, "%.1f" % v, size=10.5, bold=True, anchor="start")
        s.text(420, y + 36, sub, size=9.5, color="muted", anchor="start")
    s.box(420, 188, 204, 56, "Sell: 40 > 34.4 > 25. Exit early: buyers pay before the decline is obvious.", tone="green", size=10.5)
    s.box(20, 258, 300, 68, "Harvest in practice: before leaving Europe at the end of 2015, Chevrolet sold an Aveo listed at €12,605 for "
          "€8,605 (−€4,000, 32%).", tone="orange", size=10.5)
    s.box(326, 258, 298, 68, "Sale in practice: IBM sold its PC business to Lenovo in 2005 and refocused on services and consulting.",
          tone="orange", size=10.5)
    return s.render()


def mini_restr():
    s = Svg(200, 110, "A loss-making business forks into two options: fix it (assets, capital, management) or exit it (sale, harvest, liquidation).")
    s.box(4, 38, 62, 34, "loss-making\nunit", tone="grey", size=9.5, rx=5, pad=2)
    s.box(96, 6, 100, 44, "assets · capital · management", title="Fix", tone="blue", size=9, title_size=10, rx=5, pad=3)
    s.box(96, 60, 100, 44, "sale · harvest · liquidation", title="Exit", tone="red", size=9, title_size=10, rx=5, pad=3)
    s.arrow(67, 50, 94, 30, color="blue", sw=1.3)
    s.arrow(67, 62, 94, 80, color="red", sw=1.3)
    return s.render()


# ------------------------------------------------------------------ chapters
CHAPTERS = [
    dict(
        title="Where to grow: Ansoff's product–market matrix",
        lead="Growth goes in four directions depending on whether the product and the market are new; risk rises as you move away from what you know.",
        mini=mini_ansoff(),
        gl="Same or new product × same or new market: risk rises as the company moves away from what it knows.",
        steps=[dict(
            id="u7-ansoff",
            title="Four growth directions and the growth gap",
            kp="Ansoff's matrix (matriz producto-mercado) crosses <b>existing or new products</b> with <b>existing or new markets</b>. Three cells "
               "are expansion (expansión): <b>market penetration</b>, <b>product development</b> and <b>market development</b>; the fourth, "
               "<b>diversification</b> (diversificación), means new products for new markets. Risk and the need for new capabilities rise as you "
               "move away from cell 1.",
            fig=fig_ansoff(),
            cap="Left: the four directions with Disney's moves. Right: the growth gap; what the three expansion cells bring falls €8m short of the target.",
            how=[
                "<b>Penetration</b> sells more of the same in the same market: win people who never bought the category, take customers from rivals, "
                "use a cost advantage, or buy a rival to take over its customers. <b>Product development</b> launches new or improved products for "
                "current customers (technological innovation, a wider range). <b>Market development</b> takes current products to new segments "
                "(other customer types, incomes or channels), new uses or new regions. <b>Diversification</b> changes both and is covered in 7.3.1.",
                "Disney has used all four: more visitors and more spending per visitor in its parks (penetration); new films and, in 2019, Disney+ "
                "for the same families (product development); the park formula abroad, Tokyo 1983, Paris 1992, Hong Kong 2005 and Shanghai 2016 "
                "(market development); and new businesses such as Disney Cruise Line in 1998 (diversification, related through the characters).",
                "Use it with numbers through the <b>growth gap</b> (figure, right). A firm with €100m of revenue wants €150m in three years. "
                "Penetration adds €15m, product development €12m and market development €15m: 100 + 15 + 12 + 15 = €142m. The €8m left needs a "
                "riskier move, diversification or an acquisition, or a lower target.",
                "In the exam, classify each option the case offers in a cell, size what it brings with the exhibit data and recommend an order: "
                "the cheapest, least risky growth first. Then say how (build, ally or buy, 7.4.1).",
            ],
            trap="Ansoff says <b>where</b> to grow, not <b>how</b>: the same market development can be organic, an alliance or an acquisition. And a new "
                 "country with the same product is market development, not diversification.",
            more='<div class="tbl"><table><thead><tr><th>Cell</th><th>Product</th><th>Market</th><th>Typical levers</th><th>Risk</th></tr></thead><tbody>'
                 "<tr><td>Market penetration</td><td>Existing</td><td>Existing</td><td>Promotion, price, loyalty, distribution, buying a rival's customer base</td><td>Low</td></tr>"
                 "<tr><td>Product development</td><td>New</td><td>Existing</td><td>Innovation in traditional products, a wider range</td><td>Medium</td></tr>"
                 "<tr><td>Market development</td><td>Existing</td><td>New</td><td>New segments or channels, new uses, new regions or countries</td><td>Medium</td></tr>"
                 "<tr><td>Diversification</td><td>New</td><td>New</td><td>Related or unrelated businesses; usually by acquisition or alliance</td><td>High</td></tr>"
                 "</tbody></table></div>",
            sm=["Penetration (same product, same market) → product development / market development → diversification: risk rises.",
                "Growth gap = target − today − what each cell adds; what is left must come from diversification, M&A or a lower target."],
            rule="Classify each growth option in Ansoff, size it, and start with the lowest-risk cells.",
        )],
    ),
    dict(
        title="Make or buy: vertical integration and transaction costs",
        lead="A firm brings an activity in-house when using the market costs more than managing it inside.",
        mini=mini_integration(),
        gl="Backward to suppliers, forward to customers; integrate when transaction costs exceed administration costs.",
        steps=[dict(
            id="u7-integration",
            title="Transaction costs against administration costs",
            kp="Vertical integration (integración vertical) brings into the firm activities of its suppliers (<b>backward</b>, hacia atrás) or of "
               "its customers (<b>forward</b>, hacia delante). Every market transaction has <b>transaction costs</b> (search, negotiation, "
               "contracting, monitoring, enforcement, and investments specific to the deal); doing it inside has <b>administration costs</b>. "
               "If Ct &lt; Cadm, buy from the market; if Ct &gt; Cadm, integrate.",
            fig=fig_integration(),
            cap="Left: what each kind of cost includes. Right: a standard part is cheaper to buy (100 against 110); a specific part with high "
                "transaction costs is cheaper to make (110 against 114).",
            how=[
                "Scenario A is a standard input with many suppliers: market price €96 plus €4 of transaction costs = €100, against €100 of "
                "internal production plus €10 of administration = €110. Buy. The course example is McDonald's and its beef: a standard input with "
                "many suppliers, so it outsources.",
                "Scenario B is a part designed for one product: few suppliers, investments that only serve this deal and the risk of hold-up push "
                "transaction costs to €18, so buying costs €114 against €110 to make it. Integrate. Carmakers make their own engines for this "
                "reason. Transaction costs rise with <b>asset specificity</b>, <b>uncertainty</b> and the <b>frequency</b> of the transaction.",
                "Integration also gives market power (control of inputs or of access to customers) but adds rigidity: capital tied up, less "
                "pressure on the in-house unit and the risk of being locked into an old technology. Disney integrated forward when it decided in "
                "2017 to stop licensing its new films to Netflix and launched Disney+ in 2019, taking the relationship with the viewer; Inditex "
                "(Unit 4) controls design, much of its production, logistics and its own stores to gain speed.",
                "In the case, when asked “should it buy its supplier or its distributor?”, list the transaction costs with case evidence (few "
                "suppliers, quality problems, late deliveries, specific moulds), estimate both sides with the exhibit numbers, and decide. Then add "
                "the strategic side: does integration protect a source of advantage (6.2.1) or only tie up capital?",
            ],
            trap="Do not compare only the price: the supplier can be cheaper than your own cost (it has scale) and integrating can still win if "
                 "transaction costs are high, as in scenario B. And integration is not all or nothing: long-term contracts and minority stakes are "
                 "in-between options.",
            more='<div class="tbl"><table><thead><tr><th>Transaction cost</th><th>What it is</th><th>Signal in the case</th></tr></thead><tbody>'
                 "<tr><td>Search</td><td>Finding and qualifying suppliers or distributors</td><td>Few suppliers, new markets</td></tr>"
                 "<tr><td>Negotiation and contracting</td><td>Agreeing price, volumes, quality and writing it down</td><td>Complex specifications, frequent renegotiation</td></tr>"
                 "<tr><td>Monitoring</td><td>Checking quality, deadlines and compliance</td><td>Defects, claims, late deliveries</td></tr>"
                 "<tr><td>Enforcement</td><td>Making the other party comply; disputes</td><td>Litigation, penalties</td></tr>"
                 "<tr><td>Specific investments</td><td>Assets that only serve this relationship (moulds, dedicated plants)</td><td>Risk of hold-up by the other party</td></tr>"
                 "</tbody></table></div>",
            sm=["Backward (supplier) or forward (customer). Integrate if transaction costs (search, negotiation, contract, monitoring, enforcement, "
                "specific investments) exceed administration costs.",
                "McDonald's buys its beef (Ct &lt; Cadm); carmakers make their engines (Ct &gt; Cadm); Disney+ is forward integration."],
            rule="Buy when Ct < Cadm, make when Ct > Cadm; asset specificity is what drives Ct up.".replace("<", "&lt;").replace(">", "&gt;"),
        )],
    ),
    dict(
        title="Related or unrelated diversification, and what the parent adds",
        lead="Diversification only creates value if the businesses are worth more together than apart: through shared resources or through a parent that manages them better.",
        mini=mini_divers(),
        gl="Related: horizontal links (scope, market power). Unrelated: vertical links (parenting, restructuring, portfolio).",
        steps=[dict(
            id="u7-diversification",
            title="Horizontal synergies against a value-adding parent",
            kp="Diversification must create <b>synergy</b> (sinergia): 1 + 1 &gt; 2. In <b>related diversification</b> the value comes from "
               "horizontal links between businesses: shared core competences and activities (economies of scope) and market power. In "
               "<b>unrelated diversification</b> (conglomerates) it comes from vertical links with the corporate office: <b>parenting</b>, "
               "<b>restructuring</b> and <b>portfolio management</b>. Performance tends to peak with related diversification.",
            fig=fig_divers(),
            cap="Left: Disney's businesses share one pool of characters and stories. Right: a conglomerate whose only links run through the "
                "corporate office. Bottom: the numbers that prove synergy.",
            how=[
                "Disney is related diversification: the same characters and stories feed films, theme parks and cruises, consumer products, games, "
                "TV and streaming. A hit film raises park visits and merchandise sales, and the parks keep the characters alive between films. "
                "The businesses share an intangible resource (the brand and the characters) and activities (marketing, licensing).",
                "Unrelated diversification has no shared operations, so the corporate office must add the value itself: competent central functions "
                "and management know-how (<b>parenting</b>); <b>restructuring</b> the businesses it buys, of assets (sell unproductive ones), capital "
                "(change the debt–equity mix) and management (new team and structure); and <b>portfolio management</b> with the BCG matrix (Unit 4) "
                "to move cash from cash cows to stars and question marks. The course's picture is a group spanning electronics, financial services, "
                "films and music.",
                "Test it with numbers: two businesses worth €60m and €40m on their own are worth €110m together only if the shared resource saves "
                "cost or adds revenue worth €10m (10%). If the only link is that the group finances both, shareholders could diversify themselves "
                "by owning both shares: no synergy, and conglomerates often trade at a discount for this reason.",
                "In the case, when asked whether to enter a new business: classify it (related through which resource?), name the synergy and put "
                "a number on it, and run three checks: is the new industry attractive (five forces)? is the cost of entering lower than the value "
                "it will create? will the business be better off inside the group than alone?",
            ],
            trap="Shared customers or a shared name are not synergy unless they change cost or revenue. And the course warns about managerial "
                 "motives: growth for its own sake, prestige and executive pay can push diversification that destroys value.",
            more='<div class="tbl"><table><thead><tr><th></th><th>Related</th><th>Unrelated</th></tr></thead><tbody>'
                 "<tr><td>Where value comes from</td><td>Horizontal links between businesses</td><td>Vertical links with the corporate office</td></tr>"
                 "<tr><td>Mechanisms</td><td>Core competences, shared activities (economies of scope), market power: joint bargaining, vertical integration</td><td>Parenting, restructuring of assets, capital and management, portfolio management (BCG)</td></tr>"
                 "<tr><td>Example</td><td>Disney: characters across films, parks, products, streaming</td><td>A group in electronics, financial services, films and music</td></tr>"
                 "<tr><td>Main risk</td><td>Synergies overestimated or copied by rivals</td><td>The centre adds cost but no value; conglomerate discount</td></tr>"
                 "</tbody></table></div>",
            sm=["Related: shared competences and activities (economies of scope) and market power. Disney: characters across films, parks, products and streaming.",
                "Unrelated: parenting, restructuring (assets, capital, management) and portfolio management (BCG). Test: worth more together than apart?"],
            rule="Diversify only where you can name the shared resource, or the parent's skill, and put a number on it.",
        )],
    ),
    dict(
        title="Build, ally or buy: internal growth, alliances and M&A",
        lead="Once the direction is clear, choose the method: build it yourself, cooperate with a partner or buy a company that already works.",
        mini=mini_modes(),
        gl="Build: control but slow. Ally: shared, faster, reversible. Buy: fast and full control, but a premium and integration risk.",
        steps=[dict(
            id="u7-modes",
            title="Choosing the method of growth, and the seven types of alliance",
            kp="Growth can be <b>internal</b> (desarrollo interno: investing in the firm's own structure) or <b>external</b> (desarrollo externo: "
               "mergers and acquisitions, or cooperation). Alliances are the middle way: firms pool resources and capabilities but keep their legal "
               "and economic identity. The choice depends on speed, control, cost, integration risk and how easy it is to undo.",
            fig=fig_modes(),
            cap="The three methods compared on five criteria (green = strength, red = weakness), with Disney's examples.",
            fig2=fig_alliances(),
            cap2="The seven types of cooperation in the course, from the loosest (a contract on one activity) to the tightest (a jointly owned company).",
            how=[
                "Internal development avoids sharing profits with partners, combining value chains and merging cultures, but it takes a long time "
                "and needs new capabilities. Acquisitions are fast, and speed matters in technology (Apple bought Siri instead of building it), but "
                "they cost a premium and carry integration risk. Alliances give access to markets, money, marketing know-how, lower costs or new "
                "technology with less capital, if the partner has complementary, unique strengths and both are willing to trust each other.",
                "Disney's parks show the whole range: the US parks were built in-house; Tokyo Disneyland (1983) is a licence, owned and run by a "
                "Japanese company that pays Disney royalties; Hong Kong (2005) and Shanghai (2016) are joint ventures with the Hong Kong government "
                "and a Shanghai state-owned group; Disneyland Paris became wholly owned in 2017. Pixar (2006), Marvel (2009), Lucasfilm (2012) and "
                "21st Century Fox (2019) were acquisitions: speed and creative assets that could not be built.",
                "Put numbers on it. A market brings €20m of profit a year. Buying a local player costs €120m (€40m of it premium) and captures the "
                "profit from year 1. Building costs €50m but captures it from year 5, after rivals have taken the best customers. A 50/50 joint "
                "venture costs €30m and captures €10m a year from year 1, with an option to buy out the partner later.",
                "Then name the alliance type precisely (second figure): long-term contract, franchise, licence, subcontracting, spin-off, "
                "consortium or joint venture (the Spanish UTE is a temporary one for a project). Starbucks uses several: licensed stores run by "
                "partners in airports and many countries, and the 2018 deal under which Nestlé sells Starbucks coffee in supermarkets.",
            ],
            trap="A joint venture is a new company owned by the partners; a consortium or a long-term contract is not. In a franchise the "
                 "franchisee runs the whole business under your format and pays fees; in a licence the licensee only pays to use one asset "
                 "(a brand, a patent, know-how).",
            sm=["Build = control, slow; ally = shared, faster, reversible; buy = fast, full control, premium and integration risk.",
                "Alliances: contract, franchise, licence, subcontracting, spin-off, consortium, JV/UTE. Disney parks: built (US), licence (Tokyo), JVs (Hong Kong, Shanghai), wholly owned (Paris)."],
            rule="Choose the method by speed, control, cost and reversibility, and name the alliance type precisely.",
        )],
    ),
    dict(
        title="Mergers and acquisitions: synergies, premium, risks and defences",
        lead="An acquisition creates value only if the synergies, net of integration costs, are worth more than the premium paid.",
        mini=mini_ma(),
        gl="Value to the buyer = standalone + synergies − integration costs; pay more than that and value is destroyed.",
        steps=[dict(
            id="u7-ma",
            title="Will the deal create value? The synergy bridge",
            kp="In a <b>merger</b> (fusión) two firms combine into one legal entity; in an <b>acquisition</b> (adquisición) one buys the shares of "
               "another and both may survive. Buyers usually pay a <b>premium</b> above market value, often more than 30%, and the course cites that "
               "70–90% of acquisitions destroy value for the buyer's shareholders. A deal only works if the <b>net synergies</b> exceed the premium.",
            fig=fig_ma(),
            cap="The synergy bridge of a fictional deal: the target is worth €255m to this buyer, who pays €270m. Bottom: what each stake gives in control.",
            fig2=fig_ma_tree(),
            cap2="Your M&A framework: synergies and risks added to the standalone value. Use it as the checklist of an M&A question.",
            how=[
                "Read the bridge. The target is worth €200m on its own. Cost synergies of €5m a year are worth €50m (a perpetuity at 10%: 5 / 0.10), "
                "revenue synergies of €2m a year €20m, and integration costs €15m: the target is worth €255m to this buyer. Paying a 35% premium "
                "(€270m) destroys €15m; the maximum premium is 55 / 200 = 27.5%.",
                "List synergies and risks with your framework (second figure). Synergies: cost (scale in staff, buildings, transport, distribution, "
                "production, R&D), growth (access to patents and technology, channels, customers, talent) and others (reputation, stability, "
                "diversification). Risks: financial (price, funding, wrong estimates, opportunity cost), legal (competition authorities, permits), "
                "competitors' reaction, operational integration, culture and reputation, and technology.",
                "Motives the course gives: speed, resources that widen the offer, synergies (core competences, shared activities, market power), "
                "consolidation of an industry (Delta–Northwest 2008, United–Continental 2010) and entry into new segments. Limits: high premiums, "
                "rivals who copy the synergies, managers' egos and culture: Daimler and Chrysler merged in 1998 and separated in 2007. Disney kept "
                "Pixar's creative culture after buying it in 2006, one reason that deal is cited as a success.",
                "Types and control: a merger can be natural (two firms create a new one), by absorption (one absorbs the other) or by spin-off (a firm "
                "splits off a unit that is merged into another). Acquisitions are paid in cash, with debt or with shares; for listed companies the "
                "instrument is a takeover bid (OPA), like Orange's bid for Jazztel, and selling shares to the public is an OPV. Control depends on "
                "the stake: below 50% minority, 50–80% majority, above 80% absolute.",
            ],
            trap="Do not count synergies the buyer could get without buying (a supply contract would do) or that rivals can copy. The premium is "
                 "paid on day one while synergies arrive later and are uncertain: discount them and subtract the integration costs.",
            more='<div class="tbl"><table><thead><tr><th>Takeover defence</th><th>How it works</th><th>Issue</th></tr></thead><tbody>'
                 "<tr><td>Greenmail (chantaje)</td><td>A raider buys enough shares to threaten a takeover and makes the company buy them back at a premium</td><td>Pays the raider with the shareholders' money</td></tr>"
                 "<tr><td>Golden parachutes (blindajes)</td><td>Large payouts for executives who lose their jobs after a takeover; they reduce managers' incentive to oppose a deal</td><td>Can reward managers more than shareholders</td></tr>"
                 "<tr><td>Poison pills (píldoras venenosas)</td><td>Rights for current shareholders to buy shares cheaply if a hostile bid succeeds, making the target far more expensive</td><td>Can entrench management against a good offer</td></tr>"
                 "</tbody></table></div>"
                 "<p>These tactics can protect several stakeholders, not only managers, but they raise ethical questions when managers do not act in the shareholders' best interest.</p>",
            sm=["Value to the buyer = standalone + PV(cost synergies) + PV(revenue synergies) − integration costs; maximum premium = net synergies / standalone value.",
                "Risks: price, funding, legal, competitors, integration, culture (Daimler–Chrysler). Control: &lt;50% minority, 50–80% majority, &gt;80% absolute."],
            rule="Pay a premium below the net synergies, or walk away.",
        )],
    ),
    dict(
        title="Restructuring and exit: what the company stops doing",
        lead="When a business destroys value, the parent first tries to fix it (assets, capital, management) and otherwise exits by selling, harvesting or liquidating.",
        mini=mini_restr(),
        gl="Fix it (assets, capital, management) or exit it: sale, harvest or liquidation, whichever is worth the most.",
        steps=[dict(
            id="u7-restructuring",
            title="Fix it or leave it",
            kp="Restructuring (reestructuración) redefines what the company does. Its reasons are shareholder value, turbulent markets and the need "
               "to focus on the core; its triggers are businesses with losses or without synergies. Inside, the parent can restructure "
               "<b>assets</b>, <b>capital</b> or <b>management</b>; if that is not enough, it exits (abandono) by <b>sale</b>, <b>harvest</b> "
               "or <b>liquidation</b>.",
            fig=fig_restr(),
            cap="From the diagnosis to the decision: fix what can be fixed; otherwise compare the three exits and take the highest value.",
            how=[
                "Start from the diagnosis: why does the business lose money? The course lists inefficient management, growth beyond capacity, the "
                "wrong competitive strategy, high costs, new rivals and structural changes in demand. The first four can usually be fixed inside; the "
                "last two often cannot.",
                "Fixing inside: asset restructuring sells unproductive assets; capital restructuring changes the debt–equity mix (adding debt or "
                "capital); management restructuring changes the top team, the structure and the reporting lines. Disney's 2023 reorganisation into "
                "three segments (Disney Entertainment, ESPN, and Parks, Experiences and Products), with about 7,000 job cuts, is a management and cost "
                "restructuring.",
                "Exiting: <b>sale</b> (an IPO or OPV, a sale to another company, or to the managers in a buyout), <b>harvest</b> (stop investing, "
                "price aggressively and take the cash before closing) or <b>liquidation</b> (sell the assets). Choose the one worth most: in the "
                "figure a buyer offers €40m, harvesting yields €15m, €12m, €9m and €6m over four years, a present value at 10% of 13.6 + 9.9 + 6.8 + "
                "4.1 = €34.4m, and the assets fetch €25m. Sell.",
                "In the case: diagnose the cause, say whether it can be fixed inside and with which type of restructuring, and if not, compare the "
                "three exits with numbers. Add the people side (Unit 10): announcing an exit early protects the sale price but needs a plan for "
                "staff and customers.",
            ],
            trap="Harvest does not rescue a business: it deliberately lets it shrink while taking the cash, and it can speed up the decline. And "
                 "the loss-making unit is not always the one to drop: check first whether it gives the others synergies (shared customers, capacity) "
                 "that would disappear with it.",
            more='<div class="tbl"><table><thead><tr><th>Exit</th><th>Forms</th><th>Fits when</th><th>Example</th></tr></thead><tbody>'
                 "<tr><td>Sale</td><td>IPO or OPV, sale to another company, management buyout</td><td>Someone values the business more than you do</td><td>IBM's PC business to Lenovo, 2005</td></tr>"
                 "<tr><td>Harvest (cosecha)</td><td>No new investment, aggressive prices, cash out before liquidation</td><td>Loyal customers, slow decline, no buyer</td><td>Chevrolet's clearance before leaving Europe, 2015</td></tr>"
                 "<tr><td>Liquidation</td><td>Selling the assets one by one</td><td>No buyer and no cash left to harvest</td><td>The last resort</td></tr>"
                 "</tbody></table></div>",
            sm=["Restructure assets (sell unproductive ones), capital (debt–equity mix) or management (team, structure, reporting lines).",
                "Exit by sale (IPO, trade sale, MBO), harvest (no investment, take the cash) or liquidation; pick the highest value: sale €40m &gt; harvest PV €34.4m &gt; liquidation €25m."],
            rule="Diagnose the cause, fix what can be fixed, and exit at the highest value when it cannot.",
        )],
    ),
]

EXS = [
    ("A furniture maker buys 50,000 hinges a year at €2.00 each. Searching for, negotiating with and monitoring the supplier costs €30,000 a year, "
     "and late deliveries cost another €20,000 in stopped production. Making the hinges needs machines with €60,000 of annual depreciation, "
     "€1.10 of materials and labour per hinge and €15,000 of coordination overheads. Make or buy? What if volume falls to 30,000?",
     "<p><b>Buy</b>: 50,000 × 2.00 = €100,000 + transaction costs 30,000 + 20,000 = <b>€150,000</b> (€3.00 per hinge).</p>"
     "<p><b>Make</b>: 60,000 + 50,000 × 1.10 + 15,000 = <b>€130,000</b> (€2.60 per hinge). Transaction costs (€50,000) exceed administration "
     "costs (€15,000) by more than own production costs exceed the market price (115,000 − 100,000 = €15,000): make, saving €20,000 (13%).</p>"
     "<p>At 30,000 hinges: buy = 60,000 + 50,000 = €110,000; make = 60,000 + 33,000 + 15,000 = €108,000. Almost equal: the machines are a fixed "
     "cost, so integration only pays with enough volume. Check first whether a better contract (penalties for late delivery) would cut the transaction costs.</p>"),
    ("ParqueSol, a fictional chain of children's parks with €80m of revenue, wants €120m in four years. Options: (a) annual passes and more spending "
     "per visit in its three parks, +€10m; (b) indoor play centres for the same families in the same cities, +€8m; (c) a park in Portugal, +€12m; "
     "(d) buying a chain of bowling alleys in other cities, +€15m of revenue at a 20% margin, for €90m. Classify the options and close the gap.",
     "<p>(a) <b>Market penetration</b>; (b) <b>product development</b> (new product, same customers); (c) <b>market development</b> (same product, new "
     "country); (d) <b>diversification</b> by acquisition (new product, new customers).</p>"
     "<p>80 + 10 + 8 + 12 = €110m: a gap of €10m. Option (d) closes it (€125m) but brings 15 × 20% = €3m of profit a year for €90m, a 3.3% return: "
     "poor, and the riskiest cell.</p><p><b>Recommendation</b>: do (a), (b) and (c) in that order, and either lower the target to about €110m or look "
     "for a related diversification that uses the characters (for example, licensing) instead of the bowling alleys.</p>"),
    ("PagoYa, a fictional Spanish fintech, wants to enter Mexico. Build: €25m today, profit €8m a year from year 4. Joint venture 50/50 with a "
     "Mexican bank: €10m today, profit €12m a year from year 2, half for PagoYa. Buy a local fintech: €70m today, profit €10m a year from year 1 "
     "(including synergies). Discount rate 10%, profits as perpetuities. Which method?",
     "<p><b>Build</b>: (8 / 0.10) / 1.1³ = 80 / 1.331 = 60.1 → NPV 60.1 − 25 = <b>€35.1m</b>.</p>"
     "<p><b>Joint venture</b>: (6 / 0.10) / 1.1 = 54.5 → NPV 54.5 − 10 = <b>€44.5m</b>.</p>"
     "<p><b>Buy</b>: 10 / 0.10 = 100 → NPV 100 − 70 = <b>€30.0m</b>.</p>"
     "<p>The joint venture creates the most value, is fast and reversible, and the bank brings licences and customers. Its risks are shared control "
     "and partner conflicts: agree an option to buy the partner's half later. Buying is fastest but the price leaves the least value.</p>"),
    ("BuyCo offers €26 a share for TargetCo, which trades at €20 with 50m shares. Expected synergies: €12m a year of cost savings and €4m a year of "
     "extra profit from revenue, as perpetuities at 10%; integration costs €30m. (a) Does the deal create value for BuyCo? (b) What is the "
     "maximum price per share? (c) What does BuyCo control with 60% of the shares?",
     "<p>(a) Standalone value = 20 × 50m = €1,000m. Premium = 6 / 20 = 30%, €300m. Net synergies = 12 / 0.10 + 4 / 0.10 − 30 = 120 + 40 − 30 = "
     "<b>€130m</b>. 130 − 300 = <b>−€170m</b>: it destroys value.</p>"
     "<p>(b) Maximum premium = 130 / 1,000 = 13%: <b>€22.60</b> a share.</p>"
     "<p>(c) 60% is <b>majority control</b> (50–80%): it controls the board and consolidates TargetCo, but minority shareholders remain; above 80% "
     "it would have absolute control.</p>"),
    ("Classify each cooperation: (a) Nestlé selling Starbucks coffee and capsules in supermarkets since 2018; (b) local owners running McDonald's "
     "restaurants; (c) Airbus in 1970; (d) Inditex and Trent (Tata group) selling Zara in India; (e) Foxconn assembling iPhones; (f) three "
     "construction firms building one stretch of motorway together.",
     "<p>(a) <b>Licence</b>: the right to use a brand. (b) <b>Franchise</b> (service franchise: brand, format and know-how). (c) <b>Consortium</b>: "
     "several firms doing what none could alone. (d) <b>Joint venture</b>: a company owned by both partners. (e) <b>Subcontracting</b>: Apple keeps "
     "responsibility for the product. (f) <b>UTE</b>: a temporary joint venture for one project.</p>"),
    ("A group's division has no operating profit left and needs €5m a year of investment to stay competitive. A rival offers €18m for it. If the "
     "group stops investing, the division yields €8m, €6m and €4m over three years and then closes, selling its assets for €2m. Selling the "
     "assets today would bring €12m. Discount rate 10%. What should the group do?",
     "<p><b>Sale</b>: <b>€18m</b> today.</p>"
     "<p><b>Harvest</b>: 8 / 1.1 + 6 / 1.1² + (4 + 2) / 1.1³ = 7.27 + 4.96 + 4.51 = <b>€16.7m</b>.</p>"
     "<p><b>Liquidation</b>: <b>€12m</b>.</p>"
     "<p>Sell: 18 &gt; 16.7 &gt; 12. Before deciding, check the cause (if it were bad management, a management restructuring could be worth more "
     "than any exit) and whether the division gives the rest of the group synergies that would be lost.</p>"),
]
