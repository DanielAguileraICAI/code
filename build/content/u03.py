"""Unit 3: the environment: PESTEL, five forces and the Diamond (module 2, McDonald's)."""
import math
from svg import Svg, C, text_width

N = 3
TITLE = "The environment: PESTEL, five forces and the Diamond"
SHORT = "External environment"

INTRO = [
    "Module 2 starts the strategic analysis from the outside: the environment the company cannot control but must read. The course splits it "
    "in two. The <b>general environment</b> holds the macro trends, studied with PESTEL and the strategic profile, plus Porter's Diamond and "
    "clusters for why some places breed winners. The <b>specific (competitive) environment</b> is the industry, studied with the five forces "
    "and strategic groups. The class case is <b>McDonald's</b>: which trends threaten its advantage, how it stands against its rivals and how "
    "it competes abroad.",
    "In the exam this is the most common opening question: “Which external factors affect the company?”, “Is the industry attractive?”, "
    "“How is the company positioned against its competitors?”. A good answer does not list factors: it rates each one (opportunity or "
    "threat, and how strong), backs it with a number from the case and ends with the implication. Your consulting framework adds what the "
    "course leaves implicit: the size and growth of the market, estimated top-down and checked bottom-up.",
    "The external analysis produces the opportunities and threats of the SWOT; Unit 4 adds the strengths and weaknesses from inside.",
]

KEYWORDS = [
    ("General environment (entorno general)", "macro factors that touch every firm and that no firm controls: PESTEL."),
    ("Specific environment (entorno específico o competitivo)", "the industry: rivals, customers, suppliers, potential entrants and substitutes."),
    ("Strategic profile (perfil estratégico del entorno)", "each key PESTEL variable scored from very negative to very positive; the dots draw the profile."),
    ("Five forces (5 fuerzas de Porter)", "entrants, suppliers, buyers, substitutes and rivalry: together they set how much profit an industry can earn."),
    ("Entry barriers (barreras de entrada)", "what makes entry costly: scale, capital, brand, switching costs, access to channels, regulation."),
    ("Porter's Diamond (diamante de Porter)", "four determinants that explain why a country or region is competitive in an industry."),
    ("Cluster (distrito industrial)", "firms and institutions in one activity and one place that make each other more productive and innovative."),
    ("Strategic group (grupo estratégico)", "firms in an industry with similar strategies, separated from other groups by mobility barriers."),
]

SM_BIG = dict(
    title="External analysis in a case answer: five moves",
    sm=[
        "<b>Draw the perimeter</b>: industry, segment and geography (burger fast food in Spain, not “food”).",
        "<b>PESTEL</b>: the 5–6 factors that move this company's results, each with sign (O or T), strength and evidence.",
        "<b>Five forces</b>: each force rated with its driver and trend; conclude on the industry's attractiveness.",
        "<b>Size and growth</b>: a top-down number checked bottom-up; then TAM, SAM, SOM.",
        "<b>So what</b>: key success factors and what the company must do; these are the O and T of the SWOT.",
    ],
    rule="Every factor needs evidence, a sign and a so-what.",
)

TONE_COL = {"red": C["red"], "orange": C["orange"], "green": C["green"], "blue": C["blue"]}


def _ellipse(s, cx, cy, rx, ry, fill, stroke, sw=1.5, dash=None):
    s.raw('<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="%s" stroke="%s" stroke-width="%s"%s/>' % (
        cx, cy, rx, ry, fill, stroke, sw, ' stroke-dasharray="%s"' % dash if dash else ""))


def _ell_hit(x1, y1, cx, cy, rx, ry, gap=1.5):
    """Where the line from (x1, y1) towards an ellipse's centre meets its outline, pulled back by gap px (arrow tips)."""
    dx, dy = cx - x1, cy - y1
    u = 1 / math.sqrt((dx / rx) ** 2 + (dy / ry) ** 2)
    t = 1 - u - gap / math.hypot(dx, dy)
    return x1 + t * dx, y1 + t * dy


# ------------------------------------------------------------------ 3.1 environments
def fig_environments():
    s = Svg(640, 362, "Left: the firm inside the specific environment (entrants, suppliers, customers, substitutes, rivals) inside the general "
                      "environment (political, economic, socio-cultural, technological, ecological, legal). Right: scanning, monitoring and "
                      "competitive intelligence feed the forecasts.")
    cx, cy = 195, 190
    _ellipse(s, cx, cy, 190, 150, C["blue_s"], C["blue"])
    _ellipse(s, cx, cy, 116, 92, C["orange_s"], C["orange"])
    s.text(cx, 16, "General environment → PESTEL", size=11.5, bold=True, color="blue")
    s.text(cx, 31, "(also demographic and global factors)", size=10, color="muted", italic=True)
    for i, lab in enumerate(["Political", "Economic", "Socio-cultural", "Technological", "Ecological", "Legal"]):
        a = math.radians(-90 + 60 * i)
        s.text(cx + 151 * math.cos(a), cy + 121 * math.sin(a) + 4, lab, size=10.5, color="blue", bold=True)
    s.text(cx, cy - 66, "Specific environment", size=10.5, bold=True, color="orange")
    s.text(cx, cy - 53, "→ five forces", size=10.5, bold=True, color="orange")
    s.box(cx - 33, cy - 18, 66, 36, "Firm and rivals", tone="solid_dark", size=10.5, bold=True, pad=4)
    # each label sits >= 4 px from its arrow; each arrow stops 1 px short of the firm box
    s.text(cx, cy - 34, "Entrants", size=10, color="fg")
    s.text(cx, cy + 44, "Substitutes", size=10, color="fg")
    s.text(cx - 53, cy + 4, "Suppliers", size=10, color="fg", anchor="end")
    s.text(cx + 53, cy + 4, "Customers", size=10, color="fg", anchor="start")
    s.arrow(cx, cy - 29, cx, cy - 19, color="orange", sw=1.2)
    s.arrow(cx, cy + 30, cx, cy + 19, color="orange", sw=1.2)
    s.arrow(cx - 49, cy, cx - 34, cy, color="orange", sw=1.2)
    s.arrow(cx + 49, cy, cx + 34, cy, color="orange", sw=1.2)
    s.text(8, 356, "outside: the non-relevant environment", size=10, color="muted", italic=True, anchor="start")

    rx = 410
    s.text(rx + 105, 16, "The environment-aware company", size=11.5, bold=True)
    inputs = [("Scanning (observación)", "watch broadly to detect change early"),
              ("Monitoring (control)", "track trends: hard = measurable facts, soft = probable events"),
              ("Competitive intelligence", "rivals' strengths, weaknesses and next moves")]
    for i, (t, d) in enumerate(inputs):
        y = 30 + i * 66
        s.box(rx, y, 182, 56, d, title=t, tone="white", size=10, title_size=10.5)
        s.line(rx + 182, y + 28, rx + 200, y + 28, color="blue", sw=1.4)
    s.line(rx + 200, 58, rx + 200, 240, color="blue", sw=1.4)
    s.arrow(rx + 200, 240, rx + 200, 254, color="blue", sw=1.4)
    s.box(rx, 256, 215, 62, "scenarios that feed the strategy and the O and T of the SWOT", title="Forecasts (previsiones)",
          tone="solid_blue", size=10.5, title_size=11)
    return s.render()


def mini_environments():
    s = Svg(200, 110, "Three nested rings: the firm, the specific environment read with the five forces and the general environment read with PESTEL.")
    s.circle(62, 55, 50, tone="blue")
    s.circle(62, 55, 31, tone="orange")
    s.circle(62, 55, 13, tone="solid_dark")
    s.text(62, 59, "firm", size=9, color="#ffffff", bold=True)
    s.line(104, 28, 132, 22, color="blue")
    s.text(135, 20, "general", size=9.5, color="blue", bold=True, anchor="start")
    s.text(135, 32, "PESTEL", size=9.5, color="blue", anchor="start")
    s.line(88, 70, 132, 78, color="orange")
    s.text(135, 76, "specific", size=9.5, color="orange", bold=True, anchor="start")
    s.text(135, 88, "five forces", size=9.5, color="orange", anchor="start")
    return s.render()


# ------------------------------------------------------------------ 3.2 PESTEL
PESTEL_ROWS = [
    ("P", "Curbs on junk-food ads aimed at children", -1),
    ("E", "Inflation: households trade down to value menus", 1),
    ("E", "Minimum-wage rises push up labour cost", -1),
    ("S", "Health and diet awareness; obesity debate", -2),
    ("S", "Busy households eat out and order delivery", 1),
    ("T", "Apps, self-order kiosks, delivery platforms", 2),
    ("E", "Packaging rules; carbon footprint of beef", -1),
    ("L", "Nutrition and allergen labelling rules", 0),
]


def fig_pestel():
    s = Svg(640, 360, "Strategic profile of the environment: eight PESTEL factors for burger fast food in Europe scored from very negative "
                      "to very positive; the dots are joined into a profile; the sum is minus one.")
    xs = [352, 400, 448, 496, 544]
    tints = [("red_s", 1), ("red_s", 0.45), ("grey", 1), ("green_s", 0.45), ("green_s", 1)]
    y0, rh = 46, 30
    n = len(PESTEL_ROWS)
    for x, (f, op) in zip(xs, tints):
        s.rect(x - 22, y0 - 8, 44, n * rh + 10, fill=f, stroke="white", rx=4, opacity=op)
    s.text(20, 16, "Factor: burger fast food in Europe", size=11, bold=True, anchor="start", color="muted")
    s.text(376, 16, "← threat", size=10.5, color="red", bold=True)
    s.text(520, 16, "opportunity →", size=10.5, color="green", bold=True)
    for x, lab in zip(xs, ["MN", "N", "I", "P", "MP"]):
        s.text(x, 34, lab, size=11, bold=True)
    s.text(596, 34, "score", size=10.5, color="muted", bold=True)
    pts = []
    for i, (l, f, sc) in enumerate(PESTEL_ROWS):
        y = y0 + i * rh
        s.line(20, y + rh - 1, 620, y + rh - 1, color="light", sw=1)
        s.pill(20, y + 5, l, tone="solid_blue", size=10, pad=6)
        s.text(48, y + 19, f, size=10.5, anchor="start")
        pts.append((xs[sc + 2], y + 14))
        s.text(596, y + 19, "%+d" % sc if sc else "0", size=11, bold=True,
               color="red" if sc < 0 else ("green" if sc > 0 else "muted"))
    s.path("M" + " L".join("%s,%s" % p for p in pts), color="blue", sw=2)
    for (x, y), (_, _, sc) in zip(pts, PESTEL_ROWS):
        s.circle(x, y, 6, tone="solid_blue")
    s.box(20, y0 + n * rh + 10, 600, 52, "Sum = −1 + 1 − 1 − 2 + 1 + 2 − 1 + 0 = **−1**: a mixed environment. Ride the strongest opportunity "
                                          "(digital, +2) and neutralise the strongest threat (health, −2).", tone="blue", size=11)
    return s.render()


