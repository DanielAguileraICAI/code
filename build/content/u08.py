"""Unit 8: competing through technology, sustainability and talent (modules 6, 7 and 8: Netflix, Ikea, Glovo)."""
from svg import Svg, TONES

N = 8
TITLE = "Competing through technology, sustainability and talent"
SHORT = "Technology, ESG, talent"

INTRO = [
    "Modules 6 to 8 of the course add three <b>levers</b> (palancas) to the competitive and corporate strategies of Units 6 and 7: "
    "<b>technology</b> (the Netflix case), <b>sustainability</b> (Ikea) and <b>talent</b> (Glovo). None of them is a strategy on its own: each "
    "one lowers cost, raises the customer's willingness to pay or opens new growth, and the exam wants you to say which, with a number.",
    "In a case they appear as questions like: which digital business model does the company follow and where should it move; which "
    "sustainability topics are material and what targets follow from them; how should the company hire, train, appraise and pay its people so "
    "that the strategy happens. The tools are the MIT CISR digital business model grid, platform and subscription economics, ESG and the "
    "materiality matrix, the circular economy and carbon accounting, the HR cycle from hire to retire, and appraisal and pay.",
    "Termoibérica is the running example: a supplier that sells through installers, a heat-pump maker whose product sits at the centre of the "
    "energy transition, and a company whose bonus scheme pushed its country managers the wrong way.",
]

KEYWORDS = [
    ("Digital business model (modelo de negocio digital, DBM)", "MIT CISR grid that crosses knowledge of the end customer with business design (value chain or ecosystem): supplier, omnichannel, modular producer, ecosystem driver."),
    ("Platform and ecosystem (plataforma y ecosistema)", "a platform matches two or more groups and grows with network effects; the ecosystem is the coordinated network of firms, devices and customers around it."),
    ("ESG", "environmental, social and governance criteria that investors and regulators use to judge a company beyond its financial results."),
    ("SDGs (ODS)", "the UN's 17 Sustainable Development Goals, adopted in 2015 for 2030; a company picks the few it contributes to most."),
    ("Materiality (materialidad)", "the sustainability topics that matter both to the business and to its stakeholders; they go into strategy, targets and the report."),
    ("Circular economy (economía circular)", "keeping products and materials in use through reuse, repair, remanufacturing and recycling instead of take, make and dispose."),
    ("From hire to retire (ciclo de RRHH)", "the whole employee cycle: planning, recruitment, selection, orientation, training, appraisal, pay, career and exit."),
    ("Performance appraisal (evaluación del desempeño)", "judging how people perform against standards of behaviour or results, to train, pay and promote them."),
]

SM_BIG = dict(
    title="Three levers, one test",
    sm=[
        "<b>Technology</b>: place the company on the DBM grid (customer knowledge × business design), name its digital advantage and the move it should make (8.1.1).",
        "<b>Platforms and subscriptions</b>: show the network effect and compute the unit economics: contribution per order, LTV / CAC (8.2.1).",
        "<b>Sustainability</b>: build the materiality matrix with case topics and turn the top three into targets (8.3.1); count emissions by scope (8.4.1).",
        "<b>Talent</b>: walk the HR cycle and check that the five HR decisions fit the strategy (8.5.1); fix what the bonus rewards (8.6.1).",
        "Close every answer with the link to advantage: lower cost, higher willingness to pay or new growth.",
    ],
    rule="A lever counts only if it moves cost, willingness to pay or growth: say which, with a number.",
)


def _soft(tone):
    return TONES[tone][0], TONES[tone][1]


# ------------------------------------------------------------------ 8.1 DBM
def fig_dbm():
    s = Svg(640, 386, "MIT CISR digital business model grid: knowledge of the end customer (partial or complete) against business design "
                      "(value chain or ecosystem). Four quadrants: supplier, omnichannel, modular producer and ecosystem driver, with the "
                      "typical moves between them drawn as arrows around the grid.")
    X0, Y0, CW, CH, G = 84, 34, 236, 135, 6
    cells = [
        (0, 0, "Omnichannel", "blue",
         "Owns the customer relationship across physical and digital channels; bundles products around life events.",
         "customer experience", "Walmart, Carrefour, BBVA"),
        (1, 0, "Ecosystem driver", "green",
         "The destination for a whole domain: adds complementary and even rival offers and takes a rent on each match.",
         "all three", "Amazon, WeChat, Fidelity; Netflix (course)"),
        (0, 1, "Supplier", "orange",
         "Sells through someone else's chain; wins as a low-cost producer; risks losing power and margin.",
         "content (the product)", "Sony TVs via retailers, Vanguard via brokers"),
        (1, 1, "Modular producer", "purple",
         "Plug-and-play product that fits any ecosystem through APIs; must be among the best and keep innovating.",
         "platform", "PayPal, Amazon Web Services"),
    ]
    for c, r, title, tone, body, adv, ex in cells:
        x, y = X0 + c * (CW + G), Y0 + r * (CH + G)
        f, st = _soft(tone)
        s.rect(x, y, CW, CH, fill=f, stroke=st, rx=8)
        s.text(x + 12, y + 21, title, size=13, color=st, anchor="start", bold=True)
        s.box(x + 4, y + 27, CW - 8, 56, body, tone="none", size=10.5, align="start", valign="top", pad=8)
        s.pill(x + 12, y + CH - 47, "Digital advantage: " + adv, tone=tone, size=10)
        s.text(x + 12, y + CH - 11, ex, size=10, color="muted", anchor="start", italic=True)
    xm1, xm2 = X0 + CW * 0.62, X0 + CW + G + CW * 0.38
    ym1, ym2 = Y0 + CH + G + CH * 0.5, Y0 + CH * 0.5
    s.arrow(xm1, 22, xm2, 22, color="green", label="open the platform to third parties, even rivals", lsize=10, loff=(0, -7), sw=1.6)
    s.arrow(xm1, 340, xm2, 340, color="purple", label="expose the product through APIs", lsize=10, loff=(0, 15), sw=1.6)
    s.arrow(54, ym1, 54, ym2, color="blue", sw=1.6)
    s.vtext(67, Y0 + CH + G / 2, "go direct (D2C), capture customer data", size=10, color="blue", bold=False)
    s.arrow(578, ym1, 578, ym2, color="green", sw=1.6)
    s.vtext(592, Y0 + CH + G / 2, "add the customer relationship", size=10, color="green", bold=False)
    s.vtext(14, Y0 + CH + G / 2, "Knowledge of the end customer", size=11)
    s.vtext(34, Y0 + CH / 2, "Complete", size=10.5, color="muted", bold=False)
    s.vtext(34, Y0 + CH + G + CH / 2, "Partial", size=10.5, color="muted", bold=False)
    s.text(X0 + CW / 2, 326, "Value chain", size=10.5, color="muted")
    s.text(X0 + CW + G + CW / 2, 326, "Ecosystem", size=10.5, color="muted")
    s.text(X0 + CW + G / 2, 378, "Business design: who controls brand, price, contracts, data and IP", size=11, bold=True)
    return s.render()


def mini_dbm():
    s = Svg(200, 110, "Small two-by-two grid with Netflix moving from the value-chain column to the ecosystem column in the top row.")
    x0, y0, cw, ch, g, gx = 30, 6, 72, 40, 3, 22
    names = [["Omnichannel", "Eco. driver"], ["Supplier", "Modular"]]
    for r in range(2):
        for c in range(2):
            x, y = x0 + c * (cw + gx), y0 + r * (ch + g)
            s.rect(x, y, cw, ch, fill="grey", stroke="line", rx=4)
            s.text(x + 4, y + 12, names[r][c], size=9, color="muted", anchor="start")
    s.circle(92, 32, 4.5, tone="solid_orange")
    s.circle(134, 32, 4.5, tone="solid_green")
    # the move crosses the gap between the two columns and stops 1 px short of the right cell
    s.arrow(x0 + cw + 1, 32, x0 + cw + gx - 1, 32, color="orange", sw=1.4)
    s.text(85, 35.5, "Netflix '99", size=9, color="orange", bold=True, anchor="end")
    s.text(141, 35.5, "today", size=9, color="green", bold=True, anchor="start")
    s.vtext(16, 49, "customer data", size=9, color="muted", bold=False)
    s.text(115, 104, "value chain → ecosystem", size=9, color="muted")
    return s.render()


# ------------------------------------------------------------------ 8.2 platforms
def fig_platform():
    s = Svg(640, 330, "Three-sided delivery platform: customers, restaurants and shops, and couriers around the app. Solid arrows show the money "
                      "on one illustrative order; dashed green arrows show the network effects. Right: the contribution per order.")
    # three sides on one row, couriers under the platform
    s.box(14, 130, 90, 56, "order and pay", tone="blue", title="Customers", size=10.5)
    s.box(172, 124, 130, 68, "Platform: app, matching, payments, data", tone="solid_blue", size=11, bold=True)
    s.box(370, 124, 90, 68, "extra demand", tone="orange", title="Restaurants, shops", size=10.5)
    s.box(172, 244, 130, 52, "deliver; paid per order", tone="grey", title="Couriers", size=10.5)
    s.arrow(104, 166, 171, 166, color="blue", sw=1.6)
    s.text(138, 145, "€25 basket", size=10, color="blue", bold=True)
    s.text(138, 158, "+ €3 fee", size=10, color="blue", bold=True)
    s.arrow(302, 166, 369, 166, color="orange", sw=1.6)
    s.text(336, 145, "€18.75 paid", size=10, color="orange", bold=True)
    s.text(336, 158, "(25% kept)", size=10, color="orange", bold=True)
    s.arrow(237, 192, 237, 243, color="fg", sw=1.6)
    s.text(245, 222, "€4.50 per drop", size=10, color="fg", bold=True, anchor="start")
    # network effects
    s.path("M59,129 L59,84 L415,84 L415,123", color="green", dash="5 3", head="both", sw=1.5)
    s.text(237, 76, "cross-side network effect: each side attracts the other", size=10.5, color="green", bold=True)
    s.path("M171,270 L59,270 L59,187", color="green", dash="5 3", head="end", sw=1.5)
    s.text(115, 240, "busy couriers,", size=10, color="green", italic=True)
    s.text(115, 253, "faster delivery", size=10, color="green", italic=True)
    s.text(237, 316, "Glovo-type three-sided platform; numbers illustrative", size=9.5, color="muted", italic=True)
    # unit economics panel
    x = 470
    s.rect(x, 22, 160, 300, fill="grey", stroke="line", rx=8)
    s.text(x + 80, 42, "One order", size=11.5, bold=True)
    rows = [("Basket", "€25.00", "fg"), ("Commission 25%", "+ €6.25", "green"), ("Delivery fee", "+ €3.00", "green"),
            ("Courier pay", "− €4.50", "red")]
    for i, (a, b, c) in enumerate(rows):
        y = 70 + i * 26
        s.text(x + 10, y, a, size=10.5, anchor="start", color="muted" if i == 0 else "fg")
        s.text(x + 150, y, b, size=10.5, anchor="end", bold=True, color=c)
    s.line(x + 10, 164, x + 150, 164, color="fg")
    s.text(x + 10, 182, "Contribution", size=11, anchor="start", bold=True)
    s.text(x + 150, 182, "€4.75", size=12, anchor="end", bold=True, color="blue")
    s.text(x + 80, 200, "= 17% of the €28 paid", size=10, color="muted")
    s.box(x + 8, 214, 144, 98, "Still to pay: promotions, payments, tech and support. Profit comes from **density**: orders per courier hour and per km².",
          tone="white", size=10)
    return s.render()


def fig_d2c():
    s = Svg(640, 260, "Left: a 100 euro sale through a retailer leaves the brand 20 euros of margin; sold direct it leaves 35 euros plus the "
                      "customer data. Right: subscriber value LTV of 240 euros against an acquisition cost of 60 euros.")
    s.text(160, 18, "The same €100 sale", size=11.5, bold=True)
    sc = 2.7
    bars = [("Through a retailer", [("retailer 50", 50, "grey"), ("cost 30", 30, "white"), ("20", 20, "green")], "margin €20, no data"),
            ("Direct (D2C)", [("15", 15, "grey"), ("CAC 20", 20, "orange"), ("cost 30", 30, "white"), ("35", 35, "green")], "margin €35 + customer data")]
    for i, (lab, segs, note) in enumerate(bars):
        y = 50 + i * 82
        s.text(20, y - 6, lab, size=11, anchor="start", bold=True)
        x = 20
        for t, v, tone in segs:
            f, st = _soft(tone)
            s.rect(x, y, v * sc, 30, fill=f if tone != "green" else "#1f7a4d", stroke=st, rx=3)
            s.text(x + v * sc / 2, y + 19, t, size=10, color="#ffffff" if tone == "green" else "fg", bold=tone == "green")
            x += v * sc
        s.text(20, y + 48, note, size=10.5, anchor="start", color="green" if i else "muted", bold=bool(i))
    s.text(20, 238, "15 = fulfilment and payments; CAC = marketing to win the sale", size=9.5, anchor="start", color="muted")
    # subscription chain
    x0 = 316
    s.line(x0 - 8, 14, x0 - 8, 246, color="light")
    s.text(x0 + 155, 18, "One subscriber", size=11.5, bold=True)
    s.box(x0, 32, 92, 46, "€12 a month", tone="blue", title="Fee", size=10.5)
    s.box(x0 + 108, 32, 100, 46, "60% → €7.20", tone="blue", title="Gross margin", size=10.5)
    s.box(x0 + 224, 32, 92, 46, "3% a month", tone="orange", title="Churn", size=10.5)
    s.arrow(x0 + 92, 55, x0 + 107, 55, color="muted")
    s.arrow(x0 + 208, 55, x0 + 223, 55, color="muted")
    s.text(x0 + 158, 96, "average life = 1 / 0.03 = 33 months", size=10, color="muted")
    s.box(x0, 112, 150, 54, "7.20 / 0.03 = **€240**", tone="solid_blue", title="LTV", size=11.5)
    s.box(x0 + 166, 112, 150, 54, "€60 to win one", tone="orange", title="CAC", size=11)
    s.box(x0, 184, 316, 58, "LTV / CAC = 240 / 60 = **4.0**: healthy (above 3). If churn doubles to 6%, LTV = €120 and the ratio falls to 2.",
          tone="green", size=10.5)
    s.arrow(x0 + 75, 166, x0 + 75, 183, color="green")
    s.arrow(x0 + 241, 166, x0 + 241, 183, color="green")
    return s.render()


