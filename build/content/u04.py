"""Unit 4: inside the company: SWOT, value chain, VRIO, benchmarking and the portfolio matrices (M3, Inditex)."""
import math
from svg import Svg, C, wrap

N = 4
TITLE = "Inside the company: SWOT, value chain, VRIO and portfolios"
SHORT = "Internal analysis"

INTRO = [
    "Unit 3 looked outside the company; this unit looks inside (análisis interno). In the exam it answers four questions: "
    "“what is the company good at?”, “where does it create or lose value?”, “what can rivals not copy?” and, for a group with several "
    "businesses, “where should the money go?”. The course case is <b>Inditex</b> (module 3): a multi-brand fashion group whose advantage "
    "sits in the way its activities fit together, not in any single asset.",
    "The unit follows the order of the slides: the SWOT (DAFO) as the bridge between outside and inside, the value chain (cadena de valor) "
    "to find value activity by activity, resources and capabilities tested with VRIO, benchmarking against the best, and the three "
    "portfolio matrices (matrices de cartera): BCG, McKinsey/GE and Arthur D. Little.",
    "How it scores: a SWOT is rarely the whole answer; it earns points when every item carries a case number and the crossings turn into "
    "options. VRIO earns points when you test one resource at a time and name the outcome. A matrix earns points when you show the numbers "
    "that place each business and say where the cash goes.",
]

KEYWORDS = [
    ("SWOT (DAFO)", "strengths and weaknesses inside, opportunities and threats outside; crossing them gives four kinds of strategy."),
    ("Value chain (cadena de valor)", "five primary and four support activities; the margin is what buyers pay minus the cost of all of them."),
    ("Resources and capabilities (recursos y capacidades)", "tangible and intangible assets, and the skill of combining them into results."),
    ("VRIO / VRIN", "valuable, rare, hard to imitate (and not substitutable), organised: the test for a sustained advantage."),
    ("Benchmarking", "measuring a process against the best, inside or outside the industry, to close the gap; it is not copying."),
    ("Relative market share (cuota relativa de mercado)", "our sales divided by the largest rival's; above 1 means we lead."),
    ("Portfolio matrix (matriz de cartera)", "a map of the group's businesses on an external and an internal axis, to decide where to invest, hold or exit."),
]

SM_BIG = dict(
    title="Which internal tool answers which question",
    sm=[
        "<b>“What is our starting point?”</b> → SWOT with a case number per item, then the four crossings (4.1.1).",
        "<b>“Where do we create or lose value?”</b> → value chain, activity by activity, with costs and links (4.2.1).",
        "<b>“Is the advantage sustainable?”</b> → VRIO, one resource at a time, naming the outcome (4.3.1).",
        "<b>“How far are we from the best?”</b> → benchmarking, with the gap in euros (4.4.1).",
        "<b>“Which businesses get the money?”</b> → BCG for cash, GE for a multi-criteria view, ADL for maturity and risk (4.5.1 to 4.7.1).",
    ],
    rule="Inside tools explain why the company wins or loses; the matrices decide where the money goes.",
)


# ------------------------------------------------------------------ helpers
def wedge(cx, cy, r, frac):
    """SVG path for a pie slice starting at 12 o'clock, clockwise, of size frac (0-1)."""
    a = 2 * math.pi * frac
    x2, y2 = cx + r * math.sin(a), cy - r * math.cos(a)
    large = 1 if frac > 0.5 else 0
    return "M%.1f,%.1f L%.1f,%.1f A%.1f,%.1f 0 %d 1 %.1f,%.1f Z" % (cx, cy, cx, cy - r, r, r, large, x2, y2)


# ------------------------------------------------------------------ 4.1 SWOT
def fig_swot():
    s = Svg(640, 360, "Cross-SWOT for Inditex: strengths and weaknesses as rows, opportunities and threats as columns, and the four crossed strategies in the cells.")
    L, LW = 10, 170
    c1, c2, CW = 188, 414, 216
    hy, hh = 10, 82
    r1, r2, RH = 100, 220, 112
    s.box(L, hy, LW, hh, "each cell uses its row (inside) to answer its column (outside)", tone="none", size=10.5,
          title="Cross-SWOT (DAFO cruzado)", title_size=12)
    s.box(c1, hy, CW, hh, "online growth, resale and repair, rules that reward a traceable supply chain",
          tone="green", title="Opportunities (oportunidades)", size=10.5, title_size=11.5)
    s.box(c2, hy, CW, hh, "ultra-fast online rivals (Shein), EU rules on textile waste and design, freight and cotton costs",
          tone="red", title="Threats (amenazas)", size=10.5, title_size=11.5)
    s.box(L, r1, LW, RH, "design-to-store in weeks, production close to Spain, prime stores plus online, net cash",
          tone="blue", title="Strengths (fortalezas)", size=10.5, title_size=11.5)
    s.box(L, r2, LW, RH, "dependence on Zara, higher labour cost near Spain, fast-fashion image vs sustainability",
          tone="orange", title="Weaknesses (debilidades)", size=10.5, title_size=11.5)
    cells = [
        (c1, r1, "SO: offensive (ofensiva)", "Use the fast, controlled chain to scale online and resale (Zara Pre-Owned) with little stock risk.", "green"),
        (c2, r1, "ST: defensive (defensiva)", "Answer ultra-fast rivals with speed plus quality and a traceable chain they cannot show.", "blue"),
        (c1, r2, "WO: reorientation (reorientación)", "Grow the other brands online and abroad so the group depends less on Zara.", "orange"),
        (c2, r2, "WT: survival (supervivencia)", "Cut waste and raise recycled fibres before EU rules turn the image problem into a cost.", "red"),
    ]
    for x, y, t, b, c in cells:
        s.rect(x, y, CW, RH, fill="white", stroke=c, sw=1.4)
        s.rect(x, y, 6, RH, fill=c, stroke=c, rx=3)
        s.box(x + 6, y, CW - 6, RH, b, tone="none", title=t, size=10.5, title_size=11, color="fg")
    s.text(320, 350, "Rows: what the company controls (inside); Columns: what it does not control (outside)", size=10.5, color="muted", italic=True)
    return s.render()


def mini_swot():
    s = Svg(200, 110, "Small cross-SWOT: rows S and W, columns O and T, and the four postures attack, defend, reorient, survive.")
    s.box(66, 4, 62, 20, "O", tone="green", size=10, bold=True, rx=5, pad=2)
    s.box(134, 4, 62, 20, "T", tone="red", size=10, bold=True, rx=5, pad=2)
    s.box(4, 30, 54, 36, "S", tone="blue", size=10, bold=True, rx=5, pad=2)
    s.box(4, 70, 54, 36, "W", tone="orange", size=10, bold=True, rx=5, pad=2)
    for (x, y, t) in [(66, 30, "attack"), (134, 30, "defend"), (66, 70, "reorient"), (134, 70, "survive")]:
        s.box(x, y, 62, 36, t, tone="white", size=9.5, rx=5, pad=2)
    s.arrow(59, 48, 65, 48, color="fg", sw=1.1)
    s.arrow(97, 24, 97, 29, color="fg", sw=1.1)
    return s.render()


# ------------------------------------------------------------------ 4.2 value chain
def fig_value_chain():
    s = Svg(640, 410, "Porter's value chain for Inditex: four support activities across the top, five primary activities as chevrons below, the margin at the right, and a feedback link from stores to production.")
    X0, X1 = 10, 540
    sup = [
        ("Firm infrastructure", "(infraestructura)", "HQ in Arteixo: planning, finance and IT linking stores"),
        ("Human resources", "(gestión de RRHH)", "store managers who decide orders; in-house design teams"),
        ("Technology development", "(desarrollo tecnológico)", "design studios, RFID tags on garments, online platform"),
        ("Procurement", "(aprovisionamiento)", "central fabric buying; suppliers close to Spain"),
    ]
    s.text(X0, 18, "Support activities (actividades de apoyo)", size=11, bold=True, color="blue", anchor="start")
    for i, (t, es, note) in enumerate(sup):
        y = 26 + i * 36
        s.rect(X0, y, X1 - X0, 32, fill="blue_s", stroke="blue", rx=4)
        s.text(X0 + 8, y + 14, t, size=10.5, bold=True, anchor="start")
        s.text(X0 + 8, y + 27, es, size=9.5, color="muted", anchor="start")
        s.text(X0 + 190, y + 20, note, size=10, anchor="start")
    prim = [
        ("Inbound logistics", "logística interna", "fabric and trims to own and nearby plants"),
        ("Operations", "operaciones", "small batches, much of it made near Spain"),
        ("Outbound logistics", "logística externa", "central hubs in Spain; stores restocked twice a week"),
        ("Marketing and sales", "marketing y ventas", "prime-location stores and online; little advertising"),
        ("Service", "servicio", "returns in store or online; feedback to design"),
    ]
    py, ph = 194, 120
    s.text(X0, py - 6, "Primary activities (actividades primarias)", size=11, bold=True, color="orange", anchor="start")
    w = (X1 - X0) / 5
    for i, (t, es, note) in enumerate(prim):
        x = X0 + i * w
        notch = 0 if i == 0 else 10
        pts = [(x, py), (x + w - 2, py), (x + w + 8, py + ph / 2), (x + w - 2, py + ph), (x, py + ph), (x + notch, py + ph / 2)]
        if i == 4:
            pts = [(x, py), (x + w, py), (x + w, py + ph), (x, py + ph), (x + notch, py + ph / 2)]
        s.polygon(pts, fill="orange_s", stroke="orange", sw=1.2)
        tx = x + w / 2 + 2
        lines = wrap(t, w - 26, 10.5, True)
        yy = py + 18
        for ln in lines:
            s.text(tx, yy, ln, size=10.5, bold=True)
            yy += 13
        s.text(tx, yy, "(%s)" % es, size=9, color="muted")
        yy += 16
        for ln in wrap(note, w - 28, 9.5):
            s.text(tx, yy, ln, size=9.5)
            yy += 12
    s.polygon([(546, 26), (590, 26), (632, 170), (590, py + ph), (546, py + ph)], fill="green_s", stroke="green", sw=1.4)
    s.text(584, 164, "Margin", size=12, bold=True, color="green")
    s.text(584, 180, "(margen)", size=10, color="green")
    mx = X0 + 3 * w + w / 2 + 2
    ox = X0 + 1 * w + w / 2 + 2
    s.path("M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f L%.1f,%.1f" % (mx, py + ph + 1, mx, py + ph + 16, ox, py + ph + 16, ox, py + ph + 1),
           color="blue", sw=1.5, dash="5 3", head="end")
    s.text((mx + ox) / 2, py + ph + 34, "link: what sells in stores is designed, made nearby and shipped in weeks", size=10.5, color="blue", bold=True)
    s.text(X0, 384, "Your framework's chain:", size=10.5, color="muted", anchor="start", bold=True)
    for i, t in enumerate(["Demand", "Procurement", "Production (OEE)", "Distribution"]):
        bx = 150 + i * 122
        s.box(bx, 370, 104, 28, t, tone="grey", size=10.5)
        if i:
            s.arrow(bx - 17, 384, bx - 1, 384, color="muted", sw=1.3)
    return s.render()


def mini_value_chain():
    s = Svg(200, 110, "Small value chain: a support band on top, five primary chevrons, one highlighted, and the margin tip.")
    s.rect(6, 14, 142, 18, fill="blue_s", stroke="blue", rx=3)
    s.text(77, 27, "support × 4", size=9.5, color="blue", bold=True)
    labs = ["In", "Ops", "Out", "M&S", "Serv"]
    w = 28
    for i, t in enumerate(labs):
        x = 6 + i * w
        hl = i == 2
        f, st = ("orange", "orange") if hl else ("orange_s", "orange")
        pts = [(x, 38), (x + w - 3, 38), (x + w + 3, 56), (x + w - 3, 74), (x, 74), (x + (0 if i == 0 else 6), 56)]
        s.polygon(pts, fill=f, stroke=st, sw=1)
        s.text(x + w / 2 + 2, 60, t, size=9, color="white" if hl else "fg", bold=hl)
    s.polygon([(154, 14), (168, 14), (196, 44), (168, 74), (154, 74)], fill="green_s", stroke="green", sw=1.2)
    s.text(171, 48, "margin", size=9, color="green", bold=True)
    s.text(100, 96, "cost vs value, activity by activity", size=9.5, color="fg")
    return s.render()