def mini_pestel():
    s = Svg(200, 110, "Six letter tiles P, E, S, T, E, L, each with an arrow up for an opportunity or down for a threat.")
    marks = [("P", -1), ("E", 1), ("S", -1), ("T", 1), ("E", -1), ("L", 0)]
    for i, (l, d) in enumerate(marks):
        x = 8 + i * 32
        s.box(x, 18, 26, 30, l, tone="solid_blue", size=12, bold=True, rx=5, pad=2)
        if d > 0:
            s.arrow(x + 13, 82, x + 13, 58, color="green", sw=2)
        elif d < 0:
            s.arrow(x + 13, 58, x + 13, 82, color="red", sw=2)
        else:
            s.line(x + 5, 70, x + 21, 70, color="muted", sw=2)
    s.text(100, 104, "↑ opportunity   ↓ threat", size=9.5, color="muted")
    return s.render()


# ------------------------------------------------------------------ 3.3 five forces
def _force_tone(score):
    return "red" if score >= 4 else ("orange" if score == 3 else "green")


def fig_five_forces():
    s = Svg(640, 362, "Porter's five forces for burger fast food in Spain: entrants 3, suppliers 2, buyers 3, substitutes 4 and rivalry 4 "
                      "out of 5, each with its drivers; the average 3.2 means medium-low attractiveness.")
    forces = {
        "ent": ((225, 10, 190, 84), "New entrants", 3, "One outlet is cheap to open; but brand, ad budgets, prime sites and purchasing scale protect the chains"),
        "sub": ((225, 268, 190, 84), "Substitutes", 4, "Pizza, kebab, bakery chains, ready meals, home cooking: the same quick, cheap meal"),
        "sup": ((10, 126, 165, 108), "Suppliers", 2, "Beef, potatoes and bread are commodities with many sellers; chains buy at huge scale"),
        "buy": ((465, 126, 165, 108), "Buyers", 3, "Diners do not negotiate but switch at zero cost; delivery apps concentrate orders"),
        "riv": ((225, 130, 190, 100), "Rivalry", 4, "Mature market; many chains (Burger King, Telepizza, KFC, Goiko); constant price promotions; high fixed costs per site"),
    }
    for k, ((x, y, w, h), name, sc, txt) in forces.items():
        tone = _force_tone(sc)
        lvl = {2: "low", 3: "medium", 4: "high", 5: "very high", 1: "very low"}[sc]
        s.box(x, y, w, h, txt, title="%s: %d/5 %s" % (name, sc, lvl), tone=tone, size=10, title_size=11)
    s.arrow(320, 95, 320, 128, color="fg", sw=1.5, label="new capacity", lsize=10, loff=(6, 4), lanchor="start")
    s.arrow(320, 267, 320, 232, color="fg", sw=1.5, label="price ceiling", lsize=10, loff=(6, 4), lanchor="start")
    s.arrow(176, 180, 223, 180, color="fg", sw=1.5, label="costs ↑", lsize=10, loff=(0, -6))
    s.arrow(464, 180, 417, 180, color="fg", sw=1.5, label="prices ↓", lsize=10, loff=(0, -6))
    s.box(10, 10, 190, 84, "**Industry**: burger fast food in Spain. Score 1 = weak force (good for profits), 5 = strong", tone="grey", size=10)
    s.box(440, 10, 190, 84, "**Digital shift**: delivery apps aggregate demand and charge a commission on each order: buyer power ↑", tone="white", size=10)
    s.box(10, 268, 190, 84, "Average (3 + 2 + 3 + 4 + 4) / 5 = **3.2**: medium-low attractiveness; profits go to scale", tone="blue", size=10.5)
    s.box(440, 268, 190, 84, "**Key success factors**: purchasing scale, advertising, prime sites, speed and consistency", tone="green", size=10.5)
    return s.render()


def mini_five_forces():
    s = Svg(200, 110, "Radar chart of the five force scores: entrants 3, buyers 3, substitutes 4, rivalry 4, suppliers 2.")
    cx, cy, R = 100, 58, 38
    axes = [("Entrants", 3, -90), ("Buyers", 3, -18), ("Substit.", 4, 54), ("Rivalry", 4, 126), ("Suppliers", 2, 198)]
    for lvl in (1, 2, 3, 4, 5):
        pts = [(cx + R * lvl / 5 * math.cos(math.radians(a)), cy + R * lvl / 5 * math.sin(math.radians(a))) for _, _, a in axes]
        s.polygon(pts, fill="white", stroke=C["light"], sw=1)
    for name, v, a in axes:
        ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
        s.line(cx, cy, cx + R * ca, cy + R * sa, color="light", sw=1)
        lx, ly = cx + (R + 8) * ca, cy + (R + 8) * sa
        anchor = "middle" if abs(ca) < 0.3 else ("start" if ca > 0 else "end")
        s.text(lx, ly + (3 if abs(sa) < 0.9 else (-1 if sa < 0 else 8)), "%s %d" % (name, v), size=9, anchor=anchor, bold=True)
    pts = [(cx + R * v / 5 * math.cos(math.radians(a)), cy + R * v / 5 * math.sin(math.radians(a))) for _, v, a in axes]
    s.polygon(pts, fill=C["red_s"], stroke=C["red"], sw=1.6, opacity=0.8)
    return s.render()


# ------------------------------------------------------------------ 3.4 diamond
def fig_diamond():
    s = Svg(640, 362, "Porter's Diamond for the Castellón ceramic tile cluster: factor conditions, demand conditions, related and supporting "
                      "industries, and firm strategy, structure and rivalry, with government and chance acting from outside; right: three "
                      "benefits of clusters.")
    boxes = {
        "riv": ((140, 12, 170, 74), "Strategy, structure, rivalry", "hundreds of family firms competing face to face push design and cost"),
        "fac": ((6, 144, 160, 80), "Factor conditions", "local clay and gas, generations of skilled workers, a ceramics research institute"),
        "dem": ((284, 144, 160, 80), "Demand conditions", "a home market used to tiled floors and walls; demanding builders and architects"),
        "rel": ((140, 280, 170, 76), "Related and supporting", "world-leading glaze and frit makers next door; kiln and machinery suppliers; a port"),
    }
    for k, ((x, y, w, h), t, d) in boxes.items():
        s.box(x, y, w, h, d, title=t, tone="blue", size=10, title_size=10.5)
    cx, cy = 225, 184
    s.circle(cx, cy, 48, tone="solid_orange", text="Castellón tile cluster: over 90% of Spain's output", size=9.5, bold=True)
    links = [((185, 87), (110, 143)), ((265, 87), (340, 143)), ((110, 225), (185, 279)), ((340, 225), (265, 279))]
    for (x1, y1), (x2, y2) in links:
        s.arrow(x1, y1, x2, y2, color="blue", sw=1.6, head="both")
    s.box(6, 12, 120, 74, "university and tile institute; standards; export promotion", title="Government", tone="dashed", size=9.5, title_size=10.5)
    s.box(6, 280, 120, 76, "construction booms and busts; energy-price shocks", title="Chance", tone="dashed", size=9.5, title_size=10.5)
    s.arrow(127, 50, 138, 50, color="muted", sw=1.3, dash="3 3")
    s.arrow(127, 318, 138, 318, color="muted", sw=1.3, dash="3 3")
    s.text(320, 40, "↔ the four reinforce", size=10, color="blue", italic=True, anchor="start")
    s.text(320, 54, "each other: a system", size=10, color="blue", italic=True, anchor="start")

    rx = 468
    s.text(rx + 80, 16, "Why a cluster pays", size=11.5, bold=True)
    gains = [("Productivity", "suppliers, workers, data and infrastructure are close"),
             ("Innovation", "research centres plus rivals next door force novelty"),
             ("New firms", "suppliers, banks and know-how make starting cheaper")]
    for i, (t, d) in enumerate(gains):
        y = 28 + i * 74
        s.box(rx, y, 162, 64, d, title=t, tone="green", size=10, title_size=11)
    s.box(rx, 254, 162, 102, "Elche and Alicante footwear (Shoes of Spain); the Galician automotive cluster around Vigo (CEAGA)",
          title="Course examples", tone="grey", size=10, title_size=10.5)
    return s.render()


def mini_diamond():
    s = Svg(200, 110, "A rhombus with four corners labelled factors, demand, related industries and rivalry.")
    top, right, bot, left = (100, 22), (152, 57), (100, 92), (48, 57)
    s.polygon([top, right, bot, left], fill=C["blue_s"], stroke=C["blue"], sw=1.6)
    for x, y in (top, right, bot, left):
        s.circle(x, y, 5, tone="solid_blue")
    s.text(100, 13, "rivalry", size=9.5, bold=True)
    s.text(100, 106, "related industries", size=9.5, bold=True)
    s.text(39, 61, "factors", size=9.5, bold=True, anchor="end")
    s.text(161, 61, "demand", size=9.5, bold=True, anchor="start")
    s.text(100, 61, "place", size=9.5, color="blue", italic=True)
    return s.render()


