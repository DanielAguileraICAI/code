"""Unit 2: purpose and starting point: mission, stakeholders and lean startup (module 1, El Bulli)."""
import math
from svg import Svg, C

N = 2
TITLE = "Purpose and starting point: mission, stakeholders and lean startup"
SHORT = "Purpose and stakeholders"

INTRO = [
    "Module 1 opens the strategy process at the top: what the company is for (mission, vision, values and purpose), what it wants to "
    "achieve (objectives) and whom it must answer to (stakeholders). It also covers how new businesses are born and tested: the Lean "
    "Startup method, innovation and the Business Model Canvas. The class case is <b>El Bulli</b>, the restaurant named the best in the "
    "world five times that still closed as a restaurant in 2011.",
    "The El Bulli questions frame the whole course: <i>where are we now?</i> (why is it the best, what are its challenges), <i>where do we "
    "want to go?</i> (what could it become) and <i>how do we get there?</i> This unit answers the second question and sets the yardstick "
    "for the rest: every strategy you recommend later must serve the mission, respect the key stakeholders and hit the objectives.",
    "In the exam it gives you the opening question of many cases (“Is the mission well formulated?”, “Are the objectives SMART?”, “Who "
    "are the key stakeholders and how should they be managed?”) and the vocabulary for startup cases (MVP, pivot, Lean Canvas).",
]

KEYWORDS = [
    ("Mission (misión)", "why the company exists today: what it does, for whom and on what advantage."),
    ("Vision (visión)", "the inspiring picture of the future the company wants to reach; long term and broad."),
    ("Values (valores)", "the few unbreakable principles that guide behaviour and shape the culture."),
    ("Purpose (propósito)", "the contribution beyond profit that gives the organisation its meaning."),
    ("SMART objectives and OKRs (objetivos SMART y OKR)", "targets that are specific, measurable, achievable, relevant and time-bound; "
     "an OKR pairs one qualitative objective with 2–5 measurable key results."),
    ("Stakeholders (grupos de interés)", "groups with their own goals who affect or are affected by the company; ranked by power, legitimacy and urgency."),
    ("Value creation (creación de valor)", "willingness to pay minus cost; for shareholders, profit above the cost of the capital used."),
    ("MVP (producto mínimo viable)", "the cheapest product that yields validated learning; the core of the build–measure–learn loop."),
]

SM_BIG = dict(
    title="The starting point of a case: four checks",
    sm=[
        "<b>Mission</b>: does it say what, for whom and on what advantage? Does what the company does in the case serve it?",
        "<b>Objectives</b>: run the SMART check and <b>compute</b> the A with the case numbers.",
        "<b>Stakeholders</b>: classify by power, legitimacy and urgency; say who is definitive and one action for each group.",
        "<b>New business</b>: riskiest hypothesis → MVP that tests it → metric → pivot-or-persevere threshold set beforehand.",
    ],
    rule="Mission sets the direction, objectives make it measurable, stakeholders set the limits.",
)

OK_C, BAD_C = C["green"], C["red"]


# ------------------------------------------------------------------ 2.1 mission, vision, values
def fig_mvv():
    s = Svg(640, 322, "Hierarchy of goals: purpose and vision, mission, values and objectives, from general and long term to specific and "
                      "short term, with IKEA's public statements and the test each level must pass.")
    s.text(115, 18, "Level and its question", size=11, color="muted", bold=True)
    s.text(325, 18, "IKEA, public statements", size=11, color="orange", bold=True)
    s.text(540, 18, "Test in the exam", size=11, color="muted", bold=True)
    rows = [
        ("Purpose and vision", "Why do we matter? Where do we want to be?",
         "“Create a better everyday life for the many people”",
         "Inspiring, long term, meaning beyond profit"),
        ("Mission", "What do we do, for whom, and how do we win?",
         "A wide range of functional, well-designed home furnishings at prices so low that most people can afford them",
         "Names what, for whom and the basis of the advantage"),
        ("Values", "How do we behave?",
         "Togetherness, cost-consciousness, simplicity, renew and improve, lead by example… (8 values)",
         "Few, unbreakable, visible in real decisions"),
        ("Strategic objectives", "What will we measure, by when?",
         "Turn “prices so low” into numbers: price index against rivals, cost per product (illustrative)",
         "SMART, and linked to the mission (2.2.1)"),
    ]
    tones = ["solid_blue", "solid_blue", "purple", "green"]
    for i, (lvl, q, ex, test) in enumerate(rows):
        y = 30 + i * 70
        s.box(40, y, 150, 60, q, title=lvl, tone=tones[i], size=10.5, title_size=11.5)
        s.box(206, y, 238, 60, ex, tone="orange", size=10.5)
        s.box(460, y, 162, 60, test, tone="white", size=10.5)
        s.arrow(191, y + 30, 204, y + 30, color="muted", sw=1.2)
        s.arrow(445, y + 30, 458, y + 30, color="muted", sw=1.2)
    s.line(22, 34, 22, 296, color="blue", sw=1.6)
    s.path("M16,44 L22,32 L28,44", color="blue", sw=1.6)
    s.path("M16,286 L22,298 L28,286", color="blue", sw=1.6)
    s.vtext(12, 165, "specific, short term   ↔   general, long term", size=10, color="blue")
    s.text(331, 314, "Each level makes the one above concrete; values make the mission repeatable.", size=10.5, color="muted", italic=True)
    return s.render()


def mini_mvv():
    s = Svg(200, 110, "Small pyramid of four layers: vision on top, then mission, values and objectives at the base.")
    labels = [("Vision", "solid_blue"), ("Mission", "blue"), ("Values", "purple"), ("Objectives", "green")]
    cx, top, lh = 100, 6, 24.5

    def hw(y):
        return 22 + 68 * (y - top) / (4 * lh)
    for i, (t, tone) in enumerate(labels):
        y1, y2 = top + i * lh + 1, top + (i + 1) * lh - 1
        f, st, tc = {"solid_blue": (C["blue"], C["blue"], "#fff"), "blue": (C["blue_s"], C["blue"], C["fg"]),
                     "purple": (C["purple_s"], C["purple"], C["fg"]), "green": (C["green_s"], C["green"], C["fg"])}[tone]
        s.polygon([(cx - hw(y1), y1), (cx + hw(y1), y1), (cx + hw(y2), y2), (cx - hw(y2), y2)], fill=f, stroke=st)
        s.text(cx, (y1 + y2) / 2, t, size=9.5, color=tc, bold=True, valign="middle")
    return s.render()


# ------------------------------------------------------------------ 2.2 objectives
def fig_objectives():
    s = Svg(640, 340, "Left: SMART check of Termoibérica's target of 30 percent of revenue abroad by 2027; it fails achievability and is "
                      "rewritten. Right: an OKR for Mexico with three key results scored 0.8, 0.5 and 0.9, average 0.73.")
    s.text(165, 16, "SMART check of a case target", size=11.5, bold=True)
    s.box(20, 26, 290, 32, "“30% of revenue outside Iberia by 2027”", tone="orange", size=11.5, bold=True)
    checks = [("S", "Specific", "revenue outside Spain and Portugal", True),
              ("M", "Measurable", "a share of revenue, in %", True),
              ("A", "Achievable", "needs €84m abroad vs €21m today", False),
              ("R", "Relevant", "serves the goal of growing abroad", True),
              ("T", "Time-bound", "deadline: end of 2027", True)]
    for i, (l, name, note, ok) in enumerate(checks):
        y = 64 + i * 38
        if not ok:
            s.rect(20, y, 290, 34, fill="red_s", stroke="red", rx=6)
        s.circle(38, y + 17, 12, tone="solid_blue" if ok else "solid_red", text=l, size=12, bold=True)
        s.text(58, y + 14, name, size=11, bold=True, anchor="start")
        s.text(58, y + 28, note, size=10.5, color="muted", anchor="start")
        s.text(294, y + 23, "✓" if ok else "✗", size=16, color=OK_C if ok else BAD_C, bold=True)
    s.arrow(165, 255, 165, 268, color="fg", sw=1.4)
    s.box(20, 270, 290, 58, "Rewrite: **15% of revenue abroad by end-2028**: 199.8 × 0.15 / 0.85 = €35m, about +30% a year, "
                            "with Mexico at break-even first", tone="green", size=10.5)

    rx = 336
    s.text(478, 16, "OKR for Mexico, scored at quarter end", size=11.5, bold=True)
    s.box(rx, 26, 284, 46, "Win the trust of Mexican installers", title="Objective: qualitative, inspiring", tone="solid_blue", size=11.5, title_size=10.5)
    krs = [("KR1  Certified installers 35 → 200", "reached 167:  132 / 165", 0.8),
           ("KR2  Claims per 100 units 4.8 → 2.0", "reached 3.4:  1.4 / 2.8", 0.5),
           ("KR3  Lead time 6 → 2 weeks", "reached 2.4 weeks:  3.6 / 4", 0.9)]
    for i, (t, r, sc) in enumerate(krs):
        y = 84 + i * 60
        s.rect(rx + 16, y, 268, 52, fill="white", stroke="line", rx=6)
        s.line(rx + 6, 72, rx + 6, y + 26, color="blue", sw=1.3)
        s.arrow(rx + 6, y + 26, rx + 15, y + 26, color="blue", sw=1.3)
        s.text(rx + 24, y + 16, t, size=10.5, bold=True, anchor="start")
        s.rect(rx + 24, y + 23, 190, 11, fill="grey", stroke="light", rx=3)
        col = OK_C if sc >= 0.7 else C["orange"]
        s.rect(rx + 24, y + 23, 190 * sc, 11, fill=col, stroke=col, rx=3, opacity=0.85)
        s.text(rx + 222, y + 33, "%.1f" % sc, size=12, bold=True, anchor="start", color=col)
        s.text(rx + 24, y + 46, r, size=10, color="muted", anchor="start")
    s.box(rx, 268, 284, 60, "KR score = (reached − start) / (target − start). Average (0.8 + 0.5 + 0.9) / 3 = **0.73**: a good stretch; "
                            "1.0 every quarter means the targets are too easy", tone="blue", size=10.5)
    return s.render()


