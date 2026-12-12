"""Unit 2: purpose and starting point: mission, stakeholders and lean startup (module 1, El Bulli)."""
from svg import Svg, C, TONES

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
    s = Svg(200, 110, "The five SMART letters checked one by one, with the A failing; below, an OKR key result bar scored 0.7.")
    for i, l in enumerate("SMART"):
        x = 8 + i * 38
        bad = l == "A"
        s.box(x, 6, 32, 30, l, tone="solid_red" if bad else "solid_blue", size=13, bold=True, rx=6, pad=2)
        s.text(x + 16, 54, "✗" if bad else "✓", size=13, bold=True, color="red" if bad else "green")
    s.text(8, 80, "OKR", size=9.5, bold=True, color="blue", anchor="start")
    s.rect(36, 71, 120, 11, fill="grey", stroke="light", rx=3)
    s.rect(36, 71, 84, 11, fill=C["green"], stroke=C["green"], rx=3, opacity=0.85)
    s.text(162, 80, "0.7", size=10, bold=True, color="green", anchor="start")
    s.text(100, 102, "check each letter, score each result", size=9, color="muted")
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
    # where D would land if it organises: just inside "Manage closely"; the arrow stops 1 px short of that quadrant
    gy = y0 + hh - 2 - 15
    s.raw('<circle cx="%s" cy="%s" r="10" fill="#ffffff" stroke="%s" stroke-width="1.4" stroke-dasharray="3 2"/>' % (dx, gy, C["red"]))
    s.text(dx, gy + 4, "D", size=10.5, bold=True, color="red")
    s.arrow(dx, dy - 11, dx, y0 + hh - 0.5, color="red", dash="4 3", sw=1.4)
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
    # six stations on a rectangle; each arrow leaves one box and enters the next, 1 px short of its border
    cx, cy = 165, 170
    L_, R_, T_, B_ = 72, 258, 62, 278          # centre lines of the left/right columns and top/bottom rows
    bw, bh = 104, 38
    nodes = [(cx, T_, "Ideas", "hypothesis", "white"), (R_, 116, "Build", "the MVP", "solid_blue"),
             (R_, 224, "Product", "MVP: landing page", "white"), (cx, B_, "Measure", "split test", "solid_blue"),
             (L_, 224, "Data", "conversion %", "white"), (L_, 116, "Learn", "pivot or persevere", "solid_blue")]
    for x, y, t, sub, tone in nodes:
        s.box(x - bw / 2, y - bh / 2, bw, bh, sub, title=t, tone=tone, size=9.5, title_size=11, pad=4)
    h2, w2 = bh / 2, bw / 2
    legs = [
        "M%s,%s L%s,%s Q%s,%s %s,%s L%s,%s" % (cx + w2 + 1, T_, R_ - 8, T_, R_, T_, R_, T_ + 8, R_, 116 - h2 - 1),
        "M%s,%s L%s,%s" % (R_, 116 + h2 + 1, R_, 224 - h2 - 1),
        "M%s,%s L%s,%s Q%s,%s %s,%s L%s,%s" % (R_, 224 + h2 + 1, R_, B_ - 8, R_, B_, R_ - 8, B_, cx + w2 + 1, B_),
        "M%s,%s L%s,%s Q%s,%s %s,%s L%s,%s" % (cx - w2 - 1, B_, L_ + 8, B_, L_, B_, L_, B_ - 8, L_, 224 + h2 + 1),
        "M%s,%s L%s,%s" % (L_, 224 - h2 - 1, L_, 116 + h2 + 1),
        "M%s,%s L%s,%s Q%s,%s %s,%s L%s,%s" % (L_, 116 - h2 - 1, L_, T_ + 8, L_, T_, L_ + 8, T_, cx - w2 - 1, T_),
    ]
    for d in legs:
        s.path(d, color="blue", sw=2, head="end")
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


# ------------------------------------------------------------------ backup slides
def _step(s, x, y, w, h, n, text, tone="white", ntone="solid_blue", size=10.5):
    """A numbered calculation step: a box with a number disc on the left and wrapped text."""
    f, st, _ = TONES[tone]
    s.rect(x, y, w, h, fill=f, stroke=st, rx=7)
    s.circle(x + 17, y + h / 2, 10, tone=ntone, text=n, size=10.5, bold=True)
    s.box(x + 30, y, w - 32, h, text, tone="none", size=size, align="start", pad=4)


def _chips(s, x, y, attrs, r=8, gap=24, size=10):
    """P, L, U discs: filled when the group holds the attribute, pale when it does not."""
    for j, (l, on) in enumerate(zip("PLU", attrs)):
        s.circle(x + j * gap, y, r, tone=("solid_blue", "solid_green", "solid_orange")[j] if on else "dashed", text=l, size=size, bold=True)