def mini_platform():
    s = Svg(200, 110, "A hub with three sides and a circular network-effect arrow.")
    nodes = [(46, 30, "customers", 0, -10), (154, 30, "shops", 0, -10), (100, 96, "couriers", 9, 3.5)]
    for x, y, t, dx, dy in nodes:
        s.line(x, y, 100, 52, color="blue", sw=1.3)
    s.circle(100, 52, 17, tone="solid_blue", text="App", size=9.5, bold=True)
    for x, y, t, dx, dy in nodes:
        s.circle(x, y, 5.5, tone="blue")
        s.text(x + dx, y + dy, t, size=9.5, anchor="start" if dx else "middle")
    s.path("M129.5,57.2 A30,30 0 0 1 107.8,81", color="green", dash="3 2", head="end", sw=1.4)
    s.text(140, 78, "network", size=9, color="green", anchor="start", bold=True)
    s.text(140, 89, "effect", size=9, color="green", anchor="start", bold=True)
    return s.render()


# ------------------------------------------------------------------ 8.3 ESG and materiality
TOPICS = [  # (business impact, stakeholder importance, label, pillar, side)
    (4.8, 4.6, "Product energy\nefficiency", "green", "end"),
    (4.5, 4.2, "Refrigerant gas\n(F-gas) leaks", "green", "end"),
    (3.9, 3.8, "Installer safety\nand training", "orange", "start"),
    (2.4, 4.2, "Labour rights at\nAsian suppliers", "orange", "start"),
    (3.2, 3.3, "End of life and recycling", "green", "end"),
    (3.0, 2.9, "Anti-corruption abroad", "purple", "end"),
    (3.8, 2.4, "Board independence", "purple", "start"),
    (1.8, 2.2, "Plant emissions (scope 1, 2)", "green", "start"),
    (2.4, 1.8, "Diversity and equal pay", "orange", "end"),
]


def fig_esg():
    s = Svg(640, 372, "Materiality matrix for Termoibérica with nine topics scored from 1 to 5 on impact on the business and importance to "
                      "stakeholders. Three topics sit in the material top-right corner: product energy efficiency, refrigerant gases and "
                      "installer training and safety.")
    X0, Y0, W, H = 62, 22, 380, 296

    def px(v):
        return X0 + (v - 1) / 4 * W

    def py(v):
        return Y0 + H - (v - 1) / 4 * H
    s.rect(X0, Y0, W, H, fill="white", stroke="line", rx=4)
    s.rect(px(3.5), Y0, X0 + W - px(3.5), py(3.5) - Y0, fill="green_s", stroke="green", rx=0, sw=1)
    s.line(px(3.5), Y0, px(3.5), Y0 + H, color="muted", dash="4 3")
    s.line(X0, py(3.5), X0 + W, py(3.5), color="muted", dash="4 3")
    s.text(X0 + W, Y0 - 7, "Material topics (shaded)", size=10.5, color="green", anchor="end", bold=True)
    s.text(X0 + 6, Y0 + 15, "Manage and report", size=10.5, color="muted", anchor="start", bold=True)
    s.text(X0 + 6, Y0 + H - 8, "Monitor", size=10.5, color="muted", anchor="start", bold=True)
    s.text(X0 + W - 6, Y0 + H - 8, "Business risk", size=10.5, color="muted", anchor="end", bold=True)
    for bx, sy, lab, tone, side in TOPICS:
        x, y = px(bx), py(sy)
        st = TONES[tone][1]
        s.circle(x, y, 6, fill=st, stroke="#ffffff", sw=1.5)
        s.text(x + (-10 if side == "end" else 10), y, lab, size=10, anchor=side, valign="middle")
    for v in (1, 2, 3, 4, 5):
        s.text(px(v), Y0 + H + 13, str(v), size=9.5, color="muted")
        s.text(X0 - 8, py(v) + 3, str(v), size=9.5, color="muted", anchor="end")
    s.text(X0 + W / 2, Y0 + H + 32, "Impact on the business (revenue, cost, risk) →", size=11, bold=True)
    s.vtext(22, Y0 + H / 2, "Importance to stakeholders →", size=11)
    s.text(X0 + W / 2, Y0 + H + 47, "threshold 3.5 on both axes (dashed)", size=9.5, color="muted", italic=True)
    # right panel
    rx, rw = 458, 172
    s.text(rx + rw / 2, 30, "Top-right → target and KPI", size=11.5, bold=True)
    plan = [("Product energy efficiency", "KPI: average seasonal efficiency (SCOP) of units sold; whole range in the top class by 2028"),
            ("Refrigerant gases", "KPI: % of units on a low-warming natural refrigerant; leaks per 1,000 installs"),
            ("Installer safety and training", "KPI: certified installers per country; accidents per 1,000 installs")]
    for i, (t, k) in enumerate(plan):
        s.box(rx, 40 + i * 88, rw, 82, k, tone="green", title="%d. %s" % (i + 1, t), size=10, title_size=10.5, align="start")
    s.legend(rx, 320, [("green", "E"), ("orange", "S"), ("purple", "G")], size=10.5, gap=18)
    s.text(rx, 342, "colour = ESG pillar of the topic", size=9.5, color="muted", anchor="start")
    return s.render()


def mini_esg():
    s = Svg(200, 110, "The 17 SDGs as small squares, with goals 7, 12 and 13 highlighted as the ones a heat-pump maker moves most.")
    hi = {7: "7", 12: "12", 13: "13"}
    for k in range(17):
        r, c = divmod(k, 6)
        x, y = 22 + c * 27, 8 + r * 27
        n = k + 1
        if n in hi:
            s.rect(x, y, 23, 23, fill="#1f7a4d", stroke="#1f7a4d", rx=3)
            s.text(x + 11.5, y + 15.5, hi[n], size=10, color="#ffffff", bold=True)
        else:
            s.rect(x, y, 23, 23, fill="grey", stroke="line", rx=3)
            s.text(x + 11.5, y + 15.5, str(n), size=9, color="muted")
    s.text(100, 103, "17 SDGs: pick the few you move", size=9.5, color="fg", bold=True)
    return s.render()


# ------------------------------------------------------------------ 8.4 circular economy and carbon
def fig_circular():
    s = Svg(640, 340, "Linear chain from raw materials to disposal with three circular loops: reuse and repair around use, refurbish and "
                      "remanufacture back to manufacturing, recycle back to raw materials; design for refuse, rethink and reduce feeds "
                      "manufacturing. Right: a MIPS worked example.")
    y, h = 176, 42
    chain = [(14, "Raw materials", "grey"), (164, "Manufacture", "grey"), (314, "Product in use", "solid_blue"), (464, "Disposal", "red")]
    for x, t, tone in chain:
        s.box(x, y, 110, h, t, tone=tone, size=11, bold=True)
    for x in (124, 274, 424):
        s.arrow(x, y + h / 2, x + 39, y + h / 2, color="muted", sw=1.6)
    s.text(294, y + h + 16, "linear economy: take, make, use, dispose", size=10, color="muted", italic=True)
    # loops (start and end 1px outside the boxes)
    t = y - 1
    s.path("M346,%s C346,118 402,118 402,%s" % (t, t), color="green", sw=2.2, head="end")
    s.text(374, 112, "R3–R4 reuse, repair", size=10, color="green", bold=True)
    s.path("M330,%s C330,72 240,72 240,%s" % (t, t), color="green", sw=1.8, head="end")
    s.text(262, 66, "R5–R7 refurbish, remanufacture,", size=10, color="green", bold=True, anchor="start")
    s.text(262, 79, "repurpose", size=10, color="green", bold=True, anchor="start")
    b = y + h + 1
    s.path("M519,%s C519,312 69,312 69,%s" % (b, b), color="orange", sw=1.6, head="end")
    s.text(294, 300, "R8 recycle: material back into production, least value kept", size=10, color="orange", bold=True)
    s.arrow(556, b, 556, b + 30, color="red", sw=1.4)
    s.text(548, b + 44, "R9 recover", size=10, color="red", anchor="start", bold=True)
    s.text(548, b + 56, "energy", size=10, color="red", anchor="start")
    s.box(84, 22, 160, 52, "R0–R2: refuse, rethink, reduce material", tone="purple", title="Design", size=10.5)
    s.arrow(200, 74, 200, t, color="purple", sw=1.6)
    s.text(534, 150, "tighter loop = more value kept", size=10, color="muted", italic=True, anchor="middle")
    s.box(440, 18, 188, 112, "300 kg of material over a washing machine's life / 2,000 washes = **0.15 kg per wash**. Repairs add 20 kg and double "
          "the life: 320 / 4,000 = **0.08 kg** (−47%).", tone="blue", title="MIPS: material per unit of service", size=10, title_size=10.5,
          align="start")
    return s.render()


def fig_carbon():
    s = Svg(640, 300, "Carbon waterfall of an illustrative manufacturer: 100 kilotonnes baseline (scope 1: 12, scope 2: 18, scope 3: 70), "
                      "cuts of 18, 8 and 24 leave a residual of 50, offset to reach carbon neutral.")
    base, sc = 232, 1.9
    slot, x0, bw = 82, 30, 58

    def top(v):
        return base - v * sc
    cols = [
        ("Baseline", None, None),
        ("Renewable\nelectricity", 100, 82),
        ("Electric fleet,\nplant heat", 82, 74),
        ("Suppliers and\nproduct use", 74, 50),
        ("Residual", None, None),
        ("Offsets or\nremovals", 50, 0),
        ("Net", None, None),
    ]
    for i, (lab, hi, lo) in enumerate(cols):
        x = x0 + i * slot
        if i == 0:
            yy = base
            for v, t, c in [(12, "S1 12", "#6b3fb3"), (18, "S2 18", "#2f5bd3"), (70, "Scope 3: 70", "#576274")]:
                s.rect(x, yy - v * sc, bw, v * sc, fill=c, stroke=c, rx=2, opacity=0.85)
                s.text(x + bw / 2, yy - v * sc / 2 + 4, t, size=9.5, color="#ffffff", bold=True)
                yy -= v * sc
            s.text(x + bw / 2, top(100) - 6, "100 kt", size=11, bold=True)
        elif i == 4:
            s.rect(x, top(50), bw, 50 * sc, fill="#b8460f", stroke="#b8460f", rx=2, opacity=0.85)
            s.text(x + bw / 2, top(50) - 6, "50 kt", size=11, bold=True)
        elif i == 6:
            s.line(x, base - 1, x + bw, base - 1, color="green", sw=3)
            s.text(x + bw / 2, base - 10, "0", size=12, bold=True, color="green")
        else:
            c = "#1f7a4d" if i < 5 else "#b03a3a"
            s.rect(x, top(hi), bw, (hi - lo) * sc, fill=c, stroke=c, rx=2, opacity=0.8)
            s.text(x + bw / 2, top(hi) - 6, "−%d" % (hi - lo), size=11, bold=True, color="green" if i < 5 else "red")
            s.line(x - (slot - bw), top(hi), x, top(hi), color="muted", dash="3 2")
        for j, ln in enumerate(lab.split("\n")):
            s.text(x + bw / 2, base + 15 + j * 12, ln, size=9.5, color="muted")
    s.line(x0 - 6, base, x0 + 6 * slot + bw + 6, base, color="muted")
    s.text(x0 + 1.5 * slot + bw / 2 + 40, 290, "cut first: −50%", size=10.5, color="green", bold=True)
    s.text(x0 + 5 * slot + bw / 2, 290, "carbon neutral", size=10.5, color="green", bold=True)
    s.box(372, 22, 256, 74, "Net-zero standards ask for about **90%** cuts and offsets only for the residual. Here half is still offset: "
          "carbon neutral, not net zero.", tone="orange", size=10, align="start")
    s.text(372, 112, "S1 own fuel; S2 bought electricity; S3 value chain", size=9.5, color="muted", anchor="start")
    return s.render()


def mini_circular():
    s = Svg(200, 110, "Left: a straight take-make-dispose arrow ending in a cross. Right: a closed loop arrow.")
    s.arrow(10, 40, 80, 40, color="muted", sw=1.8)
    s.line(84, 34, 94, 46, color="red", sw=2)
    s.line(94, 34, 84, 46, color="red", sw=2)
    s.text(50, 62, "linear", size=9.5, color="muted", bold=True)
    s.text(50, 76, "take, make, dispose", size=9, color="muted")
    s.path("M150,18 A24,24 0 1 1 127,40", color="green", sw=2.4, head="end")
    s.text(150, 46, "R", size=12, color="green", bold=True)
    s.text(150, 84, "circular", size=9.5, color="green", bold=True)
    s.text(150, 97, "reuse, repair, recycle", size=9, color="green")
    return s.render()