def mini_objectives():
    s = Svg(200, 110, "A target with an arrow in the centre and the five SMART letters listed beside it.")
    for r, tone in [(40, "white"), (28, "blue"), (15, "white"), (6, "solid_blue")]:
        s.circle(48, 56, r, tone=tone)
    s.arrow(110, 12, 54, 52, color="red", sw=1.6)
    for i, (l, w) in enumerate([("S", "specific"), ("M", "measurable"), ("A", "achievable"), ("R", "relevant"), ("T", "time-bound")]):
        y = 16 + i * 20
        s.text(124, y + 4, l, size=10.5, bold=True, color="blue", anchor="start")
        s.text(136, y + 4, w, size=9.5, anchor="start")
    return s.render()


# ------------------------------------------------------------------ 2.3 stakeholders
def _venn_circle(s, cx, cy, r, color):
    s.raw('<circle cx="%s" cy="%s" r="%s" fill="%s" fill-opacity="0.10" stroke="%s" stroke-width="1.5"/>' % (cx, cy, r, C[color], C[color]))


def fig_stakeholders():
    s = Svg(640, 332, "Venn diagram of power, legitimacy and urgency with seven numbered classes, and the list of classes with an El Bulli "
                      "example for each: definitive, dominant, dangerous, dependent, dormant, discretionary and demanding.")
    P, L, U, r = (140, 128), (240, 128), (190, 213), 80
    _venn_circle(s, *P, r, "blue")
    _venn_circle(s, *L, r, "green")
    _venn_circle(s, *U, r, "orange")
    s.text(92, 36, "Power (poder)", size=11.5, bold=True, color="blue")
    s.text(268, 36, "Legitimacy (legitimidad)", size=11.5, bold=True, color="green")
    s.text(190, 310, "Urgency (urgencia)", size=11.5, bold=True, color="orange")
    marks = [(1, 100, 115, "grey"), (2, 280, 115, "grey"), (3, 190, 266, "grey"), (4, 190, 98, "orange"),
             (5, 154, 190, "orange"), (6, 226, 190, "orange"), (7, 190, 152, "solid_green")]
    for n, x, y, tone in marks:
        s.circle(x, y, 11, tone=tone, text=str(n), size=11, bold=True)
    s.text(20, 326, "8 = none of the three: not a stakeholder", size=10, color="muted", anchor="start")

    rx = 360
    groups = [
        ("Definitive (crucial): all three", "green", [(7, "solid_green", "Definitive", "the partner-chefs: they decide what elBulli is")]),
        ("Expectant: two attributes", "orange", [
            (4, "orange", "Dominant (P + L)", "critics and guides: they fill or empty the book"),
            (5, "orange", "Dangerous (P + U)", "rare here; e.g. activists blocking a site"),
            (6, "orange", "Dependent (L + U)", "kitchen team and trainees: need job and learning")]),
        ("Latent: one attribute", "muted", [
            (1, "grey", "Dormant (P)", "imitators worldwide: can copy the dishes"),
            (2, "grey", "Discretionary (L)", "diners: ~2m requests for 8,000 seats a season"),
            (3, "grey", "Demanding (U)", "a would-be diner who calls every day")]),
    ]
    y = 16
    for head, hc, items in groups:
        s.text(rx, y + 4, head, size=11, bold=True, color=hc, anchor="start")
        y += 12
        for n, tone, name, ex in items:
            s.circle(rx + 10, y + 14, 9, tone=tone, text=str(n), size=10, bold=True)
            s.text(rx + 26, y + 11, name, size=10.5, bold=True, anchor="start")
            s.text(rx + 26, y + 25, ex, size=10, color="muted", anchor="start")
            y += 34
        y += 8
    return s.render()


def fig_power_interest():
    s = Svg(640, 300, "Power-interest grid with El Bulli stakeholders placed by scores from 1 to 5, the action for each quadrant, and an "
                      "arrow showing the kitchen team gaining power if it organises.")
    x0, y0, w, h = 62, 14, 280, 236
    hw_, hh = w / 2, h / 2
    quads = [(0, 0, "Keep satisfied", "blue"), (1, 0, "Manage closely", "green"), (0, 1, "Monitor", "grey"), (1, 1, "Keep informed", "orange")]
    for cx, cy, t, tone in quads:
        f, st, _ = {"blue": (C["blue_s"], C["blue"], 0), "green": (C["green_s"], C["green"], 0), "grey": (C["grey"], C["line"], 0),
                    "orange": (C["orange_s"], C["orange"], 0)}[tone]
        s.rect(x0 + cx * hw_, y0 + cy * hh, hw_ - 2, hh - 2, fill=f, stroke=st, rx=6)
        s.text(x0 + cx * hw_ + 8, y0 + cy * hh + 16, t, size=10.5, bold=True, anchor="start", color=st if tone != "grey" else "muted")
    s.arrow(x0, y0 + h + 14, x0 + w, y0 + h + 14, color="muted", sw=1.2)
    s.text(x0 + w / 2, y0 + h + 30, "Interest in the company (1–5)", size=11, bold=True)
    s.arrow(x0 - 16, y0 + h, x0 - 16, y0, color="muted", sw=1.2)
    s.vtext(x0 - 26, y0 + h / 2, "Power over the company (1–5)", size=11)
    pts = [("A", "Partner-chefs", 5, 5), ("B", "Critics and guides", 4, 2.2), ("C", "Corporate clients", 4.6, 1.2),
           ("D", "Kitchen team", 1.8, 4.6), ("E", "Diners", 1.6, 3.6), ("F", "Local community", 1.2, 1.8), ("G", "Imitators", 2.2, 1.4)]

    def pos(pw, it):
        return x0 + (it - 0.5) / 5 * w, y0 + h - (pw - 0.5) / 5 * h
    dx, dy = pos(1.8, 4.6)
    tx, ty = pos(3.9, 4.6)
    s.arrow(dx, dy - 11, tx, ty + 12, color="red", dash="4 3", sw=1.4)
    s.text(dx - 8, dy - 22, "if it organises", size=10, color="red", anchor="end")
    for k, name, pw, it in pts:
        x, y = pos(pw, it)
        s.circle(x, y, 10, tone="solid_dark", text=k, size=10.5, bold=True)
    rx = 372
    s.text(rx, 22, "Stakeholder", size=10.5, bold=True, color="muted", anchor="start")
    s.text(rx + 132, 22, "P", size=10.5, bold=True, color="muted")
    s.text(rx + 152, 22, "I", size=10.5, bold=True, color="muted")
    s.text(rx + 168, 22, "Action", size=10.5, bold=True, color="muted", anchor="start")
    acts = {"A": "manage closely", "B": "keep satisfied", "C": "keep satisfied", "D": "keep informed", "E": "keep informed",
            "F": "monitor", "G": "monitor"}
    for i, (k, name, pw, it) in enumerate(pts):
        y = 32 + i * 30
        s.rect(rx - 4, y, 256, 26, fill="grey" if i % 2 == 0 else "white", stroke="light", rx=4)
        s.circle(rx + 8, y + 13, 8, tone="solid_dark", text=k, size=9.5, bold=True)
        s.text(rx + 22, y + 17, name, size=10, anchor="start")
        s.text(rx + 132, y + 17, "%g" % round(pw), size=10.5, bold=True)
        s.text(rx + 152, y + 17, "%g" % round(it), size=10.5, bold=True)
        s.text(rx + 168, y + 17, acts[k], size=10, anchor="start", color="muted")
    s.box(rx - 4, 248, 256, 44, "Score each group 1–5 on both axes; the quadrant gives the action", tone="blue", size=10.5)
    return s.render()