def fig_mission_elbulli():
    s = Svg(640, 284, "El Bulli's mission built from its three elements (what it does, for whom, on what advantage), joined into one draft "
                      "statement; below, the value creativity first and the decision it explains.")
    cols = [("What it does", "a creative kitchen that invents techniques and serves them as a tasting menu"),
            ("For whom", "gastronomes who travel for a unique experience"),
            ("On what advantage", "constant innovation (foams, spherification) and the chef's reputation")]
    for i, (t, b) in enumerate(cols):
        x = 20 + i * 207
        s.box(x, 12, 186, 70, b, title=t, tone="blue", size=10.5, title_size=11.5)
        s.arrow(x + 93, 83, x + 93, 105, color="blue", sw=1.4)
    s.box(20, 106, 600, 52, "Draft mission, written from the case: “We invent new cooking techniques and serve them as a tasting menu to "
                            "gastronomes who travel for a unique experience, on constant innovation and our chef's reputation.”",
          tone="solid_blue", size=11)
    s.text(20, 184, "Values make the mission repeatable", size=11, bold=True, color="purple", anchor="start")
    s.box(20, 194, 170, 54, "creativity comes before customers", title="Value", tone="purple", size=10.5, title_size=11)
    s.arrow(191, 221, 219, 221, color="muted", sw=1.3)
    s.box(220, 194, 220, 54, "open about six months a year; the rest of the year is spent creating", title="Decision it explains", tone="grey",
          size=10.5, title_size=11)
    s.arrow(441, 221, 469, 221, color="muted", sw=1.3)
    s.box(470, 194, 150, 54, "the calendar serves the mission's advantage", title="✓ Coherent", tone="green", size=10.5, title_size=11)
    s.text(320, 272, "The slides' question, “creativity or customers first?”, is answered by the values, not by the mission.",
           size=10.5, color="muted", italic=True)
    return s.render()


def fig_mission_assess():
    s = Svg(640, 322, "Assessing a fictional food group's mission in three moves: it fails what, for whom and advantage, fails the coherence "
                      "check against the case facts, and is rewritten with one SMART objective attached.")
    s.box(20, 10, 600, 36, "“Our mission is to be the best food company in the world through excellence and innovation.”", tone="orange",
          size=11.5, bold=True)
    s.text(20, 64, "Case facts: chilled ready meals sold in Spanish supermarkets, 70% of them under the retailers' own labels",
           size=10.5, color="muted", anchor="start")
    for y, h, a, b in [(76, 64, "Move 1", "three elements"), (150, 44, "Move 2", "coherence"), (204, 110, "Move 3", "rewrite")]:
        s.text(20, y + h / 2 - 2, a, size=11, bold=True, anchor="start")
        s.text(20, y + h / 2 + 12, b, size=10, color="muted", anchor="start")
    cells = [("What? ✗", "“food” is not what it does: chilled ready meals"),
             ("For whom? ✗", "no customer named; it serves two: retailers and households"),
             ("Advantage? ✗", "“excellence and innovation” could be anyone's")]
    for i, (t, b) in enumerate(cells):
        s.box(110 + i * 173, 76, 164, 64, b, title=t, tone="red", size=10, title_size=11)
    s.box(110, 150, 510, 44, "“The best in the world” for a firm that sells 70% under other people's labels is a vision, and not a credible one",
          title="Coherence with the case ✗", tone="red", size=10.5, title_size=11)
    s.box(110, 204, 510, 70, "“We make fresh, healthy ready meals for Spanish households with little time, and we are the most reliable partner "
                             "for the retailers that sell them, with recipes changed every season and delivery within 24 hours.”",
          title="Rewritten mission: what, for whom, advantage", tone="green", size=10.5, title_size=11)
    s.box(110, 282, 510, 32, "Then one SMART objective that measures it: on-time delivery ≥ 98.5% in 2027", tone="blue", size=10.5)
    return s.render()


def fig_target_calc():
    s = Svg(640, 314, "Step-by-step check of the target of 30 percent of revenue abroad by 2027: it needs 83.9 million euros abroad, four times "
                      "today's 21.0; the rewrite of 15 percent by 2028 needs 35.3 million, about 30 percent growth a year.")
    s.box(20, 8, 370, 46, "Inputs: Iberia sells €192m and grows 2% a year; abroad sells €21.0m today; target: 30% of revenue outside "
                          "Iberia by 2027", tone="grey", size=10.5)
    steps = [("1", "Iberia in 2027 = 192 × 1.02 = **€195.8m**", "white", "solid_blue"),
             ("2", "Iberia must be 70% of the total: 195.8 / 0.7 = **€279.8m**", "white", "solid_blue"),
             ("3", "Abroad = 279.8 − 195.8 = **€83.9m**, that is 83.9 / 21.0 = **×4.0** in one year", "red", "solid_red"),
             ("4", "Rewrite, 15% by 2028: Iberia = 192 × 1.02² = €199.8m; abroad = 199.8 × 0.15 / 0.85 = **€35.3m**", "green", "solid_green"),
             ("5", "Growth needed: (35.3 / 21.0)^½ − 1 = **+30% a year**: stretching but possible", "green", "solid_green")]
    for i, (n, t, tone, nt) in enumerate(steps):
        _step(s, 20, 62 + i * 50, 370, 44, n, t, tone=tone, ntone=nt)
    s.text(515, 22, "Sales abroad needed (€m)", size=11.5, bold=True)
    s.vbars(410, 34, 210, 250, [("today", 21.0, "grey"), ("2028 at 15%", 35.3, "green"), ("2027 at 30%", 83.9, "red")],
            fmt="{:.1f}", size=10.5)
    s.text(515, 304, "×4.0 in one year fails the A", size=10.5, bold=True, color="red")
    return s.render()