# ------------------------------------------------------------------ 4.3 VRIO
def fig_vrio():
    s = Svg(640, 404, "VRIO ladder: four questions in order (valuable, rare, hard to imitate, organised); each 'no' leads to an outcome with a fashion-retail example; four 'yes' give a sustained advantage.")
    QX, QW = 20, 196
    OX, OW = 262, 178
    EX, EW = 454, 176
    s.box(QX, 20, QW, 34, "Resource or capability", tone="grey", size=11.5, bold=True)
    s.text(OX + OW / 2, 44, "Outcome if “no”", size=11, color="muted", bold=True)
    s.text(EX + EW / 2, 44, "Example (fashion retail)", size=11, color="muted", bold=True)
    qs = [
        ("Valuable?", "(valioso) cuts cost or raises what buyers pay"),
        ("Rare?", "(singular) few rivals have it"),
        ("Hard to imitate?", "(difícil de imitar) and hard to substitute: the N of VRIN"),
        ("Organised?", "(organización) processes and incentives to exploit it"),
    ]
    outs = [
        ("Competitive disadvantage", "(desventaja) cost with no value", "red"),
        ("Competitive parity", "(paridad) needed to play, not to win", "grey"),
        ("Temporary advantage", "(ventaja temporal) until rivals copy", "orange"),
        ("Unused advantage", "value the firm does not capture", "purple"),
    ]
    exs = [
        "A central warehouse full of slow-moving stock",
        "RFID tags, an online store: every big chain has them",
        "A hit garment design: rivals copy it within weeks",
        "Store sales data that never reaches the designers",
    ]
    prev = 54
    for i in range(4):
        y = 76 + i * 70
        s.arrow(QX + QW / 2, prev + 1, QX + QW / 2, y - 1, color="green", sw=1.4)
        if i:
            s.text(QX + QW / 2 - 6, y - 6, "yes", size=10, color="green", bold=True, anchor="end")
        s.box(QX, y, QW, 50, qs[i][1], title=qs[i][0], tone="blue", size=10, title_size=11)
        s.arrow(QX + QW + 1, y + 25, OX - 1, y + 25, color="red", sw=1.4)
        s.text((QX + QW + OX) / 2, y + 19, "no", size=10, color="red", bold=True)
        s.box(OX, y, OW, 50, outs[i][1], title=outs[i][0], tone=outs[i][2], size=10, title_size=11)
        s.line(OX + OW + 1, y + 25, EX - 1, y + 25, color="line", sw=1.1)
        s.box(EX, y, EW, 50, exs[i], tone="white", size=10.5)
        prev = y + 50
    s.arrow(QX + QW / 2, prev + 1, QX + QW / 2, 353, color="green", sw=1.4)
    s.text(QX + QW / 2 - 6, 348, "yes to all four", size=10, color="green", bold=True, anchor="end")
    s.box(QX, 354, 610, 42, "**Sustained advantage (ventaja sostenible).** Inditex's quick-response system: design, nearby production, "
          "central hubs and stores that order twice a week, coordinated for decades.", tone="green", size=10.5)
    return s.render()


def fig2_vrio():
    s = Svg(640, 262, "Tangible and intangible resources combine into a capability; four sources of inimitability make the advantage last.")
    s.box(10, 20, 190, 106, "physical (plants, stores), financial (cash, borrowing capacity), technological (patents), organisational (planning and control)",
          title="Tangible resources (tangibles)", tone="grey", size=10.5, title_size=11)
    s.box(10, 140, 190, 106, "human (know-how, trust, teamwork), innovation (ideas, design skills), reputation (brand, reliability)",
          title="Intangible resources (intangibles)", tone="grey", size=10.5, title_size=11)
    s.box(250, 70, 150, 126, "the skill of combining resources: e.g. putting a new design in every store within weeks",
          title="Capabilities (capacidades)", tone="solid_blue", size=10.5, title_size=11.5)
    s.arrow(201, 98, 249, 98, color="blue", sw=1.4)
    s.arrow(201, 170, 249, 170, color="blue", sw=1.4)
    s.text(225, 137, "combine", size=10, color="blue", bold=True)
    s.text(529, 16, "Sources of inimitability (fuentes)", size=11, bold=True, color="green")
    srcs = [
        ("Physical uniqueness", "(singularidad física) the best corner of a high street"),
        ("Path dependence", "(dependencia de la trayectoria) a supplier network built over decades"),
        ("Causal ambiguity", "(ambigüedad causal) rivals cannot tell which piece makes it work"),
        ("Social complexity", "(complejidad social) trust between designers, workshops and stores"),
    ]
    for i, (t, b) in enumerate(srcs):
        y = 26 + i * 58
        s.box(428, y, 202, 52, b, title=t, tone="green", size=10, title_size=10.5)
        s.path("M401,133 L414,133 L414,%d L427,%d" % (y + 26, y + 26), color="green", sw=1.2, head="end")
    return s.render()


def mini_vrio():
    s = Svg(200, 110, "Four circles V, R, I, O ticked in a chain that ends in a green sustained-advantage circle.")
    labs = [("V", "value"), ("R", "rare"), ("I", "copy?"), ("O", "organised")]
    for i, (l, d) in enumerate(labs):
        x = 18 + i * 40
        s.circle(x, 40, 14, tone="blue", text=l, size=11, bold=True)
        s.text(x, 68, d, size=9, color="muted")
        if i:
            s.arrow(x - 25, 40, x - 15, 40, color="fg", sw=1.1)
    s.arrow(153, 40, 166, 40, color="fg", sw=1.1)
    s.circle(182, 40, 15, tone="solid_green", text="✓", size=12, bold=True)
    s.text(100, 98, "first “no” names the outcome", size=9.5, color="red", bold=True)
    return s.render()


# ------------------------------------------------------------------ 4.4 benchmarking
def fig_benchmarking():
    s = Svg(640, 330, "Benchmarking: five steps on the left; on the right, a fictional chain against the best in its group on four KPIs, and the full-price gap valued at 48 million euros.")
    s.text(105, 18, "Five steps", size=11.5, bold=True)
    steps = ["1. Choose the process and its KPI", "2. Find the best: rival, own unit or other industry",
             "3. Measure the gap, in € if possible", "4. Understand how they achieve it", "5. Adapt to your chain, set targets, track"]
    for i, t in enumerate(steps):
        y = 28 + i * 58
        s.box(10, y, 190, 44, t, tone="blue" if i != 2 else "solid_blue", size=10.5)
        if i < 4:
            s.arrow(105, y + 45, 105, y + 57, color="fg", sw=1.3)
    s.path("M201,290 L216,290 L216,50 L201,50", color="muted", sw=1.2, dash="4 3", head="end")
    s.vtext(226, 170, "repeat", size=10, color="muted", bold=False)
    X = 246
    s.text(X, 18, "Moda Norte vs the best chain in its group (fictional data)", size=11, bold=True, anchor="start")
    kpis = [
        ("Design-to-store lead time (weeks, lower is better)", 20, 4, "16 weeks slower"),
        ("Sales at full price (%)", 60, 80, "−20 points"),
        ("Stock turns a year", 3, 6, "half as fast"),
        ("Online share of sales (%)", 8, 25, "−17 points"),
    ]
    for i, (lab, us, best, gap) in enumerate(kpis):
        y = 32 + i * 50
        s.text(X, y + 9, lab, size=10.5, bold=True, anchor="start")
        m = max(us, best)
        for j, (v, c) in enumerate([(us, "orange"), (best, "blue")]):
            bw = 210 * v / m
            yy = y + 16 + j * 14
            s.rect(X, yy, bw, 11, fill=c, stroke=c, rx=2, opacity=0.85)
            s.text(X + bw + 5, yy + 9.5, "%g" % v, size=10, anchor="start", bold=True)
        s.text(630, y + 33, gap, size=10.5, color="red", bold=True, anchor="end")
    s.legend(X, 240, [("orange", "Moda Norte"), ("blue", "best in its group")], size=10)
    s.box(X, 254, 384, 64, "**Value the gap.** €600m of list value: 600 × (0.6 + 0.4 × 0.6) = €504m of revenue; at 80% full price "
          "600 × (0.8 + 0.2 × 0.6) = €552m. The gap is **€48m a year**, almost all margin.", tone="orange", size=10.5)
    return s.render()


def mini_benchmarking():
    s = Svg(200, 110, "A ruler with two markers, us and the best, and the gap between them.")
    s.line(12, 58, 188, 58, color="muted", sw=1.4)
    for i in range(9):
        x = 12 + i * 22
        s.line(x, 54, x, 62, color="muted", sw=1)
    s.circle(56, 58, 7, tone="solid_orange")
    s.circle(166, 58, 7, tone="solid_blue")
    s.text(56, 44, "us", size=10, color="orange", bold=True)
    s.text(166, 44, "best", size=10, color="blue", bold=True)
    s.arrow(66, 26, 156, 26, color="red", head="both", sw=1.3)
    s.text(111, 20, "gap in €", size=9.5, color="red", bold=True)
    s.text(100, 86, "measure → learn → adapt", size=10, color="fg", bold=True)
    s.text(100, 101, "not copy", size=9.5, color="muted", italic=True)
    return s.render()


# ------------------------------------------------------------------ 4.5 BCG
BCG = [  # name, sales, market growth %, largest rival (or second if we lead), relative share as printed, label position
    ("Coffee", 120, 4, 60, "2.0", "r"),
    ("Plant drinks", 45, 14, 30, "1.5", "l"),
    ("Energy drinks", 20, 16, 60, "0.33", "t"),
    ("Iced tea", 30, 11, 40, "0.75", "r"),
    ("Soups", 15, 1, 50, "0.3", "l"),
]