# ------------------------------------------------------------------ 3.5 strategic groups
def fig_groups():
    s = Svg(640, 336, "Strategic group map of the burger and fast-food market: price per ticket against geographic scope, with five groups and "
                      "two mobility barriers; right: three rules to read the map.")
    x0, y0, w, h = 78, 14, 382, 270
    s.rect(x0, y0, w, h, fill="white", stroke="light", rx=4)
    s.arrow(x0, y0 + h + 10, x0 + w, y0 + h + 10, color="muted", sw=1.2)
    s.text(x0 + w / 2, y0 + h + 40, "Price per ticket", size=11, bold=True)
    for t, fx in (("low", 0.12), ("medium", 0.5), ("high", 0.88)):
        s.text(x0 + fx * w, y0 + h + 24, t, size=10, color="muted")
    s.arrow(x0 - 10, y0 + h, x0 - 10, y0, color="muted", sw=1.2)
    s.vtext(x0 - 58, y0 + h / 2, "Geographic scope", size=11)
    for t, fy in (("global", 0.15), ("national", 0.5), ("local", 0.87)):
        s.text(x0 - 16, y0 + fy * h + 4, t, size=10, color="muted", anchor="end")
    groups = [
        (172, 60, 86, 31, "blue", "Global fast food", "McDonald's, Burger King, KFC"),
        (205, 134, 72, 26, "purple", "Pizza delivery chains", "Domino's, Telepizza"),
        (378, 118, 72, 30, "orange", "Better-burger chains", "Five Guys, Goiko"),
        (170, 232, 70, 26, "green", "Delivery-only brands", "virtual kitchens"),
        (360, 246, 88, 26, "red", "Independent burger bars", "one or two sites"),
    ]
    for gx, gy, rx_, ry_, c, t, ex in groups:
        _ellipse(s, gx, gy, rx_, ry_, C[c + "_s"], C[c])
        s.text(gx, gy - 2, t, size=10.5, bold=True, color=c)
        s.text(gx, gy + 12, ex, size=10, color="fg")
    # mobility barriers: each arrow leaves its group's outline and stops 1.5 px before the target group's outline
    s.line(292, 168, 456, 168, color="fg", sw=2, dash="6 4")
    tx, ty = _ell_hit(366, 219, 378, 118, 72, 30)
    s.arrow(366, 219, tx, ty, color="red", sw=1.5)
    s.text(361, 186, "capital, systems,", size=9.5, color="red", anchor="end", bold=True)
    s.text(361, 198, "brand", size=9.5, color="red", anchor="end", bold=True)
    s.line(266, 30, 266, 100, color="fg", sw=2, dash="6 4")
    tx, ty = _ell_hit(259, 66, 378, 118, 72, 30)
    s.arrow(259, 66, tx, ty, color="blue", sw=1.5)
    s.text(273, 42, "fresh supply chain,", size=9.5, color="blue", anchor="start", bold=True)
    s.text(273, 54, "premium image", size=9.5, color="blue", anchor="start", bold=True)
    s.text(x0 + 4, y0 + h - 6, "dashed lines = mobility barriers", size=9.5, color="muted", italic=True, anchor="start")

    rx = 482
    rules = [("Rivalry", "is fiercest inside a group: same customers, same weapons", "red"),
             ("Mobility barriers", "protect a group's profits, like entry barriers protect an industry", "blue"),
             ("Empty spaces", "are opportunities, or traps with no demand", "green")]
    for i, (t, d, tone) in enumerate(rules):
        s.box(rx, 14 + i * 92, 148, 82, d, title=t, tone=tone, size=10, title_size=11)
    return s.render()


def fig_ci():
    s = Svg(640, 326, "Competitor analysis: future goals, current strategy, assumptions and capabilities lead to the rival's response profile; "
                      "right: public signals and what they suggest; bottom: the ethical limit.")
    comps = [("Future goals", "what drives it? growth, margin, share"), ("Current strategy", "how does it compete today?"),
             ("Assumptions", "what does it believe about itself and the market?"), ("Capabilities", "strengths and weaknesses")]
    for i, (t, d) in enumerate(comps):
        y = 14 + i * 58
        s.box(14, y, 190, 50, d, title=t, tone="white", size=10, title_size=10.5)
        s.arrow(205, y + 25, 237, y + 25, color="blue", sw=1.3)
    s.box(238, 14, 150, 224, "Is it satisfied?\nWhat will it do next?\nWhere is it weak?\nWhat provokes it most?", title="Response profile",
          tone="solid_blue", size=10.5, title_size=11.5)
    s.arrow(411, 126, 389, 126, color="blue", sw=1.4)
    rx = 414
    s.text(rx + 106, 12, "Public signal → what it suggests", size=10.5, bold=True)
    sig = [("12 job ads for app engineers in 3 months", "an app relaunch within a year"),
           ("permits for 20 drive-thrus on ring roads", "a push into the suburbs"),
           ("value menu cut by 10%, twice", "losing traffic: price-war risk"),
           ("product posts more frequent each week", "a launch is near (course example)")]
    for i, (a, b) in enumerate(sig):
        y = 20 + i * 56
        s.box(rx, y, 212, 26, a, tone="grey", size=10, pad=4)
        s.text(rx + 8, y + 42, "→ " + b, size=10, bold=True, color="orange", anchor="start")
    s.box(14, 252, 612, 66, "collect public data → interpret → anticipate → act. The ethical line: annual reports, job ads, permits, prices "
                            "and social media yes; misrepresenting yourself or taking confidential data, never.",
          title="Competitive intelligence (inteligencia competitiva)", tone="orange", size=10.5, title_size=11, pad=26)
    return s.render()


def mini_groups():
    s = Svg(200, 110, "Two groups of firms separated by a wall; an arrow from one group stops at the wall: a mobility barrier.")
    _ellipse(s, 46, 56, 38, 30, C["blue_s"], C["blue"])
    _ellipse(s, 156, 56, 38, 30, C["orange_s"], C["orange"])
    for x, y in ((34, 48), (54, 44), (44, 68), (60, 62)):
        s.circle(x, y, 4, tone="solid_blue")
    for x, y in ((146, 50), (166, 46), (158, 68)):
        s.circle(x, y, 4, tone="solid_orange")
    for i in range(5):
        s.rect(96, 18 + i * 15, 10, 13, fill=C["muted"], stroke=C["muted"], rx=1)
    s.arrow(68, 56, 92, 56, color="red", sw=1.6)
    s.text(100, 104, "mobility barrier", size=9.5, color="red", bold=True)
    return s.render()


# ------------------------------------------------------------------ 3.6 sizing
def fig_sizing():
    s = Svg(640, 400, "Market sizing two ways: top-down from 2.0 million adults to 200,000 customers and 60 million euros; bottom-up from 400 "
                      "restaurants to 63 million euros; triangulated at about 60 million; then TAM 60, SAM 18 and SOM 0.9 million.")
    s.text(160, 16, "Top-down: from demand", size=11.5, bold=True, color="blue")
    s.text(480, 16, "Bottom-up: from supply", size=11.5, bold=True, color="orange")
    td = [("2.0m adults aged 18–65", 250, "grey"), ("800k order delivery", 200, "grey"), ("200k target customers", 150, "grey"),
          ("€60m a year", 150, "solid_blue")]
    tl = ["× 40% order at least monthly", "× 25% want healthy bowls", "× 24 orders × €12.5"]
    bu = [("400 restaurants selling bowls", 250, "grey"), ("14,000 orders a day", 200, "grey"), ("5.04m orders a year", 150, "grey"),
          ("€63m a year", 150, "solid_orange")]
    bl = ["× 35 orders a day each", "× 360 days", "× €12.5 average ticket"]
    for (items, labs, cx, col) in ((td, tl, 160, "blue"), (bu, bl, 480, "orange")):
        for i, (t, w, tone) in enumerate(items):
            y = 28 + i * 58
            s.box(cx - w / 2, y, w, 32, t, tone=tone, size=11, bold=True)
            if i < 3:
                s.arrow(cx, y + 33, cx, y + 57, color=col, sw=1.5)
                s.text(cx + 8, y + 49, labs[i], size=10, color=col, anchor="start", bold=True)
    s.arrow(237, 220, 300, 263, color="blue", sw=1.4)
    s.arrow(403, 220, 340, 263, color="orange", sw=1.4)
    s.box(170, 264, 300, 40, "Triangulate: 60 vs 63, a 5% gap → market ≈ **€60m**", tone="green", size=11.5)
    s.text(320, 320, "From the market to what you can win", size=11, bold=True)
    bars = [("TAM €60m: the whole city", 600, "blue"), ("SAM €18m: 3 districts we can serve (30%)", 330, "orange"),
            ("SOM €0.9m: 5% of SAM by year 3", 120, "green")]
    for i, (t, w, tone) in enumerate(bars):
        y = 328 + i * 23
        f = {"blue": C["blue_s"], "orange": C["orange_s"], "green": C["green_s"]}[tone]
        s.rect(20, y, w, 20, fill=f, stroke=TONE_COL[tone], rx=4)
        # a label that does not fit its bar goes just right of it
        inside = text_width(t, 10.5, True) * 1.08 + 16 < w
        s.text(28 if inside else 20 + w + 8, y + 14, t, size=10.5, bold=True, anchor="start", color=TONE_COL[tone])
    return s.render()


def mini_sizing():
    s = Svg(200, 110, "Two arrows meet at one number: top-down 60 from above and bottom-up 63 from below give about 60 million.")
    s.arrow(70, 6, 70, 38, color="blue", sw=2)
    s.text(80, 22, "top-down €60m", size=9.5, color="blue", bold=True, anchor="start")
    s.box(24, 40, 92, 28, "≈ €60m", tone="solid_green", size=11, bold=True, rx=6, pad=2)
    s.arrow(70, 104, 70, 70, color="orange", sw=2)
    s.text(80, 92, "bottom-up €63m", size=9.5, color="orange", bold=True, anchor="start")
    s.text(124, 58, "5% gap ✓", size=9.5, color="green", bold=True, anchor="start")
    return s.render()


# ------------------------------------------------------------------ backup slides
def fig_env_chain():
    """3.1.1 backup: a hard trend worked to a number, a soft trend turned into a scenario."""
    s = Svg(640, 300, "Two impact chains for a burger chain: a hard trend (ageing) goes from the general environment through the industry "
                      "to the company and gives minus 4.5% of visits; a soft trend (a possible food tax) ends in a scenario, not a forecast.")
    xs, bw = [104, 241, 378, 515], 114
    for x, h in zip(xs, ["General environment", "Industry (specific)", "The company (case)", "Effect on results"]):
        s.text(x + bw / 2, 22, h, size=10.5, bold=True, color="muted")
    rows = [
        (34, ("Hard trend", "a measurable fact"),
         [("blue", "Ageing", "under-30 population −10% in ten years"),
          ("orange", "Fewer young diners", "the core segment of burger fast food shrinks"),
          ("white", "Evidence", "the case says under-30s make 45% of visits"),
          ("red", "−4.5% of visits", "45% × −10%, if nothing changes")]),
        (136, ("Soft trend", "a probable event"),
         [("blue", "Food tax", "a tax on ultra-processed food may come"),
          ("orange", "Prices up", "demand drifts to lighter meals"),
          ("white", "Exposure", "the core menus would carry the tax"),
          ("purple", "A scenario", "not a forecast: lighter recipes ready to launch")]),
    ]
    for y, (lt, lb), cells in rows:
        s.box(10, y, 84, 86, lb, title=lt, tone="grey", size=10, title_size=10.5)
        for i, (x, (tone, t, b)) in enumerate(zip(xs, cells)):
            s.box(x, y, bw, 86, b, title=t, tone=tone, size=10, title_size=10.5)
            if i:
                s.arrow(x - 22, y + 43, x - 1, y + 43, color="muted", sw=1.4)
    s.box(10, 238, 620, 52, "**So what**: write the chain trend → industry → company → number. Here: grow breakfast and coffee to win back the "
                            "4.5% of visits, and keep the food tax as a scenario with a ready response.", tone="green", size=10.5)
    return s.render()