def mini_stakeholders():
    s = Svg(200, 110, "Three small overlapping circles labelled power, legitimacy and urgency; where all three overlap the stakeholder is definitive.")
    _venn_circle(s, 62, 42, 28, "blue")
    _venn_circle(s, 98, 42, 28, "green")
    _venn_circle(s, 80, 72, 28, "orange")
    s.text(48, 38, "P", size=10.5, bold=True, color="blue")
    s.text(112, 38, "L", size=10.5, bold=True, color="green")
    s.text(80, 92, "U", size=10.5, bold=True, color="orange")
    s.circle(80, 52, 7, tone="solid_green")
    s.arrow(87, 52, 132, 52, color="green", sw=1.2)
    s.text(136, 48, "all three:", size=9.5, anchor="start", color="green", bold=True)
    s.text(136, 60, "definitive", size=9.5, anchor="start", color="green", bold=True)
    return s.render()


# ------------------------------------------------------------------ 2.4 value
def fig_value():
    s = Svg(640, 318, "Left: value stick of a premium coffee: willingness to pay 4.0, price 3.0, cost 1.8, supplier floor 1.2 euros; the "
                      "customer keeps 1.0, the firm 1.2, the supplier 0.6. Right: 12 million of profit against a capital charge of 13.5 "
                      "million gives an economic profit of minus 1.5 million.")
    s.text(160, 16, "Value stick: one premium coffee (illustrative)", size=11.5, bold=True)

    def y(v):
        return 296 - 62 * v
    bx, bw = 150, 54
    segs = [(4.0, 3.0, "blue"), (3.0, 1.8, "green"), (1.8, 1.2, "orange")]
    for top, bot, c in segs:
        s.rect(bx, y(top), bw, y(bot) - y(top), fill=c + "_s", stroke=c, rx=0)
    s.rect(bx, y(1.2), bw, y(0) - y(1.2), fill="grey", stroke="line", rx=0)
    for v, lab in [(4.0, "Willingness to pay"), (3.0, "Price"), (1.8, "Firm's cost"), (1.2, "Supplier's floor")]:
        s.line(bx - 6, y(v), bx + bw, y(v), color="fg", sw=1.2)
        s.text(bx - 10, y(v) + 4, "%s  €%.1f" % (lab, v), size=10.5, anchor="end")
    s.text(bx + bw / 2, y(0.6) + 4, "supplier's\nown cost", size=9.5, color="muted", valign="middle")
    for top, bot, c, lab in [(4.0, 3.0, "blue", "customer keeps €1.0"), (3.0, 1.8, "green", "firm keeps €1.2"), (1.8, 1.2, "orange", "supplier gets €0.6")]:
        s.text(bx + bw + 8, (y(top) + y(bot)) / 2 + 4, lab, size=10, color=c, bold=True, anchor="start")
    s.path("M%d,%d L%d,%d L%d,%d L%d,%d" % (bx + bw + 112, y(4.0), bx + bw + 118, y(4.0), bx + bw + 118, y(1.2), bx + bw + 112, y(1.2)), color="fg", sw=1.3)
    s.text(bx + bw + 126, (y(4.0) + y(1.2)) / 2 - 4, "value", size=10.5, bold=True, anchor="start")
    s.text(bx + bw + 126, (y(4.0) + y(1.2)) / 2 + 10, "created", size=10.5, bold=True, anchor="start")
    s.text(bx + bw + 126, (y(4.0) + y(1.2)) / 2 + 26, "€2.8", size=12, bold=True, anchor="start", color="blue")

    rx = 400
    s.line(rx - 14, 26, rx - 14, 300, color="light")
    s.text(510, 16, "Value for shareholders", size=11.5, bold=True)
    base = 236
    sc = 11.5

    def bar(x, v, c, lab, val):
        s.rect(x, base - v * sc, 52, v * sc, fill=c, stroke=c, rx=3, opacity=0.85)
        s.text(x + 26, base - v * sc - 6, val, size=11, bold=True)
        s.text(x + 26, base + 14, lab, size=10, color="muted")
    bar(rx + 4, 12, C["green"], "profit after tax", "€12m")
    bar(rx + 84, 13.5, C["red"], "capital charge", "€13.5m")
    s.text(rx + 110, base + 27, "9% × €150m", size=10, color="muted")
    s.line(rx - 4, base, rx + 220, base, color="muted")
    s.line(rx + 56, base - 12 * sc, rx + 150, base - 12 * sc, color="fg", dash="3 3")
    s.arrow(rx + 146, base - 13.5 * sc - 1, rx + 146, base - 12 * sc + 1, color="red", sw=1.3, head="both")
    s.text(rx + 152, base - 12.75 * sc + 4, "gap −€1.5m", size=11, bold=True, color="red", anchor="start")
    s.box(rx - 4, 268, 230, 42, "Economic profit = 12 − 0.09 × 150 = **−€1.5m**: profitable on paper, value destroyed", tone="red", size=10.5)
    return s.render()


def fig_fit():
    s = Svg(640, 322, "Firm-industry fit for El Bulli: the industry's customers, competitors and suppliers on the left, the firm's goals, "
                      "resources and structure on the right, joined by fit arrows; the economics did not fit and led to the 2011 change.")
    s.box(20, 10, 214, 30, "The industry: haute cuisine", tone="solid_dark", size=11.5, bold=True)
    s.box(406, 10, 214, 30, "The firm: elBulli", tone="solid_blue", size=11.5, bold=True)
    ind = [("Customers", "gastronomes who travel for a unique meal; about 2m requests for 8,000 seats"),
           ("Competitors", "a handful of avant-garde restaurants chasing the same guides and critics"),
           ("Suppliers", "top local produce and fish; no supplier can hold it to ransom")]
    firm = [("Goals and values", "creativity first; the menu changes every season"),
            ("Resources and capabilities", "the creative team, a Barcelona workshop, the chef's reputation"),
            ("Structure and systems", "open about six months a year; the rest is spent creating")]
    verdict = ["demand far above capacity", "innovation sets the pace", "quality secured"]
    for i in range(3):
        y = 50 + i * 70
        s.box(20, y, 214, 62, ind[i][1], title=ind[i][0], tone="grey", size=10.5, title_size=11)
        s.box(406, y, 214, 62, firm[i][1], title=firm[i][0], tone="blue", size=10.5, title_size=11)
        s.arrow(238, y + 36, 402, y + 36, color="green", sw=1.5, head="both")
        s.text(320, y + 28, "✓ " + verdict[i], size=10, color="green", bold=True)
    s.text(320, 264, "✗ the economics: costs above what the menus brought in", size=10.5, color="red", bold=True)
    s.box(20, 271, 600, 44, "Misfit: the restaurant did not pay its way and lived off books, talks and consulting. 2011: it closes as a "
                            "restaurant and becomes a creativity foundation, a new fit between goals and structure.", tone="red", size=10.5)
    return s.render()


def mini_value():
    s = Svg(200, 110, "Two puzzle pieces, industry and firm, that fit together.")
    s.polygon([(10, 22), (90, 22), (90, 42), (104, 42), (104, 66), (90, 66), (90, 86), (10, 86)], fill=C["grey"], stroke=C["muted"])
    s.polygon([(96, 22), (190, 22), (190, 86), (96, 86), (96, 70), (110, 70), (110, 38), (96, 38)], fill=C["blue_s"], stroke=C["blue"])
    s.text(50, 58, "Industry", size=10.5, bold=True)
    s.text(152, 58, "Firm", size=10.5, bold=True, color="blue")
    s.text(100, 104, "value needs fit", size=9.5, color="green", bold=True)
    return s.render()