def fig_okr_cascade():
    s = Svg(640, 322, "Four levels from strategic objective to task with Termoibérica examples: a SMART objective, an OKR objective, its key "
                      "results and an initiative, with how each level is checked; KPIs and the Balanced Scorecard below.")
    s.text(105, 16, "Level and horizon", size=11, color="muted", bold=True)
    s.text(336, 16, "Termoibérica example", size=11, color="orange", bold=True)
    s.text(551, 16, "How it is checked", size=11, color="muted", bold=True)
    rows = [("Strategic objective", "SMART, several years", "15% of revenue abroad by end-2028", "SMART check; reviewed every year", "solid_blue"),
            ("OKR objective", "qualitative, one quarter", "Win the trust of Mexican installers", "not scored: it gives the direction", "blue"),
            ("Key results", "2 to 5 measurable outcomes", "200 certified installers; claims 4.8 → 2.0 per 100 units; lead time 6 → 2 weeks",
             "scored 0 to 1: (reached − start) / (target − start)", "green"),
            ("Initiatives", "tasks, a few weeks", "Run a certification course in Monterrey", "done or not done: an activity, not a result", "grey")]
    for i, (lvl, hz, ex, chk, tone) in enumerate(rows):
        y = 26 + i * 64
        s.box(20, y, 170, 50, hz, title=lvl, tone=tone, size=10, title_size=11.5)
        s.box(206, y, 260, 50, ex, tone="orange", size=10.5)
        s.box(482, y, 138, 50, chk, tone="white", size=10)
        s.arrow(191, y + 25, 205, y + 25, color="muted", sw=1.2)
        s.arrow(467, y + 25, 481, y + 25, color="muted", sw=1.2)
        if i < 3:
            s.arrow(105, y + 51, 105, y + 63, color="fg", sw=1.3)
    s.box(20, 282, 600, 34, "A **KPI** (claims per 100 units, every month) is watched all the time, with or without a target; "
                            "the Balanced Scorecard collects the KPIs (10.7.1)", tone="blue", size=10.5)
    return s.render()


def fig_closure():
    s = Svg(640, 324, "A fictional plant closure: six stakeholder groups with their power, legitimacy and urgency, the class that follows "
                      "and one action for each: two definitive groups, three expectant and one latent.")
    s.text(20, 16, "Fictional textile plant closing: 300 jobs in a town of 12,000", size=11.5, bold=True, anchor="start")
    s.text(28, 36, "Group", size=10.5, bold=True, color="muted", anchor="start")
    s.text(220, 36, "Attributes", size=10.5, bold=True, color="muted")
    s.text(310, 36, "Class", size=10.5, bold=True, color="muted")
    s.text(372, 36, "One action", size=10.5, bold=True, color="muted", anchor="start")
    rows = [("Workers and unions", (1, 1, 1), "Definitive", "green", "negotiate early: severance, relocation, a retraining plan"),
            ("Controlling shareholders", (1, 1, 1), "Definitive", "green", "present the closure with its cost and the reputational risk"),
            ("Regional government", (1, 1, 0), "Dominant", "orange", "offer a plan to reindustrialise the site"),
            ("Town and local shops", (0, 1, 1), "Dependent", "orange", "keep them informed; fund a local employment office"),
            ("Activists at the gates", (1, 0, 1), "Dangerous", "orange", "security, plus dialogue through the unions"),
            ("Customers", (0, 1, 0), "Discretionary", "grey", "secure supply from the other plant")]
    for i, (g, attrs, cls, tone, act) in enumerate(rows):
        y = 44 + i * 44
        s.rect(20, y, 600, 38, fill="grey" if i % 2 == 0 else "white", stroke="light", rx=5)
        s.text(28, y + 23, g, size=10.5, bold=True, anchor="start")
        _chips(s, 196, y + 19, attrs)
        s.box(264, y + 7, 92, 24, cls, tone=tone, size=10.5, bold=True, rx=12, pad=2)
        s.box(364, y, 252, 38, act, tone="none", size=10.5, align="start", pad=6)
    s.text(20, 316, "P power, L legitimacy, U urgency. Green: definitive (all three); orange: expectant (two); grey: latent (one).",
           size=10, color="muted", anchor="start")
    return s.render()