# ------------------------------------------------------------------ 8.5 HR cycle
def fig_hr():
    s = Svg(640, 372, "The HR cycle in three bands (attract and select; develop; retain) inside the external environment, the five strategic "
                      "HR decisions on the right, a selection funnel and the cost of an unfair dismissal in Spain.")
    s.rect(6, 6, 628, 24, fill="grey", stroke="line", rx=6)
    s.text(320, 22, "External environment: economy, technology (remote work), unions and labour law (dismissal, Rider Law)", size=10.5, color="muted")
    bands = [(38, 110, "1. Attract\nand select", "blue"), (154, 58, "2. Develop", "green"), (218, 58, "3. Retain", "orange")]
    for y, h, lab, tone in bands:
        f, st = _soft(tone)
        s.rect(8, y, 470, h, fill=f, stroke=st, rx=6, sw=1)
        s.text(16, y + h / 2 - (6 if "\n" in lab else -4), lab, size=10.5, color=st, anchor="start", bold=True)
    # band 1: planning forks into recruitment (shortage) or decruitment (surplus), then selection
    s.box(96, 66, 108, 52, "job analysis, description, specification", tone="white", title="Planning", size=9.5, title_size=10.5)
    s.box(240, 42, 124, 48, "internet, referrals, campus, headhunters", tone="white", title="Recruitment", size=9.5, title_size=10.5)
    s.box(240, 96, 124, 48, "attrition, early retirement, layoffs", tone="red", title="Decruitment", size=9.5, title_size=10.5)
    s.box(386, 62, 88, 60, "tests, work samples, interviews", tone="white", title="Selection", size=9.5, title_size=10.5)
    s.line(204, 92, 222, 92, color="muted", sw=1.4)
    s.path("M222,92 L222,66 L239,66", color="blue", sw=1.4, head="end")
    s.path("M222,92 L222,120 L239,120", color="red", sw=1.4, head="end")
    s.text(218, 62, "shortage", size=9, color="blue", anchor="end")
    s.text(218, 132, "surplus", size=9, color="red", anchor="end")
    s.path("M364,66 L374,66 L374,92 L385,92", color="blue", sw=1.4, head="end")
    xs, bw = [96, 236, 376], 98
    row2 = [("Orientation", "the job and the company"), ("Training", "on the job, rotation, mentoring, e-learning"),
            ("Managers", "development, formal or informal")]
    row3 = [("Performance", "appraisal against standards"), ("Pay and benefits", "fixed, variable, benefits"),
            ("Career", "promotion, then exit or retirement")]
    for y, row in ((161, row2), (225, row3)):
        for i, (t, d) in enumerate(row):
            s.box(xs[i], y, bw + (18 if i == 1 else 0), 44, d, tone="white", title=t, size=9.5, title_size=10.5)
        s.arrow(xs[0] + bw, y + 22, xs[1] - 1, y + 22, color="muted")
        s.arrow(xs[1] + bw + 18, y + 22, xs[2] - 1, y + 22, color="muted")
    # funnel
    s.text(16, 292, "Selection funnel (illustrative)", size=10.5, anchor="start", bold=True)
    fun = [("400", "applicants"), ("80", "screened"), ("20", "interviewed"), ("5", "offers"), ("4", "hires")]
    prev = None
    for i, (n, t) in enumerate(fun):
        x = 16 + i * 92
        w = 80 - i * 9
        left = x + (80 - w) / 2
        s.rect(left, 300, w, 26, fill="#2f5bd3", stroke="#2f5bd3", rx=4, opacity=0.25 + 0.15 * i)
        s.text(x + 40, 318, n, size=11.5, bold=True)
        s.text(x + 40, 340, t, size=9.5, color="muted")
        if prev is not None:
            s.arrow(prev + 1, 313, left - 1, 313, color="muted", sw=1.2)
        prev = left + w
    s.text(16, 362, "yield = 4 / 400 = 1%: source 100 candidates for every hire", size=10, anchor="start", color="blue", bold=True)
    # five decisions
    rx = 494
    s.text(rx + 70, 48, "Five strategic decisions", size=11, bold=True)
    dec = [("1 Selection, promotion", "make or buy talent"), ("2 Appraisal", "process or results"),
           ("3 Incentives", "position or performance"), ("4 Management dev.", "build or spot skills"),
           ("5 Labour relations", "unions, participation")]
    for i, (t, d) in enumerate(dec):
        s.box(rx, 56 + i * 40, 140, 35, d, tone="blue", title=t, size=9.5, title_size=10)
    s.box(rx, 260, 140, 104, "Unfair dismissal (Spain): 33 days per year, max 24 months. 6 years on €36k: 36,000 / 365 × 33 × 6 = **€19.5k**",
          tone="orange", size=9.5, align="start")
    return s.render()


def fig_selection():
    s = Svg(640, 236, "Selection decision outcomes for 100 candidates: 24 correct accepts, 56 correct rejects, 6 accept errors and 14 reject errors.")
    X0, Y0, cw, ch = 150, 40, 130, 72
    s.text(X0 + cw / 2, 30, "Accept", size=11.5, bold=True)
    s.text(X0 + cw + 6 + cw / 2, 30, "Reject", size=11.5, bold=True)
    s.text(X0 + cw + 3, 14, "Selection decision", size=10.5, color="muted")
    s.text(X0 - 10, Y0 + ch / 2 + 4, "Later successful", size=10.5, anchor="end")
    s.text(X0 - 10, Y0 + ch + 6 + ch / 2 + 4, "Later unsuccessful", size=10.5, anchor="end")
    cells = [(0, 0, "Correct decision", "24", "green"), (1, 0, "Reject error", "14", "orange"),
             (0, 1, "Accept error", "6", "red"), (1, 1, "Correct decision", "56", "green")]
    for c, r, t, n, tone in cells:
        x, y = X0 + c * (cw + 6), Y0 + r * (ch + 6)
        f, st = _soft(tone)
        s.rect(x, y, cw, ch, fill=f, stroke=st, rx=6)
        s.text(x + cw / 2, y + 30, n, size=18, bold=True, color=st)
        s.text(x + cw / 2, y + 52, t, size=10.5)
    s.text(X0 + cw + 3, Y0 + 2 * ch + 28, "100 candidates; job performance known a year later", size=10, color="muted")
    rx = 432
    s.box(rx, 34, 196, 46, "24 / 30 hired succeed = **80%**", tone="green", title="Hit rate", size=10.5)
    s.box(rx, 88, 196, 46, "14 / 38 good candidates lost = **37%**", tone="orange", title="Talent missed", size=10.5)
    s.box(rx, 142, 196, 66, "Valid: predicts job performance. Reliable: same result every time. Work samples cut both errors.",
          tone="blue", size=10, align="start")
    return s.render()


def mini_hr():
    s = Svg(200, 110, "A circular cycle with four stops: hire, develop, retain, retire.")
    cx, cy, r = 100, 55, 34
    s.path("M%s,%s A%s,%s 0 1 1 %s,%s" % (cx, cy - r, r, r, cx - 1, cy - r), color="blue", sw=1.8)
    pts = [(cx, cy - r, "hire", 0, -6), (cx + r, cy, "develop", 8, 4), (cx, cy + r, "retain", 0, 16), (cx - r, cy, "retire", -8, 4)]
    for x, y, t, dx, dy in pts:
        s.circle(x, y, 5, tone="solid_blue")
        s.text(x + dx, y + dy, t, size=9.5, anchor="start" if dx > 0 else ("end" if dx < 0 else "middle"), bold=True)
    s.text(cx, cy + 4, "strategy", size=9, color="muted")
    return s.render()


# ------------------------------------------------------------------ 8.6 appraisal and pay
def fig_perf():
    s = Svg(640, 350, "Seven appraisal methods plotted by time and cost to run against how specific their evidence is, coloured by what they "
                      "judge; right, SMART goals against FAST goals.")
    X0, Y0, W, H = 58, 20, 346, 262

    def px(v):
        return X0 + (v - 0.5) / 4.5 * W

    def py(v):
        return Y0 + H - (v - 0.5) / 4.5 * H
    s.rect(X0, Y0, W, H, fill="white", stroke="line", rx=4)
    pts = [(1.0, 1.2, "Written essay", "easy, says more about the writer", "grey", "start"),
           (1.5, 2.6, "Graphic rating scale", "numbers, little depth", "grey", "start"),
           (2.3, 3.5, "Multiperson comparison", "ranks people; legal risk", "grey", "start"),
           (3.0, 2.0, "Critical incident", "vivid, hard to quantify", "blue", "start"),
           (4.1, 4.1, "BARS", "scale anchored in real behaviours", "blue", "end"),
           (3.4, 4.75, "MBO (APO)", "results against agreed goals", "green", "end"),
           (4.6, 3.15, "360°", "boss, peers, reports, clients", "blue", "end")]
    for a, b, t, d, tone, side in pts:
        x, y = px(a), py(b)
        st = TONES[tone][1] if tone != "grey" else "#576274"
        s.circle(x, y, 6, fill=st, stroke="#ffffff", sw=1.5)
        dx = 10 if side == "start" else -10
        s.text(x + dx, y - 1, t, size=10.5, anchor=side, bold=True)
        s.text(x + dx, y + 12, d, size=9.5, anchor=side, color="muted")
    s.arrow(X0, Y0 + H + 14, X0 + W, Y0 + H + 14, color="muted", sw=1.2)
    s.text(X0 + W / 2, Y0 + H + 30, "Time and cost to run →", size=11, bold=True)
    s.arrow(X0 - 14, Y0 + H, X0 - 14, Y0, color="muted", sw=1.2)
    s.vtext(X0 - 26, Y0 + H / 2, "How specific and comparable the evidence", size=11)
    s.legend(X0, Y0 + H + 52, [("grey", "overall judgement"), ("blue", "behaviour"), ("green", "results")], size=10)
    # SMART vs FAST
    rx = 430
    s.text(rx + 48, 30, "SMART", size=12, bold=True, color="blue")
    s.text(rx + 152, 30, "FAST", size=12, bold=True, color="green")
    smart = [("S", "Specific"), ("M", "Measurable"), ("A", "Achievable"), ("R", "Realistic"), ("T", "Time-bound")]
    fast = [("F", "Frequently discussed"), ("A", "Ambitious"), ("S", "Specific"), ("T", "Transparent")]
    for i, (l, w) in enumerate(smart):
        y = 42 + i * 34
        s.rect(rx, y, 26, 26, fill="#2f5bd3", stroke="#2f5bd3", rx=4)
        s.text(rx + 13, y + 18, l, size=12, color="#ffffff", bold=True)
        s.text(rx + 32, y + 17, w, size=10.5, anchor="start")
    for i, (l, w) in enumerate(fast):
        y = 42 + i * 34
        s.rect(rx + 104, y, 26, 26, fill="#1f7a4d", stroke="#1f7a4d", rx=4)
        s.text(rx + 117, y + 18, l, size=12, color="#ffffff", bold=True)
        s.box(rx + 132, y - 2, 74, 30, w, tone="none", size=10, align="start", pad=4)
    s.box(rx, 222, 200, 90, "FAST keeps goals alive during the year: reviewed often, stretching and visible to everyone. SMART checks how "
          "each goal is written.", tone="grey", size=10, align="start")
    return s.render()


def fig_bonus():
    s = Svg(640, 270, "Termoibérica Mexico country manager bonus: old scheme 80 percent units pays 96 percent of target, 28.8 thousand euros; "
                      "a balanced scheme pays 40 percent, 12.1 thousand euros.")
    s.text(20, 20, "Weights of the bonus", size=11.5, anchor="start", bold=True)
    sc = 2.6
    schemes = [("Old", [("Units 80%", 80, "#b8460f"), ("other 20%", 20, "#c3ccd9")]),
               ("New", [("Margin 30%", 30, "#1f7a4d"), ("Service 25%", 25, "#2f5bd3"), ("Installers 25%", 25, "#6b3fb3"), ("Units 20%", 20, "#b8460f")])]
    for i, (lab, segs) in enumerate(schemes):
        y = 34 + i * 44
        s.text(20, y + 20, lab, size=11, anchor="start", bold=True)
        x = 56
        for t, v, c in segs:
            s.rect(x, y, v * sc, 30, fill=c, stroke="#ffffff", rx=3, sw=1.5, opacity=0.9)
            name, pct = t.rsplit(" ", 1)
            col = "#ffffff" if c != "#c3ccd9" else "fg"
            s.text(x + v * sc / 2, y + 13, name, size=9, color=col, bold=True)
            s.text(x + v * sc / 2, y + 25, pct, size=9, color=col)
            x += v * sc
    # attainment table
    s.text(20, 146, "Mexico, 2026 (illustrative attainment)", size=11, anchor="start", bold=True)
    hdr = ["Driver", "Attainment", "Old", "New"]
    xs = [20, 174, 246, 300]
    for x, h in zip(xs, hdr):
        s.text(x, 166, h, size=10, anchor="start", color="muted", bold=True)
    rows = [("Units (with 30% discounts)", "95%", "76.0", "19.0"), ("Margin (−8.5% vs +5%)", "0%", "", "0.0"),
            ("Service: lead time 6 vs 4 wk", "50%", "", "12.5"), ("Certified installers 35 / 100", "35%", "", "8.75"),
            ("Other (discretionary)", "100%", "20.0", "")]
    for i, r in enumerate(rows):
        y = 184 + i * 16
        for x, v in zip(xs, r):
            s.text(x, y, v, size=9.5, anchor="start")
    s.line(20, 262 - 2, 336, 262 - 2, color="line")
    # payout bars
    bx = 380
    s.text(bx + 120, 20, "Bonus paid (target €30k)", size=11.5, bold=True)
    s.vbars(bx, 30, 240, 210, [("Old scheme", 28.8, "orange"), ("New scheme", 12.1, "green")], vmax=30, fmt="€{:g}k", size=11)
    s.text(bx + 60, 262, "96% of target", size=10, color="orange", bold=True)
    s.text(bx + 180, 262, "40% of target", size=10, color="green", bold=True)
    return s.render()


def mini_perf():
    s = Svg(200, 110, "Stacked pay-mix bar: fixed salary, variable pay, benefits and emotional salary.")
    segs = [("fixed", 80, "#2f5bd3"), ("variable", 40, "#1f7a4d"), ("benefits", 32, "#6b3fb3"), ("emotional", 28, "#b8460f")]
    x = 10
    mids = []
    for t, w, c in segs:
        s.rect(x, 26, w, 28, fill=c, stroke="#ffffff", rx=3, sw=1.5, opacity=0.9)
        mids.append(x + w / 2)
        x += w
    s.text(mids[0], 20, "fixed", size=9, color="muted")
    s.text(mids[2], 20, "benefits", size=9, color="muted")
    s.text(mids[1], 66, "variable", size=9, color="muted")
    s.text(190, 66, "emotional", size=9, color="muted", anchor="end")
    s.text(100, 88, "goal → appraisal → pay", size=10, color="fg", bold=True)
    s.text(100, 103, "you get what you pay for", size=9.5, color="orange", italic=True)
    return s.render()


# ------------------------------------------------------------------ backup slides
_TONE_HEX = {"grey": "#c3ccd9", "blue": "#2f5bd3", "green": "#1f7a4d", "red": "#b03a3a", "orange": "#b8460f", "purple": "#6b3fb3"}