# ------------------------------------------------------------------ 2.5 lean startup
def fig_lean():
    s = Svg(640, 330, "Left: the build-measure-learn loop through ideas, MVP and data. Right: a split test with 2.9 and 4.1 percent "
                      "conversion against a 5 percent threshold, leading to a pivot.")
    cx, cy, R = 165, 170, 108
    s.raw('<circle cx="%d" cy="%d" r="%d" fill="none" stroke="%s" stroke-width="2"/>' % (cx, cy, R, C["blue"]))
    for a in (-60, 0, 60, 120, 180, 240):
        a1, a2 = math.radians(a - 5), math.radians(a + 5)
        s.arrow(cx + R * math.cos(a1), cy + R * math.sin(a1), cx + R * math.cos(a2), cy + R * math.sin(a2), color="blue", sw=2)
    nodes = [(-90, "Ideas", "hypothesis", "white"), (-30, "Build", "the MVP", "solid_blue"), (30, "Product", "MVP: landing page", "white"),
             (90, "Measure", "split test", "solid_blue"), (150, "Data", "conversion %", "white"), (210, "Learn", "pivot or persevere", "solid_blue")]
    for a, t, sub, tone in nodes:
        x, y = cx + R * math.cos(math.radians(a)), cy + R * math.sin(math.radians(a))
        s.box(x - 50, y - 19, 100, 38, sub, title=t, tone=tone, size=9.5, title_size=11, pad=4)
    s.text(cx, cy - 6, "Goal: minimise the", size=10.5, color="muted", italic=True)
    s.text(cx, cy + 9, "time round the loop", size=10.5, color="muted", italic=True)

    rx = 352
    s.box(rx, 12, 270, 40, "Hypothesis: ≥ **5%** of visitors pre-order a €12.5 bowl plan", tone="blue", size=10.5)
    s.text(rx, 72, "Split test: A = green button, B = orange", size=10.5, bold=True, anchor="start")
    x0, px = rx + 78, 30
    for i, (lab, n, pct) in enumerate([("A", 58, 2.9), ("B", 82, 4.1)]):
        y = 82 + i * 28
        s.text(x0 - 8, y + 13, "%s: %d / 2,000" % (lab, n), size=10, anchor="end")
        s.rect(x0, y, pct * px, 18, fill=C["orange"], stroke=C["orange"], rx=3, opacity=0.85)
        s.text(x0 + pct * px - 5, y + 13, "%.1f%%" % pct, size=10, bold=True, anchor="end", color="#ffffff")
    tx_ = x0 + 5 * px
    s.line(tx_, 76, tx_, 136, color="red", dash="4 3", sw=1.4)
    s.text(tx_, 148, "threshold 5%", size=10, color="red")
    dcx, dcy = 420, 196
    s.polygon([(dcx - 58, dcy), (dcx, dcy - 30), (dcx + 58, dcy), (dcx, dcy + 30)], fill=C["grey"], stroke=C["fg"])
    s.text(dcx, dcy + 4, "best 4.1% ≥ 5%?", size=10, bold=True)
    s.arrow(dcx + 58, dcy, dcx + 82, dcy, color="green", sw=1.4, label="yes", lsize=10, loff=(0, -5))
    s.box(dcx + 84, dcy - 22, 118, 44, "Persevere: scale the channel", tone="green", size=10.5)
    s.arrow(dcx, dcy + 30, dcx, dcy + 48, color="orange", sw=1.4, label="no", lsize=10, loff=(6, 4), lanchor="start")
    s.box(rx, dcy + 50, 270, 62, "**Pivot**: keep the vision, change one block, e.g. sell to companies as an employee benefit; "
                                  "then run the loop again", tone="orange", size=10.5)
    return s.render()


def fig_innovation():
    s = Svg(640, 300, "Grid of innovation types: product, process and management by incremental or radical, with an example in each "
                      "cell, and an arrow showing product innovation early and process innovation late in the industry life cycle.")
    x0, y0, cw, ch = 132, 34, 240, 60
    s.text(x0 + cw / 2, 22, "Incremental (sustaining)", size=11.5, bold=True, color="blue")
    s.text(x0 + cw + 8 + cw / 2, 22, "Radical (disruptive)", size=11.5, bold=True, color="orange")
    rows = [("Product", "new designs, new features",
             "New flavours and toppings for frozen yogurt", "Streaming replaces DVD rental (Netflix, from 2007)"),
            ("Process", "how it is made or delivered",
             "Kaizen: small cuts in waste and cycle time on a line", "Robots bring shelves to pickers (Amazon bought Kiva in 2012)"),
            ("Management", "how the firm is run",
             "Quarterly OKR reviews instead of one annual plan", "Toyota's production system: just-in-time and kanban")]
    for i, (lab, sub, inc, rad) in enumerate(rows):
        y = y0 + i * (ch + 8)
        s.box(14, y, 110, ch, sub, title=lab, tone="solid_dark", size=10, title_size=11.5)
        s.box(x0, y, cw, ch, inc, tone="blue", size=10.5)
        s.box(x0 + cw + 8, y, cw, ch, rad, tone="orange", size=10.5)
    ya = y0 + 3 * (ch + 8) + 22
    s.arrow(x0, ya, x0 + 2 * cw + 8, ya, color="fg", sw=1.5)
    s.text(x0 + cw + 4, ya - 8, "Industry life cycle", size=10.5, bold=True)
    s.text(x0, ya + 18, "early: product innovation dominates", size=10.5, color="blue", anchor="start")
    s.text(x0 + 2 * cw + 8, ya + 18, "late: process innovation (cost) dominates", size=10.5, color="orange", anchor="end")
    s.text(14, ya + 4, "When?", size=11, bold=True, anchor="start", color="muted")
    return s.render()


def mini_lean():
    s = Svg(200, 110, "Three circles, build, measure and learn, joined in a loop around the MVP.")
    c = [(100, 24, "Build"), (154, 82, "Measure"), (46, 82, "Learn")]
    for x, y, t in c:
        s.circle(x, y, 21, tone="solid_blue", text=t, size=9, bold=True)
    s.arrow(121, 30, 148, 58, color="blue", sw=1.3, curve=-8)
    s.arrow(132, 88, 68, 88, color="blue", sw=1.3, curve=-8)
    s.arrow(52, 60, 79, 30, color="blue", sw=1.3, curve=-8)
    s.text(100, 66, "MVP", size=10.5, bold=True, color="orange")
    return s.render()


# ------------------------------------------------------------------ 2.6 canvas
def _canvas(s, x, y, w, h, blocks, gap=4):
    """blocks: dict key -> (title, text, tone). Standard 9-block layout."""
    top_h = h * 0.72
    cw = (w - 4 * gap) / 5
    col = lambda i: x + i * (cw + gap)
    half = (top_h - gap) / 2
    lay = {
        "kp": (col(0), y, cw, top_h), "ka": (col(1), y, cw, half), "kr": (col(1), y + half + gap, cw, half),
        "vp": (col(2), y, cw, top_h), "cr": (col(3), y, cw, half), "ch": (col(3), y + half + gap, cw, half),
        "cs": (col(4), y, cw, top_h),
        "cost": (x, y + top_h + gap, (w - gap) / 2, h - top_h - gap),
        "rev": (x + (w - gap) / 2 + gap, y + top_h + gap, (w - gap) / 2, h - top_h - gap),
    }
    for k, (bx, by, bw, bh) in lay.items():
        t, txt, tone = blocks[k]
        s.box(bx, by, bw, bh, txt, title=t, tone=tone, size=9.8, title_size=10.5, align="start", valign="top", pad=6)
    return lay


def fig_bmc():
    s = Svg(640, 372, "Business Model Canvas of McDonald's from public information: partners, activities, resources, value proposition, "
                      "relationships, channels, segments, costs and revenues; franchisees pay rent and royalties.")
    s.text(20, 16, "← efficiency: how the system is run", size=10.5, color="muted", bold=True, anchor="start")
    s.text(620, 16, "value: who pays, and why →", size=10.5, color="muted", bold=True, anchor="end")
    blocks = {
        "kp": ("Key partners", "**Franchisees** (about 95% of restaurants); beef, potato and bun suppliers; Coca-Cola; delivery apps", "white"),
        "ka": ("Key activities", "Running one standard system; choosing sites; marketing; supply chain", "white"),
        "kr": ("Key resources", "Brand; land and buildings; the operations manual; Hamburger University", "white"),
        "vp": ("Value proposition", "Fast, cheap food that tastes the same everywhere; convenience: drive-thru, app, delivery, long hours; "
               "a family treat (Happy Meal)", "blue"),
        "cr": ("Relationships", "Self-service; kiosks; app with loyalty points", "white"),
        "ch": ("Channels", "Restaurants and drive-thru; own app; delivery platforms", "white"),
        "cs": ("Customer segments", "Families with children; young people; commuters and travellers; budget-minded diners", "white"),
        "cost": ("Cost structure", "Food, packaging and staff in company-run restaurants; property; advertising; support to franchisees", "grey"),
        "rev": ("Revenue streams", "Sales in company-run restaurants **+ from franchisees: rent, royalties (a % of their sales) and initial fees**", "green"),
    }
    lay = _canvas(s, 20, 26, 600, 300, blocks)
    kx, ky, kw, kh = lay["kp"]
    rx, ry, rw, rh = lay["rev"]
    s.path("M%d,%d L%d,%d L%d,%d L%d,%d L%d,%d" % (kx, ky + 30, kx - 10, ky + 30, kx - 10, ry + rh + 12, rx + 60, ry + rh + 12,
                                                   rx + 60, ry + rh + 2), color="green", sw=1.5, head="end", dash="5 3")
    s.text(320, ry + rh + 32, "franchisees: a key partner that is also a paying customer (rent + royalties)", size=10.5, color="green", bold=True)
    return s.render()