def fig_bcg():
    s = Svg(640, 346, "BCG matrix for the fictional Grupo Alba: five businesses plotted by relative market share (log scale) and market growth, circles sized by sales, with cash flowing from the cash cow to the star and to one question mark.")
    X0, Y0, Y1 = 80, 300, 40

    def bx(r):
        return X0 + (2 - math.log2(r)) * 80

    def by(g):
        return Y0 - g * 13

    # quadrant tints are background zones, drawn as paths: the cash arrows are meant to cross them
    quads = [(X0, Y1, "blue_s"), (240, Y1, "orange_s"), (X0, 170, "green_s"), (240, 170, "red_s")]
    for x, y, f in quads:
        s.path("M%d,%d h160 v130 h-160 Z" % (x, y), color="white", fill=f, sw=2)
    s.text(86, 56, "Stars (estrellas)", size=10.5, bold=True, color="blue", anchor="start")
    s.text(394, 56, "Question marks (dilemas)", size=10.5, bold=True, color="orange", anchor="end")
    s.text(86, 293, "Cash cows (vacas lecheras)", size=10.5, bold=True, color="green", anchor="start")
    s.text(394, 186, "Dogs (perros)", size=10.5, bold=True, color="red", anchor="end")
    s.line(240, Y1, 240, Y0, color="muted", sw=1.2, dash="5 3")
    s.line(X0, 170, 400, 170, color="muted", sw=1.2, dash="5 3")
    s.line(X0, Y0, 400, Y0, color="muted")
    s.line(X0, Y1, X0, Y0, color="muted")
    for r, t in [(4, "4"), (2, "2"), (1, "1"), (0.5, "0.5"), (0.25, "0.25")]:
        s.text(bx(r), Y0 + 14, t, size=10, color="muted")
    for g in (0, 5, 10, 15, 20):
        s.text(X0 - 6, by(g) + 4, "%d%%" % g, size=10, color="muted", anchor="end")
    s.text(240, Y0 + 32, "Relative market share (log scale): high ← 1 → low", size=10.5, bold=True)
    s.vtext(30, 170, "Market growth (% a year)", size=10.5)
    pos = {}
    tones = {"Coffee": "green", "Plant drinks": "blue", "Energy drinks": "orange", "Iced tea": "orange", "Soups": "red"}
    for name, sales, g, rival, rs, side in BCG:
        cx, cy, rad = bx(sales / rival), by(g), 2.0 * math.sqrt(sales)
        pos[name] = (cx, cy, rad)
        tone = tones[name]
        s.raw('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s" fill-opacity="0.8" stroke="%s" stroke-width="1"/>' % (cx, cy, rad, C[tone], C[tone]))
        lab = "%s €%dm" % (name, sales)
        if name == "Coffee":  # two lines, so the label stays left of the share cut-off line
            s.text(cx + rad + 5, cy - 2, "Coffee\n€120m", size=10, anchor="start", bold=True)
        elif side == "r":
            s.text(cx + rad + 4, cy + 4, lab, size=10, anchor="start", bold=True)
        elif side == "l":
            s.text(cx - rad - 4, cy + 4, lab, size=10, anchor="end", bold=True)
        else:
            s.text(cx + rad, cy - rad - 6, lab, size=10, anchor="end", bold=True)
    cx, cy, rr = pos["Coffee"]
    px, py_, pr = pos["Plant drinks"]
    ex, ey, er = pos["Energy drinks"]
    # coffee -> plant drinks: straight up into the bottom of the star
    sx, sy = cx + 6, cy - math.sqrt(rr ** 2 - 36)
    tx, ty = px - 2, py_ + math.sqrt(pr ** 2 - 4) + 1
    s.arrow(sx, sy - 1, tx, ty, color="green", sw=1.6, dash="5 3")
    # coffee -> energy drinks: arc over the star, last stretch straight into the left side of the circle
    ax, ay = cx + rr * 0.75, cy - rr * 0.66
    s.path("M%.1f,%.1f Q%.1f,%.1f %.1f,%.1f L%.1f,%.1f" % (ax, ay - 1, 262, 60, ex - er - 22, ey, ex - er - 1, ey),
           color="green", sw=1.6, dash="5 3", head="end")
    s.text(cx + 2, cy - 48, "cash", size=10, color="green", bold=True, anchor="end")
    # right panel
    RX = 424
    s.text(RX, 34, "How each circle is placed", size=11.5, bold=True, anchor="start")
    s.text(RX, 52, "relative share = our sales / largest rival", size=10, anchor="start")
    s.text(RX, 66, "growth = the market's, a year", size=10, anchor="start")
    s.text(RX, 80, "circle area = our sales", size=10, anchor="start")
    hy = 102
    for x, t, a in [(RX, "Business", "start"), (520, "Sales", "middle"), (556, "Rival", "middle"), (592, "RS", "middle"), (624, "g", "middle")]:
        s.text(x, hy, t, size=10, bold=True, color="muted", anchor=a)
    s.line(RX, hy + 5, 636, hy + 5, color="line")
    for i, (name, sales, g, rival, rs, _) in enumerate(BCG):
        y = hy + 22 + i * 19
        s.text(RX, y, name, size=10, anchor="start")
        s.text(520, y, "%d" % sales, size=10)
        s.text(556, y, "%d" % rival, size=10)
        s.text(592, y, rs, size=10, bold=True)
        s.text(624, y, "%d%%" % g, size=10)
    s.text(RX, 222, "If we lead, rival = the second largest.", size=9.5, color="muted", italic=True, anchor="start")
    s.box(RX, 236, 208, 74, "Coffee's cash funds plant drinks (star) and one question mark, energy drinks. Iced tea gets no new money; soups: harvest or sell.",
          tone="green", size=10.5)
    return s.render()


def mini_bcg():
    s = Svg(200, 110, "Small BCG grid: star, question mark, cash cow and dog, with an arrow of cash from the cow to the question mark.")
    q = [(34, 4, "★ Star", "blue"), (118, 4, "? Question", "orange"), (34, 54, "€ Cow", "green"), (118, 54, "✕ Dog", "red")]
    for x, y, t, c in q:
        s.box(x, y, 74, 38, t, tone=c, size=10, bold=True, rx=5, pad=2)
    s.path("M98,53 L98,48 L150,48 L150,43", color="green", sw=1.4, dash="3 2", head="end")
    s.vtext(16, 48, "growth", size=9.5, color="muted")
    s.text(113, 106, "← relative share", size=9.5, color="muted")
    return s.render()


# ------------------------------------------------------------------ 4.6 McKinsey / GE
GE = [  # name, competitive position score, attractiveness score, market size €m, our share
    ("Coffee", 4.2, 2.9, 600, 0.20, "t"),
    ("Plant drinks", 3.9, 4.1, 300, 0.15, "r"),
    ("Energy drinks", 1.95, 3.85, 400, 0.05, "tr"),
    ("Iced tea", 2.8, 2.2, 250, 0.12, "l"),
    ("Soups", 2.1, 1.7, 150, 0.10, "r"),
]


def fig_ge():
    s = Svg(640, 366, "McKinsey/GE matrix for Grupo Alba: nine cells coloured in three zones, circles sized by market size with a slice for our share, and the weighted scoring of energy drinks.")
    X0, Y0, CWD, CHT = 80, 30, 100, 90
    zt = {0: "green_s", 1: "green_s", 2: "orange_s", 3: "red_s", 4: "red_s"}
    for r in range(3):
        for c in range(3):
            s.rect(X0 + c * CWD, Y0 + r * CHT, CWD, CHT, fill=zt[r + c], stroke="white", rx=0, sw=2)
    for i, t in enumerate(["High", "Medium", "Low"]):
        s.text(X0 - 6, Y0 + i * CHT + CHT / 2 + 4, t, size=10.5, color="muted", anchor="end")
    for i, t in enumerate(["Strong", "Medium", "Weak"]):
        s.text(X0 + i * CWD + CWD / 2, Y0 + 3 * CHT + 16, t, size=10.5, color="muted")
    s.text(X0 + 150, Y0 + 3 * CHT + 36, "Competitive position (posición competitiva)", size=10.5, bold=True)
    s.vtext(22, Y0 + 135, "Industry attractiveness (atractivo)", size=10.5)

    def gx(p):
        return X0 + (5 - p) / 4 * 300

    def gy(a):
        return Y0 + (5 - a) / 4 * 270

    for name, p, a, m, sh, side in GE:
        cx, cy, rad = gx(p), gy(a), 1.05 * math.sqrt(m)
        s.circle(cx, cy, rad, fill="white", stroke=C["blue"], sw=1.4)
        s.path(wedge(cx, cy, rad, sh), color="blue", fill="blue", sw=1)
        lab = name
        if side == "t":  # above the circle, inside its own cell
            s.text(cx, cy - rad - 8, lab, size=10, bold=True)
        elif side == "tr":
            s.text(X0 + 2 * CWD + 4, cy - rad - 8, lab, size=10, anchor="start", bold=True)
        elif side == "r":
            s.text(cx + rad + 4, cy + 4, lab, size=10, anchor="start", bold=True)
        else:
            s.text(cx - rad - 4, cy + 4, lab, size=10, anchor="end", bold=True)
    s.legend(X0, 358, [("green", "invest and grow"), ("orange", "selective"), ("red", "harvest or divest")], size=10)
    # scoring panel
    RX = 404
    s.text(RX, 22, "Scoring energy drinks (weight × score 1–5)", size=11, bold=True, anchor="start")
    s.text(RX, 42, "Industry attractiveness", size=10.5, bold=True, color="blue", anchor="start")
    rows_a = [("Market size", "0.20 × 4", "0.80"), ("Market growth", "0.30 × 5", "1.50"), ("Margins", "0.20 × 4", "0.80"),
              ("Rivalry (5 = mild)", "0.15 × 2", "0.30"), ("Entry barriers", "0.15 × 3", "0.45")]
    y = 58
    for f, w, v in rows_a:
        s.text(RX, y, f, size=10, anchor="start")
        s.text(580, y, w, size=10, anchor="end", color="muted")
        s.text(630, y, v, size=10, anchor="end")
        y += 15
    s.line(RX, y - 9, 630, y - 9, color="line")
    s.text(RX, y + 4, "Total 3.85 → high", size=10.5, bold=True, color="blue", anchor="start")
    y += 30
    s.text(RX, y, "Competitive position", size=10.5, bold=True, color="orange", anchor="start")
    y += 16
    rows_p = [("Relative share", "0.30 × 1", "0.30"), ("Brand", "0.25 × 2", "0.50"), ("Distribution", "0.25 × 3", "0.75"),
              ("Cost position", "0.20 × 2", "0.40")]
    for f, w, v in rows_p:
        s.text(RX, y, f, size=10, anchor="start")
        s.text(580, y, w, size=10, anchor="end", color="muted")
        s.text(630, y, v, size=10, anchor="end")
        y += 15
    s.line(RX, y - 9, 630, y - 9, color="line")
    s.text(RX, y + 4, "Total 1.95 → weak", size=10.5, bold=True, color="orange", anchor="start")
    s.box(RX, y + 16, 226, 44, "High × weak: invest selectively (a partner, a niche) or exit", tone="orange", size=10.5)
    s.text(RX, y + 76, "circle = market size; dark slice = our share", size=9.5, color="muted", italic=True, anchor="start")
    return s.render()


def mini_ge():
    s = Svg(200, 110, "Small three-by-three grid coloured green, amber and red along the diagonals, with the three strategies.")
    zt = {0: "green_s", 1: "green_s", 2: "orange_s", 3: "red_s", 4: "red_s"}
    zs = {0: "green", 1: "green", 2: "orange", 3: "red", 4: "red"}
    for r in range(3):
        for c in range(3):
            s.rect(28 + c * 30, 6 + r * 30, 28, 28, fill=zt[r + c], stroke=zs[r + c], rx=3, sw=1)
    s.vtext(16, 50, "attractiveness", size=9, color="muted")
    s.text(72, 106, "position", size=9, color="muted")
    for i, (c, t) in enumerate([("green", "invest, grow"), ("orange", "selective"), ("red", "harvest, exit")]):
        y = 22 + i * 30
        s.rect(122, y - 9, 11, 11, fill=c + "_s", stroke=c, rx=2)
        s.text(138, y, t, size=9.5, anchor="start", color=c, bold=True)
    return s.render()


# ------------------------------------------------------------------ 4.7 ADL
ZONES = [  # rows: dominant, strong, favourable, weak, marginal; cols: embryonic, growth, maturity, ageing
    [1, 1, 1, 1],
    [1, 1, 1, 2],
    [1, 1, 2, 2],
    [2, 2, 2, 3],
    [2, 3, 3, 3],
]