def _leader(s, x, y_axis, bx, w, y_box):
    """Dashed leader from a dot on a time axis to its box: straight if the dot is under the box, else an elbow to the box centre."""
    if bx + 6 < x < bx + w - 6:
        s.line(x, y_axis, x, y_box, color="muted", dash="2 2")
    else:
        ym = (y_axis + y_box) / 2
        s.path("M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f L%.1f,%.1f" % (x, y_axis, x, ym, bx + w / 2, ym, bx + w / 2, y_box), color="muted", dash="2 2")


def fig_dbm_calc():
    s = Svg(640, 290, "Termoibérica warranty app: 30,000 units registered a year, 20% of owners buy a 120 euro maintenance plan, 720,000 "
                      "euros a year of recurring revenue; on the DBM grid the app moves the company from supplier towards omnichannel.")
    s.text(20, 18, "Termoibérica: a warranty-registration app (illustrative numbers from the text)", size=11.5, bold=True, anchor="start")
    chain = [("Units registered", "30,000 a year", "grey"), ("Owners who buy a plan", "× 20% = 6,000", "blue"),
             ("Price of the plan", "× €120 a year", "blue"), ("Recurring revenue", "= **€720k** a year", "solid_green")]
    w, g = 134, 22
    for i, (t, d, tone) in enumerate(chain):
        x = 20 + i * (w + g)
        s.box(x, 30, w, 52, d, title=t, tone=tone, size=11, title_size=10.5)
        if i:
            s.arrow(x - g + 1, 56, x - 1, 56, color="muted", sw=1.4)
    s.text(20, 102, "plus data on how and where each unit is used: the asset of an omnichannel firm", size=10, color="blue",
           italic=True, anchor="start")
    # small grid with the move
    cx, cw, ch = [70, 186], 110, 50
    ry = [126, 200]
    cells = [(0, 0, "Omnichannel", "with the app", "blue"), (1, 0, "Ecosystem driver", "", "grey"),
             (0, 1, "Supplier", "Termoibérica today", "orange"), (1, 1, "Modular producer", "", "grey")]
    for c, r, t, d, tone in cells:
        s.box(cx[c], ry[r], cw, ch, d, title=t, tone=tone, size=9.5, title_size=10.5)
    s.arrow(cx[0] + 55, ry[1] - 1, cx[0] + 55, ry[0] + ch + 1, color="blue", sw=1.6)
    s.text(cx[0] + 62, ry[1] - 8, "go direct", size=9.5, color="blue", bold=True, anchor="start")
    s.vtext(52, 188, "end-customer knowledge", size=9.5, color="muted", bold=False)
    s.text(cx[0] + cw / 2, 266, "value chain", size=9.5, color="muted")
    s.text(cx[1] + cw / 2, 266, "ecosystem", size=9.5, color="muted")
    rx, rw = 322, 300
    s.box(rx, 122, rw, 46, "installers and online marketplaces gain power over price and margin", title="Risk of staying a supplier",
          tone="red", size=10, title_size=10.5, align="start")
    s.box(rx, 174, rw, 46, "an API that connects the heat pumps to smart-home platforms", title="The other exit: modular producer",
          tone="purple", size=10, title_size=10.5, align="start")
    s.box(rx, 226, rw, 50, "quadrant with evidence, the move, and its value: €720k a year plus the data", title="In the answer",
          tone="green", size=10, title_size=10.5, align="start")
    return s.render()


def fig_dbm_netflix():
    s = Svg(640, 266, "Netflix on a timeline: 1999 DVD-by-mail subscription, 2007 streaming, 2013 its own series, 2022 and 2023 an "
                      "ad-supported plan and paid sharing, end of 2024 more than 300 million paid memberships.")
    Y = 132

    def px(yr):
        return 40 + (yr - 1997) * 20.4
    s.line(px(1997), Y, px(2025.5), Y, color="muted", sw=1.4)
    for yr in (2000, 2005, 2010, 2015, 2020, 2025):
        s.line(px(yr), Y - 3, px(yr), Y + 3, color="muted")
        s.text(px(yr), Y + 15, str(yr), size=9.5, color="muted")
    ev = [(1999, 92, "up", "1999: DVD by mail", "a subscription that owns the customer relationship (experience)", "blue"),
          (2007, 250, "down", "2007: streaming", "the service on every screen (platform)", "blue"),
          (2013, 372, "up", "2013: its own series", "content nobody else has (content)", "blue"),
          (2022.5, 506, "down", "2022 and 2023", "an ad-supported plan, then paid sharing: more revenue per member", "orange"),
          (2024.9, 560, "up", "End of 2024", "more than 300 million paid memberships", "green")]
    w, bh = 140, 62
    for yr, c, side, t, d, tone in ev:
        x = px(yr)
        bx = min(max(c - w / 2, 8), 632 - w)
        by = 26 if side == "up" else 172
        _leader(s, x, Y - 5 if side == "up" else Y + 5, bx, w, by + bh + 1 if side == "up" else by - 1)
        s.circle(x, Y, 4, tone="grey", fill=_TONE_HEX[tone], stroke=_TONE_HEX[tone])
        s.box(bx, by, w, bh, d, title=t, tone=tone, size=9.5, title_size=10.5)
    s.text(20, 256, "Around it: device makers, telecom operators and producers. The course places Netflix as an ecosystem driver.",
           size=10, color="muted", anchor="start", italic=True)
    return s.render()


def fig_platform_calc():
    s = Svg(640, 290, "Contribution of one delivery order: commission 8.00 plus delivery fee 2.90, minus courier 5.00, promotions 1.50 and "
                      "card fees 0.80, leaves 3.60; fixed costs of 900,000 a month need 250,000 orders.")
    s.text(206, 18, "One order with a €40 basket (fictional app, €)", size=11.5, bold=True)
    base, k = 236, 14.5
    bars = [("Commission", "20% × 40", 0, 8.0, "green", "+8.00"), ("Delivery", "fee", 8.0, 10.9, "green", "+2.90"),
            ("Courier", "pay", 5.9, 10.9, "red", "−5.00"), ("Promo-", "tions", 4.4, 5.9, "red", "−1.50"),
            ("Card fees", "2% × 40", 3.6, 4.4, "red", "−0.80"), ("Contri-", "bution", 0, 3.6, "blue", "3.60")]
    level = None
    for i, (l1, l2, lo, hi, tone, txt) in enumerate(bars):
        x = 26 + i * 64
        s.rect(x, base - hi * k, 44, (hi - lo) * k, fill=_TONE_HEX[tone], stroke=_TONE_HEX[tone], rx=2, opacity=0.85)
        s.text(x + 22, base - hi * k - 5, txt, size=10.5, bold=True, color="red" if tone == "red" else ("blue" if tone == "blue" else "fg"))
        s.text(x + 22, base + 14, l1, size=10, color="muted")
        s.text(x + 22, base + 26, l2, size=10, color="muted")
        if level is not None:
            s.line(x - 20, base - level * k, x, base - level * k, color="muted", dash="2 2")
        level = hi if tone == "green" else lo
    s.line(16, base, 402, base, color="muted")
    s.text(16, 282, "8 + 2.90 − 5 − 1.50 − 0.80 = €3.60 per order", size=10.5, bold=True, color="blue", anchor="start")
    rx, rw = 428, 200
    s.text(rx + rw / 2, 18, "Break-even per month", size=11.5, bold=True)
    s.box(rx, 30, rw, 44, "€900k a month", title="Fixed costs", tone="grey", size=10.5, title_size=10.5)
    s.arrow(rx + rw / 2, 75, rx + rw / 2, 91, color="muted", sw=1.3)
    s.box(rx, 92, rw, 44, "÷ €3.60 per order", title="Contribution", tone="blue", size=10.5, title_size=10.5)
    s.arrow(rx + rw / 2, 137, rx + rw / 2, 153, color="muted", sw=1.3)
    s.box(rx, 154, rw, 54, "**250,000** orders a month, about 8,300 a day", title="Break-even volume", tone="solid_blue", size=10.5,
          title_size=10.5)
    s.box(rx, 216, rw, 66, "Levers: density lowers the €5 courier cost; fewer promotions once the network holds the customers.",
          tone="green", size=10, align="start")
    return s.render()


def fig_platform_ltv():
    s = Svg(640, 290, "Meal-kit subscription: 21 euros of monthly margin; LTV is 210 at 10% churn, 270 at 7.8% and 420 at 5%, against a "
                      "CAC of 90 and the healthy line of 3 times CAC, 270.")
    s.text(246, 18, "LTV of one subscriber at three churn rates (fictional meal kit, €)", size=11.5, bold=True)
    base, k = 236, 0.42
    for v, lab, txt in [(90, "CAC €90", "red"), (270, "3 × CAC = €270", "green")]:
        s.line(104, base - v * k, 398, base - v * k, color=txt, dash="5 3", sw=1.4)
        s.text(98, base - v * k + 4, lab, size=10, color=txt, bold=True, anchor="end")
    for i, (churn, sub, v, tone) in enumerate([("churn 10%", "(today)", 210, "orange"), ("churn 7.8%", "", 270, "blue"),
                                                ("churn 5%", "", 420, "green")]):
        x = 122 + i * 96
        s.rect(x, base - v * k, 60, v * k, fill=_TONE_HEX[tone], stroke=_TONE_HEX[tone], rx=2, opacity=0.85)
        s.text(x + 30, base - v * k + 16, "€%d" % v, size=11, bold=True, color="#ffffff")
        s.text(x + 30, base - v * k + 30, "%.1f × CAC" % (v / 90), size=9.5, color="#ffffff")
        s.text(x + 30, base + 15, churn, size=10, color="fg", bold=True)
        if sub:
            s.text(x + 30, base + 28, sub, size=10, color="muted")
    s.line(104, base, 398, base, color="muted")
    rx, rw = 424, 204
    s.box(rx, 30, rw, 44, "€60 × 35% = **€21**", title="Monthly margin", tone="grey", size=10.5, title_size=10.5)
    s.box(rx, 80, rw, 56, "21 / 0.10 = **€210**; 210 / 90 = **2.3**, below 3", title="LTV = margin / churn", tone="orange", size=10.5,
          title_size=10.5)
    s.box(rx, 142, rw, 64, "churn ≤ 21 / 270 = **7.8%**, or CAC ≤ 210 / 3 = **€70**", title="For LTV / CAC = 3", tone="blue", size=10.5,
          title_size=10.5)
    s.box(rx, 212, rw, 64, "Retention is the cheaper lever: skip-a-week options and menu variety attack churn.", tone="green", size=10,
          align="start")
    return s.render()


def fig_esg_calc():
    s = Svg(640, 286, "Six topics of a fictional food company with their stakeholder and business scores against a 3.5 threshold: packaging "
                      "waste and farm water are material; salt and sugar and farmers' income are manage and report; plant energy is a "
                      "business risk; board diversity is monitor.")
    T1, T2, U = 196, 336, 20
    s.text(20, 22, "Topic (fictional food company)", size=10.5, bold=True, anchor="start", color="muted")
    s.text(T1 + 50, 22, "Stakeholders", size=10.5, bold=True, color="muted")
    s.text(T2 + 50, 22, "Business", size=10.5, bold=True, color="muted")
    s.text(470, 22, "Verdict", size=10.5, bold=True, anchor="start", color="muted")
    rows = [("Packaging waste", 4.5, 4.2, "Material", "green"), ("Water use on farms", 3.8, 4.4, "Material", "green"),
            ("Salt and sugar", 4.6, 3.2, "Manage and report", "orange"), ("Farmers' income", 4.0, 2.9, "Manage and report", "orange"),
            ("Plant energy", 3.0, 3.8, "Business risk", "purple"), ("Board diversity", 2.8, 2.0, "Monitor", "grey")]
    y0 = 40
    for i, (t, a, b, verdict, tone) in enumerate(rows):
        y = y0 + i * 34
        s.text(20, y + 11, t, size=10.5, anchor="start")
        for X, v in ((T1, a), (T2, b)):
            c = _TONE_HEX["green"] if v >= 3.5 else _TONE_HEX["grey"]
            s.line(X, y + 7, X + 5 * U, y + 7, color="light", sw=1)
            s.rect(X, y, v * U, 14, fill=c, stroke=c, rx=2, opacity=0.85)
            s.text(X + 5 * U + 6, y + 11, "%.1f" % v, size=10, bold=True, anchor="start", color="green" if v >= 3.5 else "muted")
        s.pill(470, y - 3, verdict, tone=tone, size=10)
    for X in (T1, T2):
        s.line(X + 3.5 * U, y0 - 6, X + 3.5 * U, y0 + 5 * 34 + 20, color="red", dash="3 2")
        s.text(X + 3.5 * U, y0 + 5 * 34 + 32, "3.5", size=9.5, color="red", bold=True)
    s.text(20, 262, "Material = both scores at or above 3.5 (green bars). Targets for the two material topics:", size=10, anchor="start")
    s.text(20, 278, "100% recyclable packaging by 2028 (% of tonnes); −20% litres of water per kg of product by 2030.", size=10,
           anchor="start", color="green", bold=True)
    return s.render()


def fig_esg_value():
    s = Svg(640, 280, "How sustainability creates value: revenue, cost, talent, and risk and cost of capital, each with an example; a green "
                      "bond 0.2 points cheaper on 50 million saves 100,000 a year.")
    s.box(14, 106, 120, 64, "Value from sustainability", tone="solid_green", size=11.5, bold=True)
    l1 = [("Revenue", "price and volume"), ("Cost", "per unit of service"), ("Talent", "attract and keep"), ("Risk and capital", "cheaper money")]
    l2 = ["customers pay for efficient products; subsidies and new markets (heat pumps in the energy transition)",
          "less energy and material per unit of service (MIPS, 8.4.1)",
          "easier to hire and keep good people, which lowers hiring cost (8.5.1)",
          "a green bond 0.2 points cheaper on €50m saves 0.002 × 50m = **€100k a year**"]
    ys = [16 + i * 62 for i in range(4)]
    s.line(135, 138, 152, 138, color="muted")
    s.line(152, ys[0] + 25, 152, ys[-1] + 25, color="muted")
    for y, (t, d), d2 in zip(ys, l1, l2):
        s.line(152, y + 25, 169, y + 25, color="muted")
        s.box(170, y, 130, 50, d, title=t, tone="green", size=10, title_size=11)
        s.arrow(301, y + 25, 329, y + 25, color="muted", sw=1.3)
        s.box(330, y, 298, 50, d2, tone="white", size=10, align="start")
    s.text(14, 272, "Each branch ends in the profit tree (5.1.1): price, volume, cost or the cost of capital.", size=10, color="muted",
           anchor="start", italic=True)
    return s.render()