def fig_lean_canvas():
    s = Svg(640, 330, "Lean Canvas of a fictional bowl-delivery startup; four orange blocks replace key partners, activities, resources and "
                      "relationships of the Business Model Canvas; numbers are hypotheses.")
    blocks = {
        "kp": ("Problem", "1 a healthy lunch takes time; 2 delivery menus are greasy; 3 salads arrive soggy. Today: a tupper from home", "orange"),
        "ka": ("Solution", "Bowls built in 2 min; two-part insulated pack; weekly plan", "orange"),
        "kr": ("Key metrics", "Repeat rate in month 2 ≥ 40%; CAC ≤ €15", "orange"),
        "vp": ("Unique value proposition", "A fresh, warm bowl at your desk in 25 minutes for €12.5", "blue"),
        "cr": ("Unfair advantage", "Exclusive deals with 3 office parks (8,000 staff)", "orange"),
        "ch": ("Channels", "HR benefit plans; own app; aggregators at the start", "white"),
        "cs": ("Customer segments", "Office workers aged 25–45 in 3 districts; early adopters: gym members", "white"),
        "cost": ("Cost structure", "Food 32%, packaging 6%, delivery 25% of the ticket; kitchen rent €6k a month", "grey"),
        "rev": ("Revenue streams", "€12.5 ticket, 2 orders a month; contribution 12.5 × 0.37 = **€4.6 per order**", "green"),
    }
    _canvas(s, 20, 10, 600, 280, blocks)
    s.legend(20, 316, [("orange", "replaces a BMC block: problem ← key partners, solution ← activities, metrics ← resources, unfair advantage ← relationships")], size=10)
    return s.render()


def mini_bmc():
    s = Svg(200, 110, "Schematic of the nine-block canvas with the value proposition highlighted in the middle.")
    x, y, w = 6, 6, 188
    cw, g = (w - 4 * 3) / 5, 3
    top = 66
    labs = [("KP", None), ("KA", "KR"), ("VP", None), ("CR", "CH"), ("CS", None)]
    for i, (a, b) in enumerate(labs):
        bx = x + i * (cw + g)
        if b:
            s.box(bx, y, cw, (top - g) / 2, a, tone="white", size=9, bold=True, rx=3, pad=2)
            s.box(bx, y + (top + g) / 2, cw, (top - g) / 2, b, tone="white", size=9, bold=True, rx=3, pad=2)
        else:
            s.box(bx, y, cw, top, a, tone="solid_blue" if a == "VP" else "white", size=9.5, bold=True, rx=3, pad=2)
    s.box(x, y + top + g, (w - g) / 2, 28, "Costs", tone="grey", size=9.5, bold=True, rx=3, pad=2)
    s.box(x + (w + g) / 2, y + top + g, (w - g) / 2, 28, "Revenue", tone="green", size=9.5, bold=True, rx=3, pad=2)
    return s.render()