def fig_salience_moves():
    s = Svg(640, 282, "Three stages of a plant closure for the same group of workers: discretionary while the plant runs, dependent when "
                      "the closure is announced, definitive when they strike; the action changes at each stage.")
    s.text(20, 30, "Mitchell's model is dynamic:", size=11.5, bold=True, anchor="start")
    s.text(20, 46, "a group gains or loses attributes,", size=10.5, color="muted", anchor="start")
    s.text(20, 61, "and its class changes with them", size=10.5, color="muted", anchor="start")
    stages = [("1. Plant running", (0, 1, 0), "Discretionary (latent)", "grey", "keep them informed"),
              ("2. Closure announced", (0, 1, 1), "Dependent (expectant)", "orange", "talk early: timetable and a plan for each worker"),
              ("3. Strike, plant occupied", (1, 1, 1), "Definitive (crucial)", "green", "negotiate: severance, relocation, retraining")]
    w, h = 180, 116
    for i, (t, attrs, cls, tone, act) in enumerate(stages):
        x, y = 20 + i * 210, 140 - i * 50
        f, st, _ = TONES[tone]
        s.rect(x, y, w, h, fill=f, stroke=st, rx=7)
        s.text(x + 10, y + 20, t, size=11, bold=True, anchor="start", color=st if tone != "grey" else "fg")
        _chips(s, x + 20, y + 40, attrs)
        s.text(x + 10, y + 70, cls, size=10.5, bold=True, anchor="start")
        s.box(x, y + 76, w, 38, act, tone="none", size=10.5, align="start", pad=10, valign="top", color=C["muted"])
        if i:
            s.arrow(x - 29, y + 83, x - 1, y + 83, color="fg", sw=1.4)
    s.text(320, 276, "Redraw the map at each stage of a closure, a merger or a strike: the same group can change class in weeks.",
           size=10.5, color="muted", italic=True)
    return s.render()


def fig_divisions():
    s = Svg(640, 304, "Two fictional divisions against an 8 percent cost of capital: A earns 15 percent on 40 million and creates 2.8 "
                      "million of economic profit; B earns 7.5 percent on 120 million and destroys 0.6 million despite a larger profit.")
    cols = [("Division A", [("Inputs", "profit after tax €6m; capital €40m"), ("Return on capital", "6 / 40 = **15%**, above 8%"),
                            ("Capital charge", "8% × 40 = €3.2m"), ("Economic profit", "6 − 3.2 = **+€2.8m**: creates value")], "green"),
            ("Division B", [("Inputs", "profit after tax €9m; capital €120m"), ("Return on capital", "9 / 120 = **7.5%**, below 8%"),
                            ("Capital charge", "8% × 120 = €9.6m"), ("Economic profit", "9 − 9.6 = **−€0.6m**: destroys value")], "red")]
    for i, (name, rows, tone) in enumerate(cols):
        x = 20 + i * 196
        s.box(x, 8, 180, 28, name, tone="solid_dark", size=11.5, bold=True)
        for j, (t, b) in enumerate(rows):
            s.box(x, 44 + j * 52, 180, 46, b, title=t, tone=tone if j == 3 else "white", size=10.5, title_size=10.5)
    s.text(520, 22, "Profit against economic profit (€m)", size=11, bold=True)
    z, k = 196, 13
    bars = [(434, 6.0, C["blue"], "6.0"), (474, 2.8, C["green"], "+2.8"), (534, 9.0, C["blue"], "9.0"), (574, -0.6, C["red"], "−0.6")]
    for x, v, c, lab in bars:
        top = z - v * k if v > 0 else z
        s.rect(x, top, 34, abs(v) * k, fill=c, stroke=c, rx=2, opacity=0.85)
        s.text(x + 17, top - 5 if v > 0 else z + abs(v) * k + 13, lab, size=10.5, bold=True)
    s.line(420, z, 620, z, color="muted")
    s.text(471, 232, "A", size=11.5, bold=True)
    s.text(571, 232, "B", size=11.5, bold=True)
    s.legend(424, 252, [("solid_blue", "profit"), ("solid_green", "economic profit")], size=10)
    s.box(20, 264, 600, 34, "B makes more profit but destroys value; the next €20m goes to A if it can earn above 8%, and B needs a plan "
                            "to lift its return first", tone="orange", size=10.5)
    return s.render()


def fig_value_split():
    s = Svg(640, 318, "Four value sticks for an illustrative coffee: base case; strong buyers push the price down; strong suppliers push the "
                      "cost up; differentiation raises willingness to pay. The firm keeps 1.2, 0.8, 0.8 and 1.6 euros.")
    cases = [("Base case", "", 4.0, 3.0, 1.8), ("Strong buyers", "price 3.0 → 2.6", 4.0, 2.6, 1.8),
             ("Strong suppliers", "cost 1.8 → 2.2", 4.0, 3.0, 2.2), ("Differentiation", "WTP 4.0 → 4.8, price 3.4", 4.8, 3.4, 1.8)]
    floor = 1.2

    def y(v):
        return 252 - 50 * (v - 1.0)
    for i, (t, sub, wtp, p, c) in enumerate(cases):
        cx, bw = 90 + i * 150, 56
        bx = cx - bw / 2
        s.text(cx, 16, t, size=11.5, bold=True)
        if sub:
            s.text(cx, 32, sub, size=10, color="muted")
        for top, bot, col in [(wtp, p, "blue"), (p, c, "green"), (c, floor, "orange")]:
            s.rect(bx, y(top), bw, y(bot) - y(top), fill=col + "_s", stroke=col, rx=0)
            s.text(cx, (y(top) + y(bot)) / 2 + 4, "%.1f" % (top - bot), size=10.5, bold=True, color=col)
        s.rect(bx, y(floor), bw, y(1.0) - y(floor), fill="grey", stroke="line", rx=0)
        s.text(cx, 272, "firm keeps €%.1f" % (p - c), size=10.5, bold=True, color="green")
        s.text(cx, 287, "value created €%.1f" % (wtp - floor), size=10, color="muted")
    s.legend(20, 310, [("blue", "customer keeps (WTP − price)"), ("green", "firm keeps (price − cost)"),
                       ("orange", "supplier gets (cost − its floor)")], size=10)
    return s.render()