def fig_circ_calc():
    s = Svg(640, 286, "Emissions of a fictional manufacturer: scope 1 from 20 to 10, scope 2 from 30 to 15, scope 3 from 150 to 105 kilotonnes; "
                      "70 kt of cuts, 35% of the total; scope 3 is 75%; offsetting the 130 kt left at 15 euros costs 1.95 million a year.")
    s.text(160, 18, "Emissions by scope, today and 2030 target (kt CO2e)", size=11.5, bold=True)
    base, k = 236, 1.1
    groups = [("Scope 1", "−50%", 20, 10), ("Scope 2", "−50%", 30, 15), ("Scope 3", "−30%", 150, 105)]
    for i, (lab, cut, a, b) in enumerate(groups):
        x = 44 + i * 92
        s.rect(x, base - a * k, 32, a * k, fill=_TONE_HEX["grey"], stroke=_TONE_HEX["grey"], rx=2)
        s.rect(x + 36, base - b * k, 32, b * k, fill=_TONE_HEX["green"], stroke=_TONE_HEX["green"], rx=2, opacity=0.85)
        s.text(x + 16, base - a * k - 5, str(a), size=10.5, bold=True)
        s.text(x + 52, base - b * k - 5, str(b), size=10.5, bold=True, color="green")
        s.text(x + 34, base + 15, lab, size=10.5, bold=True)
        s.text(x + 34, base + 28, cut, size=10, color="green", bold=True)
    s.line(30, base, 300, base, color="muted")
    s.legend(132, 44, [("grey", "today"), ("solid_green", "2030")], size=10)
    rx, rw = 326, 302
    s.box(rx, 30, rw, 62, "scopes 1 + 2: 50 × 50% = 25 kt; scope 3: 150 × 30% = 45 kt; total **70 kt** of 200 = 35%",
          title="Cuts", tone="green", size=10, title_size=10.5, align="start")
    s.box(rx, 100, rw, 62, "scope 3 = 150 / 200 = **75%** of the total: the plan depends on suppliers and on the use of the products",
          title="Where the tonnes are", tone="blue", size=10, title_size=10.5, align="start")
    s.box(rx, 170, rw, 62, "130 kt left × €15 a tonne = **€1.95m a year**: weak, as net zero expects about 90% cuts first",
          title="Carbon neutral with offsets?", tone="orange", size=10, title_size=10.5, align="start")
    s.text(rx, 254, "€15 per tonne of offsets is an assumption of the example", size=9.5, color="muted", italic=True, anchor="start")
    return s.render()


def fig_circ_ikea():
    s = Svg(640, 306, "The R-ladder from R0 refuse to R9 recover, grouped into design, longer life and materials and energy, with Ikea's moves: "
                      "flat packs reduce, buy-back is reuse, spare parts are repair, recycled materials are recycling.")
    s.text(320, 14, "Ikea on the R-ladder (course case)", size=11.5, bold=True)
    rungs = ["R0 Refuse", "R1 Rethink", "R2 Reduce", "R3 Reuse", "R4 Repair", "R5 Refurbish", "R6 Remanufacture", "R7 Repurpose",
             "R8 Recycle", "R9 Recover"]
    tone_of = lambda i: "purple" if i < 3 else ("green" if i < 8 else ("orange" if i == 8 else "red"))
    Y0, H, X, W = 26, 27, 236, 150
    for i, r in enumerate(rungs):
        s.box(X, Y0 + i * H, W, 23, r, tone=tone_of(i), size=10.5, bold=True)
    for i0, i1, lab, tone in [(0, 2, "design: use less", "purple"), (3, 7, "longer life of the product", "green"),
                              (8, 9, "materials and energy", "orange")]:
        y0, y1 = Y0 + i0 * H + 2, Y0 + i1 * H + 21
        s.line(X - 12, y0, X - 12, y1, color=tone, sw=2)
        s.text(X - 20, (y0 + y1) / 2 + 4, lab, size=10, color=tone, bold=True, anchor="end")
    s.arrow(30, Y0 + 9 * H + 22, 30, Y0 + 1, color="muted", sw=1.4)
    s.vtext(18, Y0 + 4.5 * H + 11, "more of the product's value kept", size=10, color="muted", bold=False)
    moves = [(2, "Flat packs: less volume to ship"), (3, "Buy-back: resells used furniture"), (4, "Spare parts: keep furniture in use"),
             (8, "Recycled materials in new products")]
    for i, t in moves:
        y = Y0 + i * H
        s.box(430, y, 198, 23, t, tone="orange", size=10)
        s.arrow(429, y + 11.5, X + W + 1, y + 11.5, color="orange", sw=1.3)
    s.box(430, 168, 198, 60, "only renewable or recycled materials, and climate positive by 2030", title="Ikea's goals", tone="grey",
          size=10, title_size=10.5, align="start")
    return s.render()


def fig_hr_calc():
    s = Svg(640, 290, "Cutting 60 jobs at a fictional plant: unfair dismissal 27.1 thousand per person, 1.63 million; fair objective "
                      "dismissal 0.99 million; attrition of 54 people in 18 months plus 6 early retirements, about 0.16 million.")
    s.text(20, 18, "600 employees, €30,000 average salary, 10 years of seniority (fictional)", size=11.5, bold=True, anchor="start")
    rows = [("Unfair dismissal", "€82.2 a day (30,000 / 365) × 33 days × 10 years\n= **€27.1k** each; × 60 people = **€1.63m**", "red"),
            ("Fair objective dismissal", "€82.2 × 20 days × 10 years = **€16.4k** each\n× 60 people = **€0.99m**", "orange"),
            ("Attrition and early retirement", "600 × 6% × 1.5 years = **54** leavers; 6 more by\nearly retirement, about 6 × €27k = **€0.16m**",
             "green")]
    for i, (t, d, tone) in enumerate(rows):
        s.box(20, 30 + i * 66, 340, 58, d, title=t, tone=tone, size=10, title_size=10.5, align="start")
    s.text(20, 246, "Caps not reached: 33 × 10 = 330 days, under 24 months;", size=10, color="muted", anchor="start")
    s.text(20, 260, "20 × 10 = 200 days, under 12 months.", size=10, color="muted", anchor="start")
    rx = 384
    s.text(rx + 122, 40, "Cost of cutting 60 jobs (€m)", size=11, bold=True)
    s.hbars(rx, 54, 244, [("Unfair", 1.63, "red"), ("Fair objective", 0.99, "orange"), ("Soft plan", 0.16, "green")],
            bar_h=20, gap=10, label_w=86, fmt="{:.2f}", size=10.5)
    s.box(rx, 156, 244, 80, "The soft plan is ten times cheaper and better for the climate, but slower; the best people often leave "
          "first, so add retention bonuses.", tone="green", size=10, align="start")
    return s.render()


def fig_hr_glovo():
    s = Svg(640, 290, "Glovo-type courier as an employee: 1,200 gross a month times 1.30 social security is 1,560; to match 4.50 per drop "
                      "the courier must deliver 347 orders a month, about 2.2 an hour. Right: cost per order falls as orders per hour rise.")
    s.text(20, 18, "From riders paid per drop to employees (illustrative numbers)", size=11.5, bold=True, anchor="start")
    s.box(20, 32, 320, 50, "paid **€4.50** per drop (8.2.1): a variable cost, nothing when idle", title="Self-employed rider", tone="orange",
          size=10, title_size=10.5, align="start")
    s.box(20, 90, 320, 50, "€1,200 gross a month × 1.30 social security\n= **€1,560**: a fixed cost, paid even when idle", title="Employed rider", tone="blue",
          size=10, title_size=10.5, align="start")
    s.box(20, 148, 320, 64, "1,560 / 4.50 = **347** orders a month; over 160 paid\nhours that is **2.2 orders an hour**",
          title="Orders needed to stay at €4.50 an order", tone="green", size=10, title_size=10.5, align="start")
    s.box(20, 220, 320, 50, "higher fees, more density (orders per hour), automation and better routing", title="How the platform recovers it",
          tone="grey", size=10, title_size=10.5, align="start")
    X0, X1, base, k = 392, 614, 246, 16

    def px(o):
        return X0 + (o - 1) * (X1 - X0) / 2.5

    def py(v):
        return base - v * k
    s.text(503, 40, "Cost per order of an employed courier (€)", size=10.5, bold=True)
    s.line(X0, base, X1, base, color="muted")
    s.line(X0, base, X0, py(10.4), color="muted")
    for v in (0, 5, 10):
        s.text(X0 - 6, py(v) + 3.5, str(v), size=9.5, color="muted", anchor="end")
    for o in (1, 2, 3):
        s.text(px(o), base + 14, str(o), size=9.5, color="muted")
    s.text(503, base + 30, "orders per paid hour", size=10, color="muted")
    pts = [(1 + j * 0.1, 9.75 / (1 + j * 0.1)) for j in range(26)]
    s.path("M" + " L".join("%.1f,%.1f" % (px(o), py(c)) for o, c in pts), color="blue", sw=2)
    s.line(X0, py(4.5), X1, py(4.5), color="orange", dash="5 3", sw=1.3)
    s.text(X1, py(4.5) - 6, "€4.50 per drop", size=10, color="orange", bold=True, anchor="end")
    oe = 9.75 / 4.5
    s.line(px(oe), py(4.5), px(oe), base, color="muted", dash="2 2")
    s.circle(px(oe), py(4.5), 4, tone="solid_blue")
    s.text(px(oe) + 6, base - 8, "2.2", size=10, bold=True, color="blue", anchor="start")
    s.text(px(1.1) + 8, py(9.75 / 1.1) + 4, "9.75 / orders per hour", size=9.5, color="blue", anchor="start")
    return s.render()


def fig_perf_chain():
    s = Svg(640, 236, "One goal of Termoibérica's Mexico country manager followed to the bonus: a FAST goal to certify 100 installers, 35% "
                      "achieved, a 25% weight, 8.75% of the target bonus, 2,625 euros.")
    s.text(20, 18, "Mexico country manager, 2026: one goal from target to euros (Termoibérica, illustrative)", size=11.5, bold=True,
           anchor="start")
    chain = [("FAST goal", "certify 100 installers in Mexico by December 2027, reviewed monthly", "blue"),
             ("Appraisal (MBO)", "35 certified in 2026: 35 / 100 = **35%**", "blue"),
             ("Weight", "certified installers: **25%** of the target bonus", "purple"),
             ("Points earned", "0.25 × 35% = **8.75%** of the target", "purple"),
             ("Pay", "8.75% × €30k = **€2,625**", "solid_green")]
    w, g = 106, 18
    for i, (t, d, tone) in enumerate(chain):
        x = 20 + i * (w + g)
        s.box(x, 32, w, 100, d, title=t, tone=tone, size=10, title_size=10.5)
        if i:
            s.arrow(x - g + 1, 82, x - 1, 82, color="muted", sw=1.4)
    s.box(20, 146, 602, 48, "The four drivers together: margin 0 + service 12.5 + installers 8.75 + units 19 = **40.25%** of the target, "
          "€12.1k (previous slide).", tone="grey", size=10.5)
    s.text(20, 220, "Goal (2.2.1) → appraisal → weight → pay: if one link is vague, the bonus cannot be calculated.", size=10,
           color="muted", anchor="start", italic=True)
    return s.render()


def fig_perf_match():
    s = Svg(640, 274, "Three jobs and the appraisal method that fits each: a country manager with MBO on results, a call-centre agent with "
                      "BARS on behaviours, a leadership role with 360-degree feedback.")
    s.text(320, 18, "Match the method to what the job controls", size=11.5, bold=True)
    cols = [("Country manager", "MBO (APO)", "results against goals agreed in advance", "solid_green",
             "margin, service level, certified installers: the bonus drivers", "time-consuming"),
            ("Call-centre agent", "BARS", "each point of the scale is a real behaviour of the job", "solid_blue",
             "e.g. solves the customer's problem in the first call", "slow and hard to build"),
            ("Leadership role", "360°", "feedback from boss, peers, reports and clients", "solid_blue",
             "how the person leads, decides and communicates, seen from every side", "thorough, but time-consuming")]
    for i, (job, m, md, tone, ev, minus) in enumerate(cols):
        x, w = 20 + i * 208, 184
        s.box(x, 30, w, 36, job, tone="grey", size=11, bold=True)
        s.arrow(x + w / 2, 67, x + w / 2, 87, color="muted", sw=1.3)
        s.box(x, 88, w, 58, md, title=m, tone=tone, size=10, title_size=11.5)
        s.arrow(x + w / 2, 147, x + w / 2, 167, color="muted", sw=1.3)
        s.box(x, 168, w, 58, ev, tone="white", size=10)
        s.text(x + w / 2, 244, "minus: " + minus, size=10, color="red", italic=True)
    s.legend(20, 266, [("solid_green", "judges results"), ("solid_blue", "judges behaviour")], size=10)
    return s.render()