# ------------------------------------------------------------------ chapters
CHAPTERS = [
    dict(
        title="Mission, vision, values and purpose",
        lead="The hierarchy of goals (jerarquía de objetivos) runs from the inspiring and long term to the specific and measurable; each level makes the one above concrete.",
        mini=mini_mvv(),
        gl="Vision = where to; mission = what, for whom, how; values = how we behave; objectives = what we measure.",
        steps=[dict(
            id="u2-mvv",
            title="The hierarchy of goals, with IKEA's statements",
            kp="A company states its direction as a <b>hierarchy of goals</b>: the <b>vision</b> (visión) is the future it wants, the <b>mission</b> "
               "(misión) says what it does, for whom and on what advantage, the <b>values</b> (valores) say how it behaves and the <b>strategic "
               "objectives</b> (objetivos estratégicos) say what it will measure and by when. <b>Purpose</b> (propósito) is why it matters beyond "
               "profit; many companies fold it into the vision.",
            fig=fig_mvv(),
            cap="From top to bottom the statements become more specific, more measurable and shorter term. Middle: IKEA's public statements; "
                "right: the test each level must pass in an exam answer.",
            how=[
                "Read the statements as a chain. The vision says where the company wants to be (IKEA: a better everyday life for the many people); "
                "the mission says how it gets there in its business (a wide range of functional, well-designed furnishings at prices most people can "
                "afford); the values make the mission repeatable (cost-consciousness is what makes the low prices possible); the objectives turn it "
                "into numbers. A good mission names <b>what</b>, <b>for whom</b> and <b>the basis of the advantage</b>. A statement that could belong "
                "to any company (“be the best”, “excellence and innovation”) fails the test.",
                "In the exam the trigger is “Assess the mission” or “Propose a mission and vision for…”. Answer in three moves: (1) check the three "
                "elements and whether the statement speaks to the key stakeholders; (2) check coherence with what the company actually does in the "
                "case; (3) rewrite it. For El Bulli: <i>what</i>, a creative kitchen that invents techniques and serves them as a tasting menu; "
                "<i>for whom</i>, gastronomes who travel for a unique experience; <i>advantage</i>, constant innovation (foams, spherification) and the "
                "chef's reputation. The slides' question, “should creativity or customers come first?”, is a question about values: El Bulli chose "
                "creativity, opening only about six months a year and spending the rest creating.",
                "Test coherence with numbers. If a company promises “prices so low that most people can afford them” but its prices are 20% above the "
                "market average, the mission is not driving the strategy. If it lists sustainability as a value and none of its 10 objectives measures "
                "it, the value is decoration. Values matter because culture decides how people act when no rule applies (“culture eats strategy for "
                "breakfast”, the line usually attributed to Peter Drucker); that is why the 7S (10.2.1) checks shared values.",
            ],
            trap="Do not confuse vision and mission: the vision is the destination (future, inspiring), the mission is today's reason to exist "
                 "(what, for whom, how). A mission is not set in stone either: it can and should change when competitive conditions change.",
            more='<div class="tbl"><table><thead><tr><th>Statement (public)</th><th>Company</th><th>What it is</th><th>Verdict</th></tr></thead><tbody>'
                 "<tr><td>“Accelerate the world's transition to sustainable energy”</td><td>Tesla</td><td>Purpose-style mission</td><td>Inspiring and clear about the cause; says nothing about how it wins</td></tr>"
                 "<tr><td>“Bring inspiration and innovation to every athlete in the world” (if you have a body, you are an athlete)</td><td>Nike</td><td>Mission</td><td>Defines whom it serves very broadly and what it brings (innovation)</td></tr>"
                 "<tr><td>“Create a better everyday life for the many people”</td><td>IKEA</td><td>Vision</td><td>Clear segment (the many) and promise; the business idea adds the how (low prices)</td></tr>"
                 "<tr><td>“The happiest place on earth”</td><td>Disneyland</td><td>Vision and slogan</td><td>Strong image of the experience; not operational</td></tr>"
                 "</tbody></table></div>",
            sm=["<b>Vision</b> = future destination; <b>mission</b> = what, for whom, on what advantage; <b>values</b> = how we behave; "
                "<b>objectives</b> = numbers and dates.",
                "Assess a mission in three moves: the three elements, fit with stakeholders, coherence with what the company does in the case; then rewrite it."],
            rule="Vision inspires, mission defines, values guide, objectives measure.",
        )],
    ),
    dict(
        title="SMART objectives and OKRs",
        lead="Objectives make the mission operational; SMART is the quality check, and OKRs are the format many companies use to run them quarter by quarter.",
        mini=mini_objectives(),
        gl="SMART checks one target; an OKR pairs an inspiring objective with 2–5 key results scored from 0 to 1.",
        steps=[dict(
            id="u2-objectives",
            title="From a wish to a target: SMART check and an OKR",
            kp="<b>Strategic objectives</b> quantify the mission: what, how much and by when. They can be financial or not, they should stretch "
               "and they are the benchmark for rewards and incentives. A good objective is <b>SMART</b>: specific, measurable, achievable, relevant "
               "and time-bound. <b>OKRs</b> (objectives and key results) pair one qualitative objective with two to five measurable key results, "
               "scored at the end of each period.",
            fig=fig_objectives(),
            cap="Left: Termoibérica's 2027 target fails the A of SMART once you do the arithmetic, so it is rewritten. Right: an OKR for Mexico; "
                "each key result is scored as progress over the planned distance.",
            how=[
                "Run the five letters on any target the case gives you, and do the arithmetic for the A. Termoibérica wants 30% of revenue outside "
                "Iberia by 2027. With Iberia at €192m growing 2%, the total must be 195.8 / 0.7 = €280m, so €84m abroad against €21m today: four "
                "times more in one year, with all three subsidiaries losing money. The target is specific, measurable, relevant and dated, but not "
                "achievable, and a target nobody believes stops steering behaviour.",
                "Rewrite it so that it passes: 15% of revenue abroad by the end of 2028 means Iberia at 192 × 1.02² = €199.8m and 199.8 × 0.15 / "
                "0.85 = €35m abroad, about +30% a year: ambitious but possible if Mexico reaches break-even first. Attach the indicators that drive it "
                "(margin by country, certified installers) so the objective connects to implementation and to the Balanced Scorecard (10.7.1).",
                "An OKR separates the inspiring part from the measurable part. Objective: “Win the trust of Mexican installers”. Key results: certified "
                "installers from 35 to 200, claims per 100 units from 4.8 to 2.0, lead time from 6 to 2 weeks. Each key result is scored as (reached − "
                "start) / (target − start): 132 / 165 = 0.8, 1.4 / 2.8 = 0.5 and 3.6 / 4 = 0.9, average 0.73. Around 0.6–0.7 means the targets were a "
                "good stretch; 1.0 every quarter means they were too easy. The course slides also contrast SMART with FAST goals: frequently "
                "discussed, ambitious, specific and transparent.",
            ],
            trap="A key result is an outcome, not a task: “launch a training programme” is an activity, “200 certified installers” is a result. "
                 "And achievable does not mean easy: objectives should stretch, but the arithmetic must show they are possible.",
            more='<div class="tbl"><table><thead><tr><th>Term</th><th>What it is</th><th>Example</th></tr></thead><tbody>'
                 "<tr><td>Objective (OKR)</td><td>Qualitative, inspiring direction for the period</td><td>Win the trust of Mexican installers</td></tr>"
                 "<tr><td>Key result</td><td>Measurable outcome that proves the objective is met</td><td>200 certified installers by December</td></tr>"
                 "<tr><td>KPI</td><td>Indicator watched continuously, with or without a target</td><td>Claims per 100 units, every month</td></tr>"
                 "<tr><td>Initiative or task</td><td>Work done to move a key result</td><td>Run a certification course in Monterrey</td></tr>"
                 "<tr><td>Strategic objective (SMART)</td><td>Multi-year target derived from the mission</td><td>15% of revenue abroad by end-2028</td></tr>"
                 "</tbody></table></div>",
            sm=["Run SMART on every target in the case and <b>compute</b> the A: 30% abroad by 2027 needs €84m against €21m today, so it is not achievable.",
                "OKR = one qualitative objective + 2–5 measurable key results; score = (reached − start) / (target − start); 0.6–0.7 is a good stretch."],
            rule="No number and no date, no objective; check the arithmetic before you call it achievable.",
        )],
    ),
    dict(
        title="The stakeholder map: power, legitimacy and urgency",
        lead="Stakeholders pursue their own goals; when those goals collide, the conflict is settled in favour of whoever holds most power.",
        mini=mini_stakeholders(),
        gl="Power + legitimacy + urgency = definitive stakeholder; then manage each group by power and interest.",
        steps=[dict(
            id="u2-stakeholders",
            title="Mitchell's three attributes and the power–interest grid, applied to El Bulli",
            kp="Stakeholders (grupos de interés) are groups with their own goals who shape what the company does: shareholders, managers and "
               "workers inside; customers, suppliers, banks, the state, the local community and society outside. Mitchell, Agle and Wood rank them "
               "by three attributes: <b>power</b> (poder) to impose their will, <b>legitimacy</b> (legitimidad) of their claim and <b>urgency</b> "
               "(urgencia) of their demand. With all three a group is <b>definitive</b> (crucial); with two it is <b>expectant</b>; with one, <b>latent</b>.",
            fig=fig_stakeholders(),
            cap="The seven classes that come out of the three attributes, with an El Bulli example for each: 1–3 latent, 4–6 expectant, 7 "
                "definitive; outside the circles there is no stakeholder.",
            fig2=fig_power_interest(),
            cap2="The power–interest grid turns the map into actions; scores from 1 to 5 place each group. Groups move: a kitchen team that "
                 "organises gains power.",
            how=[
                "The course method has three steps: (1) identify the groups and what each wants; (2) value each group's importance with power, "
                "legitimacy and urgency; (3) draw the implications for management and governance. Interests collide (shareholders want dividends, "
                "workers wages, the community jobs and a clean environment, managers growth and prestige) and the slides are blunt: the conflict is "
                "resolved in favour of the group with most power.",
                "El Bulli shows why the classes matter. The partner-chefs hold all three attributes and decide everything (definitive). Diners have a "
                "legitimate claim but little power: with about 2 million requests for some 8,000 seats a season, any one of them is replaceable "
                "(discretionary). Critics and guides have power over reputation and a legitimate role (dominant). The kitchen team, many of them "
                "trainees, depend on the restaurant for the job and the learning: legitimacy and urgency without power (dependent).",
                "Then turn the map into actions with the power–interest grid (Mendelow): score each group from 1 to 5 on power and on interest. High "
                "power and high interest: manage closely (the partners). High power, low interest: keep satisfied (the companies that buy books and "
                "consulting, which subsidised the restaurant). Low power, high interest: keep informed (kitchen team, diners). Low and low: monitor. "
                "In the exam give each group its class, its main interest and one concrete action, and flag the dynamics: a dependent group that gains "
                "power (a union, a viral campaign) becomes definitive overnight.",
            ],
            trap="Power alone does not make a group the priority, and the definitive group is not always the shareholders. The model is dynamic: "
                 "urgency appears and disappears (a strike, a plant closure), so a latent group can become definitive within weeks.",
            more='<div class="tbl"><table><thead><tr><th>#</th><th>Class</th><th>Attributes</th><th>Course group</th><th>Typical example</th></tr></thead><tbody>'
                 "<tr><td>1</td><td>Dormant</td><td>Power</td><td>Latent</td><td>A large firm that could enter the market</td></tr>"
                 "<tr><td>2</td><td>Discretionary</td><td>Legitimacy</td><td>Latent</td><td>A charity the firm supports</td></tr>"
                 "<tr><td>3</td><td>Demanding</td><td>Urgency</td><td>Latent</td><td>A lone protester with no standing</td></tr>"
                 "<tr><td>4</td><td>Dominant</td><td>Power + legitimacy</td><td>Expectant</td><td>Main banks, regulators, large customers</td></tr>"
                 "<tr><td>5</td><td>Dangerous</td><td>Power + urgency</td><td>Expectant</td><td>Activists blocking a plant, a wildcat strike</td></tr>"
                 "<tr><td>6</td><td>Dependent</td><td>Legitimacy + urgency</td><td>Expectant</td><td>Local residents affected by a closure</td></tr>"
                 "<tr><td>7</td><td>Definitive</td><td>All three</td><td>Crucial</td><td>Controlling shareholders; unions during a closure</td></tr>"
                 "<tr><td>8</td><td>Non-stakeholder</td><td>None</td><td>None</td><td>No claim on the firm</td></tr>"
                 "</tbody></table></div>",
            sm=["List the groups and their interests, then classify: <b>power + legitimacy + urgency = definitive</b> (crucial); two attributes = "
                "expectant; one = latent.",
                "Turn it into actions with power × interest: manage closely, keep satisfied, keep informed, monitor; flag who could change class."],
            rule="Conflicts are settled by power: find who has it, and who could gain it.",
        )],
    ),
    dict(
        title="Value creation and firm–industry fit",
        lead="A company creates value when customers would pay more than it costs to serve them, and creates value for shareholders only when profit beats the cost of capital.",
        mini=mini_value(),
        gl="Value created = willingness to pay − cost; economic profit = profit − cost of capital; the firm must fit its industry.",
        steps=[dict(
            id="u2-value",
            title="Who captures the value, and does the firm fit its industry?",
            kp="The course states the goal of the firm as <b>creating value</b> (creación de valor) for shareholders: maximising the market value of "
               "equity in the long run. Two refinements matter in a case. Value is first created for the customer (willingness to pay above the "
               "price) and then split between customer, firm and suppliers. And <b>accounting profit is not economic profit</b>: economic profit "
               "deducts the cost of the capital used. The strategy works when the firm fits its industry: the <b>firm–industry fit</b> (encaje estratégico).",
            fig=fig_value(),
            cap="Left: the value stick of a premium coffee; of the €2.8 created, the customer keeps €1.0, the firm €1.2 and the supplier €0.6. "
                "Right: a company with €12m of profit that still destroys value.",
            fig2=fig_fit(),
            cap2="El Bulli's fit: the firm matched what its customers wanted far beyond its capacity, but the restaurant's economics did not close, "
                 "which led to the 2011 change.",
            how=[
                "The value stick (illustrative numbers): a customer would pay up to €4.0 for the coffee, the price is €3.0, the cost €1.8 and the "
                "supplier would sell its inputs for as little as €1.2. Value created = 4.0 − 1.2 = €2.8; the customer captures 4.0 − 3.0 = €1.0, the "
                "firm 3.0 − 1.8 = €1.2 and the supplier 1.8 − 1.2 = €0.6. Differentiation raises willingness to pay, cost leadership lowers cost "
                "(Unit 6), and the five forces decide how the slices are split (3.3.1).",
                "For shareholders, compare profit with the cost of capital. A company with €12m of operating profit after tax and €150m of capital "
                "at a 9% cost of capital has an economic profit of 12 − 0.09 × 150 = −€1.5m: profitable on paper, yet shareholders could earn more "
                "elsewhere at the same risk. That is why the slides separate accounting from economic profit, and shareholders' interests from "
                "managers' interests: managers may chase size, sales or prestige that do not create value.",
                "Fit closes the analysis: the firm's goals and values, resources and capabilities, and structure and systems must suit the "
                "industry's customers, competitors and suppliers. El Bulli fitted its customers perfectly (demand far above its 8,000 seats) and "
                "opening only half the year was coherent with putting creativity first. But the restaurant did not pay its way and depended on "
                "books, talks and consulting; in 2011 it closed as a restaurant and became a foundation devoted to creativity, a new fit between "
                "goals and structure. In the exam, name the misfit with a number and say which side has to move.",
            ],
            trap="Profit is not value creation: a positive accounting profit can hide value destruction if it does not cover the cost of capital. "
                 "And shareholder value is a long-term goal: cutting R&amp;D or training to boost this year's profit usually destroys it.",
            more='<div class="tbl"><table><thead><tr><th>Measure</th><th>Formula</th><th>Example</th></tr></thead><tbody>'
                 "<tr><td>Value created</td><td>Willingness to pay − supplier's floor</td><td>4.0 − 1.2 = €2.8</td></tr>"
                 "<tr><td>Customer's share</td><td>Willingness to pay − price</td><td>4.0 − 3.0 = €1.0</td></tr>"
                 "<tr><td>Firm's share (margin)</td><td>Price − cost</td><td>3.0 − 1.8 = €1.2</td></tr>"
                 "<tr><td>Economic profit</td><td>Profit after tax − cost of capital × capital</td><td>12 − 9% × 150 = −€1.5m</td></tr>"
                 "<tr><td>Return on capital vs cost</td><td>Profit after tax / capital against the cost of capital</td><td>12 / 150 = 8% &lt; 9%: destroys value</td></tr>"
                 "</tbody></table></div>",
            sm=["<b>Value created = willingness to pay − supplier cost</b>; the price splits it between customer and firm, the input cost between firm and supplier.",
                "<b>Economic profit = profit after tax − cost of capital × capital</b>: €12m − 9% × €150m = −€1.5m destroys value.",
                "Check the <b>firm–industry fit</b>: goals, resources and structure against customers, competitors and suppliers."],
            rule="A firm creates value only if it earns more than the cost of the capital it uses.",
        )],
    ),
    dict(
        title="Lean Startup: build, measure, learn",
        lead="A startup searches for a business model under extreme uncertainty; Lean Startup replaces the long business plan with fast, cheap experiments.",
        mini=mini_lean(),
        gl="Hypothesis → MVP → measure → learn → pivot or persevere; innovation is product, process or management.",
        steps=[dict(
            id="u2-lean",
            title="The build–measure–learn loop, a split test and the pivot decision",
            kp="A <b>startup</b> is a temporary organisation searching for a repeatable and scalable business model (Blank), a human institution that "
               "creates products under extreme uncertainty (Ries). The <b>Lean Startup</b> method turns ideas into hypotheses and tests them in the "
               "<b>build–measure–learn</b> loop (crear-medir-aprender) with a <b>minimum viable product</b> (MVP, producto mínimo viable): the least "
               "effort that yields the most validated learning. The data then decide whether to <b>persevere</b> or <b>pivot</b> (pivotar).",
            fig=fig_lean(),
            cap="Left: the loop, from idea to MVP to data to learning. Right: a split test (A/B) on a landing page checks the riskiest hypothesis; "
                "the result against a threshold set beforehand decides pivot or persevere.",
            fig2=fig_innovation(),
            cap2="Types of innovation by what changes (product, process, management) and by how much (incremental or radical). Along the industry "
                 "life cycle the emphasis moves from product to process innovation.",
            how=[
                "Start from the riskiest hypothesis, not from the product: “at least 5% of office workers who visit our page will pre-order a €12.5 "
                "bowl plan”. Build the cheapest MVP that tests it (a landing page with a pre-order button), measure with actionable metrics "
                "(conversion, repeat rate, cost per customer) rather than vanity metrics (downloads, likes) and learn. The slides add two habits: "
                "interview real customers without talking about your product, and track KPIs from day one.",
                "Worked test: version A (green button) gets 58 pre-orders from 2,000 visitors = 2.9%; version B (orange button) 82 from 2,000 = 4.1%. "
                "B wins the split test (as in the slides' example, orange converted more), but both miss the 5% threshold. That calls for a "
                "<b>pivot</b>: keep the vision (healthy, fast food for busy people) and change one block of the model, for example selling to "
                "companies as an employee benefit instead of to individuals, then run the loop again. A pivot changes the approach inside the same "
                "vision; it is not a jump to a different strategy.",
                "Innovation is the second half of the module. By what it changes it is <b>product</b> innovation (new designs, common early in an "
                "industry's life), <b>process</b> innovation (better use of materials, shorter cycles, common late and in cost strategies) or "
                "<b>management</b> innovation; by degree it is <b>incremental</b> (small improvements) or <b>radical</b>, also called disruptive "
                "after Christensen (it changes the practices of a whole industry). And for “what does a startup need to succeed?”, the slides' answer "
                "is a viable opportunity, the resources to pursue it and a committed, qualified founding team.",
            ],
            trap="An MVP is not a cheap version of the final product: it is an experiment built to answer one question. Set the pivot threshold "
                 "<i>before</i> the test; if you choose it after seeing the data, any result looks like a success.",
            more='<div class="tbl"><table><thead><tr><th>Entrepreneurial orientation (orientación emprendedora)</th><th>What it means</th><th>Sign in a case</th></tr></thead><tbody>'
                 "<tr><td>Autonomy</td><td>Teams can carry an idea through to the end</td><td>A unit launches a product without waiting for head office</td></tr>"
                 "<tr><td>Innovativeness</td><td>Experimentation, creativity and technology add value</td><td>Share of sales from products less than 3 years old</td></tr>"
                 "<tr><td>Proactiveness</td><td>Acts ahead of market demand</td><td>First mover into a new channel</td></tr>"
                 "<tr><td>Competitive aggressiveness</td><td>Intense effort to beat rivals</td><td>Price war, comparative advertising</td></tr>"
                 "<tr><td>Risk-taking</td><td>Assumes realistic risks without full certainty</td><td>Invests ahead of proven demand</td></tr>"
                 "</tbody></table></div>"
                 '<div class="tbl"><table><thead><tr><th>Stage</th><th>Typical funding</th></tr></thead><tbody>'
                 "<tr><td>Idea and first tests</td><td>Founders, friends and family; crowdfunding</td></tr>"
                 "<tr><td>Pre-seed, seed and early stage</td><td>Business angels, accelerators and incubators, public aid, banks</td></tr>"
                 "<tr><td>Growth, scale and exit</td><td>Venture capital, commercial banks, a sale or listing</td></tr>"
                 "</tbody></table></div>",
            sm=["Hypothesis → <b>MVP</b> → measure (actionable metrics) → learn → <b>pivot or persevere</b>, with the threshold set before the test.",
                "Split test: 58 / 2,000 = 2.9% and 82 / 2,000 = 4.1%, both below 5% → pivot one block, keep the vision.",
                "Innovation: product, process or management; incremental or radical; product early in the life cycle, process late."],
            rule="Test the riskiest assumption first, with the cheapest experiment that could prove it wrong.",
        )],
    ),
    dict(
        title="Business Model Canvas and Lean Canvas",
        lead="Nine blocks describe how a company creates, delivers and captures value; the Lean Canvas swaps four of them for a startup that is still searching.",
        mini=mini_bmc(),
        gl="BMC: value side on the right, efficiency side on the left; Lean Canvas swaps in problem, solution, metrics and unfair advantage.",
        steps=[dict(
            id="u2-bmc",
            title="McDonald's on the canvas, and a startup on the Lean Canvas",
            kp="The <b>Business Model Canvas</b> (lienzo de modelo de negocio, Osterwalder) describes a business in nine blocks: customer segments, "
               "value proposition, channels, customer relationships and revenue streams (the value side), and key activities, key resources, key "
               "partners and cost structure (the efficiency side). The <b>Lean Canvas</b> (Maurya) keeps five blocks and, for a startup, swaps in "
               "<b>problem</b>, <b>solution</b>, <b>key metrics</b> and <b>unfair advantage</b>.",
            fig=fig_bmc(),
            cap="McDonald's business model from public information. The right half explains why customers come and who pays; the left half how "
                "the system runs and what it costs. Franchising links the two: franchisees pay rent and royalties.",
            fig2=fig_lean_canvas(),
            cap2="Lean Canvas of a fictional startup. The four orange blocks replace key partners, activities, resources and relationships; every "
                 "number is a hypothesis to test with the MVP (2.5.1).",
            how=[
                "Fill the canvas from right to left: who the customer is, what job the offer does for them, how it reaches them and who pays how much; "
                "then what it takes to deliver (activities, resources, partners) and what that costs. McDonald's shows why the canvas beats a list of "
                "facts: about 95% of its more than 40,000 restaurants are run by franchisees, so a large part of its revenue is not burger sales but "
                "rent and royalties paid by franchisees, many of them on sites McDonald's controls. The franchisee is at once a key partner and a "
                "paying customer of the brand.",
                "Use it in the exam when the question says “describe the business model”, “compare two business models” or “what changes if…”. "
                "Write the blocks that differ, not all nine: a better-burger chain differs from McDonald's in value proposition (fresh, made to order, "
                "higher price), key activities (cooking to order) and channels (fewer sites, in city centres), and those three differences explain "
                "its higher ticket and slower service.",
                "For a startup the Lean Canvas turns each block into a hypothesis with a number. For the fictional bowl startup: a €12.5 ticket, with "
                "food at 32%, packaging 6% and delivery 25% of the price, leaves 12.5 × (1 − 0.63) = €4.6 per order. If winning a customer costs "
                "€15 and a customer orders twice a month, that cost is paid back in 15 / (2 × 4.6) = 1.6 months. The key metric says which number to "
                "watch first: here, the repeat rate in the second month (Unit 5 covers unit economics).",
            ],
            trap="The value proposition is not the product (“bowls”) but the job it does for a specific segment (“a fresh lunch at your desk in 25 "
                 "minutes”). And the canvas is a snapshot: in a case, show which block the strategy changes and how that moves revenue or cost.",
            more='<div class="tbl"><table><thead><tr><th>BMC block</th><th>Question it answers</th><th>Lean Canvas</th></tr></thead><tbody>'
                 "<tr><td>Customer segments</td><td>For whom do we create value?</td><td>Same, plus early adopters</td></tr>"
                 "<tr><td>Value proposition</td><td>Which problem do we solve, which need do we meet?</td><td>Unique value proposition</td></tr>"
                 "<tr><td>Channels</td><td>How do we reach and deliver to them?</td><td>Same</td></tr>"
                 "<tr><td>Customer relationships</td><td>What relationship does each segment expect?</td><td>Unfair advantage</td></tr>"
                 "<tr><td>Revenue streams</td><td>What do they pay for, how and how much?</td><td>Same</td></tr>"
                 "<tr><td>Key resources</td><td>Which assets does the model need?</td><td>Key metrics</td></tr>"
                 "<tr><td>Key activities</td><td>What must we do well?</td><td>Solution</td></tr>"
                 "<tr><td>Key partners</td><td>Who supplies or does part of the work?</td><td>Problem (top three, with today's alternatives)</td></tr>"
                 "<tr><td>Cost structure</td><td>What are the main costs, fixed and variable?</td><td>Same</td></tr>"
                 "</tbody></table></div>",
            sm=["Fill the <b>BMC</b> right to left: segments, value proposition, channels, relationships, revenue; then activities, resources, partners, costs.",
                "McDonald's: about 95% franchised, so rent and royalties are a key revenue stream; the franchisee is partner and customer at once.",
                "<b>Lean Canvas</b>: problem, solution, key metrics and unfair advantage; each block is a hypothesis with a number (€4.6 per order)."],
            rule="Describe the business model block by block; in a comparison, write only the blocks that differ.",
        )],
    ),
]