def fig_padel():
    s = Svg(640, 300, "A fictional padel app runs two MVPs: players convert 3.0 percent against a 4 percent threshold (75 percent of it), clubs "
                      "30 percent against 20 percent (150 percent of it); the segment pivots to clubs, worth 70.6 thousand euros a year.")
    s.box(20, 8, 290, 60, "1,500 visitors → 45 sign-ups; threshold set before the test: 4%", title="MVP 1. Players: a landing page",
          tone="white", size=10.5, title_size=11)
    s.box(330, 8, 290, 60, "30 clubs contacted → 9 sign a letter of intent at €49 a month; threshold: 20%",
          title="MVP 2. Clubs: letters of intent", tone="white", size=10.5, title_size=11)
    s.text(20, 94, "Result as a share of its threshold", size=11, bold=True, anchor="start")
    x0, k = 200, 160
    t100 = x0 + k
    for i, (lab, calc, v, c) in enumerate([("Players", "3.0% of 4%", 0.75, C["red"]), ("Clubs", "30% of 20%", 1.5, C["green"])]):
        yy = 106 + i * 34
        s.text(x0 - 8, yy + 14, "%s: %s" % (lab, calc), size=10.5, bold=True, anchor="end")
        s.rect(x0, yy, v * k, 20, fill=c, stroke=c, rx=3, opacity=0.85)
        s.text(x0 + v * k - 6, yy + 14, "%d%%" % round(v * 100), size=10.5, bold=True, anchor="end", color="#ffffff")
    s.line(t100, 100, t100, 168, color="fg", dash="4 3", sw=1.4)
    s.text(t100, 184, "threshold = 100%", size=10, color="fg")
    s.box(20, 198, 380, 94, "keep the vision (fill padel courts with less friction), sell to clubs as a booking tool and let players arrive "
                            "through their clubs; then run the loop again", title="Pivot the customer segment", tone="orange", size=10.5,
          title_size=11)
    s.box(416, 198, 204, 94, "400 clubs × 30% × €49 × 12 = **€70.6k a year** if the 30% holds", title="Size of the prize", tone="green",
          size=10.5, title_size=11)
    return s.render()


def fig_funding():
    s = Svg(640, 266, "Three startup stages from the course: who usually funds each one and what the startup must prove to move to the "
                      "next; uncertainty falls and the amounts raised rise from left to right.")
    stages = [("Idea and first tests", "founders, friends and family; crowdfunding", "the problem is real: customer interviews and a first MVP"),
              ("Pre-seed, seed, early stage", "business angels, accelerators and incubators, public aid, banks",
               "customers pay: the MVP beats the threshold set before the test"),
              ("Growth, scale and exit", "venture capital, commercial banks, then a sale or a listing",
               "the model repeats and scales, with unit economics that hold")]
    w = 180
    for i, (t, who, proof) in enumerate(stages):
        x = 20 + i * 210
        s.box(x, 12, w, 36, t, tone="solid_blue", size=11, bold=True)
        s.box(x, 58, w, 72, who, title="Who funds it", tone="white", size=10.5, title_size=10.5)
        s.box(x, 140, w, 78, proof, title="What it must prove", tone="green", size=10.5, title_size=10.5)
        if i:
            s.arrow(x - 29, 30, x - 1, 30, color="fg", sw=1.4)
    s.arrow(20, 236, 620, 236, color="muted", sw=1.3, label="uncertainty falls; the amount raised rises", loff=(0, 20), lsize=10.5)
    return s.render()