def fig_adl():
    s = Svg(640, 352, "Arthur D. Little matrix: industry maturity in four stages against five competitive positions, cells coloured by zone, with Grupo Alba's businesses plotted and the zone strategies on the right.")
    X0, Y0, CW, CH = 120, 44, 80, 50
    fills = {1: "green_s", 2: "orange_s", 3: "red_s"}
    for r in range(5):
        for c in range(4):
            s.rect(X0 + c * CW, Y0 + r * CH, CW, CH, fill=fills[ZONES[r][c]], stroke="white", rx=0, sw=2)
    rows = [("Dominant", "dominante"), ("Strong", "fuerte"), ("Favourable", "favorable"), ("Weak", "débil"), ("Marginal", "marginal")]
    for i, (t, es) in enumerate(rows):
        y = Y0 + i * CH + CH / 2
        s.text(X0 - 6, y - 1, t, size=10.5, anchor="end")
        s.text(X0 - 6, y + 12, "(%s)" % es, size=9.5, color="muted", anchor="end")
    cols = [("Embryonic", "nuevo"), ("Growth", "crecimiento"), ("Maturity", "madurez"), ("Ageing", "declive")]
    for i, (t, es) in enumerate(cols):
        x = X0 + i * CW + CW / 2
        s.text(x, Y0 + 5 * CH + 15, t, size=10.5)
        s.text(x, Y0 + 5 * CH + 28, "(%s)" % es, size=9.5, color="muted")
    s.text(X0 + 160, Y0 + 5 * CH + 48, "Industry maturity (madurez del sector)", size=10.5, bold=True)
    s.vtext(26, Y0 + 125, "Competitive position", size=10.5)
    s.arrow(X0 + 4 * CW, 26, X0, 26, color="green", sw=1.4)
    s.text(X0 + 160, 18, "industry risk (riesgo sectorial) rises", size=10, color="green", bold=True)
    s.arrow(X0 + 4 * CW + 12, Y0, X0 + 4 * CW + 12, Y0 + 5 * CH, color="green", sw=1.4)
    s.vtext(X0 + 4 * CW + 24, Y0 + 125, "competitive risk rises", size=10, color="green")
    s.text(X0 + CW / 2, Y0 + CH / 2 + 4, "Zone I", size=11, bold=True, color="green")
    s.text(X0 + 2.5 * CW, Y0 + 3 * CH + CH / 2 + 4, "Zone II", size=11, bold=True, color="orange")
    s.text(X0 + 2.5 * CW, Y0 + 4 * CH + CH / 2 + 4, "Zone III", size=11, bold=True, color="red")
    biz = [("Coffee", 2, 1, 120), ("Plant", 1, 1, 45), ("Energy", 1, 3, 20), ("Iced tea", 2, 2, 30), ("Soups", 3, 4, 15)]
    for name, c, r, sales in biz:
        rad = 1.5 * math.sqrt(sales)
        cx = X0 + c * CW + 22
        cy = Y0 + r * CH + CH / 2
        s.circle(cx, cy, rad, fill=C["blue"], stroke=C["blue"], sw=1)
        s.text(cx + rad + 3, cy + 4, name, size=10, anchor="start", bold=True)
    RX, RW = 480, 150
    zones = [("Zone I: natural development", "invest to grow with the market or hold the lead and generate cash", "green"),
             ("Zone II: selective development", "improve the position, find a niche or prove the business is viable", "orange"),
             ("Zone III: withdrawal", "harvest the cash, sell or close", "red")]
    for i, (t, b, c) in enumerate(zones):
        s.box(RX, 40 + i * 86, RW, 76, b, title=t, tone=c, size=10, title_size=10.5)
    s.text(RX + RW / 2, 306, "circle area = sales", size=9.5, color="muted", italic=True)
    return s.render()


def mini_adl():
    s = Svg(200, 110, "Industry life-cycle curve split into four stages, with three dots marked zone I, II and III.")
    s.path("M8,84 C40,82 52,30 90,24 C122,20 140,26 160,40 C172,48 182,58 192,66", color="blue", sw=2)
    for x in (50, 100, 150):
        s.line(x, 14, x, 88, color="line", dash="3 3")
    for x, t in [(29, "new"), (75, "growth"), (125, "mature"), (172, "decline")]:
        s.text(x, 102, t, size=9, color="muted")
    for x, y, t, tone in [(72, 40, "I", "solid_green"), (124, 26, "II", "solid_orange"), (176, 59, "III", "solid_red")]:
        s.circle(x, y, 9, tone=tone, text=t, size=9, bold=True)
    s.text(8, 12, "maturity × position", size=9.5, color="fg", bold=True, anchor="start")
    return s.render()


# ------------------------------------------------------------------ backup slides
def fig_swot_termo():
    """4.1.1 backup: Termoibérica's SWOT with a case number per item and two crossings."""
    s = Svg(640, 348, "Termoibérica SWOT: strengths and weaknesses on the left, threats and opportunities on the right, each with a number "
                      "from the case; in the middle the ST crossing (defend Iberia on service) and the WO crossing (fix service in Chile).")
    s.text(105, 18, "Inside: what it controls", size=10.5, bold=True, color="muted")
    s.text(320, 18, "Crossing = a strategy", size=10.5, bold=True, color="muted")
    s.text(535, 18, "Outside: what it does not", size=10.5, bold=True, color="muted")
    s.box(10, 30, 190, 120, "23% of the Iberian market\n1,400 certified installers\n9.8% operating margin, above the European average",
          title="Strengths (fortalezas)", tone="blue", size=10, title_size=11)
    s.box(10, 170, 190, 120, "9.9% of sales abroad (plan: 18%)\n12-week lead time to Chile\ndecisions centralised in Paterna",
          title="Weaknesses (debilidades)", tone="orange", size=10, title_size=11)
    s.box(440, 30, 190, 120, "Asian rivals 20% cheaper in Iberia\nand 35% cheaper in Mexico", title="Threats (amenazas)", tone="red",
          size=10, title_size=11)
    s.box(440, 170, 190, 120, "EU renovation subsidies\nenergy-efficiency rules in Chile", title="Opportunities (oportunidades)",
          tone="green", size=10, title_size=11)
    s.box(236, 50, 168, 80, "defend Iberia on service and certified installation, not on price", title="ST: defensive", tone="white",
          size=10, title_size=11)
    s.box(236, 190, 168, 80, "spare parts in Santiago and certified local installers turn Chile's rules into sales", title="WO: reorientation",
          tone="white", size=10, title_size=11)
    for y in (90, 230):
        s.arrow(201, y, 235, y, color="muted", sw=1.4)
        s.arrow(405, y, 439, y, color="muted", sw=1.4)
    s.box(10, 300, 620, 42, "**The other two crossings.** SO: use the installer model to capture subsidised renovation demand. "
                            "WT: in Mexico, where cost pressure is extreme and the product does not fit, refocus the range or exit.",
          tone="grey", size=10.5)
    return s.render()


VC_COST = [("Inbound logistics", 40, 35), ("Operations", 150, 120), ("Outbound logistics", 60, 40), ("Marketing and sales", 50, 50),
           ("Service", 10, 10), ("Support activities", 40, 45)]


def fig_cost_gap():
    """4.2.1 backup: cost per table by activity against the benchmark rival, at the same price."""
    s = Svg(640, 332, "Cost per table by value-chain activity for Mesa Viva and its rival, both selling at 400 euros: Mesa Viva 350 against 300; "
                      "the 50-euro gap is 30 in operations, 20 in outbound logistics, 5 in inbound and minus 5 in support.")
    X, k, y0, rh = 140, 1.6, 40, 34
    s.text(10, 18, "Cost per table (€); both sell at €400", size=11, bold=True, anchor="start")
    s.legend(236, 18, [("orange", "Mesa Viva"), ("blue", "benchmark rival")], size=10)
    s.text(466, 18, "Gap", size=10.5, bold=True, color="muted", anchor="end")
    for i, (act, us, rv) in enumerate(VC_COST):
        y = y0 + i * rh
        s.text(X - 8, y + 15, act, size=10.5, bold=True, anchor="end")
        for j, (v, c) in enumerate([(us, "orange"), (rv, "blue")]):
            yy = y + 2 + j * 13
            s.rect(X, yy, k * v, 11, fill=c, stroke=c, rx=2, opacity=0.85)
            s.text(X + k * v + 5, yy + 9.5, "%d" % v, size=10, bold=True, anchor="start")
        g = us - rv
        s.text(466, y + 16, ("+€%d" % g) if g > 0 else ("−€%d" % -g if g < 0 else "0"), size=11, bold=True,
               color="red" if g > 0 else ("green" if g < 0 else "muted"), anchor="end")
    s.line(X, y0 - 4, X, y0 + 6 * rh - 6, color="muted", sw=1.2)
    s.box(484, 34, 146, 202, "operations €30 (60%)\noutbound €20 (40%)\ninbound €5\nsupport −€5: the rival spends a little more here",
          title="Where the €50 gap is", tone="orange", size=10.5, title_size=11)
    s.box(10, 248, 620, 74, "Mesa Viva: 40 + 150 + 60 + 50 + 10 + 40 = €350 → margin 400 − 350 = **€50 (12.5%)**. Rival: 35 + 120 + 40 + 50 + 10 "
                            "+ 45 = €300 → margin **€100 (25%)**. Fix operations (OEE, layout) and outbound (flat-pack, routes), not "
                            "“costs everywhere”: closing both gaps doubles the margin.", tone="green", size=10.5)
    return s.render()


VRIO_TERMO = [
    ("Paterna plant", "rivals have plants too", ["y", "n", "", ""], "Competitive parity", "grey"),
    ("Heat-pump efficiency", "Japanese and Chinese groups can match it in a few product cycles", ["y", "y", "n", ""], "Temporary advantage", "orange"),
    ("1,400 certified installers", "built since 1987: trust and a points programme", ["y", "y", "y", "y"], "Sustained advantage (in Iberia)", "green"),
    ("Climas del Norte (€11m)", "a developer network, but the product and the decisions do not fit", ["y", "y", "y", "n"], "Unused advantage", "purple"),
]


def fig_vrio_termo():
    """4.3.1 backup: the VRIO ladder run on four Termoibérica resources."""
    s = Svg(640, 304, "VRIO table for four Termoibérica resources: the Paterna plant gives parity, product efficiency a temporary advantage, "
                      "the 1,400 installers a sustained advantage in Iberia and the Mexican distributor an unused advantage.")
    cols = [("V", 255), ("R", 305), ("I", 355), ("O", 405)]
    s.text(10, 26, "Resource (Termoibérica)", size=10.5, bold=True, color="muted", anchor="start")
    for t, x in cols:
        s.text(x, 26, t, size=12, bold=True, color="blue")
    s.text(535, 26, "Outcome", size=10.5, bold=True, color="muted")
    for i, (r, d, marks, out, tone) in enumerate(VRIO_TERMO):
        y = 38 + i * 60
        s.box(10, y, 220, 52, d, title=r, tone="white", size=10, title_size=10.5, align="start")
        for (t, x), m in zip(cols, marks):
            if m == "y":
                s.circle(x, y + 26, 11, tone="solid_green", text="✓", size=11, bold=True)
            elif m == "n":
                s.circle(x, y + 26, 11, tone="solid_red", text="✕", size=11, bold=True)
            else:
                s.text(x, y + 30, "–", size=12, color="line")
        s.box(440, y + 6, 190, 40, out, tone=tone, size=10.5, bold=True)
    s.text(320, 292, "Stop at the first ✕: it names the outcome. Abroad the network hardly exists (35, 22 and 0 installers).",
           size=10.5, color="fg")
    return s.render()


def fig_fullprice_calc():
    """4.4.1 backup: revenue from 600 of list value at 60%, 70% and 80% sold at full price."""
    s = Svg(640, 340, "Stacked bars of revenue from 600 million euros of list value: 504 million at 60% full price, 528 at 70% and 552 at "
                      "80%; the gap to the best is 48 million a year and the 70% target is worth 24 million.")
    base, k, bw = 292, 0.45, 84
    s.line(30, base - 600 * k, 400, base - 600 * k, color="muted", sw=1.2, dash="5 3")
    s.text(400, base - 600 * k - 6, "list value €600m", size=10, color="muted", anchor="end", italic=True)
    scen = [("today", "60% full price", 0.6, None), ("target", "70% full price", 0.7, "+24"), ("best in group", "80% full price", 0.8, "+48")]
    for i, (t, sub, fp, gain) in enumerate(scen):
        x = 50 + i * 120
        full, mark = 600 * fp, 600 * (1 - fp) * 0.6
        s.rect(x, base - full * k, bw, full * k, fill="blue", stroke="blue", rx=2, opacity=0.85)
        s.rect(x, base - (full + mark) * k, bw, mark * k, fill="orange", stroke="orange", rx=2, opacity=0.85)
        s.text(x + bw / 2, base - full * k / 2, "%.0f" % full, size=10.5, bold=True, color="#ffffff", valign="middle")
        s.text(x + bw / 2, base - full * k - mark * k / 2, "%.0f" % mark, size=10.5, bold=True, color="#ffffff", valign="middle")
        s.text(x + bw / 2, base - (full + mark) * k - 6, "€%.0fm" % (full + mark) + (" (%s)" % gain if gain else ""), size=10.5,
               bold=True, color="green" if gain else "fg")
        s.text(x + bw / 2, base + 14, t, size=10.5, bold=True)
        s.text(x + bw / 2, base + 27, sub, size=10, color="muted")
    s.line(30, base, 400, base, color="muted")
    s.legend(30, 334, [("blue", "sold at full price"), ("orange", "sold at 40% off")], size=10)
    s.box(424, 40, 206, 132, "600 × (0.6 + 0.4 × 0.6) = **504**\n600 × (0.7 + 0.3 × 0.6) = **528**\n600 × (0.8 + 0.2 × 0.6) = **552**",
          title="Revenue = list value × (full-price share + rest × 0.6)", tone="white", size=10.5, title_size=10.5)
    s.box(424, 184, 206, 116, "gap to the best: 552 − 504 = **€48m** a year. Target 70% by 2028: 528 − 504 = **€24m** = 600 × 0.10 × 0.40",
          title="What the gap is worth", tone="orange", size=10.5, title_size=11)
    return s.render()