EXS = [
    ("A fictional food group states: “Our mission is to be the best food company in the world through excellence and innovation.” It makes "
     "chilled ready meals sold in Spanish supermarkets, 70% of them under the retailers' own labels. Assess the mission and rewrite it.",
     "<p><b>Assessment.</b> It fails the three elements: <i>what</i> (“food” is not what it does: chilled ready meals), <i>for whom</i> (no "
     "customer named; in fact it serves two, retailers and the end consumer) and <i>advantage</i> (“excellence and innovation” could be anyone's). "
     "“Be the best in the world” is a vision, and not a credible one for a firm that sells 70% under other people's labels.</p>"
     "<p><b>Rewrite.</b> Mission: “We make fresh, healthy ready meals for Spanish households with little time, and we are the most reliable "
     "partner for the retailers that sell them, with recipes changed every season and delivery within 24 hours.” Vision: “Make a healthy home-style "
     "meal the easiest choice on a weekday.” Then add one SMART objective that measures it (e.g. on-time delivery ≥ 98.5% in 2027).</p>"),
    ("A fictional solar installer sold €4m in Portugal in 2026, a 2% share of a market growing 10% a year. The board's objective is “to grow a "
     "lot in Portugal”. Turn it into a SMART objective for 2028 and an OKR for the next quarter.",
     "<p>Market 2026 = 4 / 0.02 = €200m; 2028 = 200 × 1.1² = €242m. Just keeping a 2% share gives 242 × 0.02 = €4.8m; a 3% share gives "
     "<b>€7.3m</b>.</p><p><b>SMART:</b> “Reach €7.3m of sales in Portugal (3% share) by December 2028, with an operating margin of at least 8%.” "
     "Specific (Portugal, sales), measurable (€, share), achievable (+22% a year in a market growing 10%), relevant (growth abroad), time-bound (2028).</p>"
     "<p><b>OKR:</b> Objective “Become the installer Lisbon households recommend”. KR1: from 40 to 70 installations a month; KR2: from 2 to 4 "
     "partner electricians; KR3: customer rating from 4.1 to 4.6. If at quarter end it reaches 61, 3 and 4.4: scores 21/30 = 0.7, 1/2 = 0.5, "
     "0.3/0.5 = 0.6, average <b>0.6</b>.</p>"),
    ("A fictional textile company will close a plant with 300 workers in a town of 12,000 people. Classify the stakeholders with power, "
     "legitimacy and urgency, and propose one action for the key ones.",
     "<ul><li><b>Workers and unions</b>: legitimacy and urgency, and power when they can strike or occupy the plant: <b>definitive</b>. Action: "
     "negotiate early (severance, relocation, a retraining plan).</li><li><b>Controlling shareholders</b>: power and legitimacy, urgency if the plant "
     "loses money: <b>definitive</b>. Action: present the closure with its cost and the reputational risk.</li><li><b>Regional government</b>: "
     "power (permits, aid) and legitimacy: <b>dominant</b>. Action: offer a plan to reindustrialise the site.</li><li><b>Town and local shops</b>: "
     "legitimacy and urgency, little power: <b>dependent</b>. Action: keep them informed, fund a local employment office.</li><li><b>Activists "
     "blocking the gates</b> with no direct claim: power and urgency: <b>dangerous</b>. Action: security plus dialogue through the unions.</li>"
     "<li><b>Customers</b>: legitimacy, no urgency if supply is guaranteed: <b>discretionary</b>. Action: secure supply from the other plant.</li></ul>"),
    ("A fictional group has two divisions. Division A: profit after tax €6m on €40m of capital. Division B: €9m on €120m. The cost of capital is "
     "8%. Which division creates value? Which should get the next €20m of investment?",
     "<p>Return on capital: A = 6 / 40 = <b>15%</b>; B = 9 / 120 = <b>7.5%</b>.</p><p>Economic profit: A = 6 − 0.08 × 40 = <b>+€2.8m</b>; B = 9 − 0.08 "
     "× 120 = <b>−€0.6m</b>.</p><p>B makes more accounting profit but destroys value because it earns less than the 8% shareholders require. The "
     "next €20m should go to A if it can be invested at a return above 8%; B needs a plan to lift its return (cut capital or raise margin) before "
     "it gets more money.</p>"),
    ("A fictional app for booking padel courts runs two MVPs. Players: a landing page with 1,500 visitors and 45 sign-ups (threshold set "
     "beforehand: 4%). Clubs: 30 clubs contacted, 9 sign a letter of intent to pay €49 a month (threshold: 20%). What should the founders do?",
     "<p>Players: 45 / 1,500 = <b>3.0%</b> &lt; 4%: the hypothesis that players will sign up on their own fails. Clubs: 9 / 30 = <b>30%</b> &gt; 20%: "
     "the hypothesis that clubs will pay holds.</p><p><b>Pivot</b> the customer segment: keep the vision (fill padel courts with less friction) but "
     "sell to clubs as a booking tool, and let players arrive through their clubs. Potential revenue if the 30% holds across 400 clubs in the "
     "region: 400 × 0.3 × 49 × 12 = <b>€70.6k a year</b>; the next loop should test whether clubs keep paying after three months (churn).</p>"),
    ("In 2011 El Bulli stopped serving dinners and became a foundation devoted to creativity. Which blocks of its business model canvas change?",
     "<p><b>Value proposition</b>: from a unique tasting menu to creative knowledge (research, archives, ideas shared with the culinary world). "
     "<b>Customer segments</b>: from diners to chefs, researchers, companies and the public. <b>Revenue streams</b>: from menus (which did not cover "
     "costs) to sponsorship, partnerships, books and exhibitions. <b>Key activities</b>: from cooking a season's menu to researching, cataloguing "
     "and communicating creativity. <b>Cost structure</b>: no restaurant service costs; research and content costs instead.</p><p>Unchanged: the "
     "key resources (the creative team and the reputation) and the value of creativity first. The change is a re-fit between goals and structure (2.4.1).</p>"),
]