def fig_bowl_calc():
    s = Svg(640, 304, "Waterfall of one 12.5 euro order of a fictional bowl startup: food 4.00, packaging 0.75 and delivery 3.125 leave a "
                      "contribution of 4.625; the customer acquisition cost pays back in 1.6 months and the kitchen breaks even at 1,298 orders a month.")
    s.text(185, 16, "One order, €12.5 ticket (fictional)", size=11.5, bold=True)
    base, k = 250, 15

    def y(v):
        return base - k * v
    steps = [("ticket", "100%", 12.5, 0.0, C["blue"], "12.50"), ("food", "32%", 12.5, 8.5, C["orange"], "−4.00"),
             ("packaging", "6%", 8.5, 7.75, C["orange"], "−0.75"), ("delivery", "25%", 7.75, 4.625, C["orange"], "−3.125"),
             ("contribution", "37%", 4.625, 0.0, C["green"], "4.625")]
    for i, (lab, pct, hi, lo, c, val) in enumerate(steps):
        x = 30 + i * 66
        s.rect(x, y(hi), 46, y(lo) - y(hi), fill=c, stroke=c, rx=2, opacity=0.85)
        s.text(x + 23, y(hi) - 5, val, size=10.5, bold=True)
        s.text(x + 23, base + 15, lab, size=10, color="muted")
        s.text(x + 23, base + 28, pct, size=10, color="muted")
        if i < 4:
            nxt = steps[i + 1][2]
            s.line(x + 46, y(nxt), x + 66, y(nxt), color="muted", dash="3 3")
    s.line(24, base, 356, base, color="muted")
    s.box(380, 10, 240, 62, "12.5 × (1 − 0.32 − 0.06 − 0.25) = 12.5 × 0.37 = **€4.625**, about €4.6", title="Contribution per order",
          tone="blue", size=10.5, title_size=11)
    s.box(380, 80, 240, 62, "CAC €15 / (2 orders a month × €4.625) = 15 / 9.25 = **1.6 months**", title="Payback of winning a customer",
          tone="white", size=10.5, title_size=11)
    s.box(380, 150, 240, 78, "€6,000 rent / €4.625 = **1,298 orders a month**, about 650 customers ordering twice",
          title="Break-even of the kitchen", tone="white", size=10.5, title_size=11)
    s.box(380, 236, 240, 60, "Watch the repeat rate first: the payback only holds if customers keep ordering", tone="orange", size=10.5)
    return s.render()