# ------------------------------------------------------------------ chapters
CHAPTERS = [
    dict(
        title="The DBM grid: four digital business models",
        lead="Two questions place any company on the MIT CISR grid: how well does it know the end customer, and does it run a value chain or an ecosystem?",
        mini=mini_dbm(),
        gl="Know the end customer? Run a chain or orchestrate an ecosystem? Four models; drivers earn most, suppliers least.",
        steps=[dict(
            id="u8-dbm",
            title="Supplier, omnichannel, modular producer, ecosystem driver",
            kp="The digital business model framework (marco DBM) of MIT CISR (Weill and Woerner) crosses <b>knowledge of the end customer</b> "
               "(partial or complete) with <b>business design</b> (an integrated value chain the company controls, or an ecosystem of partners). "
               "It gives four models: supplier, omnichannel, modular producer and ecosystem driver. In MIT's surveys ecosystem drivers come first in "
               "revenue growth and margin and suppliers come last. The exam asks you to place a company and say where it should move.",
            fig=fig_dbm(),
            ft="The DBM grid: four digital business models",
            side=["Up means more knowledge of the end customer; right means an ecosystem instead of an own value chain. Arrows are the usual moves.",
                  "Termoibérica sells 92% through installers: partial knowledge and a value chain, so bottom left (supplier)."],
            figs=[dict(t="The calculation: what a warranty app is worth", fig=fig_dbm_calc(),
                       cap="The move from supplier towards omnichannel for Termoibérica, with the numbers of the text.",
                       side=["Volume × take-up × price: the same chain as a bottom-up market sizing (3.6.1).",
                             "The second prize is the data on each installed unit, the asset that moves a supplier towards omnichannel."]),
                  dict(t="Netflix's path to ecosystem driver", fig=fig_dbm_netflix(),
                       cap="The Netflix case on a timeline: each step added a digital advantage and more partners around the service.",
                       side=["DVD by mail already owned the customer relationship; streaming and its own series added the platform and the content.",
                             "The ad plan and paid sharing raise revenue per member: the subscription arithmetic of 8.2.1."])],
            cap="The DBM grid. Each quadrant shows how the model wins, its digital advantage and course examples; the arrows around the grid are the usual moves between models.",
            how=[
                "<b>Placing the company.</b> Ask two questions and answer them with case evidence. (1) Does it know who the end customer is, what they "
                "bought and what they want? If it sells through agents, retailers or installers, its knowledge is partial. (2) Who controls brand, "
                "price, contracts and data? If the company runs its own chain, it is a value chain; if it opens its offer to third parties (even "
                "rivals) and takes a cut, it is an ecosystem. Termoibérica sells 92% through installers and distributors and households barely know "
                "the brand: partial knowledge and a value chain, so a <b>supplier</b>, exposed to losing power as installers and online marketplaces gain it.",
                "<b>Digital advantage.</b> Each model wins with a different asset: suppliers with <b>content</b> (the product itself), omnichannel firms "
                "with <b>customer experience</b>, modular producers with the <b>platform</b> (the processes, data and infrastructure that plug into "
                "others), ecosystem drivers with all three. Netflix shows the path: a DVD-by-mail subscription that owned the customer relationship "
                "(1999), streaming on every screen (2007), its own series from 2013 and more than 300 million paid memberships by the end of 2024, "
                "with device makers, telecom operators and producers around it. The course places it as an ecosystem driver.",
                "<b>The move, with a number.</b> A supplier has two exits: go direct (towards omnichannel) or open APIs (towards modular producer). "
                "For Termoibérica, a warranty-registration app turns the installers' customers into known customers: if 30,000 units a year are "
                "registered and 20% of owners buy a €120 maintenance plan, that is 30,000 × 20% × €120 = <b>€720k</b> of recurring revenue a year, "
                "plus data on how each unit is used. Connecting its heat pumps to smart-home platforms through an API would be the modular route.",
                "<b>In the exam</b>, “Which digital business model does the company follow and how should it evolve?” wants the quadrant with evidence "
                "on both axes, the digital advantage it relies on, the risk of staying there and one concrete move with a target. Do not jump to "
                "“become an ecosystem driver”: only one or two firms per domain manage it, and it needs the capabilities of the other three models.",
            ],
            trap="Being online does not make a company an ecosystem driver. A retailer that sells only its own products in its own app is a value "
                 "chain (omnichannel); the test is whether third parties, even rivals, sell through it and it collects a rent, as Amazon does with "
                 "its marketplace.",
            more='<div class="tbl"><table><thead><tr><th>Model</th><th>How it makes money and competes</th><th>Main risk</th><th>Examples</th></tr></thead><tbody>'
                 "<tr><td>Supplier</td><td>Best product at the best cost and good access to the intermediary; content is the advantage</td><td>Loses power and price as everything goes digital; industry consolidation</td><td>Sony, Vanguard, P&amp;G</td></tr>"
                 "<tr><td>Omnichannel</td><td>Integrated chain that owns the customer relationship and solves life events with bundles; experience is the advantage</td><td>Keeps pushing products in silos instead of integrating channels</td><td>Walmart, BBVA, USAA</td></tr>"
                 "<tr><td>Modular producer</td><td>Plug-and-play product that any ecosystem connects through APIs; platform is the advantage</td><td>Hyper-competitive: only the top three or four earn money; sees only part of the customer data</td><td>PayPal, Amazon Web Services</td></tr>"
                 "<tr><td>Ecosystem driver</td><td>Destination for a domain: strong brand, multi-sided platform, data from every interaction, rents from participants</td><td>Hardest to build; needs all capabilities and robust governance; room for one or two per domain</td><td>Amazon, WeChat, Fidelity, Netflix</td></tr>"
                 "</tbody></table></div>"
                 "<p><b>Digital maturity checklist</b> (course slides): a business strategy driven by digital; digitising the core (customer offer and "
                 "go-to-market, operations, support functions); new digital growth (new products, pilots, venture programmes and incubators); and the "
                 "enablers (ways of working and culture, data and technology, partnerships and ecosystems). The course's warning: digital is about "
                 "talent, not technology. Almost any technology can be bought; the scarce thing is people who can use it.</p>",
            sm=["Two axes: knowledge of the end customer (partial or complete) × business design (value chain or ecosystem).",
                "Supplier (content), omnichannel (experience), modular producer (platform), ecosystem driver (all three); drivers earn most, suppliers least.",
                "Answer = quadrant with evidence + digital advantage + risk + one move with a number."],
            rule="Place it on both axes with evidence, then name the move.",
        )],
    ),
    dict(
        title="Platforms, ecosystems, D2C and subscription",
        lead="Digital models earn money in new ways: matching sides of a market, selling direct and charging every month. Each has its own arithmetic.",
        mini=mini_platform(),
        gl="Platforms grow by network effects; D2C swaps a retailer's margin for data and logistics; subscriptions live on churn.",
        steps=[dict(
            id="u8-platforms",
            title="How platforms, D2C and subscriptions make money",
            kp="A <b>platform</b> (plataforma) creates value by matching groups that need each other (customers, restaurants, couriers) and charging "
               "a commission; it grows through <b>network effects</b>: each new user on one side makes it more valuable to the other. The "
               "<b>ecosystem</b> is the coordinated network of firms, devices and customers that the platform organises. <b>D2C</b> (direct to "
               "consumer) cuts out the intermediary to keep its margin and the customer data. <b>Subscription</b> turns sales into recurring revenue "
               "whose value depends on churn.",
            fig=fig_platform(),
            ft="A three-sided platform: money per order, network effects",
            side=["Solid arrows carry the money of one order; dashed green arrows are the network effects that make the platform grow.",
                  "Contribution per order is a unit margin: the break-even logic of 5.2.1, counted in orders."],
            cap="A three-sided delivery platform of the Glovo type: money on one illustrative order (solid arrows) and the network effects that make it grow (dashed green).",
            how=[
                "<b>Platforms.</b> Glovo, the course's talent case, is a three-sided platform founded in Barcelona in 2015: customers order, partner "
                "restaurants and shops sell, couriers deliver, and the app matches them and takes a cut. The economics are per order: on an "
                "illustrative €25 basket with a 25% commission, a €3 delivery fee and €4.50 paid to the courier, the platform keeps "
                "6.25 + 3 − 4.50 = <b>€4.75</b> (17% of the €28 paid) before promotions, payments, technology and support. Profit comes from "
                "<b>density</b>: more orders per courier hour and per square kilometre.",
                "<b>Network effects and the chicken-and-egg problem.</b> More restaurants bring more customers, more customers attract more "
                "restaurants and keep couriers busy, which makes delivery faster. That is why platforms subsidise one side at the start (free "
                "delivery, low commissions) and why markets tend to end with one or two winners per city. Amazon's marketplace runs on the same "
                "loop: third-party sellers now supply more than half of the units sold on Amazon.",
                "<b>D2C.</b> Selling direct swaps the retailer's margin for your own costs of fulfilment, payments and customer acquisition. In the "
                "second figure a brand that keeps €20 per €100 sale through a retailer keeps €35 selling direct, but only while acquisition stays near "
                "€20 per sale. The second prize is the data on each customer, which is what moves a supplier towards omnichannel (8.1.1).",
                "<b>Subscription.</b> Netflix has charged a monthly fee since its DVD days, and added an ad-supported plan (2022) and paid sharing "
                "(2023) to raise revenue per member. The case test is LTV / CAC, with LTV = monthly fee × gross margin ÷ monthly churn. With €12, 60% "
                "and 3%: 7.20 / 0.03 = <b>€240</b>; with a CAC of €60 the ratio is 4, above the usual threshold of 3. If churn rises to 6%, LTV "
                "halves to €120 and the ratio falls to 2: the model needs fixing (see 5.5.1).",
            ],
            fig2=fig_d2c(),
            ft2="D2C margin and what one subscriber is worth",
            side2=["Left: compare the green margin blocks. Selling direct keeps €15 more, but the brand must win the customer itself (CAC).",
                   "Right: LTV = fee × margin / churn, as in unit economics (5.5.1); above 3 times CAC is healthy."],
            figs=[dict(t="The calculation: delivery app contribution and break-even", fig=fig_platform_calc(),
                       cap="Worked example of this unit: what one order leaves, and how many orders pay the fixed costs.",
                       side=["Contribution per order is what is left after every cost that moves with the order; fixed costs are paid from it.",
                             "Break-even = fixed costs / unit contribution, as in 5.2.1: 900,000 / 3.60 = 250,000 orders a month."]),
                  dict(t="The calculation: when does a subscription pay back?", fig=fig_platform_ltv(),
                       cap="Worked example of this unit: a meal-kit subscription's LTV at three churn rates against its acquisition cost.",
                       side=["Halving churn doubles LTV: retention is usually the cheaper lever.",
                             "The dashed green line is the test: LTV must reach 3 × CAC = €270, which needs churn of 7.8% or less."])],
            cap2="Left: the same €100 sale through a retailer and direct to the consumer. Right: what one subscriber is worth (LTV) against what it costs to win one (CAC).",
            trap="A platform does not own what it sells. If the company buys stock and resells it, it is a retailer (a pipeline); if third parties "
                 "sell and it charges a commission, it is a platform. Many firms are both (Amazon retail and Amazon Marketplace) and the margins of "
                 "the two are very different.",
            sm=["Platform: matches groups, charges a commission, grows by network effects; compute the contribution per order and stress density.",
                "D2C keeps the retailer's margin and the data, but pays fulfilment and acquisition.",
                "Subscription: LTV = fee × margin ÷ churn; LTV / CAC above 3 is healthy."],
            rule="Platforms: contribution per order × density. Subscriptions: LTV / CAC, driven by churn.",
        )],
    ),
    dict(
        title="ESG, the SDGs and the materiality matrix",
        lead="Sustainability enters strategy through a short list of material topics, not through a list of good intentions.",
        mini=mini_esg(),
        gl="ESG is how investors judge you; the SDGs say where you contribute; materiality picks the few topics that matter.",
        steps=[dict(
            id="u8-esg",
            title="From ESG and the SDGs to the topics that matter",
            kp="<b>ESG</b> groups the criteria investors and regulators use beyond the financial accounts: environmental (climate, pollution and "
               "waste, scarce resources), social (human rights, working conditions, health and safety, equality, data protection) and governance "
               "(board independence, executive pay, accounting practices, ethics). The <b>SDGs</b> (ODS) are the UN's 17 goals for 2030. The "
               "<b>materiality matrix</b> (matriz de materialidad) plots each topic by its importance to stakeholders and its impact on the "
               "business; the top-right corner is what the strategy must address.",
            fig=fig_esg(),
            ft="Termoibérica's materiality matrix",
            side=["Each dot is a topic scored 1 to 5 on both axes; only the shaded corner (both at or above 3.5) gets a target and a KPI.",
                  "The y axis comes from the stakeholder map (2.3.1); the x axis is the topic's effect on revenue, cost or risk."],
            figs=[dict(t="The calculation: sorting six topics with a 3.5 threshold", fig=fig_esg_calc(),
                       cap="Worked example of this unit: each topic's two scores against the threshold, and the verdict that follows.",
                       side=["A topic is material only if both scores pass 3.5; one high score puts it in manage and report or business risk.",
                             "Each material topic then gets a target, an indicator and a date, as SMART objectives do (2.2.1)."]),
                  dict(t="How sustainability creates value: four levers", fig=fig_esg_value(),
                       cap="The value levers of the text as a tree, each with an example or a number.",
                       side=["Each branch ends in the profit tree (5.1.1): price or volume, cost, or the cost of capital.",
                             "Green bond: 0.2 points less interest on €50m = 0.002 × 50,000,000 = €100k a year."])],
            cap="Materiality matrix for Termoibérica (illustrative scores from 1 to 5). The three topics in the top-right corner become targets with indicators; the rest are managed, reported or monitored.",
            how=[
                "<b>Building the matrix.</b> List 10 to 20 topics from the sector's reporting standards (GRI is the most used) and from peers, then "
                "score each from 1 to 5 on two axes: importance to stakeholders (surveys of customers, investors, employees, regulators) and impact "
                "on the business (revenue, cost, risk). Plot them; a threshold, here 3.5 on both axes, separates the material topics. DIA, CaixaBank "
                "and Inditex publish matrices of this kind; the course asks whether their action plans really match them.",
                "<b>Reading it for Termoibérica.</b> A heat-pump maker sells a product that cuts household emissions, so product energy efficiency "
                "(4.8 business, 4.6 stakeholders) is its strongest material topic and an argument for growth; refrigerant gases and installer "
                "training and safety follow. Labour rights at Asian component suppliers matter to stakeholders (4.2) more than to today's business "
                "(2.4): manage and report. Board independence in a family firm matters to the business (3.8) but is not yet a stakeholder priority.",
                "<b>Why it creates value.</b> Sustainability moves the same levers as any strategy: pricing power and market share (customers pay "
                "for efficient products), cost savings (less energy and material), talent (easier to attract and keep), subsidies and new markets, and "
                "a lower cost of capital. Illustration: if a green bond saves 0.2 points of interest on €50m, that is €100k a year.",
                "<b>In the exam</b>, “Which sustainability issues should the company prioritise?” wants a small matrix with 6 to 8 topics taken from "
                "the case, one line of evidence for each placement, and the top three turned into targets with an indicator and a date. Then answer "
                "the course's question: does the plan actually address the topics in the top-right corner?",
            ],
            trap="A matrix where every topic is material, or where the top-right topics have no target, budget or owner, is greenwashing. And ESG is "
                 "not philanthropy: a topic is material because it affects the business model or its licence to operate, not because it is a good cause.",
            more='<div class="tbl"><table><thead><tr><th>Pillar</th><th>Typical topics</th><th>Example indicators</th></tr></thead><tbody>'
                 "<tr><td>E: environmental</td><td>Climate change, pollution and waste, water, scarce resources, biodiversity</td><td>t CO2e by scope, % renewable energy, kg of waste per unit, % recycled material</td></tr>"
                 "<tr><td>S: social</td><td>Human rights, working conditions, health and safety, equal opportunities, data protection, communities</td><td>Accident rate, gender pay gap, training hours, supplier audits passed</td></tr>"
                 "<tr><td>G: governance</td><td>Board independence, executive pay, accounting practices, ethics and anti-corruption</td><td>% independent directors, pay linked to ESG targets, compliance cases</td></tr>"
                 "</tbody></table></div>"
                 "<p><b>Reporting.</b> GRI Standards are the most used; Integrated Reporting (IR) joins financial and non-financial information. In the EU "
                 "the Corporate Sustainability Reporting Directive (CSRD) asks for <i>double materiality</i>: the company's impact on people and planet "
                 "and the financial impact of sustainability on the company. In Spain, Law 11/2018 on non-financial information applies to large companies.</p>",
            sm=["ESG: E (climate, waste, resources), S (people, safety, rights), G (board, pay, ethics); SDGs: pick the two or three goals the business moves.",
                "Materiality matrix: stakeholders × business impact, scored 1 to 5; each top-right topic gets a target, an indicator and an owner.",
                "Link to value: pricing power, cost, talent, risk and cost of capital."],
            rule="Material = matters to stakeholders and to the business; every material topic needs a target.",
        )],
    ),
    dict(
        title="Circular economy and the road to carbon neutral",
        lead="Two practical questions: how long can we keep products and materials in use, and how many tonnes of CO2 do we emit, cut and offset?",
        mini=mini_circular(),
        gl="Tighter loops keep more value; carbon neutral = emissions by scope, minus cuts, minus offsets for the rest.",
        steps=[dict(
            id="u8-circular",
            title="Closing the loop and counting the carbon",
            kp="The <b>circular economy</b> (economía circular) replaces take, make, use and dispose with loops that keep products and materials in "
               "use. The R-ladder runs from refuse, rethink and reduce (design) through reuse, repair, refurbish, remanufacture and repurpose "
               "(longer life) to recycle and recover (materials and energy). <b>Carbon neutral</b> means the emissions left after cutting them are "
               "offset; <b>net zero</b> demands deep cuts first. Measurement tools (MIPS, MFA, LCA, i-PAT) turn both into numbers.",
            fig=fig_circular(),
            ft="The R-ladder: loops that keep products in use",
            side=["Grey arrows are the linear chain; each green loop sends the product back earlier, and the tighter the loop the more value is kept.",
                  "MIPS (top right) puts a number on it: material per wash falls 47% when repairs double the machine's life."],
            cap="Linear chain (grey arrows) and the circular loops: the tighter the loop, the more of the product's value is kept. Top right: MIPS, worked.",
            how=[
                "<b>Circular moves.</b> Ikea, the course's sustainability case, aims to use only renewable or recycled materials and to become climate "
                "positive by 2030, and runs a buy-back service that resells used Ikea furniture. In loop terms: buy-back is reuse, spare parts are "
                "repair, flat packs reduce transport volume and recycled materials are recycling. The business logic: a longer use means more value "
                "from the same material.",
                "<b>Measuring.</b> <b>MIPS</b> (material input per service unit) divides all the material a product uses over its life by the "
                "service it delivers: 300 kg for 2,000 washes is 0.15 kg per wash; with 20 kg of repairs that double its life, 320 / 4,000 = "
                "0.08 kg (−47%). <b>MFA</b> (material flow analysis) follows the flows and stocks of a material through a system as a mass balance. "
                "<b>LCA</b> (life cycle assessment, ISO 14040) adds up the impacts from raw material to end of life. <b>i-PAT</b>: impact = population "
                "× affluence × technology; if population grows 10% and affluence 20%, the impact per unit of technology must fall to "
                "1 / (1.1 × 1.2) = 0.76, a 24% cut, just to stand still.",
                "<b>Carbon by scope.</b> Scope 1 is the fuel the company burns, scope 2 the electricity it buys, scope 3 the rest of its value chain "
                "(suppliers, transport, use of its products), usually the largest. In the second figure, 100 kt fall to a residual of 50 kt with "
                "renewable power (−18), an electric fleet and plant heat (−8) and supplier and product-efficiency programmes (−24); offsetting the 50 kt "
                "left makes the company carbon neutral. Net-zero standards ask for about 90% cuts and offsets only for the residual, so offsets are "
                "the last lever, not the first. The course slides show that most IBEX companies now have emission-reduction targets.",
                "<b>In the exam</b>, “How can the company compete through sustainability?” wants circular moves placed on the R-ladder with their "
                "effect on cost or willingness to pay, and an emissions plan by scope with numbers. The <b>twin transition</b> (digital and green "
                "together) is a strong argument: sensors for predictive maintenance extend product life, AI optimises energy use, marketplaces match "
                "second-hand buyers and sellers. For Termoibérica, remote monitoring of installed heat pumps does all three.",
            ],
            fig2=fig_carbon(),
            ft2="Carbon waterfall: cut by scope, then offset the rest",
            side2=["Start from the baseline by scope, subtract each lever, and offset only what is left.",
                   "Scope 3 is 70 of the 100 kt: suppliers and product use. For a heat-pump maker, product efficiency is the biggest lever."],
            figs=[dict(t="The calculation: 2030 emission targets by scope", fig=fig_circ_calc(),
                       cap="Worked example of this unit: cuts by scope, the weight of scope 3 and the cost of offsetting the rest.",
                       side=["Each % target applies to its own block: 30% of scope 3 (45 kt) is worth more than 50% of scopes 1 and 2 (25 kt).",
                             "Offsetting the 130 kt left costs €1.95m a year and is still far from the 90% cuts net zero expects."]),
                  dict(t="Ikea on the R-ladder", fig=fig_circ_ikea(),
                       cap="The Ikea case placed on the ladder: each move keeps more or less of the product's value.",
                       side=["Higher rungs keep more value: buy-back (reuse) keeps the whole product, recycling only the material.",
                             "Each move should lower cost or raise willingness to pay (6.2.1): flat packs cut transport cost per unit."])],
            cap2="Carbon waterfall of an illustrative manufacturer: baseline by scope, three reduction levers, the residual and the offsets that make it carbon neutral.",
            trap="Recycling is not the best circular option: it is the loosest loop and keeps the least value. And “carbon neutral” bought mostly "
                 "with offsets while scope 3 is ignored is weak; examiners reward cuts by scope first.",
            more='<div class="tbl"><table><thead><tr><th>Tool</th><th>Question it answers</th><th>How</th></tr></thead><tbody>'
                 "<tr><td>MIPS</td><td>How much material does one unit of service cost?</td><td>Total material input over the life cycle ÷ units of service (washes, km, years)</td></tr>"
                 "<tr><td>MFA</td><td>Where does a material go, and where does it pile up?</td><td>Mass balance of flows and stocks in a system (a plant, a city, a country)</td></tr>"
                 "<tr><td>LCA</td><td>What is the total impact of a product?</td><td>Inventory and impact of each stage: materials, manufacture, transport, use, end of life</td></tr>"
                 "<tr><td>i-PAT</td><td>What drives total impact?</td><td>I = P × A × T: population, affluence (consumption per person), technology (impact per unit)</td></tr>"
                 "</tbody></table></div>",
            sm=["R-ladder: refuse, rethink, reduce → reuse, repair, refurbish, remanufacture, repurpose → recycle, recover; tighter loop = more value kept.",
                "Emissions by scope 1, 2 and 3; cut first, offset only the residual (net zero ≈ 90% cuts).",
                "Measure: MIPS (kg per unit of service), MFA, LCA, i-PAT (I = P × A × T)."],
            rule="Cut by scope before you offset; keep products in use before you recycle.",
        )],
    ),
    dict(
        title="From hire to retire: the HR cycle",
        lead="Talent becomes an advantage only if hiring, training, appraisal and pay work as one system that serves the strategy.",
        mini=mini_hr(),
        gl="Plan, recruit or decruit, select, orient, train, appraise, pay, develop; five HR decisions must fit the strategy.",
        steps=[dict(
            id="u8-hr-cycle",
            title="The HR cycle and the five strategic HR decisions",
            kp="Human resource management (dirección de RRHH) is a process with three aims: <b>identify and select</b> competent people (planning, "
               "recruitment or decruitment, selection), <b>give them up-to-date skills</b> (orientation, training) and <b>retain the best</b> "
               "(performance management, pay and benefits, career development). At the strategic level it comes down to five decisions: selection, "
               "promotion and placement (make or buy), appraisal, incentives, management development and labour relations. They must be consistent "
               "with each other and with the strategy.",
            fig=fig_hr(),
            ft="From hire to retire: the HR cycle and five decisions",
            side=["The three bands follow the employee: attract and select, develop, retain. The five decisions on the right set the policy for each.",
                  "The funnel's 1% yield says how many candidates to source per hire; the orange box prices an exit."],
            cap="The HR cycle in three bands inside the external environment, the five strategic decisions on the right, a selection funnel and the cost of a dismissal in Spain.",
            how=[
                "<b>Make or buy.</b> The first strategic decision is whether to build talent inside (hire at entry level, promote, develop over years) "
                "or buy it outside (hire experienced people). A differentiator built on know-how, like Termoibérica's engineering, tends to make; a "
                "platform growing fast buys. The other four decisions follow: what you appraise (process or results, individual or team), what you pay "
                "for (position or performance, cooperation or internal competition), how you develop managers (formal or informal programmes) and how "
                "you deal with unions and participation.",
                "<b>Recruitment and selection.</b> Each source has a trade-off: job websites reach many people but bring many unqualified candidates; "
                "employee referrals bring good candidates but little diversity; campus recruiting suits entry jobs; headhunters know the industry but "
                "commit to no one employer. Selection tools (application forms, written tests, work samples, interviews, background checks, medical "
                "exams) must be <b>valid</b> (they predict job performance) and <b>reliable</b> (they measure the same thing every time). A funnel of "
                "400 applicants, 80 screened, 20 interviews, 5 offers and 4 hires is a 1% yield: plan the sourcing accordingly.",
                "<b>When there are too many people.</b> Decruitment ranges from firing and layoffs to softer options: attrition (not replacing "
                "leavers), transfers, shorter working weeks, early retirement and job sharing. In Spain an unfair dismissal costs 33 days' pay per year "
                "of service, capped at 24 months (20 days and 12 months for a fair objective dismissal): six years on €36,000 is 36,000 / 365 × 33 × 6 "
                "= <b>€19.5k</b>. With 8% natural attrition, a firm of 500 that must lose 40 jobs can do it in a year without a single dismissal.",
                "<b>In the exam: Glovo.</b> The gig economy is a labour-relations decision with a price. Glovo built its model on self-employed couriers; "
                "in 2020 Spain's Supreme Court ruled that a Glovo rider was an employee, the 2021 Rider Law (Ley Rider) made employment the legal "
                "presumption for delivery platforms, and in 2024 Glovo announced it would move its Spanish couriers to employment contracts. A good "
                "answer prices the change (employer social security in Spain adds roughly 30% to gross pay, so €1,200 a month costs about €1,560) "
                "and asks how the platform recovers it: fees, density, automation.",
            ],
            fig2=fig_selection(),
            ft2="Selection outcomes: two right decisions, two errors",
            side2=["Read by column: of 30 accepted, 24 succeed (hit rate 80%); of 38 good candidates, 14 were rejected (37% missed).",
                   "A valid and reliable tool, such as a work sample, shrinks both error cells at once."],
            figs=[dict(t="The calculation: cutting 60 jobs, dismissal or attrition", fig=fig_hr_calc(),
                       cap="Worked example of this unit: severance by type of dismissal against a plan based on attrition and early retirement.",
                       side=["Severance = daily pay × days per year × years, capped (24 months unfair, 12 fair): 82.2 × 33 × 10 = €27.1k.",
                             "Attrition covers 54 of the 60 jobs at no cost, but slowly: plan it as a change process (10.4.1)."]),
                  dict(t="Glovo: pricing the move from riders to employees", fig=fig_hr_glovo(),
                       cap="Illustrative numbers: what an employed courier costs per order depends on the orders delivered per hour.",
                       side=["Employment turns a cost per drop into a cost per hour: density then sets the cost per order.",
                             "€4.50 per drop is the benchmark of the platform slide (8.2.1); the salary beats it above 2.2 orders an hour."])],
            cap2="Outcomes of a selection decision for 100 candidates: two right answers and two errors. A valid tool shrinks both errors.",
            trap="Recruitment is not selection: recruitment builds the pool, selection screens it. And talent policy is strategy, not administration: "
                 "the course stresses that digital transformation fails more often for lack of people than for lack of technology.",
            more='<div class="tbl"><table><thead><tr><th>Recruitment source</th><th>Advantage</th><th>Disadvantage</th></tr></thead><tbody>'
                 "<tr><td>Internet job sites</td><td>Reach many people, fast feedback</td><td>Many unqualified candidates</td></tr>"
                 "<tr><td>Employee referrals</td><td>Candidates know the firm; strong references</td><td>Little added diversity</td></tr>"
                 "<tr><td>Company website</td><td>Wide reach; can target groups</td><td>Many unqualified candidates</td></tr>"
                 "<tr><td>Campus recruiting</td><td>Large, central pool</td><td>Only entry-level jobs</td></tr>"
                 "<tr><td>Headhunters and agencies</td><td>Know the industry's needs</td><td>Little commitment to one firm</td></tr>"
                 "</tbody></table></div>"
                 '<div class="tbl"><table><thead><tr><th>Decruitment option</th><th>What it means</th></tr></thead><tbody>'
                 "<tr><td>Firing</td><td>Permanent involuntary termination</td></tr>"
                 "<tr><td>Layoffs</td><td>Temporary involuntary termination, days to years</td></tr>"
                 "<tr><td>Attrition</td><td>Not filling jobs left by resignations or retirements</td></tr>"
                 "<tr><td>Transfers</td><td>Moving people sideways or down; rarely cuts cost but rebalances supply and demand</td></tr>"
                 "<tr><td>Reduced workweeks</td><td>Fewer hours, part time or shared work</td></tr>"
                 "<tr><td>Early retirement</td><td>Incentives for senior staff to retire early</td></tr>"
                 "<tr><td>Job sharing</td><td>Several people share one full-time job</td></tr>"
                 "</tbody></table></div>"
                 "<p><b>HR trends in the course:</b> remote and smart working managed by objectives, employer branding (review sites such as Glassdoor), "
                 "people analytics (with the ethics of employee data), continuous learning (lifelong learning), diverse teams, gamification, transparent "
                 "two-way internal communication and automated screening.</p>",
            sm=["Cycle: plan → recruit or decruit → select → orient → train → appraise → pay → develop → exit.",
                "Five strategic decisions: make or buy, appraisal, incentives, management development, labour relations; all consistent with the strategy.",
                "Numbers: funnel yield, dismissal cost (33 days per year, max 24 months), employer social security about 30%."],
            rule="Decide make or buy first; then point every HR practice at the same strategy.",
        )],
    ),
    dict(
        title="Performance appraisal and pay",
        lead="What you measure and pay for is what you get: the appraisal method and the bonus formula are strategy in disguise.",
        mini=mini_perf(),
        gl="Seven appraisal methods, SMART or FAST goals, a pay mix; at Termoibérica the bonus rewarded volume over margin.",
        steps=[dict(
            id="u8-performance",
            title="Appraisal methods, goals and incentive design",
            kp="Performance management sets the standards people are judged against. The course lists seven appraisal methods: <b>written essay, "
               "critical incident, graphic rating scale, BARS, multiperson comparison, MBO (APO) and 360°</b>, each trading cost against depth. Goals "
               "can be <b>SMART</b> (specific, measurable, achievable, realistic, time-bound) or <b>FAST</b> (frequently discussed, ambitious, "
               "specific, transparent). Pay combines fixed salary, variable pay, shares and benefits, plus the emotional salary that employees now "
               "weigh alongside money.",
            fig=fig_perf(),
            ft="Seven appraisal methods, and SMART against FAST goals",
            side=["Higher dots give more specific evidence, dots further right cost more to run; the colour says what the method judges.",
                  "SMART checks how one goal is written (2.2.1); FAST keeps goals alive during the year."],
            cap="Appraisal methods by what they cost to run and how specific their evidence is, coloured by what they judge; right, SMART against FAST goals.",
            how=[
                "<b>Choosing the method.</b> Essays and graphic rating scales are cheap but shallow; critical incidents give vivid examples but are hard "
                "to quantify; <b>BARS</b> (behaviourally anchored rating scales) anchor each point of the scale in real behaviours of the job, specific "
                "but slow to build; <b>MBO</b> judges results against objectives agreed in advance; <b>360°</b> collects feedback from boss, peers, "
                "reports and clients, thorough but time-consuming; multiperson comparisons rank people against each other, which is hard with large "
                "teams and legally risky. Match the method to the job: MBO for a country manager, BARS for a call-centre agent, 360° for leadership roles.",
                "<b>Goals.</b> SMART is the classic test of how a goal is written (see 2.2.1). FAST adds what keeps goals alive during the year: "
                "discussed often, ambitious, specific and transparent to the whole organisation. A country manager's goal written FAST: “certify 100 "
                "installers in Mexico by December 2027, reviewed monthly in the international committee and visible to every country manager”.",
                "<b>Pay and incentives.</b> The level of pay depends on the size and profitability of the company, the job and the skills it needs, the "
                "industry, tenure and performance, unionisation, labour or capital intensity, location and management philosophy. Skill-based pay "
                "rewards what people can demonstrate; variable pay rewards results. High-performance work practices (self-managed teams, "
                "decentralised decisions, training, flexible hours, open communication, pay for performance) raise individual and company results.",
                "<b>In the exam: Termoibérica.</b> Country managers were paid 80% on units, so Mexico sold with 30% discounts and Chile's director was "
                "penalised for refusing orders he could not deliver. With a €30k target bonus and an illustrative 95% of the unit target, the old "
                "scheme pays 0.8 × 95% + 0.2 × 100% = 96%, <b>€28.8k</b>, while Mexico loses 8.5% on sales. A balanced scheme (margin 30%, service "
                "25%, certified installers 25%, units 20%) pays 0 + 0.25 × 50% + 0.25 × 35% + 0.2 × 95% = 40%, <b>€12.1k</b>. The bonus now follows "
                "the strategy; tie it to the Balanced Scorecard (10.7.1).",
            ],
            fig2=fig_bonus(),
            ft2="Termoibérica: the Mexico bonus, old against balanced",
            side2=["Bonus = sum of weight × attainment, times the €30k target: the old scheme paid 96% for volume bought with 30% discounts.",
                   "The balanced scheme pays for the strategy's drivers, like a scorecard (10.7.1), not for volume alone."],
            figs=[dict(t="The calculation: one FAST goal turned into euros", fig=fig_perf_chain(),
                       cap="One goal of the Mexico country manager followed from the target to the bonus it pays.",
                       side=["Goal setting (2.2.1), appraisal and pay form one chain: if the goal is vague, the bonus cannot be calculated.",
                             "MBO fits a country manager: results against goals agreed in advance, reviewed monthly (FAST)."]),
                  dict(t="Matching the appraisal method to the job", fig=fig_perf_match(),
                       cap="Three jobs, three methods: choose by what the job controls.",
                       side=["Results the person controls: MBO. Observable behaviour: BARS. Work with many people: 360°.",
                             "Results-based methods feed a bonus directly; behaviour-based ones feed training and promotion."])],
            cap2="Termoibérica: the Mexico country manager's bonus under the old scheme (80% units) and under a balanced one. The old formula paid 96% of target for volume bought with 30% discounts.",
            trap="Do not pay only for what is easy to count. A bonus on volume alone buys volume (with discounts); one on short-term profit alone "
                 "cuts training and service. Balance results with the drivers that build the future, and keep the weights few and clear.",
            more='<div class="tbl"><table><thead><tr><th>Method</th><th>How it works</th><th>+</th><th>−</th></tr></thead><tbody>'
                 "<tr><td>Written essay</td><td>The rater describes strengths, weaknesses and potential</td><td>Easy to use</td><td>Rates the writer's skill as much as the employee</td></tr>"
                 "<tr><td>Critical incident</td><td>Focus on the behaviours that separate effective from ineffective work</td><td>Rich, behaviour-based examples</td><td>Slow; not quantified</td></tr>"
                 "<tr><td>Graphic rating scale</td><td>Score on a list of factors with an incremental scale</td><td>Quantitative, quick</td><td>Little depth on behaviour</td></tr>"
                 "<tr><td>BARS</td><td>Rating scale whose points are real behaviours of the job</td><td>Specific, measurable behaviours</td><td>Slow and hard to build</td></tr>"
                 "<tr><td>Multiperson comparison</td><td>Ranks or compares people with each other</td><td>Separates people</td><td>Hard with many employees; legal issues</td></tr>"
                 "<tr><td>MBO (APO)</td><td>Results against goals agreed with the boss</td><td>Results-oriented</td><td>Time-consuming</td></tr>"
                 "<tr><td>360°</td><td>Feedback from the whole circle around the employee</td><td>Thorough</td><td>Time-consuming</td></tr>"
                 "</tbody></table></div>"
                 "<p><b>Pay items</b> in the course: fixed salary, variable salary or bonus, share plans, specific awards, car, housing, health and life "
                 "insurance, fuel, meals, plus the emotional salary: flexibility, training, nursery, a good working environment.</p>",
            sm=["Seven methods: essay, critical incident, graphic scale, BARS, multiperson comparison, MBO, 360°; cost against depth.",
                "Goals SMART (how they are written) and FAST (frequently discussed, ambitious, specific, transparent).",
                "Pay = fixed + variable + shares + benefits + emotional salary; the bonus must reward the strategy's drivers, not only volume."],
            rule="You get what you pay for: weight the bonus on the drivers of the strategy.",
        )],
    ),
]