PESTEL_DIMS = [("Political", [-1]), ("Economic", [1, -1]), ("Socio-cultural", [-2, 1]), ("Technological", [2]),
               ("Ecological", [-1]), ("Legal", [0])]


def fig_pestel_sum():
    """3.2.1 backup: the eight scores of the main slide added up by dimension."""
    s = Svg(640, 306, "The eight PESTEL scores grouped by dimension as a diverging bar chart: political minus 1, economic 0, socio-cultural "
                      "minus 1, technological plus 2, ecological minus 1, legal 0; opportunities add to plus 4, threats to minus 5, net minus 1.")
    ax, k, y0, rh = 300, 50, 40, 36
    s.text(104, 24, "Dimension", size=10.5, bold=True, color="muted", anchor="end")
    s.text(112, 24, "Scores", size=10.5, bold=True, color="muted", anchor="start")
    s.text(ax - k * 1.2, 24, "← threat", size=10.5, bold=True, color="red")
    s.text(ax, 24, "net", size=10.5, bold=True, color="muted")
    s.text(ax + k * 1.3, 24, "opportunity →", size=10.5, bold=True, color="green")
    for v in (-2, -1, 1, 2):
        s.line(ax + k * v, y0 - 4, ax + k * v, y0 + 6 * rh - 4, color="light", sw=1, dash="3 3")
    s.line(ax, y0 - 4, ax, y0 + 6 * rh - 4, color="muted", sw=1.4)
    for v in (-2, -1, 0, 1, 2):
        s.text(ax + k * v, y0 + 6 * rh + 12, "%+d" % v if v else "0", size=10, color="muted")
    for i, (dim, scs) in enumerate(PESTEL_DIMS):
        y = y0 + i * rh
        net = sum(scs)
        s.text(104, y + 14, dim, size=10.5, bold=True, anchor="end")
        s.text(112, y + 14, " ".join("%+d" % v if v else "0" for v in scs).replace("-", "−"), size=10.5, color="muted", anchor="start")
        if net:
            tone = "green" if net > 0 else "red"
            x = ax if net > 0 else ax + k * net
            s.rect(x, y + 1, abs(k * net), 18, fill=tone, stroke=tone, rx=3, opacity=0.85)
            s.text(ax + k * net + (6 if net > 0 else -6), y + 14, ("%+d" % net).replace("-", "−"), size=11, bold=True,
                   color=tone, anchor="start" if net > 0 else "end")
        else:
            s.text(ax + 6, y + 14, "0", size=11, bold=True, color="muted", anchor="start")
    s.box(430, 36, 200, 70, "+1 value menus, +1 eating out, +2 digital = **+4**", title="Opportunities", tone="green", size=10.5, title_size=11)
    s.box(430, 114, 200, 70, "−1 ads, −1 wages, −2 health, −1 packaging = **−5**", title="Threats", tone="red", size=10.5, title_size=11)
    s.box(430, 192, 200, 70, "+4 − 5 = **−1**: a mixed environment; read the shape, not only the sum", title="Net profile", tone="blue",
          size=10.5, title_size=11)
    s.text(320, 294, "Strongest opportunity: technological (+2). Strongest threat: health awareness (−2). Both go first in the SWOT.",
           size=10.5, color="fg")
    return s.render()


def fig_concentration():
    """3.3.1 backup: CR4 and HHI worked from market shares, before and after a merger."""
    s = Svg(640, 304, "Market shares as stacked bars: A 30%, B 25%, C 20%, D 10% and 15 small firms with 1% each give CR4 85% and HHI 2,040; "
                      "if D buys C the new firm has 30% and the HHI rises 400 points to 2,440.")
    k = 6

    def bar(y, segs):
        x = 20
        for lab, v, fill, tc in segs:
            s.rect(x, y, k * v, 30, fill=fill, stroke="white", rx=3, sw=1.5)
            s.text(x + k * v / 2, y + 15, lab, size=10.5, bold=True, color=tc, valign="middle")
            x += k * v

    s.text(20, 18, "Today: market shares (an illustrative industry)", size=11, bold=True, anchor="start")
    bar(26, [("A 30%", 30, C["blue"], "#ffffff"), ("B 25%", 25, C["blue_s"], C["fg"]), ("C 20%", 20, C["purple_s"], C["fg"]),
             ("D 10%", 10, C["orange_s"], C["fg"]), ("15 firms × 1%", 15, C["grey"], C["muted"])])
    s.text(20, 78, "CR4 = 30 + 25 + 20 + 10 = **85%**", size=11, anchor="start")
    s.text(20, 98, "HHI = 30² + 25² + 20² + 10² + 15 × 1² = 900 + 625 + 400 + 100 + 15 = **2,040**", size=11, anchor="start")
    s.text(20, 132, "If D buys C", size=11, bold=True, anchor="start")
    bar(140, [("A 30%", 30, C["blue"], "#ffffff"), ("B 25%", 25, C["blue_s"], C["fg"]), ("C + D 30%", 30, C["orange_s"], C["fg"]),
              ("15 firms × 1%", 15, C["grey"], C["muted"])])
    s.text(20, 192, "HHI = 900 + 625 + 30² + 15 = 900 + 625 + 900 + 15 = **2,440**: up **400** points (2 × 20 × 10)", size=11, anchor="start")
    s.box(20, 210, 296, 84, "CR4 of 85%: a few large players watch each other; rivalry tends to move to brand and service, but a price war "
                            "would hurt all four.", title="Read today's market", tone="blue", size=10.5, title_size=11)
    s.box(326, 210, 294, 84, "two leaders of 30% instead of one: rivalry falls, and a 400-point jump is the kind of deal a competition "
                             "authority examines closely.", title="Read the deal", tone="orange", size=10.5, title_size=11)
    return s.render()


def fig_diamond_score():
    """3.4.1 backup: the four vertices scored for a candidate location, and the fix for the weakest one."""
    s = Svg(640, 292, "A radar in the shape of a diamond: rivalry 4, demand 4, related industries 5 and factor conditions 2 give an average "
                      "of 3.75; a training programme lifts factor conditions to 4 and the average to 4.25.")
    cx, cy, u = 200, 152, 20.8
    axes = {"riv": (0, -1), "dem": (1, 0), "rel": (0, 1), "fac": (-1, 0)}
    for lvl in range(1, 6):
        s.polygon([(cx + dx * u * lvl, cy + dy * u * lvl) for dx, dy in axes.values()], fill="white", stroke=C["light"], sw=1)
    for dx, dy in axes.values():
        s.line(cx, cy, cx + dx * u * 5, cy + dy * u * 5, color="light", sw=1)
    now = {"riv": 4, "dem": 4, "rel": 5, "fac": 2}
    fix = dict(now, fac=4)
    s.polygon([(cx + dx * u * fix[a], cy + dy * u * fix[a]) for a, (dx, dy) in axes.items()], fill="none", stroke=C["green"], sw=1.6)
    s.raw('<polygon points="%s" fill="%s" fill-opacity="0.75" stroke="%s" stroke-width="1.8"/>' % (
        " ".join("%.1f,%.1f" % (cx + dx * u * now[a], cy + dy * u * now[a]) for a, (dx, dy) in axes.items()), C["blue_s"], C["blue"]))
    for a, (dx, dy) in axes.items():
        s.circle(cx + dx * u * now[a], cy + dy * u * now[a], 4, tone="solid_blue")
    s.circle(cx - u * 4, cy, 4, tone="solid_green")
    s.arrow(cx - u * 2 - 6, cy - 8, cx - u * 4 + 6, cy - 8, color="green", sw=1.4)
    s.text(cx, 36, "Strategy, structure, rivalry: 4", size=10.5, bold=True)
    s.text(cx, 274, "Related and supporting industries: 5", size=10.5, bold=True)
    s.text(cx + u * 5 + 8, cy - 3, "Demand", size=10.5, bold=True, anchor="start")
    s.text(cx + u * 5 + 8, cy + 11, "conditions: 4", size=10.5, bold=True, anchor="start")
    s.text(cx - u * 5 - 8, cy - 3, "Factor", size=10.5, bold=True, anchor="end")
    s.text(cx - u * 5 - 8, cy + 11, "conditions: 2", size=10.5, bold=True, anchor="end", color="red")
    s.text(cx - u * 5 - 8, cy + 27, "→ 4 with training", size=10, bold=True, anchor="end", color="green")
    s.text(12, 18, "A candidate location,", size=10, color="muted", italic=True, anchor="start")
    s.text(12, 31, "illustrative scores", size=10, color="muted", italic=True, anchor="start")
    s.box(420, 24, 210, 72, "each with case evidence; here rivalry 4, demand 4, related industries 5, factors 2",
          title="Score each vertex 1 to 5", tone="blue", size=10.5, title_size=11)
    s.box(420, 106, 210, 56, "(2 + 4 + 4 + 5) / 4 = **3.75**: strong, with one weak vertex", title="Average today", tone="white",
          size=10.5, title_size=11)
    s.box(420, 172, 210, 96, "no specialised workforce: a training programme with the local university lifts factors to 4: "
                             "(4 + 4 + 4 + 5) / 4 = **4.25**", title="Fix the weak vertex", tone="green", size=10.5, title_size=11)
    return s.render()


GROUP_DOTS = [  # colour, price, quality, scope (0-1)
    ("blue", 0.14, 0.18, 0.86), ("blue", 0.24, 0.26, 0.80),
    ("purple", 0.32, 0.36, 0.52), ("purple", 0.40, 0.42, 0.58),
    ("orange", 0.80, 0.80, 0.56), ("orange", 0.88, 0.86, 0.48),
    ("green", 0.20, 0.30, 0.16), ("red", 0.74, 0.70, 0.14), ("red", 0.84, 0.78, 0.22),
]