def fig_elbulli_canvas():
    s = Svg(640, 300, "El Bulli's business model canvas before and after 2011: value proposition, segments, revenue, activities and costs "
                      "change when the restaurant becomes a foundation; key resources and the value of creativity stay.")
    s.text(80, 16, "Block", size=11, bold=True, color="muted")
    s.text(263, 16, "Restaurant, to 2011", size=11, bold=True, color="muted")
    s.text(511, 16, "Foundation, from 2011", size=11, bold=True, color="orange")
    rows = [("Value proposition", "a unique tasting menu, about six months a year", "creative knowledge: research, archives, ideas shared"),
            ("Customer segments", "gastronomes who travel for one meal", "chefs, researchers, companies and the public"),
            ("Revenue streams", "menus that did not cover costs, plus books, talks and consulting",
             "sponsorship, partnerships, books and exhibitions"),
            ("Key activities", "creating and cooking a season's menu", "researching, cataloguing and sharing creativity"),
            ("Cost structure", "restaurant service costs", "research and content costs"),
            ("Key resources", "unchanged: the creative team and the reputation", None),
            ("Values", "unchanged: creativity first", None)]
    for i, (b, before, after) in enumerate(rows):
        y = 26 + i * 38
        s.box(20, y, 120, 34, b, tone="solid_orange" if after else "grey", size=10.5, bold=True, pad=4)
        if after:
            s.box(148, y, 230, 34, before, tone="white", size=10)
            s.arrow(379, y + 17, 401, y + 17, color="orange", sw=1.4)
            s.box(402, y, 218, 34, after, tone="orange", size=10)
        else:
            s.box(148, y, 472, 34, before, tone="grey", size=10.5)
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
            ft="Hierarchy of goals: IKEA's statements, level by level",
            side=["Read top to bottom: each level makes the one above concrete, from purpose down to numbers with a date.",
                  "The bottom row is where this unit meets the SMART check (2.2.1) and, later, the Balanced Scorecard (10.7.1).",
                  "Values are checked again in the 7S as shared values (10.2.1): a value that no decision reflects is decoration."],
            cap="From top to bottom the statements become more specific, more measurable and shorter term. Middle: IKEA's public statements; "
                "right: the test each level must pass in an exam answer.",
            figs=[
                dict(t="El Bulli's mission, built from its three elements", fig=fig_mission_elbulli(),
                     cap="What it does, for whom and on what advantage, joined into one draft statement; the value “creativity first” explains "
                         "why the restaurant opened only half the year.",
                     side=["Three boxes in, one sentence out: if any box is empty, the mission fails the test.",
                           "The advantage box holds the VRIO resources of Unit 4 (4.3.1): the creative team and the chef's reputation.",
                           "Creativity first is also what El Bulli kept in its 2011 re-fit (2.4.1)."]),
                dict(t="Assessing a weak mission in three moves", fig=fig_mission_assess(),
                     cap="A fictional food group's statement fails all three elements and the coherence check; the rewrite names what, for "
                         "whom and the advantage, and adds one SMART objective.",
                     side=["Move 1 checks the words, move 2 checks them against the case facts, move 3 rewrites: the order of a scoring answer (1.5.1).",
                           "“Best in the world” is a vision, not a mission; the 70% private-label fact is what makes it not credible.",
                           "End with a measurable objective, so the mission links to the SMART check (2.2.1)."]),
            ],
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
            ft="SMART check of a case target, and an OKR scored",
            side=["Left: run the letters top to bottom and do the arithmetic for the A; the red row is the one that fails.",
                  "Right: each bar is (reached − start) / (target − start); the average of 0.73 is a good stretch.",
                  "Key results are outcomes, like the BSC indicators of 10.7.1; tasks do not belong here."],
            cap="Left: Termoibérica's 2027 target fails the A of SMART once you do the arithmetic, so it is rewritten. Right: an OKR for Mexico; "
                "each key result is scored as progress over the planned distance.",
            figs=[
                dict(t="The calculation: is 30% abroad by 2027 achievable?", fig=fig_target_calc(),
                     cap="Inputs, three steps and the rewrite: the 2027 target needs four times today's sales abroad in one year; 15% by "
                         "2028 needs about +30% a year.",
                     side=["Steps 1 to 3 are the share arithmetic of the exhibits (1.4.1): Iberia's share fixes the total.",
                           "Red bar: the target as written; green: the rewrite. Achievable means stretching but possible, not easy.",
                           "Tie the rewrite to Mexico reaching break-even first: the margins by country are in 1.4.1."]),
                dict(t="From strategic objective to task: four levels", fig=fig_okr_cascade(),
                     cap="A multi-year SMART objective, a quarterly OKR, its key results and the initiatives that move them, with how each "
                         "level is checked.",
                     side=["Read down: each level makes the one above concrete, like the hierarchy of goals in 2.1.1.",
                           "Only key results are scored from 0 to 1; initiatives are simply done or not done.",
                           "KPIs are watched all the time; the Balanced Scorecard (10.7.1) links them in a strategy map."]),
            ],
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
            ft="Power, legitimacy and urgency: seven classes at El Bulli",
            side=["Each circle is one attribute and each number a class; the more circles a group sits in, the more attention it gets.",
                  "7, in the centre, is definitive: at El Bulli, the partner-chefs. Classes 1 to 3 hold one attribute and can usually wait.",
                  "Classes change when urgency or power appears: see the closure example two slides on."],
            cap="The seven classes that come out of the three attributes, with an El Bulli example for each: 1–3 latent, 4–6 expectant, 7 "
                "definitive; outside the circles there is no stakeholder.",
            fig2=fig_power_interest(),
            ft2="Power–interest grid: El Bulli's groups and actions",
            side2=["Read the quadrant, then the action: high power and high interest means manage closely.",
                   "The dashed D is a group on the move: a kitchen team that organises gains power and needs closer management.",
                   "Same logic as buyer and supplier power in the five forces (3.3.1): power decides who gets their way."],
            cap2="The power–interest grid turns the map into actions; scores from 1 to 5 place each group. Groups move: a kitchen team that "
                 "organises gains power.",
            figs=[
                dict(t="A plant closure: six groups classified, one action each", fig=fig_closure(),
                     cap="Fictional textile plant with 300 jobs in a town of 12,000: each group's attributes, its class and one concrete "
                         "action, as the exam answer expects.",
                     side=["Count the filled letters: three = definitive (green), two = expectant (orange), one = latent (grey).",
                           "Two groups are definitive at once; the answer still gives each one its own action.",
                           "Workers hold power only when they can strike or occupy the plant: the class depends on the moment."]),
                dict(t="Salience moves: the workers during a closure", fig=fig_salience_moves(),
                     cap="The same group climbs from discretionary to dependent to definitive as urgency and then power appear; the "
                         "action changes at each step.",
                     side=["Read left to right: each step adds one attribute and lifts the group one class.",
                           "This is resistance to change (10.4.1): talk early, before urgency turns into power.",
                           "Redraw the map at each stage; the power–interest action changes with the class."]),
            ],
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
            ft="Value stick and economic profit: who keeps what",
            side=["Left: the stick runs from willingness to pay down to the supplier's floor; price and cost cut it into three slices.",
                  "Right: profit creates value only if it beats the capital charge, cost of capital × capital.",
                  "ROI and ROE (5.6.1) use the same profit; economic profit also charges for the capital behind it."],
            cap="Left: the value stick of a premium coffee; of the €2.8 created, the customer keeps €1.0, the firm €1.2 and the supplier €0.6. "
                "Right: a company with €12m of profit that still destroys value.",
            fig2=fig_fit(),
            ft2="Firm–industry fit: El Bulli before 2011",
            side2=["Industry on the left, firm on the right; each arrow is a fit test. Green fits, red is the misfit.",
                   "The industry side is the five forces (3.3.1); the firm side is resources and capabilities (4.3.1).",
                   "The misfit was economic: the restaurant lived off books, talks and consulting."],
            cap2="El Bulli's fit: the firm matched what its customers wanted far beyond its capacity, but the restaurant's economics did not close, "
                 "which led to the 2011 change.",
            figs=[
                dict(t="The calculation: which division creates value?", fig=fig_divisions(),
                     cap="Two fictional divisions against an 8% cost of capital: B makes more profit but earns less than its capital costs.",
                     side=["Return on capital against the cost of capital gives the sign; the capital charge gives the size.",
                           "For portfolio questions: the BCG matrix (4.5.1) shows cash needs, economic profit shows value.",
                           "Same test as NPV (5.4.1): an investment creates value only if it returns more than the cost of capital."]),
                dict(t="Forces and strategy move the value stick", fig=fig_value_split(),
                     cap="Illustrative coffee: strong buyers or suppliers change the split without changing the value created; "
                         "differentiation makes the stick taller.",
                     side=["Compare the green slices: it is what the firm keeps on each coffee.",
                           "Buyer and supplier power (3.3.1) take value from the firm; they do not destroy it.",
                           "Differentiation raises willingness to pay, cost leadership lowers cost (6.1.1): both widen the green slice."]),
            ],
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
            ft="Build–measure–learn loop and a split test",
            side=["Left: go round the loop clockwise; blue boxes are actions, white boxes are what each action produces.",
                  "Right: the threshold is set before the test; both versions miss 5%, so the answer is pivot.",
                  "A pivot changes one block of the canvas (2.6.1), not the vision."],
            cap="Left: the loop, from idea to MVP to data to learning. Right: a split test (A/B) on a landing page checks the riskiest hypothesis; "
                "the result against a threshold set beforehand decides pivot or persevere.",
            fig2=fig_innovation(),
            ft2="Types of innovation: what changes, and by how much",
            side2=["Rows say what changes, columns how much; each cell holds one known example.",
                   "Along the industry life cycle (6.6.1) product innovation comes first and process innovation later.",
                   "Process innovation is a cost driver (6.2.1): it is how cost leaders keep their lead."],
            cap2="Types of innovation by what changes (product, process, management) and by how much (incremental or radical). Along the industry "
                 "life cycle the emphasis moves from product to process innovation.",
            figs=[
                dict(t="The calculation: two MVPs, one pivot", fig=fig_padel(),
                     cap="A fictional padel-booking app tests players and clubs against thresholds set beforehand; only clubs pass, so the "
                         "customer segment pivots.",
                     side=["Each bar is the result divided by its own threshold: past the dashed line the hypothesis holds.",
                           "The pivot keeps the vision and changes one block, the customer segment of the canvas (2.6.1).",
                           "The next loop tests churn: do clubs keep paying after three months? (5.5.1)"]),
                dict(t="Funding a startup: who pays at each stage", fig=fig_funding(),
                     cap="The course's three stages: who usually funds each one and what the startup must prove to move to the next.",
                     side=["Read left to right: uncertainty falls and the amounts grow; each stage needs proof from the one before.",
                           "“Repeats and scales” is Blank's definition: the startup has found its business model.",
                           "For investors the proof is unit economics: CAC, LTV and churn (5.5.1)."]),
            ],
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
            ft="McDonald's on the Business Model Canvas",
            side=["Right half: who pays and why. Left half: what it takes and what it costs. The value proposition sits in the middle.",
                  "The green dashed line: franchisees are a key partner and also pay rent and royalties.",
                  "The value chain (4.2.1) details the activities block; the profit tree (5.1.1) details revenue and costs."],
            cap="McDonald's business model from public information. The right half explains why customers come and who pays; the left half how "
                "the system runs and what it costs. Franchising links the two: franchisees pay rent and royalties.",
            fig2=fig_lean_canvas(),
            ft2="Lean Canvas of a bowl-delivery startup",
            side2=["Orange blocks are the four that replace BMC blocks; each holds a hypothesis with a number.",
                   "The key metric, repeat rate in month 2, is what the MVP loop measures first (2.5.1)."],
            cap2="Lean Canvas of a fictional startup. The four orange blocks replace key partners, activities, resources and relationships; every "
                 "number is a hypothesis to test with the MVP (2.5.1).",
            figs=[
                dict(t="The calculation: contribution, payback and break-even", fig=fig_bowl_calc(),
                     cap="Fictional bowl startup: what is left of a €12.5 order, how fast it pays back the cost of winning a customer, and "
                         "how many orders cover the kitchen rent.",
                     side=["Waterfall: start from the ticket and take off each variable cost; what is left is the contribution.",
                           "Break-even = fixed costs / unit contribution, the formula of 5.2.1.",
                           "The CAC payback is unit economics (5.5.1): it only holds if customers keep ordering."]),
                dict(t="El Bulli's canvas before and after 2011", fig=fig_elbulli_canvas(),
                     cap="Five blocks change when the restaurant becomes a creativity foundation; the key resources and the value of "
                         "creativity first stay.",
                     side=["Orange blocks change, grey ones stay: in a comparison, write only the blocks that differ.",
                           "The change is a re-fit between goals and structure (2.4.1): the menus never covered costs.",
                           "What stays is the VRIO core (4.3.1): the creative team and the reputation."]),
            ],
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
     "Specific (Portugal, sales), measurable (€, share), achievable (sales +35% a year: 10% from the market and about 22% a year from share), relevant (growth abroad), time-bound (2028).</p>"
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