EXS = [
    ("Brisamar Seguros (fictional) sells home insurance only through 300 independent agents: 400,000 policies at an average premium of €320, "
     "with a 15% agent commission. The board wants an app where customers manage their policy and report claims. Which digital business model "
     "is it in, where would the app move it and what is at stake?",
     "<p><b>Today: supplier</b> (partial knowledge of the end customer, value chain run through agents), like the insurers selling through "
     "independent agents in the course.</p><p><b>The app moves it towards omnichannel</b>: it would own the relationship and the claims data. "
     "Premiums = 400,000 × €320 = €128m; commissions = 15% = €19.2m. If 25% of renewals move to the app at a 5% service cost, the saving is "
     "(15% − 5%) × 25% × €128m = <b>€3.2m a year</b>.</p><p><b>Risk:</b> channel conflict with the agents who sell 100% today. Keep them for "
     "advice and new sales, and pay them a smaller commission on online renewals so they do not fight the app.</p>"),
    ("A fictional meal-kit subscription charges €60 a month with a 35% gross margin, loses 10% of its subscribers every month and spends €90 to "
     "win each new one. Is the model healthy? What churn, or what CAC, would give LTV / CAC = 3?",
     "<p>LTV = 60 × 35% / 10% = 21 / 0.10 = <b>€210</b>; LTV / CAC = 210 / 90 = <b>2.3</b>, below 3: each new subscriber barely pays back.</p>"
     "<p>For a ratio of 3 with CAC €90, LTV must be €270, so churn = 21 / 270 = <b>7.8%</b>. Or, with churn unchanged, CAC must fall to "
     "210 / 3 = <b>€70</b>.</p><p>Retention is the cheaper lever: skip-a-week options and menu variety attack churn directly.</p>"),
    ("A fictional grocery-delivery app has an average basket of €40, takes a 20% commission and a €2.90 delivery fee, pays couriers €5 per "
     "order, spends €1.50 per order on promotions and pays 2% of the basket in card fees. What is the contribution per order and how many "
     "orders a month cover €900k of fixed costs?",
     "<p>Contribution = 40 × 20% + 2.90 − 5 − 1.50 − 40 × 2% = 8 + 2.90 − 5 − 1.50 − 0.80 = <b>€3.60</b> per order.</p>"
     "<p>Break-even = 900,000 / 3.60 = <b>250,000 orders a month</b>, about 8,300 a day. The levers are density (more orders per courier hour "
     "lowers the €5) and fewer promotions once the network effect holds the customers.</p>"),
    ("A fictional food company scores its topics (stakeholders, business) from 1 to 5: packaging waste (4.5, 4.2), water use on farms (3.8, 4.4), "
     "salt and sugar (4.6, 3.2), farmers' income (4.0, 2.9), plant energy (3.0, 3.8), board diversity (2.8, 2.0). With a 3.5 threshold on both "
     "axes, which topics are material and what should it do?",
     "<p><b>Material</b> (both ≥ 3.5): packaging waste and water use on farms. Each needs a target and an indicator, e.g. 100% recyclable "
     "packaging by 2028 (% of tonnes) and −20% litres per kg of product by 2030.</p><p><b>Stakeholder concerns</b> (stakeholders high, business "
     "lower): salt and sugar and farmers' income: manage and report; salt and sugar is close to the line and could become material with sugar "
     "taxes. <b>Business risk</b>: plant energy (3.8 business): manage it as a cost. <b>Monitor</b>: board diversity.</p>"),
    ("A fictional manufacturer emits 20 kt CO2e in scope 1, 30 kt in scope 2 and 150 kt in scope 3. Its 2030 targets are −50% on scopes 1 and 2 "
     "and −30% on scope 3. How many tonnes must it cut, what share of the total is scope 3, and what would it cost to call itself carbon neutral "
     "by buying offsets at an assumed €15 per tonne after the cuts?",
     "<p>Cuts: scopes 1 + 2 = 50 kt × 50% = 25 kt; scope 3 = 150 × 30% = 45 kt; total <b>70 kt</b> of 200 kt = 35%.</p>"
     "<p>Scope 3 is 150 / 200 = <b>75%</b> of the total: the plan depends on suppliers and on the use of its products, not on its own plants.</p>"
     "<p>Residual = 130 kt × €15 = <b>€1.95m a year</b> of offsets: expensive and weak, because net-zero standards expect about 90% cuts first.</p>"),
    ("A fictional plant with 600 employees must lose 60 jobs within 18 months. Natural attrition is 6% a year, the average salary is €30,000 and "
     "average seniority 10 years. Compare unfair dismissals now with a plan based on attrition and early retirement.",
     "<p>Unfair dismissal: 30,000 / 365 × 33 × 10 = €27.1k per person; 60 people = <b>€1.63m</b> (fair objective dismissal: 20 days, "
     "€16.4k each, €0.99m).</p><p>Attrition: 600 × 6% × 1.5 years = <b>54 leavers</b> in 18 months; the other 6 can come from early retirement "
     "or voluntary exits, about 6 × €27k = €0.16m.</p><p>The soft plan is ten times cheaper and protects the climate, but slower, and the people "
     "who leave voluntarily are often the best: add retention bonuses for key roles.</p>"),
]