def fig_group_axes():
    """3.5.1 backup: the same nine firms on a bad pair of axes and on a good one."""
    s = Svg(640, 308, "The same nine burger and fast-food firms on two maps: on price against quality they all fall on one diagonal and no "
                      "groups appear; on price against geographic scope they split into five groups.")
    plots = [(60, "Price × quality: axes that move together", "red", "quality", 2),
             (380, "Price × scope: axes that separate", "green", "geographic scope", 3)]
    py0, ph, pw = 40, 186, 230
    for x0, title, col_, ylab, yi in plots:
        s.text(x0 + pw / 2, 22, title, size=11, bold=True, color=col_)
        s.rect(x0, py0, pw, ph, fill="grey", stroke="light", rx=4)
        s.arrow(x0, py0 + ph + 8, x0 + pw, py0 + ph + 8, color="muted", sw=1.2)
        s.text(x0 + pw / 2, py0 + ph + 24, "price per ticket", size=10, color="muted")
        s.arrow(x0 - 8, py0 + ph, x0 - 8, py0, color="muted", sw=1.2)
        s.vtext(x0 - 18, py0 + ph / 2, ylab, size=10, color="muted", bold=False)
        if yi == 2:
            s.line(x0 + 10, py0 + ph - 10, x0 + pw - 10, py0 + 10, color="red", sw=1.2, dash="4 3")
        else:
            for (ex, ey, erx, ery, tone) in [(0.19, 0.83, 0.12, 0.10, "blue"), (0.36, 0.55, 0.10, 0.09, "purple"), (0.84, 0.52, 0.10, 0.09, "orange"),
                                             (0.20, 0.16, 0.07, 0.08, "green"), (0.79, 0.18, 0.11, 0.09, "red")]:
                _ellipse(s, x0 + ex * pw, py0 + (1 - ey) * ph, erx * pw, ery * ph, C[tone + "_s"], C[tone], sw=1.2)
        for d in GROUP_DOTS:
            s.circle(x0 + d[1] * pw, py0 + (1 - d[yi]) * ph, 5.5, fill=C[d[0]], stroke=C[d[0]])
    s.text(70, 62, "every firm on one diagonal:", size=10, color="red", bold=True, anchor="start")
    s.text(70, 75, "no groups appear", size=10, color="red", bold=True, anchor="start")
    lx = 60
    for c, t in [("blue", "global fast food"), ("purple", "pizza delivery"), ("orange", "better-burger"), ("green", "delivery-only"),
                 ("red", "independent bars")]:
        s.circle(lx + 5, 270, 5, fill=C[c], stroke=C[c])
        s.text(lx + 14, 274, t, size=10, color="muted", anchor="start")
        lx += 24 + text_width(t, 10) + 12
    s.text(320, 298, "Quantify the split: a better-burger ticket of €16 against €8 in global fast food is a 2× price gap.", size=10.5)
    return s.render()


def fig_som_calc():
    """3.6.1 backup: TAM, SAM and SOM to scale, and the TAM grown for three years."""
    s = Svg(640, 304, "Bars to scale: TAM 60 million euros, SAM 18 million (30%), SOM 0.9 million (5% of the SAM, 1.5% of the TAM); "
                      "growing 12% a year, the TAM reaches 84 million in three years.")
    k = 9
    s.text(630, 18, "bars to scale", size=10, color="muted", italic=True, anchor="end")
    rows = [(18, "**TAM** = the whole city's healthy-bowl delivery spend = **€60m** a year", 60, "blue", "€60m"),
            (72, "**SAM** = TAM × 30% (the 3 districts we can serve) = 60 × 0.30 = **€18m**", 18, "orange", "€18m"),
            (126, "**SOM** = SAM × 5% (a realistic share by year 3) = 18 × 0.05 = **€0.9m**", 0.9, "green", "€0.9m = 1.5% of the TAM")]
    for y, t, v, tone, lab in rows:
        s.text(20, y, t, size=11, anchor="start")
        s.rect(20, y + 8, max(k * v, 2), 20, fill=tone + "_s", stroke=tone, rx=3)
        s.text(20 + max(k * v, 2) + 8, y + 22, lab, size=10.5, bold=True, color=tone, anchor="start")
    s.box(20, 196, 300, 92, "if the segment grows 12% a year: TAM in 3 years = 60 × 1.12³ = 60 × 1.405 = **€84m**. With the SAM still "
                             "30% of it and the same 5% share, the SOM reaches about **€1.3m**.", title="Add growth", tone="blue",
          size=10.5, title_size=11)
    s.text(490, 196, "TAM by year (€m), +12% a year", size=10.5, bold=True)
    s.vbars(360, 204, 260, 92, [("today", 60, "blue"), ("year 1", 67.2, "blue"), ("year 2", 75.3, "blue"), ("year 3", 84.3, "green")],
            fmt="{:.0f}")
    return s.render()