BCG_TOOLS = [("Power tools", 200, 4, "200 / 150 = 1.33", "Cash cow", "green"),
             ("Garden robots", 30, 25, "30 / 20 = 1.5 (we lead)", "Star", "blue"),
             ("Hand tools", 60, 1, "60 / 180 = 0.33", "Dog", "red"),
             ("Smart sensors", 10, 30, "10 / 40 = 0.25", "Question mark", "orange")]


def fig_bcg_tools():
    """4.5.1 backup: relative share and box worked for each business of a tools group."""
    s = Svg(640, 300, "Calculation table for a tools group: power tools relative share 1.33 and growth 4% (cash cow), garden robots 1.5 and 25% "
                      "(star), hand tools 0.33 and 1% (dog), smart sensors 0.25 and 30% (question mark); a small BCG grid shows the result.")
    hy = 24
    for x, t, a in [(10, "Business", "start"), (150, "Sales €m", "middle"), (204, "Growth", "middle"), (250, "RS = sales / largest rival", "start"),
                    (388, "Box", "start")]:
        s.text(x, hy, t, size=10, bold=True, color="muted", anchor=a)
    s.line(10, hy + 6, 478, hy + 6, color="line")
    for i, (n, sales, g, rs, box, tone) in enumerate(BCG_TOOLS):
        y = 56 + i * 40
        s.text(10, y, n, size=10.5, bold=True, anchor="start")
        s.text(150, y, "%d" % sales, size=10.5)
        s.text(204, y, "%d%%" % g, size=10.5, bold=g > 10, color="fg")
        s.text(250, y, rs, size=10.5, anchor="start")
        s.pill(388, y - 13, box, tone=tone, size=10)
    s.text(10, 210, "Cut-offs: growth above 10% is high; relative share above 1 means we lead.", size=10, color="muted", italic=True, anchor="start")
    gx, gy, cw, ch = 500, 30, 64, 74
    cells = [("Star", "garden robots", "blue"), ("Question mark", "smart sensors", "orange"), ("Cash cow", "power tools", "green"), ("Dog", "hand tools", "red")]
    for j, (t, b, tone) in enumerate(cells):
        s.box(gx + (j % 2) * (cw + 4), gy + (j // 2) * (ch + 4), cw, ch, b, title=t, tone=tone, size=9.5, title_size=10, pad=4)
    s.vtext(gx - 10, gy + ch + 2, "market growth →", size=9.5, color="muted", bold=False)
    s.text(gx + cw + 2, gy + 2 * ch + 20, "high ← relative share → low", size=9.5, color="muted")
    s.box(10, 226, 620, 66, "Power tools are 200 / 300 = **67%** of sales: they fund the group. Cash goes first to garden robots, to keep the lead "
                            "while the market grows 25%; then to smart sensors only with a credible path to leadership (a partner or an "
                            "acquisition), otherwise exit. Hand tools: harvest or sell.", tone="green", size=10.5)
    return s.render()


GE_COFFEE = {"a": [("size", 0.20, 4), ("growth", 0.30, 2), ("margins", 0.20, 3), ("rivalry", 0.15, 3), ("barriers", 0.15, 3)],
             "p": [("relative share", 0.30, 5), ("brand", 0.25, 4), ("distribution", 0.25, 4), ("cost", 0.20, 3.5)]}


def fig_ge_coffee():
    """4.6.1 backup: coffee's attractiveness and position built factor by factor."""
    s = Svg(640, 300, "Two stacked bars on a 1 to 5 scale: coffee's industry attractiveness adds to 2.9 (medium) and its competitive position "
                      "to 4.2 (strong); the GE verdict is to invest selectively to hold the lead.")
    X, k = 150, 90
    rows = [("a", "Attractiveness", 36, "blue", ["low", "medium", "high"]), ("p", "Position", 132, "orange", ["weak", "medium", "strong"])]
    for key, name, y, tone, bands in rows:
        for b, (lo, hi) in zip(bands, [(0, 7 / 3), (7 / 3, 11 / 3), (11 / 3, 5)]):
            s.text(X + k * (lo + hi) / 2, y - 6, b, size=10, color="muted")
        s.rect(X, y, k * 5, 26, fill="grey", stroke="light", rx=3)
        for cut in (7 / 3, 11 / 3):
            s.line(X + k * cut, y - 4, X + k * cut, y + 30, color="muted", sw=1.1, dash="3 3")
        s.text(X - 10, y + 17, name, size=11, bold=True, color=tone, anchor="end")
        x, tot = X, 0
        for i, (f, w, sc) in enumerate(GE_COFFEE[key]):
            v = w * sc
            s.rect(x, y + 3, k * v, 20, fill=C[tone] if i % 2 == 0 else C[tone + "_s"], stroke=C[tone], rx=2, sw=1)
            s.text(x + k * v / 2, y + 13, "%.2f" % v, size=9.5, bold=True, color="#ffffff" if i % 2 == 0 else C["fg"], valign="middle")
            x += k * v
            tot += v
        s.text(x + 6, y + 17, "= %.1f" % tot, size=11, bold=True, color=tone, anchor="start")
        s.text(10, y + 50, " + ".join("%s %.2f × %g" % (f, w, sc) for f, w, sc in GE_COFFEE[key]) + " = **%.1f**" % tot, size=10.5,
               anchor="start")
    s.box(10, 206, 306, 86, "medium attractiveness (2.9) × strong position (4.2): the green zone next to the top-left corner. Invest "
                            "selectively to hold the lead and keep costs down.", title="GE verdict", tone="green", size=10.5, title_size=11)
    s.box(326, 206, 304, 86, "relative share 2.0, market growth 4%. GE agrees coffee is strong, but medium attractiveness earns a "
                             "maintenance budget, not a growth one; its cash goes to plant drinks.", title="BCG said: cash cow", tone="blue",
          size=10.5, title_size=11)
    return s.render()


def _lc_y(x):
    """Industry sales curve for the life-cycle backup slide (a bell peaking in maturity)."""
    return 205 - 140 * math.exp(-((x - 380) / 150) ** 2)


def fig_adl_lifecycle():
    """4.7.1 backup: three businesses of an energy-equipment group on the life cycle, each with its ADL zone."""
    s = Svg(640, 304, "Industry life-cycle curve in four stages with three businesses: hydrogen electrolysers in the embryonic stage with a weak "
                      "position (zone II), heat pumps in growth with a favourable position (zone I), gas boilers in ageing with a strong "
                      "position (zone II, edge of zone I).")
    for x in (175, 320, 465):
        s.line(x, 30, x, 212, color="line", dash="4 3")
    for x, t in [(102, "Embryonic (nuevo)"), (247, "Growth (crecimiento)"), (392, "Maturity (madurez)"), (537, "Ageing (declive)")]:
        s.text(x, 228, t, size=10.5, bold=True, color="muted")
    s.path("M" + " L".join("%.1f,%.1f" % (x, _lc_y(x)) for x in range(30, 612, 6)), color="blue", sw=2.2)
    s.text(392, 52, "industry sales", size=10, color="blue", italic=True)
    # each label sits on the open side of the curve, clear of the stage dividers
    dots = [(110, "1", "weak", 0, -36, "middle"), (262, "2", "favourable", -14, -19, "end"), (545, "3", "strong", 15, -23, "start")]
    for x, n, pos, dx, dy, anc in dots:
        y = _lc_y(x)
        s.circle(x, y, 10, tone="solid_dark", text=n, size=10, bold=True)
        s.text(x + dx, y + dy, "position:\n" + pos, size=10, bold=True, color="fg", anchor=anc)
    cards = [("1. Hydrogen electrolysers", "embryonic × weak → **zone II**: prove it with a partner or a pilot and a deadline", "orange"),
             ("2. Heat pumps", "growth × favourable → **zone I**: invest to grow with the market and reach strong", "green"),
             ("3. Gas boilers", "ageing × strong → **zone II**, edge of I: cash, maintenance only, plan the exit", "orange")]
    for i, (t, b, tone) in enumerate(cards):
        s.box(10 + i * 210, 238, 200, 60, b, title=t, tone=tone, size=10, title_size=10.5)
    return s.render()


# ------------------------------------------------------------------ chapters
CHAPTERS = [
    dict(
        title="SWOT and the cross-SWOT",
        lead="The SWOT sums up the analysis in four boxes; crossing the boxes is what turns a list into strategic options.",
        mini=mini_swot(),
        gl="S and W are inside, O and T outside; crossing them gives four postures: attack, defend, reorient, survive.",
        steps=[dict(
            id="u4-swot",
            title="From four lists to four strategies: Inditex's cross-SWOT",
            kp="A <b>SWOT</b> (DAFO) sets the company's internal <b>strengths</b> (fortalezas) and <b>weaknesses</b> (debilidades) next to the "
               "external <b>opportunities</b> (oportunidades) and <b>threats</b> (amenazas). On its own it is a diagnosis. The <b>cross-SWOT</b> "
               "(DAFO cruzado) crosses each inside box with each outside box and gives four kinds of strategy: offensive (SO), defensive (ST), "
               "reorientation (WO) and survival (WT).",
            ft="Cross-SWOT for Inditex: four crossed strategies",
            side=["Rows are inside (what the firm controls), columns outside; each cell uses its row to answer its column.",
                  "O and T come from PESTEL (3.2.1) and the five forces (3.3.1); S and W from the value chain (4.2.1) and VRIO (4.3.1)."],
            figs=[dict(t="Termoibérica's SWOT: one case number per item", fig=fig_swot_termo(),
                       cap="Termoibérica, the class case: each SWOT item with its number from the exhibits, and two of the four crossings "
                           "(worked example 4 below).",
                       side=["Every item carries a number from the case; a SWOT line without one earns no points.",
                             "The arrows show two crossings: a strength used against a threat (ST), a weakness fixed to seize an opportunity (WO).",
                             "The weaknesses abroad (lead time, no installers) are what the 7S (10.2.1) and the BSC (10.7.1) later fix."])],
            fig=fig_swot(),
            cap="A cross-SWOT for Inditex built from public facts. Rows are inside (what the company controls), columns are outside (what it does "
                "not); each cell is a strategy that uses its row to answer its column.",
            how=[
                "Build it from the analysis you have already done: opportunities and threats come from PESTEL and the five forces (Unit 3); strengths "
                "and weaknesses from the value chain, VRIO and the numbers (this unit and Unit 5). A strength only counts if it is <b>relative to "
                "rivals</b>: “good designers” is not a strength if every chain has them; “new designs reach the stores in weeks, while most rivals "
                "need months” is.",
                "Then cross. <b>SO</b> uses a strength to seize an opportunity (Inditex's fast, controlled chain lets it test resale and online with "
                "little stock risk); <b>ST</b> uses a strength to blunt a threat; <b>WO</b> fixes a weakness so the company can seize an opportunity; "
                "<b>WT</b> limits the damage where a weakness meets a threat. The slides say the same in one line: build on strengths, work on "
                "weaknesses, seize opportunities and protect the company from threats.",
                "In the exam, give each item a number from the case and keep three or four items per box. Termoibérica: S = 23% of the Iberian market "
                "and 1,400 certified installers; W = only 9.9% of sales abroad and 12-week lead times to Chile; O = EU subsidies for renovation; "
                "T = Asian rivals 20% cheaper. One crossing (ST): use the installer network, which an importer does not have, to defend Iberia on "
                "service rather than on price.",
                "Know its limits, because the course asks about them: it is a good starting point but not an action plan; a strength need not give an "
                "advantage (test it with VRIO, 4.3.1); its view of the outside is narrow; it is a snapshot of a target that keeps moving; and it "
                "pushes strategy along a single dimension.",
            ],
            trap="Do not put external facts in the internal boxes or the reverse: “the market grows 12% a year” is an opportunity, never a strength, even "
                 "if the company benefits from it; “we hold a 23% share” is a strength, not an opportunity.",
            more='<div class="tbl"><table><thead><tr><th>Crossing</th><th>Course name</th><th>Logic</th><th>Typical move</th></tr></thead><tbody>'
                 "<tr><td>S × O</td><td>Offensive (ofensiva)</td><td>Use what we do well where the market opens</td><td>Expand, launch, enter a new segment</td></tr>"
                 "<tr><td>S × T</td><td>Defensive (defensiva)</td><td>Use what we do well to blunt a threat</td><td>Differentiate, lock in customers, defend share</td></tr>"
                 "<tr><td>W × O</td><td>Reorientation (reorientación)</td><td>Fix a weakness to be able to seize an opportunity</td><td>Alliance, acquisition of a capability, training</td></tr>"
                 "<tr><td>W × T</td><td>Survival (supervivencia)</td><td>Where we are weak and the threat hits</td><td>Cut exposure, restructure, exit a segment</td></tr>"
                 "</tbody></table></div>",
            sm=["S and W are inside and relative to rivals; O and T are outside and come from PESTEL and the five forces.",
                "Cross them: SO offensive, ST defensive, WO reorientation, WT survival; every item with a case number.",
                "Limits: not an action plan, static, narrow outside; a strength still needs the VRIO test."],
            rule="List with numbers, then cross: a SWOT without crossings is only a diagnosis.",
        )],
    ),
    dict(
        title="Porter's value chain",
        lead="Split the company into the activities that create value and find where the margin is made or lost.",
        mini=mini_value_chain(),
        gl="Five primary and four support activities; the margin is what buyers pay minus the cost of all nine.",
        steps=[dict(
            id="u4-value-chain",
            title="Nine activities and their links: Inditex's quick-response chain",
            kp="The <b>value chain</b> (cadena de valor) splits the company into <b>five primary activities</b> (inbound logistics, operations, outbound "
               "logistics, marketing and sales, service) and <b>four support activities</b> (procurement, technology development, human resource "
               "management, firm infrastructure). Value is what buyers are willing to pay; the <b>margin</b> is that value minus the cost of all the "
               "activities. Advantage often lives in the <b>links</b> (interrelaciones) between activities, and with suppliers' and customers' chains.",
            ft="Inditex's value chain: nine activities and the key link",
            side=["Support activities span the whole chain on top; primary activities flow left to right towards the margin.",
                  "The dashed arrow is the link from store sales back to production: advantage often sits in links, not boxes (6.2.1).",
                  "Bottom: the same chain in four steps from your framework; OEE measures the production step (5.6.1)."],
            figs=[dict(t="The calculation: Mesa Viva's cost gap by activity", fig=fig_cost_gap(),
                       cap="Mesa Viva, a fictional furniture maker (worked example 5 below): cost per table by activity against its benchmark rival.",
                       side=["Orange = Mesa Viva, blue = the rival, activity by activity; the right column is the gap in € per table.",
                             "Same price, so the whole margin gap is cost: €50 a table, 60% of it in operations.",
                             "Cost by activity is how a cost leader finds its sources (6.2.1); the rival's figures are a benchmark (4.4.1)."])],
            fig=fig_value_chain(),
            cap="Porter's value chain filled in for Inditex. The dashed arrow is the key link: store sales flow back to design and the chain makes and "
                "ships what sells within weeks. Bottom: the same chain in your consulting framework.",
            how=[
                "Use it to answer “where does the company create (or lose) value?”. Go activity by activity and ask two things: what does it cost "
                "compared with rivals, and does it raise what the customer will pay? Inditex is the course example: making a large share of garments "
                "close to Spain costs more per unit than sourcing in Asia, but short runs and twice-weekly deliveries mean more is sold at full price "
                "and less ends in markdowns. The extra cost in operations buys margin in marketing and sales.",
                "The links matter more than the boxes. Store managers report what sells, design reacts, nearby workshops make small batches and central "
                "hubs in Spain ship to every store. Each activity alone could be copied; the coordination of all of them is what rivals find hard "
                "(see VRIO, 4.3.1). The chain also reaches outside the firm: the supplier's chain feeds yours, and yours feeds the customer's.",
                "Your consulting framework has the same chain in four steps: demand, procurement, production and distribution. Use whichever fits the "
                "case, but add numbers: the share of cost per activity, lead time, stock turns or OEE in a plant (5.6.1). Example answer: "
                "“Termoibérica's chain is strong in Iberia (service through 1,400 installers) but breaks in outbound logistics abroad: 12 weeks to "
                "Chile against 2 at home, and no spare parts in the country”.",
            ],
            trap="Do not mix the two groups. Training staff is HR (support), not service; baggage handling at an airline is a primary activity "
                 "(operations), while the buy-or-lease decision on aircraft is procurement and lobbying is firm infrastructure. The course quiz asks exactly this.",
            more='<div class="tbl"><table><thead><tr><th>Activity</th><th>What it covers</th><th>Question to ask in the case</th></tr></thead><tbody>'
                 "<tr><td>Inbound logistics</td><td>Receiving, storing and moving inputs; inventory control</td><td>Are inputs available on time and at what stock cost?</td></tr>"
                 "<tr><td>Operations</td><td>Turning inputs into the product: production, assembly, testing, packaging</td><td>Cost per unit, OEE, quality, flexibility</td></tr>"
                 "<tr><td>Outbound logistics</td><td>Storing and delivering the product; order processing</td><td>Lead time, service level, delivery cost</td></tr>"
                 "<tr><td>Marketing and sales</td><td>Advertising, pricing, sales force, channels</td><td>Does it raise willingness to pay or volume?</td></tr>"
                 "<tr><td>Service</td><td>Installation, repair, training, spare parts</td><td>Claims, repeat purchase, reputation</td></tr>"
                 "<tr><td>Procurement</td><td>How inputs are bought; supplier relations</td><td>Purchase cost, dependence on one supplier</td></tr>"
                 "<tr><td>Technology development</td><td>R&amp;D, process and product innovation, IT</td><td>Speed and quality of innovation</td></tr>"
                 "<tr><td>Human resources</td><td>Hiring, training, pay and retention</td><td>Turnover, skills, incentives aligned with the strategy</td></tr>"
                 "<tr><td>Firm infrastructure</td><td>Planning, finance, IT, management, relations with stakeholders</td><td>Does the centre coordinate the chain?</td></tr>"
                 "</tbody></table></div>",
            sm=["Five primary (inbound, operations, outbound, marketing and sales, service) and four support (procurement, technology, HR, infrastructure).",
                "For each activity: cost against rivals and effect on willingness to pay; the advantage is usually in the links.",
                "Inditex: nearby production + twice-weekly deliveries + store feedback = fewer markdowns, more full-price sales."],
            rule="Margin = value to the buyer minus the cost of all nine activities; look for the link rivals cannot copy.",
        )],
    ),
    dict(
        title="Resources, capabilities and the VRIO test",
        lead="The resource-based view asks what the company has that rivals cannot get or copy; VRIO is the test.",
        mini=mini_vrio(),
        gl="Valuable, rare, hard to imitate, organised: the first ‘no’ tells you how long the advantage lasts.",
        steps=[dict(
            id="u4-vrio",
            title="From resources to a sustained advantage",
            kp="The <b>resource-based view</b> (RBV, visión basada en los recursos) says advantage comes from <b>tangible resources</b> (plant, cash, "
               "patents, systems), <b>intangible resources</b> (people's know-how, innovation, brand and reputation) and <b>capabilities</b> "
               "(capacidades organizativas): the skill of combining them. A resource gives a <b>sustained</b> advantage only if it is <b>valuable, rare, "
               "hard to imitate and not substitutable</b> (VRIN, in the slides) and the firm is <b>organised</b> to exploit it (the O of VRIO, in the study sheet).",
            ft="The VRIO ladder: four questions, five outcomes",
            side=["Go down the green spine while the answer is yes; the first red “no” names the outcome in the middle column.",
                  "Only the bottom box reaches a sustained advantage: Inditex's quick-response system, a capability rather than one asset.",
                  "The O (organised) is what the 7S checks: structure, systems and incentives (10.2.1)."],
            ft2="From resources to capabilities, protected by inimitability",
            side2=["Left: tangible and intangible resources; the blue box is the capability that combines them.",
                   "Right: the four reasons rivals cannot copy it; any one of them makes the advantage last.",
                   "Causal ambiguity is also why copying a benchmark's result rarely works (4.4.1)."],
            figs=[dict(t="VRIO applied: four Termoibérica resources", fig=fig_vrio_termo(),
                       cap="The VRIO test run on four Termoibérica resources from the class case (worked example 3 below).",
                       side=["Read each row left to right and stop at the first ✕: it names the outcome in the last column.",
                             "Only the installer network passes all four, and only in Iberia: 35, 22 and 0 installers abroad.",
                             "An unused advantage is an implementation problem: structure and decisions, not resources (10.3.1)."])],
            fig=fig_vrio(),
            cap="The VRIO ladder: ask the questions in order and stop at the first “no”. Examples from fashion retail; the last row is Inditex's quick-response system.",
            fig2=fig2_vrio(),
            cap2="Resources become an advantage when the firm combines them into a capability, and the advantage lasts when one of the four sources of inimitability protects it.",
            how=[
                "Test <b>one resource at a time</b> and name the outcome. Not valuable: competitive disadvantage (a cost with no benefit). Valuable but "
                "common: parity. Valuable and rare but easy to copy: temporary advantage. Valuable, rare and hard to imitate: sustained advantage, "
                "provided the organisation exploits it; if it does not, the advantage is unused.",
                "Inditex: RFID tags and an online store are valuable but every large chain has them (parity). Its quick-response system (design, nearby "
                "production, central hubs, stores that order twice a week) has run for decades. It is valuable (more sales at full price), rare, and "
                "hard to imitate through <b>path dependence</b> (built over time), <b>causal ambiguity</b> (rivals cannot tell which piece makes it "
                "work) and <b>social complexity</b> (trust between designers, workshops and store managers).",
                "In the exam, a table works well: resource, V, R, I, O, outcome, evidence. Termoibérica: the network of 1,400 certified installers is "
                "V, R, I (path dependence: built since 1987) and O (the points programme), so it is a sustained advantage in Iberia; abroad there are "
                "35, 22 and 0 installers, so the advantage does not travel. The Mexican distributor bought for €11m is valuable and rare, but the "
                "company is not organised to exploit it (the catalogue does not fit the market): an unused advantage.",
            ],
            trap="A capability is not a resource. The course quiz on Gillette combining several technologies to lead the razor market wants "
                 "“organisational capabilities”, not tangible or intangible resources. And “hard to imitate” is not the same as “patented”: patents expire "
                 "and can be invented around.",
            more='<div class="tbl"><table><thead><tr><th>Valuable?</th><th>Rare?</th><th>Hard to imitate?</th><th>No substitutes?</th><th>Implication</th></tr></thead><tbody>'
                 "<tr><td>No</td><td>No</td><td>No</td><td>No</td><td>Competitive disadvantage</td></tr>"
                 "<tr><td>Yes</td><td>No</td><td>No</td><td>No</td><td>Competitive parity</td></tr>"
                 "<tr><td>Yes</td><td>Yes</td><td>No</td><td>No</td><td>Temporary competitive advantage</td></tr>"
                 "<tr><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Sustained competitive advantage</td></tr>"
                 "</tbody></table></div><p>The course table (adapted from Barney, 1991) uses VRIN; the study sheet adds the O: a VRIN resource the "
                 "organisation does not exploit gives an unused advantage.</p>",
            sm=["Resources are tangible or intangible; capabilities combine them.",
                "VRIO in order: not V = disadvantage; V only = parity; V+R = temporary; V+R+I = sustained (if organised).",
                "Inimitability: physical uniqueness, path dependence, causal ambiguity, social complexity."],
            rule="One resource at a time; the first “no” names the outcome.",
        )],
    ),
    dict(
        title="Benchmarking against the best",
        lead="Measure a process against whoever does it best, inside or outside the industry, and turn the gap into a target.",
        mini=mini_benchmarking(),
        gl="Pick the KPI, find the best, value the gap in €, learn how they do it, adapt; never just copy.",
        steps=[dict(
            id="u4-benchmarking",
            title="Measuring the gap and turning it into money",
            kp="<b>Benchmarking</b> compares a company's process or result with a reference point (the “bench mark”): the best rival, the best unit "
               "inside the group, or the best firm in another industry at the same function. The aim is to match or beat the competitors' strengths. "
               "It is <b>not imitation or plagiarism</b>: you learn how the result is achieved and adapt it to your own chain.",
            ft="Benchmarking: five steps and a gap valued in euros",
            side=["Left: the five steps, with step 3 (measure the gap) highlighted; the dashed arrow says the loop repeats.",
                  "Right: four KPIs against the best of the strategic group (3.5.1); each gap becomes a target in the BSC (10.7.1)."],
            figs=[dict(t="The calculation: what the full-price gap is worth", fig=fig_fullprice_calc(),
                       cap="Moda Norte (fictional): revenue from €600m of list value at three full-price rates; the 70% target is the BSC "
                           "goal in the text.",
                       side=["Each bar is revenue from €600m of list value: blue sold at full price, orange at 40% off.",
                             "Revenue = 600 × (full-price share + rest × 0.6): each 10 points of full-price sales is worth €24m.",
                             "Lead time drives the gap: stock committed 20 weeks ahead misses demand more often (value chain links, 4.2.1)."])],
            fig=fig_benchmarking(),
            cap="Left: the five steps. Right: Moda Norte, a fictional mid-market fashion chain, against the best chain in its strategic group "
                "(fictional data); the gap in full-price sales is worth €48m of revenue a year.",
            how=[
                "Choose a KPI that matters for the strategy and can be compared: lead time, share of sales at full price, cost per unit, stock turns, "
                "claims per 100 units. Then pick the reference: a direct rival (competitive benchmarking), the best plant or country in your own group "
                "(internal) or a firm from another industry that is the best at that function (functional).",
                "Put the gap in money. Moda Norte has €600m of list value; it sells 60% at full price and the rest at 40% off, so revenue = "
                "600 × (0.6 + 0.4 × 0.6) = €504m. At the benchmark's 80%: 600 × (0.8 + 0.2 × 0.6) = €552m. The 20-point gap costs €48m a year, "
                "almost all of it margin. Lead time explains it: a chain that commits its stock 20 weeks ahead guesses wrong more often than one that "
                "needs 4.",
                "The slides list how a company gets the information: paying for it, through a merger or acquisition, through an alliance with mutual "
                "exchange, by hiring key people from the other firm or by hiring advisers who know it. In a case, benchmarking justifies a target in "
                "the Balanced Scorecard (Unit 10): “cut lead time from 20 to 8 weeks by 2028 and raise full-price sales to 70%”, which is worth "
                "600 × 0.10 × 0.40 = €24m a year.",
            ],
            trap="Benchmarking is not copying the leader's product or brand: the slides stress that it is neither imitation nor plagiarism. Copying a "
                 "result without the system that produces it rarely works (causal ambiguity, 4.3.1).",
            sm=["Steps: choose the KPI → find the best (rival, internal, other industry) → measure the gap → learn how → adapt and set targets.",
                "Always value the gap in €: Moda Norte's 20 points of full-price sales = €48m of revenue a year.",
                "Benchmarking is learning, not imitation or plagiarism."],
            rule="A benchmark is only useful once the gap has a number and a target date.",
        )],
    ),
    dict(
        title="The BCG growth-share matrix",
        lead="Place each business by market growth and relative share to decide where the group's cash comes from and where it goes.",
        mini=mini_bcg(),
        gl="Growth cut-off 10%, relative share cut-off 1: cows fund stars and chosen question marks; dogs are harvested or sold.",
        steps=[dict(
            id="u4-bcg",
            title="Plotting a portfolio: relative share, growth and cash",
            kp="The <b>BCG matrix</b> (matriz crecimiento-cuota de mercado) places each business on <b>market growth</b> (cut-off around 10% a year) "
               "and <b>relative market share</b> (our sales divided by the largest rival's; cut-off 1, on a log scale). Four boxes: <b>stars</b> "
               "(estrellas), <b>question marks</b> (dilemas), <b>cash cows</b> (vacas lecheras) and <b>dogs</b> (perros or pesos muertos). Circle "
               "size shows each business's weight in group sales.",
            ft="BCG matrix: Grupo Alba's five businesses and the cash",
            side=["Circle area = sales; position = relative share (log scale, high on the left) and market growth. Dashed lines are the cut-offs 1 and 10%.",
                  "Green arrows are cash: from the cow to the star and to one chosen question mark.",
                  "A business moves through the boxes as its industry ages (6.6.1): question mark, star, cow, dog."],
            figs=[dict(t="The calculation: placing a tools group on the BCG", fig=fig_bcg_tools(),
                       cap="A fictional tools group (worked example 1 below): the calculation that places each business, and where the cash goes.",
                       side=["Compute the relative share first (our sales / largest rival, or / the second if we lead), then read the box.",
                             "Power tools are 67% of sales: the cow funds the group, so its health matters most.",
                             "A question mark needs a path to lead: build it, ally or buy (7.4.1)."])],
            fig=fig_bcg(),
            cap="Grupo Alba, a fictional food and drinks group. Circle area is proportional to sales; the green arrows show the cash the cow "
                "releases to the businesses that need it.",
            how=[
                "Calculate before you plot. Growth = (sales<sub>t+1</sub> − sales<sub>t</sub>) / sales<sub>t</sub> of the <b>market</b>, not of the "
                "company. Relative share = our sales / sales of the largest rival; if we are the leader, divide by the second. Coffee: 120 / 60 = 2.0 "
                "(we sell twice the next brand) in a market growing 4%: cash cow. Energy drinks: 20 / 60 = 0.33 in a market growing 16%: question mark.",
                "Then read the cash. Cash cows (strong share, slow market) generate more cash than they need; stars roughly finance themselves; question "
                "marks consume cash and the group must choose which ones to back; dogs neither generate nor absorb much and are candidates to harvest "
                "or sell. Grupo Alba: coffee's cash pushes plant drinks (a star) and backs one question mark, energy drinks; iced tea (growth 11%, just "
                "over the line) and soups (a dog) get no new money.",
                "Link it to the life cycle: a business usually enters as a question mark, becomes a star in the growth stage, a cow in maturity and a "
                "dog in decline. The course's Inditex exercise for 2015 puts Bershka as a star, Zara and Stradivarius as cash cows, Massimo Dutti, "
                "Oysho and Zara Home as question marks, and Uterqüe and Pull&amp;Bear as dogs; the group later folded Uterqüe into Massimo Dutti, "
                "which is what the matrix suggests for a dog.",
                "In the exam, show the table (business, sales, market growth, largest rival, relative share, box), the plot, and end with the cash "
                "decision: which business funds which, and which is sold. Add the limits, the slides ask for them: only two variables, a high share "
                "does not guarantee profit, the cut-offs are arbitrary and the picture is static.",
            ],
            trap="Relative share is not market share: a 15% share is a relative share of 1.5 if the next rival has 10%. And the growth axis is the "
                 "market's growth, not the company's own sales growth.",
            more='<div class="tbl"><table><thead><tr><th>Box</th><th>Market growth</th><th>Relative share</th><th>Cash</th><th>Strategy</th></tr></thead><tbody>'
                 "<tr><td>Star</td><td>High (&gt;10%)</td><td>High (&gt;1)</td><td>Roughly balanced</td><td>Invest to keep the lead until the market matures</td></tr>"
                 "<tr><td>Question mark</td><td>High</td><td>Low (&lt;1)</td><td>Consumes cash</td><td>Choose: invest to become a star, or exit</td></tr>"
                 "<tr><td>Cash cow</td><td>Low</td><td>High</td><td>Generates cash</td><td>Hold, keep costs low, release the cash to other businesses</td></tr>"
                 "<tr><td>Dog</td><td>Low</td><td>Low</td><td>Neither generates nor absorbs much</td><td>Harvest, find a profitable niche, or sell</td></tr>"
                 "</tbody></table></div>",
            sm=["Market growth (cut-off 10%) × relative share = our sales / largest rival (cut-off 1, log scale).",
                "Cows fund stars and chosen question marks; dogs are harvested or sold.",
                "Show the calculation per business and end with the cash decision."],
            rule="Relative share = our sales / largest rival; the growth is the market's.",
        )],
    ),
    dict(
        title="The McKinsey/GE matrix",
        lead="A nine-cell matrix that replaces growth and share with weighted scores for industry attractiveness and competitive position.",
        mini=mini_ge(),
        gl="Nine cells, three zones: invest and grow, selective, harvest or divest; each axis is a weighted score.",
        steps=[dict(
            id="u4-ge",
            title="Weighted scores, nine cells and three zones",
            kp="The <b>McKinsey/GE matrix</b> (pantalla de negocios) crosses <b>industry attractiveness</b> (atractivo de la industria: size, growth, "
               "margins, rivalry, entry costs, risk) with <b>competitive position</b> (posición competitiva: relative share, brand, quality, costs, "
               "distribution). Each axis is a <b>weighted score</b> split into high, medium and low, giving nine cells in three zones: invest to grow, "
               "selective investment, harvest or divest. Circles show the size of each market and a slice shows our share of it.",
            ft="McKinsey/GE matrix: Grupo Alba with weighted scores",
            side=["Circle area = market size, dark slice = our share; green cells invest, amber select, red harvest or divest.",
                  "Right: the weighted scores that put energy drinks in the high-attractiveness, weak-position cell.",
                  "Attractiveness reuses the five-forces drivers (3.3.1) and the market's size and growth (3.6.1)."],
            figs=[dict(t="The calculation: coffee's two weighted scores", fig=fig_ge_coffee(),
                       cap="Grupo Alba's coffee business scored on both GE axes (worked example 2 below).",
                       side=["Each bar adds weight × score, factor by factor, on a 1–5 scale; dashed lines are the cut-offs between bands.",
                             "Coffee lands at medium attractiveness (2.9) and a strong position (4.2): invest selectively to hold.",
                             "Compare with BCG (4.5.1): same strong share, but GE adds margins and rivalry to the market side."])],
            fig=fig_ge(),
            cap="Grupo Alba's businesses on the GE matrix: circle area = market size, dark slice = our share. Right: the scoring that places energy "
                "drinks in the high-attractiveness, weak-position cell.",
            how=[
                "Build each axis in four moves: choose four to six factors, weight them (weights add up to 1), score each from 1 to 5 and add. Energy "
                "drinks: attractiveness = 0.20 × 4 + 0.30 × 5 + 0.20 × 4 + 0.15 × 2 + 0.15 × 3 = 3.85 (high); position = 0.30 × 1 + 0.25 × 2 + "
                "0.25 × 3 + 0.20 × 2 = 1.95 (weak). High attractiveness with a weak position falls in the middle zone: invest selectively to build "
                "(a partner, a niche) or exit.",
                "GE is richer than BCG because each axis has several criteria, and it can change the verdict. Iced tea grows 11% (a question mark in "
                "BCG), but supermarket buyers squeeze its margins and rivalry is intense, so its attractiveness scores 2.2, low. With a medium position "
                "it lands in the harvest zone. Growth is not the same as attractiveness.",
                "The course shows Inditex's brands in 2010: Zara alone in the high-attractiveness, strong-position cell, most other chains around the "
                "centre, and Oysho and Uterqüe in the bottom row. The slides number the positions from 1 (very strong: main investments) through 2 "
                "(attractive: more selective investment) and 3 (slightly favourable: specific development moves) to 4 (weak: plan to exit in the "
                "medium term and harvest past investment in the short term).",
                "In the exam, show the factors, weights and scores; the marker wants to see that the cell comes from criteria, not from opinion. "
                "Then say what each zone means for the budget, as with BCG.",
            ],
            trap="The scores are subjective: two analysts can place the same business in different cells. Say which factors and weights you used, "
                 "and keep the axes apart (attractiveness is external, position is internal).",
            more='<div class="tbl"><table><thead><tr><th>Competitive position (internal)</th><th>Industry attractiveness (external)</th></tr></thead><tbody>'
                 "<tr><td>Relative market share, company image, product quality</td><td>Margin, growth rate, size</td></tr>"
                 "<tr><td>Economies of scale, experience curve, production systems</td><td>Risk, entry costs, state of competition</td></tr>"
                 "<tr><td>Distribution, sales teams, technical service, delivery speed</td><td>Demand elasticity, purchase frequency, raw materials</td></tr>"
                 "<tr><td></td><td>Innovation potential, social attractiveness</td></tr>"
                 "</tbody></table></div>",
            sm=["Attractiveness (external) × competitive position (internal), each a weighted score from 1 to 5.",
                "Three zones: invest and grow, selective, harvest or divest; circle = market size, slice = our share.",
                "Richer than BCG: growth alone does not make a market attractive (iced tea)."],
            rule="Weights × scores on each axis; the cell is a result, not an opinion.",
        )],
    ),
    dict(
        title="The Arthur D. Little matrix",
        lead="Crosses the industry's life-cycle stage with five levels of competitive position to read the risk and the strategy each business can afford.",
        mini=mini_adl(),
        gl="Four stages of maturity × five positions; zone I develops naturally, zone II selectively, zone III withdraws.",
        steps=[dict(
            id="u4-adl",
            title="Industry maturity, competitive position and risk",
            kp="The <b>ADL matrix</b> (matriz estratégica orgánica, Arthur D. Little) crosses the <b>maturity of the industry</b> (embryonic, growth, "
               "maturity, ageing) with the business's <b>competitive position</b> on five levels (dominant, strong, favourable, weak, marginal). "
               "Maturity is inversely related to <b>industry risk</b> (riesgo sectorial) and position to <b>competitive risk</b> (riesgo competitivo). "
               "The cells fall in three zones: natural development, selective development and withdrawal.",
            ft="ADL matrix: industry maturity × competitive position",
            side=["Columns = the industry's life-cycle stage, rows = position; the cell colour gives the zone and its strategy on the right.",
                  "Industry risk is highest in embryonic industries; competitive risk is highest for marginal positions.",
                  "The stages are those of the industry life cycle (6.6.1)."],
            figs=[dict(t="ADL applied: three businesses on the life cycle", fig=fig_adl_lifecycle(),
                       cap="An energy-equipment group (worked example 6 below): three businesses on the industry life cycle, each with its ADL zone.",
                       side=["Each dot is a business at its industry's stage; its card gives the position, the zone and the strategy.",
                             "One group can hold several zones: the boilers' cash funds the heat pumps and the electrolyser pilot.",
                             "For a business in decline, the decline matrix (6.6.1) chooses between harvesting and a quick exit."])],
            fig=fig_adl(),
            cap="Grupo Alba's businesses on the ADL matrix (circle area = sales): coffee, plant drinks, energy drinks, iced tea and soups. Industry "
                "risk falls as the industry matures; competitive risk falls as the position improves.",
            how=[
                "Place the industry first, with life-cycle evidence (Unit 6): growth rate, number of rivals, how standard the product is, price "
                "competition. Then rate the position on five levels. Plant drinks (growth, strong) is in zone I: invest to grow with the market. Coffee "
                "(maturity, strong) is also zone I: hold the lead and generate cash. Energy drinks (growth, weak) is zone II: develop selectively (a "
                "niche or a partner) or prove it can reach a favourable position. Soups (ageing, marginal) is zone III: harvest or exit.",
                "Read the risk on both axes: an embryonic industry is risky because the rules can still change; a marginal position is risky because "
                "any rival's move hurts. A business with a weak position in an embryonic industry carries both risks: it needs a clear test with a "
                "deadline before more money goes in.",
                "ADL shares with GE the multi-criteria, subjective “position” axis, but measures maturity more objectively; the price is that industry "
                "attractiveness shrinks to one variable. Use it when the case talks about life cycles (a new technology, a declining format): “energy "
                "drinks are in the growth stage with a weak position, zone II: invest only if the partnership lifts our share above 10% within two "
                "years, otherwise exit”.",
            ],
            trap="Do not confuse ADL's horizontal axis with market growth (BCG): it is the stage of the industry's life cycle. And a mature industry "
                 "carries <b>low</b> industry risk, not high: the rules are known and change slowly.",
            more='<div class="tbl"><table><thead><tr><th>Matrix</th><th>External axis</th><th>Internal axis</th><th>Best for</th><th>Main limit</th></tr></thead><tbody>'
                 "<tr><td>BCG</td><td>Market growth</td><td>Relative market share</td><td>Cash flows between businesses</td><td>Two variables only; share is not profit</td></tr>"
                 "<tr><td>McKinsey/GE</td><td>Industry attractiveness (weighted)</td><td>Competitive position (weighted)</td><td>Prioritising investment with several criteria</td><td>Subjective weights and scores</td></tr>"
                 "<tr><td>ADL</td><td>Industry maturity (4 stages)</td><td>Competitive position (5 levels)</td><td>Strategy and risk by life-cycle stage</td><td>Attractiveness reduced to maturity</td></tr>"
                 "</tbody></table></div><p>All three are simple, intuitive and popular, but only indicative: two dimensions, a static picture, and they "
                 "can lead to wrong decisions if read mechanically.</p>",
            sm=["Industry maturity (4 stages) × competitive position (5 levels).",
                "Zone I natural development, zone II selective development, zone III withdrawal.",
                "Maturity lowers industry risk; a better position lowers competitive risk."],
            rule="Stage of the industry × strength of the position = the risk the business can afford.",
        )],
    ),
]

EXS = [
    ("A tools group has four businesses. Power tools: sales €200m, market growth 4%, largest rival €150m. Garden robots: €30m, market growth 25%, "
     "we lead and the second sells €20m. Hand tools: €60m, growth 1%, leader €180m. Smart sensors: €10m, growth 30%, leader €40m. Place them in "
     "the BCG and say where the cash should go.",
     "<p>Relative shares: power tools 200 / 150 = <b>1.33</b> (growth 4%) → <b>cash cow</b>; garden robots 30 / 20 = <b>1.5</b> (25%) → "
     "<b>star</b>; hand tools 60 / 180 = <b>0.33</b> (1%) → <b>dog</b>; smart sensors 10 / 40 = <b>0.25</b> (30%) → <b>question mark</b>.</p>"
     "<p>Power tools are 200 / 300 = 67% of sales: they fund the group. Their cash goes first to garden robots, to keep the lead while the market "
     "grows, and then to smart sensors only if there is a credible path to leadership (for example a partner or an acquisition); otherwise exit. "
     "Hand tools: harvest (minimum investment) or sell.</p>"),
    ("Grupo Alba scores its coffee business. Attractiveness: size 0.20 × 4, growth 0.30 × 2, margins 0.20 × 3, rivalry 0.15 × 3, entry barriers "
     "0.15 × 3. Position: relative share 0.30 × 5, brand 0.25 × 4, distribution 0.25 × 4, cost 0.20 × 3.5. Where is it in the GE matrix and what "
     "does that mean?",
     "<p>Attractiveness = 0.8 + 0.6 + 0.6 + 0.45 + 0.45 = <b>2.9</b> (medium). Position = 1.5 + 1.0 + 1.0 + 0.7 = <b>4.2</b> (strong).</p>"
     "<p>Medium attractiveness × strong position = the green zone next to the top-left corner: <b>invest selectively to hold and grow</b> the "
     "lead, keep costs down and use the cash it generates for plant drinks. Note that BCG called it a cash cow; GE agrees that it is strong, but "
     "its medium attractiveness says it deserves maintenance investment, not a growth budget.</p>"),
    ("Run the VRIO test on four Termoibérica resources: (a) the Paterna plant; (b) the efficiency of its heat pumps for the Mediterranean "
     "climate; (c) the network of 1,400 certified installers; (d) Climas del Norte, the Mexican distributor it bought for €11m.",
     "<p>(a) Plant: valuable, but rivals have plants too → <b>parity</b>.</p>"
     "<p>(b) Product efficiency: valuable and rare in Iberia today, but Japanese and Chinese groups can match it in a few product cycles → "
     "<b>temporary advantage</b>.</p>"
     "<p>(c) Installer network: valuable (92% of sales go through installers and distributors), rare, hard to imitate (path dependence since 1987 "
     "and social complexity: trust and a points programme) and organised → <b>sustained advantage</b> in Iberia. Abroad it hardly exists "
     "(35, 22 and 0 installers).</p>"
     "<p>(d) Climas del Norte: valuable and rare (a network of developers), but the company is not organised to exploit it: a product that does "
     "not fit and decisions taken in Paterna → <b>unused advantage</b>.</p>"),
    ("Build a cross-SWOT for Termoibérica with one strategy per cell, using the case data.",
     "<p><b>S</b>: 23% Iberian share, 1,400 installers, 9.8% margin above the European average. <b>W</b>: 9.9% of sales abroad (plan 18%), "
     "12-week lead time to Chile, centralised decisions. <b>O</b>: EU renovation subsidies, energy-efficiency rules in Chile. <b>T</b>: Asian "
     "rivals 20% cheaper in Iberia and 35% cheaper in Mexico.</p>"
     "<p><b>SO</b>: use the installer model to capture subsidised renovation demand in Iberia and Chile's efficiency programmes. <b>ST</b>: "
     "defend Iberia on service and certified installation, not on price. <b>WO</b>: stock spare parts in Santiago and certify local installers so "
     "Chile's regulation becomes an opportunity. <b>WT</b>: where cost pressure is extreme and the product does not fit (Mexico), cut exposure: "
     "refocus the range or exit.</p>"),
    ("Mesa Viva (fictional) sells a table at €400. Cost per table by activity: inbound €40, operations €150, outbound €60, marketing and sales €50, "
     "service €10, support activities €40. Its benchmark rival, at the same price: inbound €35, operations €120, outbound €40, marketing and sales "
     "€50, service €10, support €45. Where is the gap and what would you do?",
     "<p>Mesa Viva's cost = 40 + 150 + 60 + 50 + 10 + 40 = €350 → margin €50 (12.5%). Rival = 35 + 120 + 40 + 50 + 10 + 45 = €300 → margin €100 (25%).</p>"
     "<p>Gap €50: operations €30 (60%), outbound logistics €20 (40%), inbound €5, support −€5. The answer is not “cut costs everywhere”: focus on "
     "operations (plant efficiency, OEE, layout) and outbound (flat-pack, route planning). Closing both gaps doubles the margin to 25%; spending "
     "a little more on support, as the rival does, may be part of how it gets there.</p>"),
    ("Place three businesses of an energy-equipment group in the ADL matrix and give each a strategy: (a) hydrogen electrolysers, embryonic "
     "industry, weak position; (b) gas boilers, ageing industry, strong position; (c) heat pumps, growth industry, favourable position.",
     "<p>(a) Embryonic × weak → <b>zone II</b>: selective development; prove viability with a partner or a pilot and a deadline, since it carries "
     "both industry and competitive risk.</p>"
     "<p>(b) Ageing × strong → <b>zone II</b>, edge of zone I: generate cash, invest only in maintenance, prepare the exit as regulation "
     "phases boilers out.</p>"
     "<p>(c) Growth × favourable → <b>zone I</b>: natural development; invest to grow with the market and move up to a strong position, funded "
     "by the boilers' cash.</p>"),
]