# ------------------------------------------------------------------ chapters
CHAPTERS = [
    dict(
        title="General and specific environment",
        lead="The environment has two layers: macro forces that touch every firm and the industry where the firm fights. Reading both is the job of an environment-aware company.",
        mini=mini_environments(),
        gl="General = PESTEL trends nobody controls; specific = the industry and its five forces; scan, monitor and watch rivals.",
        steps=[dict(
            id="u3-environments",
            title="Two layers of environment, and how a company keeps watch",
            kp="The <b>general environment</b> (entorno general) is the socio-economic system around the firm: demographic, socio-cultural, "
               "political-legal, technological, economic and global factors, hard to predict and impossible to control. The <b>specific "
               "environment</b> (entorno específico o competitivo) is the part closest to the firm's activity: rivals, customers, suppliers, "
               "potential entrants and substitutes. Beyond both lies the non-relevant environment. An environment-aware company feeds its "
               "forecasts with <b>scanning</b> (observación del entorno), <b>monitoring</b> (control del entorno) and <b>competitive "
               "intelligence</b> (inteligencia competitiva).",
            ft="Two layers of environment and the company that watches them",
            side=["Read from the centre out: the firm, its industry (five forces, 3.3.1), then the macro layer (PESTEL, 3.2.1).",
                  "Right column: three ways of watching that end in forecasts; the forecasts become the O and T of the SWOT (4.1.1)."],
            figs=[dict(t="The impact chain: from a trend to a number", fig=fig_env_chain(),
                       cap="Illustrative numbers. Top row: a hard trend worked through to a number. Bottom row: a soft trend turned into a scenario.",
                       side=["Read each row left to right: a trend only counts once it reaches the company's own numbers.",
                             "Hard trends get a calculation (45% × −10% = −4.5%); soft trends get a scenario, as monitoring does (left slide).",
                             "The −4.5% is the evidence that turns ageing into a scored threat in the strategic profile (3.2.1)."])],
            fig=fig_environments(),
            cap="Left: the two layers around the firm, each with its tool. Right: the three inputs that turn signals into forecasts for the strategy.",
            how=[
                "Start every external analysis by drawing the boundary: which industry, which segment, which geography. For McDonald's in Spain the "
                "specific environment is the fast-food restaurant industry: Burger King, Telepizza, KFC or Goiko as rivals, diners and delivery "
                "platforms as buyers, meat and potato processors as suppliers. Whatever affects every restaurant and retailer alike (inflation, an "
                "ageing population, a tax on sugary drinks) belongs to the general environment.",
                "The three inputs do different jobs. Scanning watches broadly to detect change early, before it shows in the numbers. Monitoring "
                "tracks the trends already spotted: <b>hard trends</b> are measurable facts (the share of the population over 65 rises every year), "
                "<b>soft trends</b> are probable events (a tax on ultra-processed food may come). Competitive intelligence collects and interprets "
                "data on rivals to anticipate their moves and cut the response time, always by ethical means (3.5.1).",
                "In the exam, when a question says “environment” or “external factors”, organise the answer in these two layers and name the tool for "
                "each. A trend counts only through its effect on the industry, so write the chain: ageing (general) matters to a burger chain because "
                "it shrinks the young core segment and moves demand toward other occasions such as breakfast and coffee; if the case says customers "
                "under 30 are 45% of visits, that number is your evidence.",
            ],
            trap="Do not put rivals or customers in the PESTEL: they are the specific environment (five forces). And not every trend matters: keep "
                 "the 5–6 that change this company's results, each with evidence.",
            more='<div class="tbl"><table><thead><tr><th>Layer</th><th>What is in it</th><th>Tool</th><th>Exam question</th></tr></thead><tbody>'
                 "<tr><td>General</td><td>Political, economic, socio-cultural, technological, ecological, legal; demographic and global</td><td>PESTEL, strategic profile, Diamond</td><td>Which trends affect the company?</td></tr>"
                 "<tr><td>Specific</td><td>Rivals, customers, suppliers, potential entrants, substitutes</td><td>Five forces, strategic groups</td><td>Is the industry attractive? Who are the rivals?</td></tr>"
                 "<tr><td>Watching</td><td>Scanning, monitoring (hard and soft trends), competitive intelligence</td><td>Forecasts and scenarios</td><td>What will change, and what will rivals do?</td></tr>"
                 "</tbody></table></div>",
            sm=["<b>General</b> environment: macro trends no firm controls → PESTEL and the strategic profile.",
                "<b>Specific</b> environment: rivals, customers, suppliers, entrants, substitutes → five forces and strategic groups.",
                "Scanning (detect), monitoring (hard and soft trends) and competitive intelligence (rivals) feed the forecasts."],
            rule="Draw the boundary first: which industry, which segment, which geography.",
        )],
    ),
    dict(
        title="PESTEL and the strategic profile of the environment",
        lead="PESTEL lists the macro factors; the strategic profile scores each one from very negative to very positive, so the list becomes a diagnosis.",
        mini=mini_pestel(),
        gl="Score each PESTEL factor from very negative to very positive and join the dots: the profile shows threats and opportunities.",
        steps=[dict(
            id="u3-pestel",
            title="Scoring the environment: burger fast food in Europe",
            kp="<b>PESTEL</b> reviews six dimensions of the general environment: political, economic, socio-cultural, technological, ecological and "
               "legal. The course turns it into the <b>strategic profile of the environment</b> (perfil estratégico del entorno): fix the geographic "
               "scope, choose the key variables in each dimension and score each one on five levels, from very negative (MN) through indifferent "
               "(I) to very positive (MP). Joining the scores draws the profile.",
            ft="Strategic profile: eight PESTEL factors scored from −2 to +2",
            side=["Each dot is one factor: left of the centre a threat, right an opportunity. Read the extremes first: health −2, digital +2.",
                  "The scored factors are the O and T of the SWOT (4.1.1); the two extremes give its first crossings."],
            figs=[dict(t="The calculation: the profile added up by dimension", fig=fig_pestel_sum(),
                       cap="The eight scores of the main slide grouped by dimension. The net −1 hides +4 of opportunities and −5 of threats.",
                       side=["Bars show each dimension's net score; the grey column lists the factor scores behind it.",
                             "Quote both totals, +4 and −5, not only the net −1: a sum near zero can hide strong forces both ways.",
                             "Same caution as the five-forces average (3.3.1): the extremes drive the strategy, not the mean."])],
            fig=fig_pestel(),
            cap="Strategic profile of the European burger fast-food environment as McDonald's faces it. The trends are public; the scores are an "
                "analyst's judgement. Points to the left are threats, to the right opportunities.",
            how=[
                "Pick the scope first (Europe, Spain, a region), then one or two variables per dimension that move this company's revenue or costs, "
                "not generic ones. For a burger chain: health awareness and the obesity debate (social), curbs on advertising unhealthy food to "
                "children (political), minimum-wage rises (economic), apps, kiosks and delivery platforms (technological), packaging rules and the "
                "carbon footprint of beef (ecological), nutrition and allergen labelling (legal).",
                "Score and add: with MN = −2, N = −1, I = 0, P = +1 and MP = +2, the eight factors in the figure sum to −1, a mixed environment "
                "with one strong threat (health, −2) and one strong opportunity (digital, +2). The shape matters more than the sum: the strategy "
                "should ride the strongest opportunity and neutralise the strongest threat. McDonald's has publicly done both: self-order kiosks, "
                "its app and delivery partnerships on one side, lighter options and recipe changes on the other.",
                "In the exam write each factor as trend → effect on the company → sign and strength, with evidence: “Inflation pushes households "
                "toward cheaper meals (economic): an opportunity for value menus, +1, if the case shows traffic rising in the value range.” Then rank "
                "them and say which two the strategy must answer. The profile is the source of the opportunities and threats of the SWOT (4.1.1).",
            ],
            trap="A factor is not a threat or an opportunity in itself: it depends on the company. Ageing is a threat for a chain built on teenagers "
                 "and an opportunity for one strong in breakfast and coffee. Always say for whom and why.",
            more='<div class="tbl"><table><thead><tr><th>Dimension</th><th>Variables from the course slides</th><th>Ask</th></tr></thead><tbody>'
                 "<tr><td>Political</td><td>Political system, government regulation, economic policy, deregulation</td><td>Will the rules of the game change?</td></tr>"
                 "<tr><td>Economic</td><td>GDP, inflation, unemployment, interest rates, exchange rates, balance of payments</td><td>Will customers spend more or less, and at what cost of capital?</td></tr>"
                 "<tr><td>Socio-cultural and demographic</td><td>Ageing, income distribution, women in the workforce, dual-income families, health and diet awareness, education</td><td>How do needs and habits change?</td></tr>"
                 "<tr><td>Technological</td><td>Maturity of technologies, new technologies available, innovation (digital, materials, AI)</td><td>Can technology create a substitute or cut our costs?</td></tr>"
                 "<tr><td>Ecological</td><td>Climate, emissions, waste, resources</td><td>What will sustainability cost or earn us?</td></tr>"
                 "<tr><td>Legal</td><td>Labour law, minimum wage, consumer protection, labelling, competition law</td><td>What must we comply with, and when?</td></tr>"
                 "<tr><td>Global</td><td>Trade agreements, emerging economies, exchange rates, tariffs</td><td>Where are the new markets and rivals?</td></tr>"
                 "</tbody></table></div>",
            sm=["Fix the scope, choose 1–2 key variables per dimension and score each from MN (−2) to MP (+2).",
                "Read the shape: ride the strongest opportunity (digital, +2), neutralise the strongest threat (health, −2).",
                "Write each factor as trend → effect → sign, with case evidence; the profile gives the O and T of the SWOT."],
            rule="A trend is only an opportunity or a threat for a given company: say for whom and why.",
        )],
    ),
    dict(
        title="Porter's five forces and what drives each one",
        lead="Five forces decide how much of the value an industry creates stays with its firms; each force has drivers you can check in the case.",
        mini=mini_five_forces(),
        gl="Entrants, suppliers, buyers, substitutes and rivalry: rate each by its drivers; the stronger the forces, the lower the profits.",
        steps=[dict(
            id="u3-five-forces",
            title="The five forces of burger fast food, each with its drivers and a score",
            kp="The <b>five forces</b> (5 fuerzas de Porter) explain an industry's profitability: the <b>threat of new entrants</b> (amenaza de nuevos "
               "entrantes), the <b>bargaining power of suppliers</b> (poder de negociación de los proveedores) and of <b>buyers</b> (de los clientes), "
               "the <b>threat of substitutes</b> (productos sustitutivos) and the <b>rivalry among existing competitors</b> (rivalidad). The stronger "
               "the forces, the less profit is left for the firms in the industry.",
            ft="Five forces of burger fast food, each scored 1 to 5",
            side=["Colour = strength: red forces take profit from the firms, green ones leave it. Arrows show what each force does to price or cost.",
                  "The average 3.2 rates the industry; the key success factors (bottom right) are what a firm must master to win in it.",
                  "Each generic strategy defends against these forces in its own way: see 6.3.1."],
            figs=[dict(t="The calculation: concentration with CR4 and HHI", fig=fig_concentration(),
                       cap="Concentration from market shares (worked example 3 below): CR4 and HHI today, and the HHI if D buys C.",
                       side=["Bar length = market share. CR4 adds the four largest shares; the HHI squares every share, so big firms weigh more.",
                             "Use it in the rivalry force: a CR4 of 85% means a few large players who watch each other.",
                             "A merger adds 2 × s1 × s2 to the HHI (here 400): the jump competition authorities look at in M&amp;A (7.5.1)."])],
            fig=fig_five_forces(),
            cap="The five forces of burger fast food in Spain, each with its drivers and a score from 1 (weak, good for profits) to 5 (strong). "
                "Red = strong, orange = medium, green = weak. The average of 3.2 points to medium-low attractiveness.",
            how=[
                "Rate each force by its drivers, not by intuition. <b>Entry</b> depends on the barriers: economies of scale, product "
                "differentiation, capital needs, switching costs, access to distribution, cost advantages independent of scale, the incumbents' "
                "expected reaction and regulation. <b>Buyers</b> are powerful when they are concentrated or buy in volume, the product is standard, "
                "switching is cheap, their own margins are thin or they can integrate backwards. <b>Suppliers</b> are powerful when a few of them "
                "dominate, their input has no substitute, they sell to many industries, the input is critical for quality, it is differentiated or "
                "costly to switch, or they can integrate forwards.",
                "<b>Substitutes</b> come from another industry and do the same job; they put a ceiling on price, and the better their "
                "price-performance ratio, the lower the ceiling. <b>Rivalry</b> is intense with many or evenly matched competitors, slow growth, "
                "high fixed costs, little differentiation or switching costs, capacity added in big steps and high exit barriers. When the case "
                "gives market shares, measure concentration: shares of 30%, 25%, 20% and 10% give CR4 = 85%, so a few large players watch each other "
                "closely and price wars hurt everyone.",
                "In the exam give each force its intensity, the driver with case evidence, the trend and the implication, then conclude on the "
                "industry. Worked answer for burger fast food: entrants 3 (an outlet is cheap to open, but brand, advertising and prime sites protect "
                "the chains), suppliers 2 (commodities bought at scale), buyers 3 (diners switch at zero cost; delivery apps concentrate orders and "
                "charge commissions), substitutes 4 (any quick meal), rivalry 4 (mature market, constant promotions). Average (3 + 2 + 3 + 4 + 4) / 5 "
                "= 3.2: medium-low attractiveness, so the winners are those with scale in purchasing and advertising and a strong network of sites. "
                "The slides' pizzeria exercise follows the same steps (worked example 1 below).",
            ],
            trap="Do not confuse the buyer with the final consumer (the supermarket chain, not the shopper, negotiates with a food maker), nor "
                 "substitutes with rivals: define the industry first. And the five forces assess the industry, not the company: “McDonald's is strong” "
                 "is not a force.",
            more='<div class="tbl"><table><thead><tr><th>Force</th><th>Strong when…</th><th>Number to look for in the case</th><th>Digital effect</th></tr></thead><tbody>'
                 "<tr><td>New entrants</td><td>Barriers are low: little scale or capital needed, open channels, weak brands, light regulation</td><td>Capex per plant or site, ad spend / sales, licences</td><td>Online channels lower the barriers</td></tr>"
                 "<tr><td>Buyers</td><td>Few, large buyers; standard product; low switching cost; backward integration possible</td><td>Share of sales of the top 3 customers</td><td>Price comparison raises buyer power</td></tr>"
                 "<tr><td>Suppliers</td><td>Few suppliers; critical, differentiated input; forward integration possible</td><td>Share of costs from the main input; number of suppliers</td><td>Platforms can become powerful intermediaries</td></tr>"
                 "<tr><td>Substitutes</td><td>Better price-performance from another industry; low switching cost</td><td>Price and performance of the substitute vs ours</td><td>Digital products create new substitutes</td></tr>"
                 "<tr><td>Rivalry</td><td>Many or equal rivals, slow growth, high fixed costs, no differentiation, high exit barriers</td><td>CR4, market growth, fixed / total costs, capacity use</td><td>Transparency intensifies price competition</td></tr>"
                 "</tbody></table></div>",
            sm=["Rate each force 1–5 with its driver and evidence: entrants (barriers), buyers and suppliers (concentration, switching costs, "
                "integration), substitutes (price-performance), rivalry (growth, fixed costs, differentiation).",
                "Burger fast food: 3, 2, 3, 4, 4 → average 3.2, medium-low attractiveness; profits go to scale.",
                "Always conclude on the industry's attractiveness and what it implies for the company."],
            rule="Each force needs an intensity, a driver with evidence and a so-what.",
        )],
    ),
    dict(
        title="Porter's Diamond and clusters",
        lead="Why do firms from some countries or regions win in an industry? The Diamond answers with four determinants that reinforce each other; clusters are where they meet.",
        mini=mini_diamond(),
        gl="Factor and demand conditions, related industries and rivalry, plus government and chance, explain why a place breeds winners.",
        steps=[dict(
            id="u3-diamond",
            title="The Diamond applied to the Castellón tile cluster",
            kp="<b>Porter's Diamond</b> (diamante de Porter) explains how belonging to a country, and to that country's industry, helps a firm build "
               "competitive advantage. It has four determinants: <b>factor conditions</b> (specialised, hard-to-copy inputs: skilled labour, "
               "infrastructure, science), <b>demand conditions</b> (an informed, demanding home market that anticipates world demand), <b>related "
               "and supporting industries</b> (competitive suppliers and complementary sectors nearby) and <b>firm strategy, structure and "
               "rivalry</b> (strong domestic rivalry). Government and chance act on all four. A <b>cluster</b> (distrito industrial) is where they "
               "concentrate: firms and institutions around one activity in one place.",
            ft="Porter's Diamond: the Castellón tile cluster",
            side=["The four blue vertices feed each other (double arrows); government and chance act on them from outside (dashed).",
                  "Right column: what a firm gains by being inside the cluster. Choosing where to go abroad weighs the same clusters (9.1.1).",
                  "Diamond = why a place breeds winners; five forces (3.3.1) = why an industry earns money."],
            figs=[dict(t="Scoring a location on the Diamond", fig=fig_diamond_score(),
                       cap="The Diamond scored for a candidate location (illustrative): the weakest vertex is where the firm or the government acts first.",
                       side=["Each axis is one vertex scored 1 to 5: the blue shape is today, the green outline after the fix.",
                             "The weakest vertex limits the system, so the fix goes there: training lifts factor conditions from 2 to 4.",
                             "Government acts on the vertices (dashed boxes of the main slide): a programme with the local university is the typical lever."])],
            fig=fig_diamond(),
            cap="The four determinants for the ceramic tile cluster of Castellón, home to over 90% of Spain's tile production; government and "
                "chance act from outside. Right: why belonging to a cluster pays.",
            how=[
                "Use the Diamond when the case asks why a country or region is competitive in an industry, where to locate a plant or R&amp;D centre, "
                "or whether a firm gains from its home base. Go through the four vertices with evidence and show how they feed each other: in "
                "Castellón, rivalry among hundreds of nearby firms pushes design and cost; that concentration attracted world-leading glaze and frit "
                "makers and machinery suppliers; together they sustain a specialised workforce and a research institute; and a home market used to "
                "tiled floors demanded quality from the start.",
                "Clusters pay in three ways (the course list): <b>productivity</b> (specialised suppliers, workers, information and infrastructure "
                "are close), <b>innovation</b> (research centres plus rivals next door force constant novelty) and <b>new firm creation</b> "
                "(suppliers, banks and know-how lower the cost of starting). The course examples are the footwear cluster of Elche and Alicante "
                "(Shoes of Spain) and the automotive cluster of Galicia around Vigo (CEAGA).",
                "The Diamond also explains where fast food came from: a home market with strong demand for convenience and car-based suburbs "
                "(demand), food-processing and franchising industries able to supply a standard system (related industries) and fierce rivalry "
                "among domestic burger chains (rivalry). In an exam answer, score each vertex for the location being assessed and conclude: “three "
                "of the four vertices are strong (score 4, 4 and 5 out of 5); the weak one, factor conditions at 2 because there is no specialised "
                "workforce, can be fixed with a training programme at the local university”.",
            ],
            trap="The Diamond is about how competitive a place is in an industry, not about one firm and not about an industry's profitability "
                 "(that is the five forces). Cheap, abundant basic factors such as low wages are not the advantage Porter means: advanced, "
                 "specialised factors are what is hard to copy.",
            more='<div class="tbl"><table><thead><tr><th>Determinant</th><th>Strong when…</th><th>Evidence to look for in a case</th></tr></thead><tbody>'
                 "<tr><td>Factor conditions</td><td>Advanced, specialised factors that other countries cannot easily copy</td><td>Specialised universities and institutes, skilled workforce, infrastructure</td></tr>"
                 "<tr><td>Demand conditions</td><td>Home buyers are informed and demanding and anticipate world trends</td><td>Quality standards at home, early adoption, sophisticated customers</td></tr>"
                 "<tr><td>Related and supporting industries</td><td>Internationally competitive suppliers (capacity, quality, competitiveness) and complementary sectors nearby</td><td>Local suppliers that export, shared technologies, alliances</td></tr>"
                 "<tr><td>Strategy, structure, rivalry</td><td>Strong domestic rivalry forces constant improvement</td><td>Number of local rivals, price and design competition at home</td></tr>"
                 "<tr><td>Government and chance</td><td>Policy improves the four determinants; shocks open or close windows</td><td>Research centres, standards, export support; crises, booms</td></tr>"
                 "</tbody></table></div>",
            sm=["Four determinants: <b>factors</b> (advanced, specialised), <b>demand</b> (demanding home buyers), <b>related industries</b> "
                "(competitive suppliers nearby), <b>rivalry</b> (strong at home); government and chance act on all four.",
                "Clusters raise productivity, innovation and new-firm creation (Castellón tiles, Elche footwear, Vigo automotive).",
                "Use it for location and “why this country” questions; the five forces answer industry profitability."],
            rule="The Diamond explains why a place breeds winners; the five forces explain why an industry earns money.",
        )],
    ),
    dict(
        title="Strategic groups and competitive intelligence",
        lead="Inside an industry firms cluster in groups with similar strategies: your real rivals are in your group, and competitive intelligence tells you what they will do next.",
        mini=mini_groups(),
        gl="Map rivals on two strategic dimensions; rivalry is fiercest inside a group, and mobility barriers protect it.",
        steps=[dict(
            id="u3-groups",
            title="The burger market's strategic groups, and how to read a rival",
            kp="A <b>strategic group</b> (grupo estratégico) is a set of firms in an industry that follow similar strategies on the key dimensions "
               "(price, scope, channel, service). The <b>strategic group map</b> places them on two of those dimensions. Groups are separated by "
               "<b>mobility barriers</b> (barreras de movilidad), which protect the profits of a group the way entry barriers protect an industry. "
               "<b>Competitive intelligence</b> then studies the closest rivals to anticipate their moves.",
            ft="Strategic groups of burger and fast food in Spain",
            side=["Each ellipse is a group with a similar price and scope; dashed lines are mobility barriers, arrows the moves that must cross them.",
                  "Rivalry is fiercest inside an ellipse; the five forces (3.3.1) treat the whole map as one industry.",
                  "Changing group needs new resources: test them with VRIO (4.3.1) before moving."],
            ft2="Competitor analysis: from public signals to a response",
            side2=["Left: the four components Porter uses to read a rival; together they predict its response.",
                   "Right: public signals read over time; each one hints at a move before it happens.",
                   "A rival's likely move is a soft trend for monitoring (3.1.1) and a threat for the SWOT (4.1.1)."],
            figs=[dict(t="Choosing the axes: why price and quality fail", fig=fig_group_axes(),
                       cap="The same nine firms on two maps (positions are qualitative). Only axes that do not move together reveal the groups.",
                       side=["Left: price and quality rise together, so every firm lands on one diagonal and no group stands out.",
                             "Right: price and scope are independent, so the same firms split into five groups with gaps between them.",
                             "Good axes come from strategic choices: cost or differentiation, broad or narrow scope (6.1.1)."])],
            fig=fig_groups(),
            cap="Strategic groups of the burger and fast-food market in Spain (positions are qualitative). The arrows that cross the dashed lines "
                "show the mobility barriers a firm must overcome to change group.",
            fig2=fig_ci(),
            cap2="Competitor analysis: four components give the rival's response profile; public signals, read over time, tell you its next move.",
            how=[
                "Choose two dimensions that separate strategies and do not move together (price and geographic scope, not price and quality). Place "
                "the firms, draw the groups and read three things. Rivalry is fiercest <b>inside</b> a group: McDonald's and Burger King fight for "
                "the same customer with the same weapons. <b>Mobility barriers</b> explain why firms do not simply move: a local burger bar that "
                "wants to become a national chain needs capital, systems and a brand. <b>Empty spaces</b> are either opportunities or traps.",
                "Competitive intelligence is a loop: collect public data (annual reports, job ads, opening permits, prices, social media), "
                "interpret it, anticipate the move and act. Porter's competitor analysis structures the interpretation: the rival's future goals, "
                "current strategy, assumptions and capabilities give its <b>response profile</b> (is it satisfied, what will it do, where is it "
                "weak, what will provoke it most). The course slides tell of a startup that saw a rival's posts become more frequent and upbeat, "
                "guessed a launch was near and released a limited version first to secure its name.",
                "In the exam the trigger is “How is the company positioned against its competitors?”, which the McDonald's case asks. Answer with "
                "a map, the group the company belongs to with evidence (price, scope, channel), its direct rivals and the indirect ones in other "
                "groups, and finish with the move and its barrier: “if it pushes a premium burger range it moves toward the better-burger group; "
                "the barrier is credibility on freshness, so it needs a visible change in supply or a separate brand”. Quantify when you can: "
                "if a better-burger ticket is €16 against €8, the price gap alone says these are different groups.",
            ],
            trap="Do not use two axes that move together (price and quality): every firm falls on the diagonal and the map shows nothing. And "
                 "competitive intelligence is legal and ethical: public sources, never misrepresenting yourself or taking confidential data.",
            more='<div class="tbl"><table><thead><tr><th>Typical map dimensions</th><th>Example of a group split</th></tr></thead><tbody>'
                 "<tr><td>Price level</td><td>Low-cost vs premium</td></tr>"
                 "<tr><td>Product range breadth</td><td>Specialist vs full range</td></tr>"
                 "<tr><td>Geographic scope</td><td>Local, national, global</td></tr>"
                 "<tr><td>Channel</td><td>Own stores, franchise, delivery-only, online</td></tr>"
                 "<tr><td>Vertical integration</td><td>Makes its inputs vs buys them</td></tr>"
                 "<tr><td>Brand and advertising intensity</td><td>Mass-advertised brand vs word of mouth</td></tr>"
                 "</tbody></table></div>",
            sm=["Map rivals on two strategic dimensions that do not move together (price, scope, channel): rivalry is fiercest inside a group.",
                "<b>Mobility barriers</b> protect each group; empty spaces are opportunities or traps.",
                "Competitive intelligence: public signals → interpret (goals, strategy, assumptions, capabilities) → anticipate → act, ethically."],
            rule="Your real rivals share your group; watch what they signal before they move.",
        )],
    ),
    dict(
        title="Market sizing: top-down and bottom-up",
        lead="Before saying a market is attractive, put a number on it: two independent estimates that agree are worth more than one precise-looking figure.",
        mini=mini_sizing(),
        gl="Top-down from demand, bottom-up from supply; triangulate, then narrow from TAM to SAM to SOM.",
        steps=[dict(
            id="u3-sizing",
            title="Sizing a healthy-food delivery market two ways",
            kp="<b>Market sizing</b> (tamaño de mercado) estimates how much customers spend in a market per year. <b>Top-down</b> starts from the "
               "population and narrows it with shares, then multiplies by frequency and price: revenue = customers × frequency × spend per "
               "purchase. <b>Bottom-up</b> starts from the supply side: outlets × volume per outlet × price. When both estimates are close, the "
               "number is credible. Then split it into <b>TAM</b> (total market), <b>SAM</b> (the part you can serve) and <b>SOM</b> (the part you "
               "can realistically win).",
            ft="Market sizing two ways: healthy-bowl delivery",
            side=["Two independent chains, demand on the left and supply on the right, meet in the green box; a gap under 20–30% makes the number credible.",
                  "The bottom bars narrow the market to what the firm can win; only the SOM goes into a launch plan (12.7.1)."],
            figs=[dict(t="The calculation: TAM, SAM, SOM and three years of growth", fig=fig_som_calc(),
                       cap="From the €60m market of the main slide to the revenue the startup can plan on, with the bars drawn to scale.",
                       side=["Bars to scale: the SOM is a sliver, 1.5% of the TAM. That is the revenue the plan should assume.",
                             "Growth compounds: 12% a year adds 40% in three years (1.12³ = 1.405).",
                             "Feed the SOM into break-even (5.2.1) and NPV (5.4.1) to see whether entering pays."])],
            fig=fig_sizing(),
            cap="Healthy-bowl delivery in a city of about 2 million adults (fictional assumptions). Top-down gives €60m, bottom-up €63m; the 5% gap "
                "makes €60m credible. Bottom: from TAM to SAM to SOM (bars not to scale).",
            how=[
                "Top-down: 2.0m adults × 40% who order delivery at least monthly = 800k; × 25% who would buy healthy bowls = 200k customers; × 24 "
                "orders a year × €12.5 = <b>€60m</b>. Bottom-up: 400 restaurants selling bowls on the apps × 35 orders a day = 14,000 orders; × 360 "
                "days = 5.04m orders; × €12.5 = <b>€63m</b>. The gap is 5%, so use about €60m. If the two differ by more than 20–30%, one assumption "
                "is wrong: find it (often the frequency or the share of buyers) before going on.",
                "Then narrow to what the company can win. SAM: the startup can deliver in 3 districts with 30% of the city's demand, so 60 × 0.3 = "
                "<b>€18m</b>. SOM: a realistic 5% of the SAM by year 3 = <b>€0.9m</b> of revenue. Add growth: if the segment grows 12% a year, the "
                "TAM reaches 60 × 1.12³ = €84m in three years. Segment as your framework does (product type, price tier premium, mid or budget, "
                "region, age) when the case gives the data, and compare with the main competitors' sales and shares.",
                "In the exam sizing appears in market-entry and launch questions (“Is it worth entering?”, “How big could the business be?”). State "
                "each assumption and where it comes from in the case, show the chain of multiplications, cross-check with a second method and round "
                "the result. Then link it to the rest: a €60m market growing 12% with medium forces is attractive; whether the company can win its "
                "€0.9m depends on its resources (Unit 4) and its unit economics (Unit 5).",
            ],
            trap="Do not confuse the market with your sales: the TAM is what all customers spend, the SOM is your realistic share. And a single "
                 "top-down figure built on a guessed percentage is fragile; the bottom-up check is what makes it defensible.",
            more='<div class="tbl"><table><thead><tr><th>Method</th><th>Formula</th><th>Data in a case</th><th>Main risk</th></tr></thead><tbody>'
                 "<tr><td>Top-down (demand)</td><td>Population × % in segment × % buyers × frequency × price</td><td>Census, surveys, penetration rates</td><td>Guessed percentages pile up errors</td></tr>"
                 "<tr><td>Bottom-up (supply)</td><td>Outlets or firms × volume each × price</td><td>Number of outlets, capacity, sales per site</td><td>Measures capacity, not demand</td></tr>"
                 "<tr><td>Value chain or proxy</td><td>Sales of a linked product × ratio (e.g. chargers per electric car)</td><td>Registrations, sales of the complement</td><td>The ratio may differ in the new market</td></tr>"
                 "<tr><td>Growth</td><td>Size × (1 + g)<sup>n</sup></td><td>Historical growth, trends in the PESTEL</td><td>Extrapolating a boom</td></tr>"
                 "</tbody></table></div>",
            sm=["<b>Top-down</b>: population × share × frequency × price (2.0m × 40% × 25% × 24 × €12.5 = €60m).",
                "<b>Bottom-up</b>: outlets × daily volume × days × price (400 × 35 × 360 × €12.5 = €63m); a gap under 20–30% makes the number credible.",
                "<b>TAM → SAM → SOM</b>: €60m → €18m (the 30% we can serve) → €0.9m (5% share by year 3)."],
            rule="Size it twice, from demand and from supply, and state every assumption.",
        )],
    ),
]

EXS = [
    ("You plan to open a pizzeria in a town of 40,000 people. There are already 9 pizzerias, two of them national delivery chains; a "
     "supermarket sells frozen pizzas at €3; flour, cheese and tomato come from wholesalers that serve the whole region. Assess the five forces.",
     "<ul><li><b>New entrants: 4/5 (high).</b> One pizzeria needs little capital, no licence beyond the usual permits and no proprietary "
     "technology; the only barriers are local reputation and a good site.</li><li><b>Suppliers: 2/5 (low).</b> Commodity inputs from several "
     "wholesalers; switching is easy.</li><li><b>Buyers: 3/5 (medium).</b> Diners do not negotiate, but they switch at zero cost and compare in "
     "apps; the apps' commission is a second buyer-side squeeze.</li><li><b>Substitutes: 4/5 (high).</b> Frozen pizza at €3, burgers, kebabs, "
     "home cooking.</li><li><b>Rivalry: 4/5 (high).</b> 9 rivals for 40,000 people (one per 4,400 inhabitants), two with national brands and "
     "advertising; a mature market.</li></ul><p>Average (4 + 2 + 3 + 4 + 4) / 5 = <b>3.4</b>: an unattractive industry for a standard "
     "pizzeria. Enter only with a clear difference (an occasion or quality the chains do not cover) and a cost base that survives price promotions.</p>"),
    ("A fictional e-scooter sharing operator in Madrid faces: (a) the city caps the fleet at 3 licensed operators; (b) electricity prices "
     "rise; (c) young urban adults avoid owning cars; (d) batteries double their range; (e) low-emission zones widen; (f) a new rule requires "
     "insurance for every ride. Build the strategic profile and conclude.",
     "<p>(a) Political: if the firm wins one of the 3 licences, the cap limits rivals: <b>P, +1</b> (if it loses, MN). (b) Economic: higher "
     "charging cost: <b>N, −1</b>. (c) Socio-cultural: more demand for shared mobility: <b>MP, +2</b>. (d) Technological: fewer battery swaps, "
     "lower operating cost: <b>P, +1</b>. (e) Ecological: cars pushed out of the centre: <b>P, +1</b>. (f) Legal: extra cost per ride: <b>N, −1</b>.</p>"
     "<p>Sum = 1 − 1 + 2 + 1 + 1 − 1 = <b>+3</b>: a favourable environment, conditional on the licence. The strategy must secure the licence "
     "first (the factor that flips from +1 to −2) and pass the insurance and electricity costs into the price per minute.</p>"),
    ("An industry has these market shares: A 30%, B 25%, C 20%, D 10% and 15 small firms with 1% each. Calculate CR4 and the HHI. What do "
     "they say about rivalry? What happens if D buys C?",
     "<p>CR4 = 30 + 25 + 20 + 10 = <b>85%</b>. HHI = 30² + 25² + 20² + 10² + 15 × 1² = 900 + 625 + 400 + 100 + 15 = <b>2,040</b>.</p>"
     "<p>A concentrated industry: four firms watch each other, so rivalry tends to be on brand and service rather than price, but a price war "
     "would hurt everyone.</p><p>If D buys C, the new firm has 30%: HHI = 900 + 625 + 900 + 15 = <b>2,440</b>, up 400 points. Rivalry falls (two "
     "leaders of 30%) and the competition authority would likely examine the deal closely.</p>"),
    ("A fictional company wants to install home chargers for electric cars in a region with 1.2m households. 55% have a garage or a house; 8% "
     "of those will buy an electric car in the next three years; 70% of buyers install a home charger at €1,100. A bottom-up check: 60 "
     "installers, each doing 5 installations a week, 46 weeks a year. Size the market.",
     "<p><b>Top-down</b>: 1.2m × 0.55 = 660k households × 0.08 = 52,800 buyers × 0.70 = 36,960 chargers in three years = 12,320 a year × €1,100 = "
     "<b>€13.6m a year</b>.</p><p><b>Bottom-up</b>: 60 × 5 × 46 = 13,800 installations a year × €1,100 = <b>€15.2m a year</b>.</p><p>Gap = "
     "15.2 / 13.6 − 1 = 12%: credible; take about <b>€14m a year</b>. The bottom-up figure measures installer capacity, so it should be the "
     "higher one. If the firm can serve the two main cities (60% of households), SAM ≈ €8.4m; a 10% share in year 3 gives a SOM of about €0.8m.</p>"),
    ("Name the tool for each question: (a) Why are so many of the world's leading tile makers in Castellón? (b) Is the Spanish low-cost airline "
     "industry attractive? (c) Which macro trends threaten a maker of diesel vans? (d) Who are the closest rivals of a better-burger chain?",
     "<p>(a) <b>Porter's Diamond</b> and the cluster: factors, demand, related industries and rivalry in one place.</p><p>(b) <b>Five "
     "forces</b>: rivalry, buyer power (price comparison), supplier power (aircraft makers, airports) and substitutes (high-speed rail).</p>"
     "<p>(c) <b>PESTEL</b> and the strategic profile: low-emission zones, EU CO₂ rules, electric vans, fuel prices.</p><p>(d) <b>Strategic "
     "groups</b>: map price against scope; its direct rivals are the other better-burger chains, while global fast food is an adjacent group.</p>"),
    ("McDonald's case, question 1: which trends in McDonald's external environment have the greatest impact on its ability to keep its "
     "competitive advantage? Outline the answer.",
     "<p><b>Conclusion first</b>: the two trends that matter most are the shift to healthier eating (the strongest threat) and digital ordering "
     "and delivery (the strongest opportunity); labour costs and new rivals sharpen both.</p><ul><li><b>Socio-cultural, MN</b>: health and "
     "diet awareness erodes the core offer; the brand is the symbol of the problem. Implication: menu changes and transparency on ingredients.</li>"
     "<li><b>Technological, MP</b>: apps, kiosks and delivery platforms reward the firm with most sites and data. Implication: use the network "
     "for speed and personalisation.</li><li><b>Economic and legal, N</b>: minimum-wage rises hit a labour-intensive model. Implication: "
     "automation and simpler menus.</li><li><b>Specific environment</b>: better-burger and fast-casual chains take the customers willing to pay "
     "more, and substitutes multiply on delivery apps.</li></ul><p><b>So what</b>: the advantage (scale, sites, speed, consistency) survives if "
     "digital turns it into faster, more personal service and the menu answers the health trend.</p>"),
]
