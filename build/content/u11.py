"""Unit 11: industries, what drives each sector (from the author's Industrias sheet plus the course-case industries)."""
from svg import Svg, text_width

N = 11
TITLE = "Industries: what drives each sector"
SHORT = "Industries"

INTRO = [
    "Every exam case sits in an industry (sector): heat pumps in Termoibérica, fast food in McDonald's, fashion retail in Inditex, "
    "streaming in Netflix, insurance in Mapfre. Knowing how that industry makes money lets you read the exhibits faster and argue with "
    "the right number: a 4-point fall in load factor is a crisis for an airline, a 4-point rise in the combined ratio wipes out an insurer's "
    "underwriting profit, and a 20% price cut asks an industrial maker to triple its volume.",
    "This unit is built from the author's Industrias sheet (value chains, revenue streams, cost structures and KPIs per sector) plus the "
    "industries of the course cases and the class case. Each chapter has the same parts: a diagram of the industry's economics with its "
    "typical cost structure and main KPI, how it makes money, a five-forces snapshot, the KPIs and trends that matter, and what a case in "
    "that industry usually asks, with the course tools that answer it.",
    "Figures marked typical, approximate or illustrative are orders of magnitude to reason with, not data about any real company. In the "
    "exam, the numbers in the exhibits always come first; use these ranges to judge whether the case company's numbers are good or bad.",
]

KEYWORDS = [
    ("Cost structure (estructura de costes)", "how total cost splits into fixed and variable; it decides how sensitive profit is to volume."),
    ("Operating leverage (apalancamiento operativo)", "with high fixed costs a small change in volume moves profit a lot (see 5.3.1)."),
    ("Break-even (punto muerto)", "the volume, load factor or utilisation at which revenue just covers all costs."),
    ("Unit economics (economía unitaria)", "revenue and cost of one unit: one seat, one parcel, one order, one policy."),
    ("Key performance indicator, KPI (indicador clave)", "the number that best tracks the industry's profit driver: load factor, combined ratio, take rate…"),
    ("Profit pool (bolsa de beneficios)", "how an industry's total profit splits across the steps of its value chain or its product lines."),
    ("Value system (sistema de valor)", "the chain of firms from raw material to end customer; each chapter draws the one of its industry."),
]


# ------------------------------------------------------------------ helpers
def hseg(s, x, y, w, h, parts, size=10, total=100.0):
    """Horizontal 100% bar. parts = [(label, value, fill, text colour)]; a label is drawn only if it fits."""
    cx = x
    for lab, v, c, tc in parts:
        ww = w * v / total
        s.rect(cx, y, ww, h, fill=c, stroke="white", rx=0, sw=1)
        if lab and text_width(lab, size, True) + 3 < ww:
            s.text(cx + ww / 2, y + h / 2, lab, size=size, color=tc, bold=True, valign="middle")
        cx += ww


def vseg(s, x, y, w, h, parts, total=100.0):
    """Vertical 100% bar from the top. parts = [(value, fill)]. Returns the middle y of each segment."""
    mids, cy = [], y
    for v, c in parts:
        hh = h * v / total
        s.rect(x, cy, w, hh, fill=c, stroke="white", rx=0, sw=1)
        mids.append(cy + hh / 2)
        cy += hh
    return mids


FF_ES = ["Rivalry (rivalidad entre competidores)", "Buyers' power (poder de negociación de los clientes)",
         "Suppliers' power (poder de negociación de los proveedores)", "New entrants (amenaza de nuevos entrantes)",
         "Substitutes (amenaza de productos sustitutivos)"]
FF_EN = ["Rivalry", "Buyers' power", "Suppliers' power", "New entrants", "Substitutes"]


def ff(rows, names=FF_EN, title="Five forces snapshot"):
    """Five-forces table: rows = [(pressure, why)] in the order rivalry, buyers, suppliers, entrants, substitutes."""
    body = "".join("<tr><td>%s</td><td><b>%s</b></td><td>%s</td></tr>" % (n, p, w) for n, (p, w) in zip(names, rows))
    return ("<p><b>%s</b></p>" % title + '<div class="tbl"><table><thead><tr><th>Force</th><th>Pressure</th><th>Why</th></tr></thead>'
            "<tbody>%s</tbody></table></div>" % body)


BLUE, ORANGE, GREEN, RED, PURPLE, MUTED = "#2f5bd3", "#b8460f", "#1f7a4d", "#b03a3a", "#6b3fb3", "#576274"


# ------------------------------------------------------------------ 1 airlines
def fig_airlines():
    s = Svg(640, 334, "Airline economics: ticket, ancillary and cargo revenue on the left, a 70/30 fixed-variable cost split on the right; "
                      "both meet in the break-even load factor of 82.5%. Of 100 seats, 82.5 pay the costs, 3.5 are the profit and 14 fly empty.")
    s.text(20, 18, "Revenue: yield 8.0 c per passenger-km", size=11.5, bold=True, anchor="start", color="blue")
    rev = ["**Tickets**: budget, premium economy, business",
           "**Ancillaries**: bags, seat choice, food, wifi",
           "**Cargo, loyalty miles, commissions**"]
    for i, t in enumerate(rev):
        s.box(20, 28 + i * 36, 280, 30, t, tone="blue", size=10.5, align="start")
    s.arrow(160, 131, 160, 163, color="blue", label="yield 8.0 c", lsize=10)

    s.text(330, 18, "Costs: CASK 6.6 c per seat-km", size=11.5, bold=True, anchor="start", color="orange")
    s.rect(330, 28, 203, 26, fill="blue", stroke="blue", rx=3)
    s.rect(533, 28, 87, 26, fill="orange", stroke="orange", rx=3)
    s.text(431.5, 41, "Fixed 70%", size=11, color="white", bold=True, valign="middle")
    s.text(576.5, 41, "Variable 30%", size=10, color="white", bold=True, valign="middle")
    for i, t in enumerate(["fleet: leases or depreciation", "pilots, cabin and ground crew", "IT, insurance, airport slots", "marketing and overheads"]):
        s.text(336, 70 + i * 13, t, size=10, anchor="start")
    for i, t in enumerate(["fuel", "airport fees", "maintenance", "catering", "CO₂ allowances", "commissions"]):
        s.text(538, 70 + i * 13, t, size=10, anchor="start")
    s.arrow(431, 116, 431, 163, color="orange", label="CASK 6.6 c", lsize=10)

    s.box(20, 164, 600, 40, "Break-even load factor = CASK / yield = 6.6 / 8.0 = **82.5%**\n"
                            "Actual load factor **86%** → RASK = yield × load factor = 8.0 × 0.86 = **6.88 c** per seat-km",
          tone="white", size=11)

    x0, W, y = 40, 560, 232
    be, lf = 0.825, 0.86
    xb, xl = x0 + W * be, x0 + W * lf
    s.text(x0, 224, "100 seats on the plane", size=10.5, color="muted", anchor="start", bold=True)
    s.rect(x0, y, W * be, 32, fill="blue", stroke="blue", rx=0)
    s.rect(xb, y, W * (lf - be), 32, fill="green", stroke="green", rx=0)
    s.rect(xl, y, W * (1 - lf), 32, fill="#e1e5ec", stroke="line", rx=0)
    s.text(x0 + W * be / 2, y + 16, "82.5 seats pay for fleet, crew, fuel and fees", size=11, color="white", bold=True, valign="middle")
    s.text((xl + x0 + W) / 2, y + 16, "14 empty", size=10.5, color="muted", valign="middle")
    s.line(xb, 214, xb, 270, color="fg", dash="3 2")
    s.line(xl, 214, xl, 270, color="green", dash="3 2")
    s.text(xb - 4, 222, "break-even 82.5%", size=10.5, anchor="end", bold=True)
    s.text(xl + 4, 222, "actual 86%", size=10.5, anchor="start", bold=True, color="green")
    s.arrow(512, 286, 512, 265, color="green", sw=1.4)
    s.text(505, 290, "3.5 seats = all the profit", size=10.5, anchor="end", bold=True, color="green")
    s.text(x0, 308, "Margin = (6.88 − 6.6) / 6.88 ≈ 4%, the industry's typical 3–5%", size=10.5, color="muted", anchor="start")
    s.text(x0, 324, "Load factor 4 points lower (86% → 82%) and the flight loses money: very high operating leverage",
           size=10.5, color="red", anchor="start")
    return s.render()


def mini_airlines():
    s = Svg(200, 110, "Margin against load factor: the line crosses zero at the 82.5% break-even and reaches +4% at 86%.")

    def X(v):
        return 24 + (v - 0.74) / 0.20 * 166

    def Y(m):
        return 52 - m * 3.0
    s.line(24, 52, 192, 52, color="muted")
    s.line(24, 10, 24, 92, color="muted")
    pts = []
    for i in range(21):
        v = 0.74 + i * 0.01
        pts.append("%.1f,%.1f" % (X(v), Y(100 * (1 - 6.6 / (8.0 * v)))))
    s.path("M" + " L".join(pts), color="blue", sw=2)
    s.circle(X(0.825), 52, 2.8, tone="solid_dark")
    s.text(X(0.825) + 14, 66, "BE 82.5%", size=9, anchor="start", bold=True)
    s.circle(X(0.86), Y(4.07), 3.5, tone="solid_green")
    s.text(X(0.86) + 5, 48, "86% → +4%", size=9, anchor="start", color="green", bold=True)
    s.text(28, 12, "margin", size=9, anchor="start", color="muted")
    s.text(108, 104, "load factor 74% → 94%", size=9, color="muted")
    return s.render()


# ------------------------------------------------------------------ 2 logistics
def fig_logistics():
    s = Svg(640, 326, "A parcel's journey in five stages with the typical share of the delivery cost: first mile 10%, line haul 20%, sorting 15%, "
                      "warehouse and customs 10%, last mile 45%. Below: asset-heavy carriers with 70% fixed costs and asset-light forwarders that buy their capacity.")
    s.text(20, 16, "A parcel's journey and its share of the delivery cost (typical, approx.)", size=11.5, bold=True, anchor="start")
    stages = [("First mile", "pickup at sender", 10), ("Line haul", "road, rail, air, sea", 20), ("Sorting hub", "scan, cross-dock", 15),
              ("Warehouse", "storage, customs", 10), ("Last mile", "van or locker", 45)]
    base, k = 200, 2.4
    for i, (t, b, v) in enumerate(stages):
        x = 20 + i * 123
        last = i == 4
        s.box(x, 26, 108, 42, b, title=t, tone="orange" if last else "grey", size=10, title_size=10.5)
        if i:
            s.arrow(x - 14, 47, x - 1, 47, color="fg", sw=1.3)
        bh = v * k
        c = ORANGE if last else BLUE
        s.rect(x + 28, base - bh, 52, bh, fill=c, stroke=c, rx=2, opacity=0.85)
        s.text(x + 54, base - bh - 5, "%d%%" % v, size=11, bold=True)
    s.line(20, base, 620, base, color="muted")
    for j, t in enumerate(["most expensive leg:", "one stop per parcel,", "failed attempts, returns"]):
        s.text(455, 104 + j * 13, t, size=10, color="orange")
    s.arrow(518, 117, 539, 117, color="orange", sw=1.3)
    s.text(320, 214, "10 + 20 + 15 + 10 + 45 = 100% of the cost of delivering one parcel", size=10, color="muted")

    s.box(20, 228, 260, 62, "Own fleet, hubs and IT. Variable costs: fuel, energy, tolls, packaging. Profit = utilisation.",
          title="Asset-heavy: integrators, parcel carriers", tone="blue", size=10, title_size=10.5)
    s.box(360, 228, 260, 62, "Buy capacity, sell door-to-door service and customs know-how. Margin = sell price − capacity bought.",
          title="Asset-light: forwarders, brokers, 3PL", tone="purple", size=10, title_size=10.5)
    s.arrow(359, 259, 281, 259, color="purple", label="buys capacity", lsize=10)
    hseg(s, 20, 298, 260, 18, [("fixed 70%", 70, BLUE, "white"), ("var. 30%", 30, ORANGE, "white")], size=9.5)
    s.pill(360, 297, "KPIs: utilisation; cost per drop; OTIF", tone="green", size=10)
    return s.render()


def mini_logistics():
    s = Svg(200, 110, "Two trucks: half full costs 1.70 per parcel, 90 percent full costs 1.08 (index: full truck = 1).")
    for i, (u, idx) in enumerate([(0.5, "1.70"), (0.9, "1.08")]):
        x = 8 + i * 98
        c = ORANGE if i == 0 else GREEN
        s.rect(x, 20, 62, 36, fill="white", stroke="fg", rx=2, sw=1.2)
        s.rect(x + 1, 21, 60 * u, 34, fill=c, stroke="none", rx=1, opacity=0.75)
        s.rect(x + 62, 32, 20, 24, fill="grey", stroke="fg", rx=3, sw=1.2)
        s.circle(x + 14, 60, 5, tone="solid_dark")
        s.circle(x + 70, 60, 5, tone="solid_dark")
        s.text(x + 41, 82, "%d%% full" % (u * 100), size=9.5, bold=True)
        s.text(x + 41, 96, "cost/parcel %s" % idx, size=9.5, color=c, bold=True)
    return s.render()


# ------------------------------------------------------------------ 3 banking
def fig_banking():
    s = Svg(640, 350, "Bank economics: deposits at about 1% fund loans at about 4.5%, the spread is net interest income. Waterfall per 100 of revenue: "
                      "NII 70, fees 20, insurance 5, trading 5, costs minus 50, credit losses minus 15, profit 35. Right: a card payment and how its fee is split.")
    s.box(20, 24, 140, 50, "savers, companies", title="Depositors", tone="grey", size=10.5)
    s.box(250, 18, 140, 62, "keeps the spread:\n4.5 − 1.0 = 3.5 points", title="Bank", tone="solid_blue", size=10.5)
    s.box(480, 24, 140, 50, "mortgages, consumer, firms", title="Borrowers", tone="grey", size=10.5)
    s.arrow(161, 38, 249, 38, color="blue", label="€ deposits", lsize=10)
    s.arrow(391, 38, 479, 38, color="blue", label="€ loans", lsize=10)
    s.arrow(479, 62, 391, 62, color="green", label="interest ≈ 4.5%", lsize=10, loff=(0, 14))
    s.arrow(249, 62, 161, 62, color="orange", label="interest ≈ 1%", lsize=10, loff=(0, 14))
    s.text(320, 100, "net interest income (NII) = loans × 4.5% − deposits × 1%", size=10, color="muted")

    s.text(20, 124, "Per €100 of revenue (typical retail bank)", size=11, bold=True, anchor="start")
    s.text(20, 140, "KPIs: NIM; cost-to-income; cost of risk; ROE; CET1", size=10, color="muted", anchor="start")
    base, k = 312, 1.5
    items = [("NII", 0, 70, BLUE, "70"), ("Fees", 70, 90, BLUE, "+20"), ("Insur.", 90, 95, BLUE, "+5"), ("Trading", 95, 100, BLUE, "+5"),
             ("Revenue", 0, 100, "#17202e", "100"), ("Costs", 50, 100, RED, "−50"), ("Credit\nlosses", 35, 50, RED, "−15"),
             ("Profit", 0, 35, GREEN, "35")]
    levels = [70, 90, 95, 100, 100, 50, 35]
    for i, (lab, lo, hi, c, v) in enumerate(items):
        x = 24 + i * 47
        s.rect(x, base - hi * k, 32, (hi - lo) * k, fill=c, stroke=c, rx=2, opacity=0.85)
        s.text(x + 16, base - hi * k - 4, v, size=10, bold=True)
        s.text(x + 16, base + 13, lab, size=9.5, color="muted")
        if i < 7:
            s.line(x + 32, base - levels[i] * k, x + 47, base - levels[i] * k, color="line", dash="2 2")
    s.line(20, base, 392, base, color="muted")

    s.text(525, 124, "Payments: a fee business", size=11, bold=True)
    s.box(430, 136, 190, 30, "**Cardholder** pays €100", tone="white", size=10.5)
    s.arrow(525, 167, 525, 191, color="orange", label="merchant fee ≈ 1–2%", loff=(-6, 4), lanchor="end", lsize=10)
    s.box(430, 192, 190, 30, "**Merchant** keeps ≈ €98–99", tone="white", size=10.5)
    s.arrow(525, 223, 525, 245, color="orange", label="fee split", loff=(-6, 4), lanchor="end", lsize=10)
    for j, (t, b) in enumerate([("Issuer", "interchange"), ("Network", "scheme fee"), ("Acquirer", "margin")]):
        s.box(430 + j * 64, 246, 62, 40, b, title=t, tone="orange", size=9, title_size=9.5, pad=3)
    s.text(525, 304, "EU cap on consumer-card interchange:", size=9.5, color="muted")
    s.text(525, 317, "0.2% debit, 0.3% credit", size=9.5, color="muted")
    s.text(525, 337, "KPI: payment volume × take rate", size=10, color="orange", bold=True)
    return s.render()


def mini_banking():
    s = Svg(200, 110, "Deposit rate 1 percent and loan rate 4.5 percent: the 3.5-point spread is the bank's net interest income.")
    base = 86
    s.line(66, base - 14, 146, base - 14, color="green", dash="3 2")
    s.line(132, base - 63, 146, base - 63, color="green", dash="3 2")
    s.rect(30, base - 14, 36, 14, fill="orange", stroke="orange", rx=2, opacity=0.85)
    s.rect(96, base - 63, 36, 63, fill="blue", stroke="blue", rx=2, opacity=0.85)
    s.line(20, base, 150, base, color="muted")
    s.text(48, base - 18, "1%", size=9.5, bold=True)
    s.text(114, base - 67, "4.5%", size=9.5, bold=True)
    s.text(48, 100, "deposits", size=9.5, color="muted")
    s.text(114, 100, "loans", size=9.5, color="muted")
    s.arrow(146, base - 15, 146, base - 62, color="green", head="both", sw=1.2)
    s.text(151, 44, "spread", size=9.5, color="green", bold=True, anchor="start")
    s.text(151, 57, "3.5 pts", size=9.5, color="green", bold=True, anchor="start")
    s.text(151, 70, "= NII", size=9.5, color="green", anchor="start")
    return s.render()


# ------------------------------------------------------------------ 4 insurance
def fig_insurance():
    s = Svg(640, 334, "Insurance: premiums of 100 are collected up front and invested as float; claims are paid later, short tail within a year or two, "
                      "long tail over decades. Right: of 100 of premium, claims 67, fixed running costs 18, variable 10, underwriting profit 5: combined ratio 95%.")
    s.text(20, 18, "Inverted cycle: cash comes in first, claims go out later", size=11.5, bold=True, anchor="start")
    ax = 160
    s.rect(64, 62, 326, 78, fill="blue_s", stroke="blue", rx=6)
    s.text(227, 96, "Float: invested in bonds, real estate, mortgages", size=10.5, color="blue", bold=True)
    s.text(227, 113, "→ investment income ≈ €4 per €100", size=10.5, color="blue")
    s.arrow(50, 32, 50, ax - 1, color="green", sw=2.2)
    s.text(58, 46, "Premiums €100, collected up front", size=10.5, color="green", bold=True, anchor="start")
    s.line(40, ax, 396, ax, color="fg", sw=1.4)
    for x, t in [(50, "0"), (100, "1"), (150, "2"), (215, "5"), (290, "10"), (370, "30 years")]:
        s.line(x, ax - 3, x, ax + 3, color="fg")
        s.text(x + 4 if x == 50 else x, ax - 6, t, size=9, color="muted", anchor="start" if x == 50 else "middle")
    for x, h in zip([56, 70, 84, 98, 112, 126], [46, 56, 40, 30, 20, 12]):
        s.rect(x, ax + 2, 11, h, fill="red", stroke="red", rx=1, opacity=0.8)
    for j, h in enumerate([10, 9, 9, 8, 8, 7, 7, 6, 6, 5]):
        s.rect(170 + j * 22, ax + 2, 11, h, fill="red", stroke="red", rx=1, opacity=0.8)
    s.text(270, ax + 30, "long tail: liability, life, annuities (decades)", size=9.5, color="red")
    s.text(56, ax + 74, "short tail: car, home, paid within 1–2 years", size=10, color="red", anchor="start")
    s.text(56, ax + 90, "claims ≈ €67 of every €100, paid out over time", size=10, color="muted", anchor="start")
    s.pill(20, 268, "KPIs: combined ratio; loss ratio; solvency ratio; retention", tone="green", size=10)

    s.text(436, 18, "Per €100 of premium, typical", size=11, bold=True, anchor="start")
    s.arrow(254, 42, 443, 42, color="muted", label="where each €100 goes", lsize=10)
    mids = vseg(s, 444, 30, 46, 250, [(67, RED), (18, BLUE), (10, ORANGE), (5, GREEN)])
    labs = [("Claims 67", "loss ratio 67%", "red"), ("Fixed running 18", "staff, IT, adjusters", "blue"),
            ("Variable running 10", "brokers, reinsurance", "orange")]
    for m, (a, b, c) in zip(mids, labs):
        s.text(498, m - 3, a, size=10, color=c, bold=True, anchor="start")
        s.text(498, m + 9, b, size=9.5, color="muted", anchor="start")
    s.text(498, mids[3] + 6, "Underwriting profit 5", size=10, color="green", bold=True, anchor="start")
    s.text(530, 298, "claims 67 + costs 28 = combined ratio 95%", size=10, bold=True)
    s.text(530, 313, "+ investment income ≈ 4", size=10, color="blue", bold=True)
    s.text(530, 328, "= pre-tax result ≈ 9 per €100", size=10, color="green", bold=True)
    return s.render()


def mini_insurance():
    s = Svg(200, 110, "A pool: 100 of premiums in; 67 claims, 28 costs and 5 margin out; the float earns interest meanwhile.")
    s.arrow(6, 51, 45, 51, color="green", sw=1.6, label="100 in", lsize=9.5)
    s.box(46, 28, 70, 46, "premium pool", tone="blue", size=9.5, bold=True)
    for y, t, c in [(36, "67 claims", RED), (51, "28 costs", ORANGE), (66, "5 margin", GREEN)]:
        s.arrow(117, y, 136, y, color=c, sw=1.4)
        s.text(140, y + 3.5, t, size=9.5, color=c, bold=True, anchor="start")
    s.text(100, 14, "combined ratio 95%", size=9.5, bold=True)
    s.text(100, 94, "float invested until claims are paid", size=9, color="blue")
    return s.render()


# ------------------------------------------------------------------ 5 energy
def fig_energy():
    s = Svg(640, 360, "Oil and gas in three segments: upstream earns the oil price minus lifting cost and swings with it; midstream earns tariffs on volume "
                      "and is stable; downstream earns the refining margin. Crude is about 85% of a refinery's costs. Below: the power chain from generation to retail.")
    xs, w = [20, 228, 436], 184
    heads = [("Upstream: find and extract", ORANGE), ("Midstream: move and store", BLUE), ("Downstream: refine and sell", GREEN)]
    earns = ["**(oil price − lifting cost) × barrels**\ncapex-heavy, dry-well risk, price taker",
             "**tariff × volume moved or stored**\nregulated or take-or-pay contracts",
             "**refining margin × throughput**\n(products − crude), plus fuel stations"]
    kpis = [("KPIs: break-even oil price, lifting", "cost per barrel, reserve replacement"),
            ("KPIs: throughput, utilisation,", "share of capacity under contract"),
            ("KPIs: refining margin per barrel,", "utilisation, retail volumes")]
    lines = [[0, 14, -10, 16, -14, 6, 18, -8, 12, -16, 4, 15, -6],
             [12, 12, 13, 12, 12, 13, 12, 12, 13, 12, 12, 13, 12],
             [6, 10, 4, -2, 8, 12, 5, 0, 9, 11, 3, 7, 10]]
    for i, x in enumerate(xs):
        t, c = heads[i]
        pts = [(x, 12), (x + w - 10, 12), (x + w + 8, 31), (x + w - 10, 50), (x, 50)]
        if i:
            pts.append((x + 12, 31))
        s.polygon(pts, fill=c, stroke=c)
        s.text(x + w / 2 + (5 if i else 0), 31, t, size=10.5, color="white", bold=True, valign="middle")
        s.box(x, 60, w, 58, earns[i], tone="white", size=10)
        s.rect(x, 126, w, 58, fill="grey", stroke="light", rx=5)
        s.text(x + 6, 137, "profit through a price cycle", size=9, color="muted", anchor="start")
        s.line(x + 6, 164, x + w - 6, 164, color="line", dash="3 2")
        s.path("M" + " L".join("%.1f,%.1f" % (x + 10 + j * 13.7, 164 - v) for j, v in enumerate(lines[i])), color=c, sw=1.8)
        s.text(x + 4, 200, kpis[i][0], size=9.5, anchor="start")
        s.text(x + 4, 212, kpis[i][1], size=9.5, anchor="start")

    s.text(20, 236, "Downstream cost structure (typical refinery, approx.)", size=10.5, bold=True, anchor="start")
    hseg(s, 20, 244, 450, 22, [("crude oil 85%", 85, GREEN, "white"), ("", 6, ORANGE, "white"), ("", 5, PURPLE, "white"), ("", 4, MUTED, "white")])
    for j, (c, t) in enumerate([(ORANGE, "energy 6%"), (PURPLE, "other opex 5%"), (MUTED, "logistics, retail 4%")]):
        s.rect(482, 232 + j * 14, 9, 9, fill=c, stroke=c, rx=2)
        s.text(496, 240 + j * 14, t, size=9.5, anchor="start")

    pw = [("Power generation", "sells MWh at market price", 20), ("Grids (transmission, distribution)", "regulated return on assets", 235),
          ("Retail supply", "thin margin, customer churn", 450)]
    for t, b, x in pw:
        s.box(x, 286, 170, 44, b, title=t, tone="grey", size=10, title_size=10.5)
    s.arrow(191, 308, 234, 308, color="fg", label="MWh", lsize=10)
    s.arrow(406, 308, 449, 308, color="fg", label="MWh", lsize=10)
    s.text(20, 350, "Transition: renewables and electrification (heat pumps, EVs) cut oil demand; refiners add biofuels and SAF",
           size=10, color="green", anchor="start", bold=True)
    return s.render()


def mini_energy():
    s = Svg(200, 110, "Profit through a price cycle: upstream swings, midstream stays flat, downstream moves with the refining margin.")
    rows = [("Upstream", ORANGE, [0, 12, -9, 13, -11, 5, 14, -7, 10, -12, 8]),
            ("Midstream", BLUE, [6, 6, 7, 6, 6, 7, 6, 6, 7, 6, 6]),
            ("Downstream", GREEN, [3, 6, 1, -2, 5, 7, 2, 0, 6, 4, 2])]
    for i, (t, c, vals) in enumerate(rows):
        yc = 20 + i * 34
        s.text(4, yc + 4, t, size=9.5, anchor="start", bold=True, color=c)
        s.line(74, yc, 196, yc, color="light", dash="2 2")
        s.path("M" + " L".join("%.1f,%.1f" % (76 + j * 12, yc - v) for j, v in enumerate(vals)), color=c, sw=1.6)
    return s.render()


# ------------------------------------------------------------------ 6 automotive
def fig_automotive():
    s = Svg(640, 346, "Automotive: an hourglass from many Tier 2 and Tier 1 suppliers to a few carmakers and then many dealers and drivers, with aftersales "
                      "and finance flowing back. Right: illustrative profit pool, new vehicles 75% of revenue at 4% margin, aftersales 15% and finance 10% at 15%. "
                      "Bottom: fixed 55%, variable 45% of costs.")
    cx = 140
    tiers = [(24, 230, 34, "**Tier 2**: steel, chemicals, chips, cells", "grey"),
             (80, 180, 34, "**Tier 1**: brakes, seats, electronics", "grey"),
             (136, 120, 40, "**OEM**: design, assemble, brand", "solid_blue"),
             (196, 180, 34, "**Dealers**: franchise or agency", "grey"),
             (252, 230, 34, "**Drivers and fleets**", "white")]
    for y, w, h, t, tone in tiers:
        s.box(cx - w / 2, y, w, h, t, tone=tone, size=10.5)
    flows = ["materials, parts", "complete systems", "cars at wholesale", "car, loan, service"]
    for i in range(4):
        y1 = tiers[i][0] + tiers[i][2]
        y2 = tiers[i + 1][0]
        s.arrow(cx, y1 + 1, cx, y2 - 1, color="fg", sw=1.3, label=flows[i], lsize=10)
    s.path("M256,269 Q280,269 280,247 L280,178 Q280,156 258,156 L201,156", color="green", sw=1.6, head="end")
    s.vtext(292, 212, "aftersales + finance: high margin", size=10, color="green")

    s.text(475, 18, "Profit pool per €100 of revenue (illustrative)", size=10.5, bold=True)
    x0, y0, W, k = 330, 270, 290, 8.0
    s.line(x0, y0, x0 + W + 2, y0, color="fg")
    s.line(x0, y0, x0, 122, color="fg")
    for m in (5, 10, 15):
        s.line(x0 - 3, y0 - m * k, x0, y0 - m * k, color="fg")
        s.text(x0 - 5, y0 - m * k + 3.5, "%d%%" % m, size=9.5, color="muted", anchor="end")
    pool = [(0.75, 4, BLUE), (0.15, 15, GREEN), (0.10, 15, PURPLE)]
    xx = x0
    for share, m, c in pool:
        ww = W * share
        s.rect(xx, y0 - m * k, ww, m * k, fill=c, stroke="white", rx=0, sw=1, opacity=0.85)
        xx += ww
    s.text(x0 + W * 0.375, y0 - 16, "New vehicles: 75% × 4% = 3.0", size=10, color="white", bold=True, valign="middle")
    s.text(x0 + W * 0.825, y0 - 15 * k - 5, "2.25", size=10, bold=True, color="green")
    s.text(x0 + W * 0.95, y0 - 15 * k - 5, "1.5", size=10, bold=True, color="purple")
    s.text(340, 168, "Aftersales: 15% × 15% margin = 2.25", size=10, color="green", bold=True, anchor="start")
    s.text(340, 184, "Finance: 10% × 15% margin = 1.5", size=10, color="purple", bold=True, anchor="start")
    s.text(340, 208, "Total profit = 3.0 + 2.25 + 1.5 = 6.75", size=10, bold=True, anchor="start")
    s.text(x0 + W * 0.375, 283, "75% of revenue", size=9.5, color="muted")
    s.text(x0 + W * 0.825, 283, "15%", size=9.5, color="muted")
    s.text(x0 + W * 0.95, 283, "10%", size=9.5, color="muted")
    s.text(475, 297, "share of revenue →", size=9.5, color="muted")

    hseg(s, 20, 304, 600, 20, [("Fixed 55%: plants, machinery, R&D, staff, marketing", 55, BLUE, "white"),
                               ("Variable 45%: parts, materials, labour", 45, ORANGE, "white")], size=9.5)
    s.text(20, 340, "KPIs: plant utilisation (break-even ≈ 75–80%), profit per vehicle, R&D % of sales, dealer stock days",
           size=10, color="muted", anchor="start")
    return s.render()


def mini_automotive():
    s = Svg(200, 110, "Hourglass: many suppliers at the top, a few carmakers at the waist, many dealers and drivers at the bottom.")
    s.polygon([(14, 6), (186, 6), (112, 50), (112, 60), (186, 104), (14, 104), (88, 60), (88, 50)], fill="blue_s", stroke="blue")
    s.text(100, 18, "Tier 2 → Tier 1 suppliers", size=9.5, bold=True)
    s.box(78, 45, 44, 20, "OEM", tone="solid_blue", size=9.5, bold=True, rx=4, pad=2)
    s.text(100, 97, "dealers → drivers", size=9.5, bold=True)
    return s.render()


# ------------------------------------------------------------------ 7 pharma
def fig_pharma():
    s = Svg(640, 364, "Pharma: a drug's timeline from discovery (3 to 6 years), preclinical (1 to 2) and three clinical phases (6 to 8) to approval, "
                      "with about 10,000 molecules for one approved drug; then sales under patent and a cliff when generics enter. Illustrative annual cash flows. "
                      "Bottom: fixed 75%, variable 25% of costs.")

    def X(yr):
        return 40 + yr * 20.5
    s.text(20, 16, "From molecule to patent cliff (typical timeline; cash flows illustrative)", size=11.5, bold=True, anchor="start")
    phases = [(0, 4.5, "Discovery 3–6 y", PURPLE), (4.5, 6, "Pre-\nclin.", PURPLE), (6, 7.5, "Ph. I", BLUE), (7.5, 9.5, "Ph. II", BLUE),
              (9.5, 12.5, "Phase III", BLUE), (12.5, 13.5, "", ORANGE), (13.5, 25, "sales under patent ≈ 10–11 y", GREEN), (25, 28, "generics", "#c3ccd9")]
    for a, b, t, c in phases:
        s.rect(X(a), 40, X(b) - X(a), 26, fill=c, stroke="white", rx=0, sw=1)
        if t:
            s.text((X(a) + X(b)) / 2, 53, t, size=9 if "\n" in t else 9.5, color="fg" if c == "#c3ccd9" else "white", bold=True, valign="middle")
    for yr, t in [(2.25, "≈10,000 molecules"), (5.25, "≈250"), (9.25, "≈5 in trials"), (13, "1 approved")]:
        s.text(X(yr), 34, t, size=9.5, bold=True, color="fg")
    s.line(X(0), 74, X(28), 74, color="muted")
    for yr in range(0, 28, 5):
        s.line(X(yr), 72, X(yr), 76, color="muted")
        s.text(X(yr), 87, "%d" % yr + (" years" if yr == 25 else ""), size=9, color="muted")

    zero, k = 200, 9.0
    cf = [-1, -1, -1, -1, -1, -1.5, -2, -2, -3, -3, -4.5, -4.5, -4.5, -3, 1, 4, 7, 9, 10, 10, 10, 10, 10, 10, 10, 2, 1.5, 1.5]
    for yr, v in enumerate(cf):
        c = RED if v < 0 else GREEN
        top = zero - v * k if v > 0 else zero
        s.rect(X(yr) + 3, top, 14.5, abs(v) * k, fill=c, stroke=c, rx=1, opacity=0.8)
    s.line(X(0), zero, X(28), zero, color="fg")
    s.text(X(0), 104, "annual cash flow", size=9.5, color="muted", anchor="start")
    s.text(X(21), 104, "peak sales under patent", size=10, color="green", bold=True)
    s.text(X(6.5), 258, "cash burn: R&D and clinical trials", size=10, color="red", bold=True)
    s.line(X(25), 96, X(25), zero, color="red", dash="4 3")
    s.arrow(X(14) + 10, 222, X(14) + 10, zero + 1, color="green", sw=1.3)
    s.text(X(14) + 16, 224, "launch", size=10, color="green", bold=True, anchor="start")
    s.arrow(X(25) + 10, 210, X(25) + 10, zero + 1, color="red", sw=1.3)
    s.text(614, 222, "patent expiry ≈ 20 y from filing:", size=10, color="red", anchor="end")
    s.text(614, 235, "generics take ≈ 80% of sales", size=10, color="red", anchor="end", bold=True)

    hseg(s, 20, 278, 600, 22, [("Fixed 75%", 75, BLUE, "white"), ("Variable 25%", 25, ORANGE, "white")], size=10.5)
    s.text(24, 316, "R&D and clinical trials; regulatory; sales force and medical liaison", size=9.5, anchor="start")
    s.text(24, 329, "GMP-certified plants and quality control; G&A", size=9.5, anchor="start")
    for j, t in enumerate(["APIs and excipients", "distribution, cold chain", "batch testing"]):
        s.text(474, 316 + j * 13, t, size=9.5, anchor="start")
    s.text(24, 356, "KPIs: R&D ≈ 15–20% of sales, pipeline by phase, peak sales, years of exclusivity left",
           size=10, color="muted", anchor="start", bold=True)
    return s.render()


def mini_pharma():
    s = Svg(200, 110, "Funnel: about 10,000 molecules screened, 250 in preclinical tests, 5 in clinical trials, 1 approved drug.")
    bands = [(190, 150, "10,000 molecules", "purple_s", "purple"), (150, 110, "250 preclinical", "blue_s", "blue"),
             (110, 70, "5 in trials", "blue_s", "blue"), (70, 36, "1 drug", "green_s", "green")]
    y = 6
    for top, bot, t, f, st in bands:
        h = 22
        s.polygon([(100 - top / 2, y), (100 + top / 2, y), (100 + bot / 2, y + h), (100 - bot / 2, y + h)], fill=f, stroke=st)
        s.text(100, y + h / 2, t, size=9.5, bold=True, valign="middle")
        y += h + 3
    return s.render()


# ------------------------------------------------------------------ 8 retail
def fig_retail():
    s = Svg(640, 350, "Retail and restaurants: sales per store equal footfall times conversion times average ticket. Where 10 euros of restaurant sales go: "
                      "food 3.00, staff 3.00, rent 0.90, other 2.10, store margin 1.00. Bottom: own stores, franchise and haute cuisine models.")
    s.text(20, 16, "What drives sales per store", size=11.5, bold=True, anchor="start")
    s.box(20, 100, 104, 56, "Sales per store", tone="solid_blue", size=11.5, bold=True)
    kids = [("Footfall", "location, brand, opening hours"), ("Conversion", "staff, stock on shelf, queue time"),
            ("Average ticket", "basket, upselling, menu bundles")]
    jx = 140
    s.line(124, 128, jx, 128, color="blue")
    s.line(jx, 52, jx, 204, color="blue")
    for (t, b), y in zip(kids, [26, 102, 178]):
        s.box(156, y, 160, 52, b, title=t, tone="blue", size=10, title_size=11)
        s.line(jx, y + 26, 156, y + 26, color="blue")
    for y in (90, 166):
        s.text(236, y, "×", size=14, bold=True, color="blue", valign="middle")
    s.text(72, 178, "× number of stores", size=10, color="muted")
    s.text(72, 192, "+ online and delivery", size=10, color="muted")
    s.arrow(317, 128, 361, 128, color="fg", label="€10", lsize=10)

    s.text(362, 16, "Where €10 of restaurant sales go", size=11, bold=True, anchor="start")
    mids = vseg(s, 362, 28, 56, 220, [(30, ORANGE), (30, BLUE), (9, PURPLE), (21, "#9aa5b4"), (10, GREEN)])
    s.text(426, mids[0] + 4, "€3.00 food and packaging (30%)", size=10, anchor="start")
    s.text(426, mids[1] + 4, "€3.00 staff (30%)", size=10, anchor="start")
    s.text(426, 98, "prime cost = 60% of sales", size=10, color="red", bold=True, anchor="start")
    s.text(426, mids[2] + 4, "€0.90 rent (9%)", size=10, anchor="start")
    s.text(426, mids[3] - 2, "€2.10 energy, marketing, royalties,", size=10, anchor="start")
    s.text(426, mids[3] + 11, "delivery apps, card fees (21%)", size=10, anchor="start")
    s.text(426, mids[4] + 4, "€1.00 store margin (10%)", size=10, color="green", bold=True, anchor="start")

    models = [("Own stores: Inditex, Starbucks", "keeps the whole store margin; carries rent, staff and stock risk", "blue"),
              ("Franchise: McDonald's", "franchisor earns rent + a royalty on sales; the franchisee runs the store and its risk", "orange"),
              ("Haute cuisine: El Bulli", "a creative lab with few covers; much of the income came from outside it (books, collaborations)", "purple")]
    for i, (t, b, tone) in enumerate(models):
        s.box(20 + i * 203.5, 262, 193, 78, b, title=t, tone=tone, size=10, title_size=10.5)
    return s.render()


def mini_retail():
    s = Svg(200, 110, "Formula: footfall times conversion times average ticket equals sales per store.")
    for i, t in enumerate(["footfall", "conversion", "ticket"]):
        x = 4 + i * 70
        s.box(x, 14, 52, 28, t, tone="blue", size=9, rx=5, pad=1)
        if i:
            s.text(x - 9, 28, "×", size=12, bold=True, color="blue", valign="middle")
    s.arrow(100, 43, 100, 63, color="fg", sw=1.2)
    s.box(40, 64, 120, 26, "sales per store", tone="solid_blue", size=10, bold=True, rx=5)
    s.text(100, 104, "× stores, + online", size=9.5, color="muted")
    return s.render()


# ------------------------------------------------------------------ 9 media
def fig_media():
    s = Svg(640, 322, "Three media models. Press: readers pay a cover price, advertisers pay for the audience. Streaming: subscribers pay monthly, the streamer "
                      "pays a fixed content budget. Delivery platform: the customer pays 27.50, the restaurant gets 17.50, the courier 5.50. "
                      "Each with its typical cost structure and KPIs.")
    cols = [20, 230, 440]
    heads = [("Press: advertising", "solid_dark"), ("Streaming: subscription", "solid_blue"), ("Platform: commission", "solid_orange")]
    for x, (t, tone) in zip(cols, heads):
        s.box(x, 10, 180, 24, t, tone=tone, size=10.5, bold=True)

    # press
    x = cols[0]
    s.box(x + 15, 50, 150, 28, "Newspaper", tone="white", size=10.5, bold=True)
    s.box(x, 140, 76, 28, "Readers", tone="grey", size=10)
    s.box(x + 104, 140, 76, 28, "Advertisers", tone="grey", size=10, pad=4)
    s.arrow(x + 38, 139, x + 38, 79, color="fg", sw=1.3)
    s.text(x + 32, 104, "€ cover", size=9.5, anchor="end")
    s.text(x + 32, 116, "price", size=9.5, anchor="end")
    s.arrow(x + 142, 139, x + 142, 79, color="blue", sw=1.3)
    s.text(x + 148, 104, "€ ads:", size=9.5, anchor="start", color="blue", bold=True)
    s.text(x + 148, 116, "most revenue", size=9.5, anchor="start", color="blue", bold=True)
    s.arrow(x + 77, 154, x + 103, 154, color="muted", dash="3 2", sw=1.2)
    s.text(x + 90, 184, "circulation sets ad rates", size=9.5, color="muted")

    # streaming
    x = cols[1]
    s.box(x + 15, 50, 150, 28, "Streamer", tone="white", size=10.5, bold=True)
    s.box(x, 140, 76, 28, "Subscribers", tone="grey", size=10, pad=4)
    s.box(x + 104, 140, 76, 28, "Studios, sports", tone="grey", size=10)
    s.arrow(x + 38, 139, x + 38, 79, color="blue", sw=1.3)
    s.text(x + 44, 104, "€ per", size=9.5, anchor="start", color="blue", bold=True)
    s.text(x + 44, 116, "month", size=9.5, anchor="start", color="blue", bold=True)
    s.arrow(x + 142, 79, x + 142, 139, color="fg", sw=1.3)
    s.text(x + 148, 104, "€ content", size=9.5, anchor="start")
    s.text(x + 148, 116, "(fixed)", size=9.5, anchor="start")
    s.arrow(x + 38, 169, x + 38, 186, color="red", dash="3 2", sw=1.2)
    s.text(x + 44, 183, "churn", size=9.5, color="red", anchor="start", bold=True)

    # platform
    x = cols[2]
    s.box(x, 46, 76, 26, "Customers", tone="grey", size=10, pad=4)
    s.box(x + 104, 46, 76, 26, "Restaurants", tone="grey", size=10, pad=4)
    s.box(x + 10, 100, 160, 28, "Platform keeps €10", tone="solid_orange", size=10.5, bold=True)
    s.box(x + 52, 152, 76, 26, "Couriers", tone="grey", size=10)
    s.arrow(x + 38, 73, x + 38, 99, color="blue", sw=1.3)
    s.text(x + 32, 84, "pays", size=9.5, anchor="end", color="blue", bold=True)
    s.text(x + 32, 96, "€27.50", size=9.5, anchor="end", color="blue", bold=True)
    s.arrow(x + 142, 99, x + 142, 73, color="fg", sw=1.3)
    s.text(x + 148, 84, "gets", size=9.5, anchor="start")
    s.text(x + 148, 96, "€17.50", size=9.5, anchor="start")
    s.arrow(x + 90, 129, x + 90, 151, color="fg", sw=1.3)
    s.text(x + 96, 144, "€5.50", size=9.5, anchor="start")

    notes = [("perishable: unsold copies are", "worth nothing the next day"),
             ("content is fixed: its cost per", "subscriber falls as the base grows"),
             ("per order (illustrative): basket €25,", "30% commission + €2.50 fee = €10")]
    bars = [("cost base, %", [("35", 35, BLUE), ("30", 30, PURPLE), ("20", 20, ORANGE), ("15", 15, MUTED)]),
            ("% of revenue", [("55", 55, BLUE), ("10", 10, PURPLE), ("10", 10, ORANGE), ("5", 5, MUTED), ("20", 20, GREEN)]),
            ("% of the €10 it keeps", [("55", 55, BLUE), ("15", 15, PURPLE), ("20", 20, ORANGE), ("10", 10, GREEN)])]
    legends = [("editorial 35; print, paper 30", "distribution 20; overheads 15"),
               ("content 55; tech 10; marketing 10", "G&A 5; operating margin 20"),
               ("couriers 55; payments, support 15", "promotions 20; contribution 10")]
    kp = [("KPIs: circulation, digital subs,", "ad yield (CPM), unsold copies"),
          ("KPIs: subscribers, ARPU, churn,", "content spend / revenue"),
          ("KPIs: orders, take rate,", "contribution per order, CAC/LTV")]
    for i, x in enumerate(cols):
        s.text(x + 90, 202, notes[i][0], size=9.5, color="fg")
        s.text(x + 90, 214, notes[i][1], size=9.5, color="fg")
        s.text(x, 232, bars[i][0], size=9, color="muted", anchor="start")
        hseg(s, x, 237, 180, 18, [(a, v, c, "white") for a, v, c in bars[i][1]], size=9.5)
        s.text(x + 90, 270, legends[i][0], size=9.5, color="muted")
        s.text(x + 90, 282, legends[i][1], size=9.5, color="muted")
        s.text(x + 90, 302, kp[i][0], size=9.5, bold=True)
        s.text(x + 90, 314, kp[i][1], size=9.5, bold=True)
    return s.render()


def mini_media():
    s = Svg(200, 110, "Two-sided platform: users and sellers on each side of the platform, network effects linking them, a take rate on every order.")
    s.box(4, 44, 48, 24, "users", tone="blue", size=9.5, rx=5, pad=2)
    s.box(70, 42, 60, 28, "platform", tone="solid_orange", size=9.5, bold=True, rx=5, pad=2)
    s.box(148, 44, 48, 24, "sellers", tone="green", size=9.5, rx=5, pad=2)
    s.arrow(53, 56, 69, 56, color="blue", sw=1.2)
    s.arrow(131, 56, 147, 56, color="green", sw=1.2)
    s.path("M28,43 C28,16 172,16 172,43", color="purple", sw=1.2, dash="3 2", head="both")
    s.text(100, 16, "network effects", size=9, color="purple", bold=True)
    s.text(100, 88, "take rate on every order", size=9.5, color="orange", bold=True)
    s.text(100, 102, "content: fixed cost, zero per extra user", size=8.8, color="muted")
    return s.render()


# ------------------------------------------------------------------ 10 industrial
def fig_industrial():
    s = Svg(640, 372, "Termoibérica's value system: component suppliers, the Paterna plant, distributors and 1,400 certified installers who choose and fit the "
                      "brand for homeowners; EU subsidies pull demand, Asian rivals push prices down, warranty and spare parts flow back. "
                      "Bottom: typical cost structure, components 55% of sales and a 10% margin.")
    s.box(20, 20, 140, 44, "compressors, exchangers (Asia, Europe)", title="Component suppliers", tone="grey", size=9.5, title_size=10.5)
    s.box(250, 20, 140, 44, "stock, credit, logistics", title="Professional distributors", tone="grey", size=9.5, title_size=10.5)
    s.box(480, 20, 140, 44, "pull demand for heat pumps", title="EU renovation subsidies", tone="green", size=9.5, title_size=10.5)
    s.box(20, 100, 140, 60, "assembly, quality, R&D", title="Plant (Paterna)", tone="solid_blue", size=10, title_size=11)
    s.box(250, 94, 140, 72, "1,400 certified; they choose and fit the brand", title="Installers: the real customer",
          tone="solid_orange", size=10, title_size=10.5)
    s.box(480, 100, 140, 60, "buys comfort and a low bill, rarely a brand", title="Homeowner or builder", tone="white", size=10, title_size=10.5)
    s.box(250, 192, 140, 38, "Asian groups: prices ≈ 20% lower", tone="red", size=10)

    s.arrow(90, 65, 90, 99, color="fg", sw=1.3)
    s.text(84, 80, "components", size=9.5, anchor="end")
    s.text(84, 92, "≈ 55% of sales", size=9.5, anchor="end", bold=True)
    s.path("M161,110 L205,110 L205,42 L249,42", color="fg", sw=1.3, head="end")
    s.text(211, 80, "units", size=9.5, anchor="start")
    s.arrow(320, 65, 320, 93, color="fg", sw=1.3, label="units, credit", lsize=9.5)
    s.arrow(161, 140, 249, 140, color="blue", sw=1.3, label="training, points", lsize=9.5)
    s.arrow(391, 118, 479, 118, color="orange", sw=1.3, label="recommends, fits", lsize=9.5)
    s.arrow(479, 148, 391, 148, color="green", sw=1.3, label="€ installed price", lsize=9.5, loff=(0, 13))
    s.arrow(550, 65, 550, 99, color="green", sw=1.3, label="demand", lsize=9.5)
    s.arrow(320, 191, 320, 167, color="red", sw=1.3, dash="4 3", label="price pressure", lsize=9.5)
    s.path("M550,161 C550,300 90,300 90,161", color="green", sw=1.4, head="end", dash="5 3")
    s.text(320, 284, "warranty, spare parts, service: lead time 2 weeks in Iberia, 12 in Chile", size=10, color="green", bold=True)

    s.text(20, 302, "Where €100 of sales go (typical heat-pump maker; margin ≈ the case's 9.8%)", size=10.5, bold=True, anchor="start")
    hseg(s, 20, 310, 600, 24, [("components and materials 55%", 55, BLUE, "white"), ("labour 10", 10, PURPLE, "white"),
                               ("plant 8", 8, MUTED, "white"), ("5", 5, ORANGE, "white"), ("4", 4, "#8a5cc7", "white"),
                               ("sales 8", 8, "#c06a2b", "white"), ("margin 10", 10, GREEN, "white")], size=9.5)
    s.text(20, 349, "plant = overheads, depreciation; 5 = logistics, warranty; 4 = R&D; sales = sales, marketing, installers",
           size=9.5, color="muted", anchor="start")
    s.text(20, 365, "Case KPIs: lead time 2 vs 12 weeks; certified installers 1,400 vs 0–35; claims per 100 units 1.1 vs 4.8",
           size=10, anchor="start")
    return s.render()


def mini_industrial():
    s = Svg(200, 110, "Maker, installer, home: the installer in the middle chooses the brand; 92 percent of sales go through installers and distributors.")
    s.box(4, 44, 50, 28, "maker", tone="blue", size=9.5, rx=5, pad=2)
    s.box(72, 38, 58, 40, "installer", tone="solid_orange", size=10, bold=True, rx=6, pad=2)
    s.box(148, 44, 48, 28, "home", tone="white", size=9.5, rx=5, pad=2)
    s.arrow(55, 58, 71, 58, color="fg", sw=1.2)
    s.arrow(131, 58, 147, 58, color="fg", sw=1.2)
    s.text(101, 28, "gatekeeper: picks the brand", size=9.5, color="orange", bold=True)
    s.text(100, 96, "92% of sales via the channel", size=9.5, color="muted")
    return s.render()


# ------------------------------------------------------------------ 11 construction and public
def fig_construction():
    s = Svg(640, 396, "Construction and real estate: banks lend to the developer, buyers pay it, the town hall grants permits, the developer pays a fixed price "
                      "to the general contractor and a fee to architects; the contractor buys materials and pays subcontractors last. Right: a new home's price, "
                      "land 30%, construction 45%, soft costs 8%, finance and sales 5%, developer margin 12%. Bottom: the frame for public-sector cases.")
    s.box(20, 26, 90, 46, "debt", title="Banks", tone="grey", size=10, title_size=10.5)
    s.box(150, 26, 130, 46, "buys land, funds, sells or leases", title="Developer", tone="solid_blue", size=10, title_size=11)
    s.box(320, 26, 90, 46, "pay price or rent", title="Buyers", tone="grey", size=10, title_size=10.5)
    s.arrow(111, 49, 149, 49, color="muted", label="loans", lsize=9.5, loff=(0, -27))
    s.arrow(319, 49, 281, 49, color="green", label="€ price, rent", lsize=9.5, loff=(0, -27))

    s.box(20, 118, 90, 46, "permits, zoning", title="Town hall", tone="grey", size=9.5, title_size=10.5)
    s.box(150, 118, 130, 46, "fixed price, carries the execution risk", title="General contractor", tone="orange", size=9.5, title_size=10.5)
    s.box(320, 118, 90, 46, "2–10% of cost", title="Architects, engineers", tone="purple", size=9.5, title_size=10)
    s.path("M65,117 L65,95 L170,95 L170,73", color="muted", sw=1.3, head="end")
    s.text(112, 91, "permits", size=9.5, color="muted")
    s.arrow(215, 73, 215, 117, color="orange", sw=1.3, label="fixed price", lsize=9.5, lpos=0.8, loff=(-6, 4), lanchor="end")
    s.path("M265,73 L265,88 L365,88 L365,117", color="purple", sw=1.3, head="end")
    s.text(318, 84, "design fee", size=9.5, color="purple")

    s.box(20, 208, 90, 46, "cement, rental", title="Materials, machinery", tone="grey", size=9.5, title_size=10)
    s.box(150, 208, 130, 46, "trades, paid at the end", title="Subcontractors", tone="grey", size=9.5, title_size=10.5)
    s.box(320, 208, 90, 46, "flows down the chain", title="Risk", tone="red", size=9.5, title_size=10.5)
    s.path("M65,207 L65,186 L170,186 L170,165", color="muted", sw=1.3, head="end")
    s.text(112, 182, "supplies", size=9.5, color="muted")
    s.arrow(215, 165, 215, 207, color="orange", sw=1.3, label="trades, paid last", lsize=9.5)

    s.text(530, 16, "Where a new home's price goes", size=10.5, bold=True)
    mids = vseg(s, 444, 26, 48, 220, [(30, ORANGE), (45, BLUE), (8, PURPLE), (5, MUTED), (12, GREEN)])
    s.text(500, mids[0] + 4, "Land 30%", size=10, anchor="start", bold=True)
    s.text(500, mids[1] - 2, "Construction 45%", size=10, anchor="start", bold=True)
    s.text(500, mids[1] + 11, "(GC margin only 3–5%)", size=9.5, anchor="start", color="muted")
    s.text(500, mids[2] + 3, "Soft costs 8%", size=10, anchor="start")
    s.text(500, mids[3] + 5, "Finance, sales 5%", size=10, anchor="start")
    s.text(500, mids[4] + 4, "Developer margin 12%", size=10, anchor="start", bold=True, color="green")

    s.text(20, 284, "Public-sector case: scarce money, policy outcomes", size=11.5, bold=True, anchor="start")
    pub = [("Objective", "e.g. cut waiting times, access, decarbonise", "blue"),
           ("Funding constraint", "taxes, EU funds, user fees, debt", "orange"),
           ("Delivery", "direct, tender or PPP; outcome-based pay", "grey"),
           ("Outcome per €", "waiting days, cost per patient, utilisation", "green")]
    for i, (t, b, tone) in enumerate(pub):
        s.box(20 + i * 158, 294, 124, 56, b, title=t, tone=tone, size=9.5, title_size=10.5)
    for i, lab in enumerate(["within", "via", "yields"]):
        x1 = 20 + i * 158 + 124
        s.arrow(x1 + 1, 322, x1 + 33, 322, color="fg", sw=1.3, label=lab, lsize=9.5)
    s.path("M556,351 C556,382 82,382 82,351", color="blue", sw=1.3, head="end", dash="4 3")
    s.text(320, 391, "benchmark with other regions and reset the objective", size=9.5, color="blue")
    return s.render()


def mini_construction():
    s = Svg(200, 110, "Cascade: the developer pays a fixed price to the contractor, who pays subcontractors at the end; risk flows down.")
    s.box(4, 6, 84, 24, "developer", tone="solid_blue", size=9.5, bold=True, rx=5, pad=2)
    s.box(58, 43, 84, 24, "contractor", tone="orange", size=9.5, bold=True, rx=5, pad=2)
    s.box(112, 80, 84, 24, "subcontractor", tone="grey", size=9.5, rx=5, pad=2)
    s.arrow(72, 31, 72, 42, color="fg", sw=1.2)
    s.text(66, 40, "fixed price", size=9, anchor="end")
    s.arrow(126, 68, 126, 79, color="fg", sw=1.2)
    s.text(120, 77, "paid last", size=9, anchor="end")
    s.text(150, 22, "risk flows down", size=9, color="red", bold=True)
    return s.render()


# ------------------------------------------------------------------ summary card figure
def fig_fixed_shares():
    s = Svg(640, 244, "Fixed costs as a share of the cost base, midpoint of the author's ranges: pharma 75, airlines 70, asset-heavy logistics 70, "
                      "insurance running costs 62.5, automotive 55, retail bank 52.5, universal bank 45 percent.")
    s.text(20, 18, "Fixed costs as a share of the cost base (midpoint of the author's ranges)", size=11.5, bold=True, anchor="start")
    data = [("Pharma (70–80%)", 75, "red"), ("Airlines (70%)", 70, "red"), ("Logistics, asset-heavy (70%)", 70, "red"),
            ("Insurance, running costs (55–70%)", 62.5, "orange"), ("Automotive (50–60%)", 55, "orange"),
            ("Retail bank (45–60%)", 52.5, "orange"), ("Universal bank (40–50%)", 45, "blue")]
    s.hbars(20, 32, 600, data, bar_h=18, gap=8, label_w=210, vmax=100, fmt="{:g}", unit="%", size=10.5)
    s.text(20, 232, "Higher fixed share → higher operating leverage (5.3.1): volume, load factor and utilisation decide profit.",
           size=10.5, color="muted", anchor="start")
    return s.render()


SM_BIG = dict(
    title="The 60-second industry scan, before the case questions",
    fig=fig_fixed_shares(),
    cap="The higher the fixed share, the more the case turns on volume and utilisation.",
    sm=[
        "<b>How does it make money?</b> Write the revenue formula: passengers × yield, loans × spread, premiums − claims, orders × take rate, footfall × conversion × ticket.",
        "<b>Fixed or variable?</b> 70% fixed (airlines, logistics, pharma) means high operating leverage: utilisation decides the year.",
        "<b>The one KPI</b>: load factor, utilisation, NIM and cost-to-income, combined ratio, refining margin, plant utilisation, pipeline, sales per m², churn, take rate.",
        "<b>The strongest force</b>: who takes the margin (suppliers in airlines, the State as buyer in pharma, buyers in retail, installers in B2B).",
        "<b>The trend that changes the game</b>: decarbonisation, platforms, Asian competition, interest rates, regulation.",
    ],
    rule="Revenue formula → cost structure → one KPI → strongest force → trend.",
)


# ------------------------------------------------------------------ backup slides, chapters 1-5
# Each entry: step id -> ft (title of the main figure), side (notes beside it), figs (extra slides). Applied after CHAPTERS.
# @@BACKUP-A-START
from svg import wrap as _bka_wrap


def bka_stack(s, x, y, w, items, size=10, gap=7, pad=9):
    """Vertical stack of boxes [(title, text, tone)] as tall as their text: inputs, formula, result, meaning. Returns the bottom y."""
    for t, b, tone in items:
        nt = len(_bka_wrap(t, w - 2 * pad, size + 0.5, True)) if t else 0
        lines = _bka_wrap(b, w - 2 * pad - 14, size)   # narrower than the box: bold runs and the real font are wider than the estimate
        h = nt * (size + 0.5) * 1.25 + len(lines) * size * 1.25 + (3 if t else 0) + 2 * pad
        s.box(x, y, w, h, "\n".join(lines), title=t, tone=tone, size=size, title_size=size + 0.5, align="start", pad=pad)
        y += h + gap
    if y - gap + 8 > s.h:          # grow the figure so the last box is never clipped
        s.h = y - gap + 8
    return y - gap


def bka_swatch(s, x, y, c, text, size=10, bold=False, color="fg"):
    """Small colour square and a label after it (y = text baseline)."""
    s.rect(x, y - 9, 10, 10, fill=c, stroke=c, rx=2)
    s.text(x + 15, y, text, size=size, anchor="start", bold=bold, color=color)


# ---------------- 1 airlines
def bka_air_rev():
    s = Svg(640, 262, "One passenger flying 1,000 km pays 80 euros at a yield of 8.0 cents: ticket 66, ancillaries 10, cargo and loyalty 4 "
                      "(illustrative split). 200 seats times an 86% load factor is 172 passengers, times 80 euros is 13,760 euros a flight, "
                      "a RASK of 6.88 cents.")
    s.text(20, 16, "One passenger flying 1,000 km pays €80 (yield 8.0 c × 1,000 km); illustrative split", size=10.5, bold=True,
           anchor="start", color="muted")
    hseg(s, 20, 24, 600, 30, [("Ticket fare €66 (82.5%)", 66, BLUE, "white"), ("€10", 10, PURPLE, "white"), ("€4", 4, GREEN, "white")],
         size=11, total=80)
    bka_swatch(s, 20, 76, BLUE, "**Ticket €66**: budget, premium economy, business; revenue management sells a seat cheap early, dear late")
    bka_swatch(s, 20, 93, PURPLE, "**Ancillaries €10 (12.5%)**: bags, seat choice, food, wifi; low-cost carriers price the fare low and earn here")
    bka_swatch(s, 20, 110, GREEN, "**Cargo, loyalty, commissions €4 (5%)**: belly cargo, miles sold to card issuers")

    items = [("**200** seats", "grey"), ("**86%** load factor", "grey"), ("**172** passengers", "blue"), ("**€80** each", "blue"),
             ("**€13,760** a flight", "solid_blue")]
    ops = ["×", "=", "×", "="]
    for i, (t, tone) in enumerate(items):
        x = 20 + i * 125
        s.box(x, 132, 100, 40, t, tone=tone, size=11)
        if i < 4:
            s.text(x + 112.5, 152, ops[i], size=15, bold=True, color="blue", valign="middle")
    s.box(20, 188, 600, 40, "RASK = revenue / seat-km = 13,760 / (200 × 1,000) = **6.88 c**: the same number as yield × load factor "
                            "(8.0 × 0.86) in the main figure", tone="white", size=10.5)
    s.text(20, 250, "The yield already includes the extras: an airline that sells more ancillaries per passenger lifts its yield without "
                    "touching the fare.", size=10, color="muted", anchor="start")
    return s.render()


def bka_air_cost():
    s = Svg(640, 318, "Cost of one 1,000 km flight with 200 seats: 13,200 euros, fixed 9,240 (70%) and variable 3,960 (30%), of which fuel 3,300. "
                      "Once scheduled, all of it is committed, so profit per flight is 80 euros times passengers minus 13,200: minus 1,200 with 150 "
                      "passengers, zero with 165, plus 560 with 172 and plus 1,200 with 180.")
    s.text(20, 16, "One 1,000 km flight, 200 seats: CASK 6.6 c × 200,000 seat-km = €13,200 (illustrative)", size=10.5, bold=True,
           anchor="start", color="muted")
    hseg(s, 20, 24, 600, 30, [("Fixed €9,240 (70%)", 70, BLUE, "white"), ("fuel €3,300", 25, ORANGE, "white"), ("", 5, "#c06a2b", "white")],
         size=11)
    for k, t in enumerate(["fleet: leases or depreciation", "pilots, cabin and ground crew", "IT, insurance, airport slots",
                           "marketing and overheads"]):
        s.text(24, 72 + k * 14, t, size=10, anchor="start", color="blue")
    for k, (t, b) in enumerate([("fuel €3,300 (25% of CASK)", True), ("other €660: airport fees,", False),
                                ("maintenance, catering, CO₂,", False), ("commissions", False)]):
        s.text(446, 72 + k * 14, t, size=10, anchor="start", color="orange", bold=b)
    s.text(446, 134, "= variable €3,960 (30%)", size=10, anchor="start", color="orange", bold=True)
    s.line(20, 144, 620, 144, color="line")
    s.text(20, 160, "Once the flight is scheduled all €13,200 is committed: profit = €80 × passengers − €13,200", size=10.5, bold=True,
           anchor="start")
    rows = [("150 passengers (75%)", -1200), ("164 passengers (82%)", -80), ("165 passengers (82.5%)", 0),
            ("172 passengers (86%)", 560), ("180 passengers (90%)", 1200)]
    ax, k = 330, 150 / 1200.0
    for i, (lab, v) in enumerate(rows):
        y = 172 + i * 24
        s.text(20, y + 9, lab, size=10.5, anchor="start", valign="middle")
        if v < 0:
            s.rect(ax + v * k, y, -v * k, 18, fill=RED, stroke=RED, rx=2, opacity=0.85)
            s.text(ax + 6, y + 9, "−€{:,}".format(-v), size=10.5, bold=True, color="red", anchor="start", valign="middle")
        elif v > 0:
            s.rect(ax, y, v * k, 18, fill=GREEN, stroke=GREEN, rx=2, opacity=0.85)
            s.text(ax + v * k + 6, y + 9, "+€{:,}".format(v), size=10.5, bold=True, color="green", anchor="start", valign="middle")
        else:
            s.text(ax + 6, y + 9, "€0: break-even", size=10.5, bold=True, anchor="start", valign="middle")
    s.line(ax, 168, ax, 292, color="fg", sw=1.2)
    s.text(20, 310, "Each passenger is worth €80 of profit: the 7 passengers between 165 and 172 are the whole €560.", size=10.5,
           anchor="start", color="muted")
    return s.render()


def bka_air_be():
    s = Svg(640, 318, "Break-even load factor before and after a fuel shock, on a load-factor scale from 78 to 92 percent with the actual 86 percent "
                      "marked: 82.5% before; 86.6% after fuel rises 20%, so the airline loses money; 82.5% again if the yield rises 5% to 8.40 cents.")
    x0, x1 = 30, 350

    def X(v):
        return x0 + (v - 78) / 14.0 * (x1 - x0)
    rows = [("Today: CASK 6.6 c, yield 8.0 c", 82.5, "margin +4.1%", "green"),
            ("Fuel +20%: CASK 6.93 c, yield 8.0 c", 86.625, "margin −0.7%", "red"),
            ("Fares +5%: CASK 6.93 c, yield 8.40 c", 82.5, "margin +4.1%", "green")]
    for i, (lab, be, m, mc) in enumerate(rows):
        y = 34 + i * 74
        s.text(x0, y - 8, lab, size=10.5, bold=True, anchor="start")
        s.rect(X(78), y, X(be) - X(78), 26, fill="red_s", stroke="red_s", rx=0)
        s.rect(X(be), y, X(92) - X(be), 26, fill="green_s", stroke="green_s", rx=0)
        s.line(X(be), y - 3, X(be), y + 29, color="fg", sw=1.6)
        s.text(X(78) + 6, y + 13, "loss", size=10, color="red", anchor="start", valign="middle")
        s.line(X(86), y - 2, X(86), y + 28, color="blue", sw=1.4, dash="4 3")
        s.text(X(be) + 5, y + 13, "BE %s%%" % ("{:g}".format(round(be, 1))), size=10, bold=True, anchor="start", valign="middle")
        s.text(x1, y + 44, m + " at 86%", size=10.5, bold=True, color=mc, anchor="end")
    s.line(x0, 262, x1, 262, color="muted")
    for v in range(78, 93, 2):
        s.line(X(v), 259, X(v), 265, color="muted")
        s.text(X(v), 277, "%d%%" % v, size=9.5, color="muted")
    s.text(X(86), 296, "actual load factor 86%", size=10, bold=True, color="blue")
    bka_stack(s, 384, 12, 236, [
        ("Inputs", "CASK 6.6 c; yield 8.0 c; load factor 86%; fuel = 25% of CASK; fuel price +20% (worked example 1)", "grey"),
        ("Formula", "break-even load factor = CASK / yield; margin = (yield × LF − CASK) / (yield × LF)", "blue"),
        ("Result", "fuel 1.65 c + 0.33 c → CASK **6.93 c**; break-even 6.93 / 8.0 = **86.6%**, above the actual 86%: margin "
                   "4.1% → **−0.7%**", "red"),
        ("Meaning", "a 20% rise in one cost line wipes out the profit. Fix it with fares and extras +5% (8.40 c), fuel hedging or a "
                    "90% load factor", "orange"),
    ], size=10)
    return s.render()


# ---------------- 2 logistics
def bka_log_rev():
    s = Svg(640, 300, "How the two logistics models make money. Left: an illustrative parcel carrier's revenue by service, B2C parcels 45%, "
                      "B2B 25%, express and international 15%, returns, fulfilment and customs 15%. Right: a forwarder sells one container door "
                      "to door for 3,000 euros, buys ocean freight 2,200, trucking 400 and customs 100, and keeps 300 (10%).")
    s.text(20, 16, "Asset-heavy carrier: revenue by service", size=11, bold=True, anchor="start", color="blue")
    s.text(20, 31, "(illustrative)", size=10, anchor="start", color="muted")
    mids = vseg(s, 24, 42, 52, 200, [(45, BLUE), (25, "#5b7fdc"), (15, PURPLE), (15, MUTED)])
    labs = [("B2C e-commerce parcels 45%", "lockers, home delivery"), ("B2B parcels 25%", "shops, offices, pallets"),
            ("Express, international 15%", "next day, air"), ("Returns, fulfilment, customs 15%", "")]
    for m, (a, b) in zip(mids, labs):
        s.text(86, m - (2 if b else -4), a, size=10.5, bold=True, anchor="start")
        if b:
            s.text(86, m + 11, b, size=10, color="muted", anchor="start")
    s.text(20, 264, "revenue = parcels × price per parcel", size=10.5, bold=True, anchor="start", color="blue")
    s.text(20, 280, "profit = how full the vans, hubs and planes are", size=10.5, anchor="start", color="blue")

    s.text(350, 16, "Asset-light forwarder: one container, door to door", size=11, bold=True, anchor="start", color="purple")
    s.text(350, 31, "(illustrative, €)", size=10, anchor="start", color="muted")
    base, k = 236, 0.058
    steps = [("price to\nshipper", 0, 3000, BLUE, "€3,000"), ("ocean\nfreight", 800, 3000, ORANGE, "−€2,200"),
             ("trucking,\nboth ends", 400, 800, ORANGE, "−€400"), ("customs,\npapers", 300, 400, ORANGE, "−€100"),
             ("gross\nmargin", 0, 300, GREEN, "€300")]
    for i, (lab, lo, hi, c, v) in enumerate(steps):
        x = 356 + i * 54
        s.rect(x, base - hi * k, 38, (hi - lo) * k, fill=c, stroke=c, rx=2, opacity=0.85)
        s.text(x + 19, base - hi * k - 5, v, size=10, bold=True, color="green" if i == 4 else "fg")
        s.text(x + 19, base + 14, lab, size=9.5, color="muted")
        if i < 4:
            lvl = [3000, 800, 400, 300][i]
            s.line(x + 38, base - lvl * k, x + 54, base - lvl * k, color="line", dash="2 2")
    s.line(350, base, 620, base, color="muted")
    s.text(350, 280, "margin = price − capacity bought: 10%, few assets", size=10.5, bold=True, anchor="start", color="purple")
    return s.render()


def bka_log_cost():
    s = Svg(640, 300, "One delivery van route, illustrative: 300 euros a day at full load, fixed 210 (70%) and variable 60 cents a parcel. "
                      "Cost per parcel: 3.40 euros half full, 2.16 at 90%, 2.00 full: the fixed part per parcel falls from 2.80 to 1.40.")
    s.text(20, 16, "One last-mile van, 150 parcels a day at full load: €300 a day (illustrative)", size=10.5, bold=True, anchor="start",
           color="muted")
    hseg(s, 20, 24, 600, 28, [("Fixed €210 a day (70%)", 70, BLUE, "white"), ("Variable €90 (30%)", 30, ORANGE, "white")], size=11)
    for k, t in enumerate(["van lease or depreciation, driver's wage,", "depot and sorting share, tracking IT"]):
        s.text(24, 70 + k * 14, t, size=10, anchor="start", color="blue")
    for k, t in enumerate(["€0.60 a parcel: fuel or power per stop,", "tolls, labels and packaging"]):
        s.text(446, 70 + k * 14, t, size=10, anchor="start", color="orange")
    s.text(20, 116, "Cost per parcel = €210 / parcels + €0.60", size=10.5, bold=True, anchor="start")
    base, k = 276, 36.0
    cols = [("half full, 75", 2.80, "€3.40", "1.70 × full"), ("90% full, 135", 1.556, "€2.16", "1.08 × full"),
            ("full, 150", 1.40, "€2.00", "1.00")]
    for i, (lab, fx, tot, idx) in enumerate(cols):
        x = 44 + i * 100
        s.rect(x, base - (fx + 0.6) * k, 50, 0.6 * k, fill=ORANGE, stroke="white", rx=0, sw=1, opacity=0.9)
        s.rect(x, base - fx * k, 50, fx * k, fill=BLUE, stroke="white", rx=0, sw=1, opacity=0.9)
        s.text(x + 25, base - (fx + 0.6) * k - 6, tot, size=11, bold=True)
        s.text(x + 25, base - fx * k / 2, "€%.2f" % fx, size=10, color="white", bold=True, valign="middle")
        s.text(x + 25, base + 14, lab, size=9.5, color="muted")
        s.text(x + 25, base - (fx + 0.6) * k - 20, idx, size=9.5, color="orange" if i == 0 else "muted", bold=i == 0)
    s.line(30, base, 330, base, color="muted")
    bka_swatch(s, 360, 140, BLUE, "fixed cost per parcel: falls as the van fills", size=10)
    bka_swatch(s, 360, 158, ORANGE, "variable €0.60: the same for every parcel", size=10)
    s.box(360, 176, 260, 92, "Half full costs **1.6 times** as much per parcel as 90% full (3.40 / 2.16). With 70% fixed costs the "
                             "industry lives on route density, load planning and first-attempt delivery.", tone="orange", size=10.5,
          align="start")
    return s.render()


def bka_log_be():
    s = Svg(640, 300, "Break-even of the van route at 2.50 euros a parcel: 111 parcels (74% full). Today 135 parcels earn 46.50 euros a day. "
                      "After a 10% price cut the same profit needs 156 parcels, more than the van holds; with a second van 283 parcels, 2.1 times today.")
    s.text(20, 16, "Parcels a day needed to earn today's €46.50", size=10.5, bold=True, anchor="start")
    x0, k = 150, 0.6
    rows = [("Today, €2.50", "90% of one van", 135, BLUE), ("After −10%, one van", "more than it holds", 156, RED),
            ("After −10%, two vans", "94% of two vans", 283, ORANGE)]
    for i, (lab, sub, q, c) in enumerate(rows):
        y = 34 + i * 40
        s.text(x0 - 8, y + 7, lab, size=10.5, anchor="end", valign="middle", bold=True)
        s.text(x0 - 8, y + 20, sub, size=9.5, anchor="end", valign="middle", color="muted")
        s.rect(x0, y, q * k, 24, fill=c, stroke=c, rx=2, opacity=0.85)
        s.text(x0 + 6, y + 12, "%d parcels" % q, size=10.5, color="white", bold=True, anchor="start", valign="middle")
    for q, lab in [(150, "1 van full"), (300, "2 vans full")]:
        s.line(x0 + q * k, 26, x0 + q * k, 150, color="fg", dash="4 3")
        s.text(x0 + q * k, 164, lab, size=9.5, color="muted", anchor="middle")
    s.line(x0, 176, x0 + 300 * k, 176, color="muted", sw=1)
    s.line(x0 + 111 * k, 172, x0 + 111 * k, 180, color="green", sw=1.6)
    s.text(x0 + 111 * k, 194, "break-even today: 111 parcels", size=10, color="green", bold=True, anchor="middle")
    s.box(20, 210, 330, 78, "The trap: fixed costs jump in steps. A cut that needs more volume than the van can carry buys a "
                            "second van and doubles the fixed cost before the first extra parcel.", tone="red", size=10.5, align="start", pad=10)
    bka_stack(s, 372, 12, 248, [
        ("Inputs", "price €2.50 a parcel; variable €0.60; fixed €210 a day; capacity 150; today 135 parcels", "grey"),
        ("Formula", "break-even = fixed / (price − variable) = 210 / 1.90 = **111 parcels** (74% full)", "blue"),
        ("Result", "today 135 × 1.90 − 210 = **€46.50 a day**. At €2.25 the margin is 1.65: 256.50 / 1.65 = **156 parcels** > 150", "red"),
        ("Meaning", "with two vans (420 + 46.50) / 1.65 = 283 parcels: volume must more than double. Cut price only with more drops "
                    "per route-hour", "orange"),
    ], size=10)
    return s.render()


# ---------------- 3 banking
def bka_bank_rev():
    s = Svg(640, 290, "How banks make money. Net interest income of worked example 3: 40 billion of loans at 4.5% minus 36 billion of deposits "
                      "at 1% is 1,440 million. Retail bank revenue 2,000 million: NII 72%, fees 20%, insurance 4%, trading 4%. Universal bank "
                      "(author's notes): NII 30%, wealth management 40%, trading 25%, investment-banking fees 5%. Neobanks and card networks live on fees.")
    s.box(20, 8, 600, 44, "NII = loans × loan rate − deposits × deposit rate = 40,000 × 4.5% − 36,000 × 1.0% = 1,800 − 360 = **€1,440m**",
          tone="white", size=10.5)
    s.text(20, 74, "Retail bank (worked example 3): revenue €2,000m", size=10.5, bold=True, anchor="start", color="blue")
    hseg(s, 20, 82, 600, 28, [("NII €1,440m (72%)", 1440, BLUE, "white"), ("fees €400m (20%)", 400, "#5b7fdc", "white"),
                              ("4%", 80, PURPLE, "white"), ("4%", 80, MUTED, "white")], size=10.5, total=2000)
    s.text(20, 126, "a spread business: grows with loan volume and the rate gap", size=10, color="muted", anchor="start")
    s.text(620, 126, "insurance €80m, trading €80m", size=10, color="muted", anchor="end")
    s.text(20, 152, "Universal bank (author's notes): % of revenue", size=10.5, bold=True, anchor="start", color="purple")
    hseg(s, 20, 160, 600, 28, [("NII 30%", 30, BLUE, "white"), ("wealth management 40%", 40, PURPLE, "white"),
                               ("trading 25%", 25, MUTED, "white"), ("5%", 5, ORANGE, "white")], size=10.5)
    s.text(20, 204, "a fee and market business: less exposed to rates, more to markets", size=10, color="muted", anchor="start")
    s.text(620, 204, "investment-banking fees 5%", size=10, color="muted", anchor="end")
    s.box(20, 220, 290, 58, "no branches; earns interchange, FX and subscription fees", title="Neobank", tone="grey", size=10.5,
          title_size=10.5)
    s.box(330, 220, 290, 58, "lends nothing: earns payment volume × take rate", title="Card network", tone="orange",
          size=10.5, title_size=10.5)
    return s.render()


def bka_bank_cost():
    s = Svg(640, 296, "Worked example 3 as a cost base of 1,660 million euros: fixed 880 million (staff 450, branches 180, IT 170, compliance 80), "
                      "variable 780 million (deposit interest 360, credit losses 300, processing and acquisition 120). Cost-to-income 50%, cost of "
                      "risk 0.75%.")
    s.text(20, 14, "Worked example 3 as a cost base: €1,660m a year (illustrative split of the €1,000m of operating costs)", size=10.5,
           bold=True, anchor="start", color="muted")
    k = 600 / 1660.0
    xf = 20 + 880 * k
    s.text((20 + xf) / 2, 34, "Fixed €880m (53%)", size=10.5, bold=True, color="blue")
    s.text((xf + 620) / 2, 34, "Variable €780m (47%)", size=10.5, bold=True, color="orange")
    for a, b, c in [(20, xf, BLUE), (xf, 620, ORANGE)]:
        s.line(a + 2, 40, b - 2, 40, color=c, sw=1)
        s.line(a + 2, 40, a + 2, 44, color=c, sw=1)
        s.line(b - 2, 40, b - 2, 44, color=c, sw=1)
    hseg(s, 20, 46, 600, 30, [("staff €450m", 450, BLUE, "white"), ("€180m", 180, "#4f74d9", "white"), ("€170m", 170, "#7593e3", "white"),
                              ("", 80, "#9ab0ec", "white"), ("deposits €360m", 360, ORANGE, "white"), ("losses €300m", 300, RED, "white"),
                              ("€120m", 120, "#c06a2b", "white")], size=10.5, total=1660)
    for j, t in enumerate(["staff €450m", "branches and premises €180m", "IT €170m", "compliance, security €80m"]):
        s.text(24, 96 + j * 14, t, size=10, anchor="start", color="blue")
    for j, t in enumerate(["deposit interest €360m", "credit losses €300m (0.75% of loans)", "processing, acquisition, card benefits €120m"]):
        s.text(344, 96 + j * 14, t, size=10, anchor="start", color="orange")
    s.box(20, 160, 290, 58, "cost-to-income = operating costs / revenue = 1,000 / 2,000 = **50%** (lower is better)", title="Efficiency",
          tone="blue", size=10.5, title_size=10.5)
    s.box(330, 160, 290, 58, "cost of risk = credit losses / loans = 300 / 40,000 = **0.75%** a year", title="Risk", tone="red",
          size=10.5, title_size=10.5)
    s.box(20, 232, 600, 48, "The €880m of fixed costs stay when revenue falls: with the same costs, 10% less revenue (−€200m) cuts the €700m "
                            "profit by **29%**.", tone="orange", size=10.5)
    return s.render()


def bka_bank_rate():
    s = Svg(640, 304, "Profit bridge after a rate cut, worked example 3: profit 700 million; loan rates down 0.7 points on 40 billion, minus 280; "
                      "deposit rates down 0.3 points on 36 billion, plus 108; profit after 528 million, minus 25%.")
    base, k = 236, 0.25
    bars = [("profit\ntoday", 0, 700, GREEN, "€700m"), ("loan rates\n−0.7 pt", 420, 700, RED, "−€280m"),
            ("deposit rates\n−0.3 pt", 420, 528, BLUE, "+€108m"), ("profit\nafter", 0, 528, GREEN, "€528m")]
    for i, (lab, lo, hi, c, v) in enumerate(bars):
        x = 44 + i * 80
        s.rect(x, base - hi * k, 48, (hi - lo) * k, fill=c, stroke=c, rx=2, opacity=0.85)
        s.text(x + 24, base - hi * k - 6, v, size=10.5, bold=True, color="red" if i == 1 else "fg")
        s.text(x + 24, base + 14, lab, size=9.5, color="muted")
        if i < 3:
            lvl = [700, 420, 528][i]
            s.line(x + 48, base - lvl * k, x + 80, base - lvl * k, color="line", dash="2 2")
    s.line(30, base, 350, base, color="muted")
    s.text(30, 16, "Pre-tax profit, €m", size=10.5, bold=True, anchor="start")
    s.text(30, 284, "NII €1,440m → €1,268m; NIM (NII / loans) 3.6% → 3.17%", size=10, color="muted", anchor="start")
    bka_stack(s, 384, 10, 236, [
        ("Inputs", "loans €40bn at 4.5%, deposits €36bn at 1.0%; after the cuts 3.8% and 0.7%; costs €1,000m, credit losses €300m", "grey"),
        ("Formula", "change in NII = loans × change in loan rate − deposits × change in deposit rate", "blue"),
        ("Result", "−280 + 108 = **−€172m** of NII: profit €700m → **€528m (−25%)**; cost-to-income 50% → 54.7%", "red"),
        ("Meaning", "loan yields fall faster than deposit costs, which cannot go much below zero: grow fees, cut costs or merge (7.5.1)",
         "orange"),
    ], size=10)
    return s.render()


# ---------------- 4 insurance
def bka_ins_rev():
    s = Svg(640, 286, "How an insurer makes money, worked example 2: revenue 836 million, premiums 800 (96%) and investment income 36 (4%); "
                      "profit 76 million, underwriting 40 (53%) and investment 36 (47%). The float of 1.2 billion is 1.5 years of premiums.")
    s.text(20, 14, "Revenue: €836m", size=10.5, bold=True, anchor="start")
    hseg(s, 20, 22, 600, 28, [("premiums €800m (96%)", 800, BLUE, "white"), ("", 36, GREEN, "white")], size=10.5, total=836)
    s.text(620, 66, "investment income €36m (4%)", size=10, color="green", bold=True, anchor="end")
    s.text(20, 90, "Profit before tax: €76m", size=10.5, bold=True, anchor="start")
    hseg(s, 20, 98, 600, 28, [("underwriting €40m (53%)", 40, "#5b7fdc", "white"), ("investment €36m (47%)", 36, GREEN, "white")],
         size=10.5, total=76)
    s.text(20, 146, "Investment income is 4% of revenue but 47% of profit: the insurer earns twice.", size=10.5, bold=True,
           anchor="start", color="green")
    s.box(20, 160, 290, 70, "premiums €800m − claims €536m − expenses €224m = **€40m**, a combined ratio of 95%", title="Underwriting",
          tone="blue", size=10.5, title_size=10.5)
    s.box(330, 160, 290, 70, "float €1.2bn × 3% = **€36m**; the float is 1.5 years of premiums held until claims are paid",
          title="Investment", tone="green", size=10.5, title_size=10.5)
    s.text(20, 254, "Float = premiums received and not yet paid out as claims. Short-tail lines (motor, home) leave a small float,",
           size=10, color="muted", anchor="start")
    s.text(20, 268, "long-tail lines (liability, life) a large one, so they can live with a thinner underwriting margin.", size=10,
           color="muted", anchor="start")
    return s.render()


def bka_ins_cost():
    s = Svg(640, 300, "Where 800 million of premiums go, worked example 2: claims 536 (67%), commissions and reinsurance 80 (10%), fixed running "
                      "costs 144 (18%), underwriting margin 40 (5%). Running costs are 64% fixed; with claims included, costs are 19% fixed and 81% variable.")
    s.text(20, 14, "Where €800m of premiums go (worked example 2)", size=10.5, bold=True, anchor="start")
    hseg(s, 20, 22, 600, 30, [("claims €536m (67%)", 536, RED, "white"), ("€80m", 80, ORANGE, "white"), ("fixed €144m (18%)", 144, BLUE, "white"),
                              ("", 40, GREEN, "white")], size=10.5, total=800)
    bka_swatch(s, 20, 72, RED, "**claims**: variable, they move with the risks written")
    bka_swatch(s, 20, 88, ORANGE, "**commissions, reinsurance €80m (10%)**: variable, they move with premiums")
    bka_swatch(s, 20, 104, BLUE, "**staff, IT, adjusters, call centres €144m (18%)**: fixed")
    bka_swatch(s, 20, 120, GREEN, "**underwriting margin €40m (5%)**")
    rows = [("Running costs €224m", [("fixed €144m (64%)", 144, BLUE, "white"), ("variable €80m (36%)", 80, ORANGE, "white")], 224),
            ("All costs, claims included, €760m", [("fixed 19%", 144, BLUE, "white"), ("variable €616m (81%)", 616, ORANGE, "white")], 760)]
    for j, (lab, parts, tot) in enumerate(rows):
        y = 144 + j * 44
        s.text(20, y + 8, lab, size=10.5, bold=True, anchor="start")
        hseg(s, 20, y + 14, 600, 22, parts, size=10.5, total=tot)
    s.box(20, 236, 600, 50, "Scale lowers the expense ratio: with 10% more premiums (€880m) and the same fixed €144m, expenses fall from "
                            "28% to **26.4%** of premiums and the combined ratio from 95% to **93.4%**.", tone="green", size=10.5)
    return s.render()


def bka_ins_cr():
    s = Svg(640, 320, "A 5% price war, worked example 2: premiums fall from 800 to 760 million with the same claims of 536 and expenses of 224. "
                      "The combined ratio rises from 95% to 100%, underwriting profit from 40 to zero and profit before tax from 76 to 36 million.")
    base, k = 246, 0.25
    cols = [("Today", 800, 40, "95%", "profit €76m"), ("Premiums −5%", 760, 0, "100%", "profit €36m (−53%)")]
    for i, (lab, prem, mg, cr, pf) in enumerate(cols):
        x = 70 + i * 150
        y = base
        for v, c, t in [(536, RED, "claims\n€536m"), (224, ORANGE, "expenses\n€224m"), (mg, GREEN, "")]:
            if not v:
                continue
            s.rect(x, y - v * k, 80, v * k, fill=c, stroke="white", rx=0, sw=1, opacity=0.9)
            if t:
                s.text(x + 40, y - v * k / 2, t, size=10, color="white", bold=True, valign="middle")
            y -= v * k
        s.text(x + 40, base - prem * k - 22, "premiums €%dm" % prem, size=10.5, bold=True)
        s.text(x + 40, base - prem * k - 8, "combined ratio " + cr, size=10, bold=True, color="red" if i else "fg")
        s.text(x + 40, base + 16, lab, size=10.5, bold=True)
        s.text(x + 40, base + 32, pf, size=10.5, bold=True, color="red" if i else "green")
    s.line(50, base, 350, base, color="muted")
    s.text(158, base - 800 * k + 6, "€40m", size=10, bold=True, color="green", anchor="start", valign="middle")
    s.text(30, 296, "Investment income stays €36m in both:", size=10, color="muted", anchor="start")
    s.text(30, 310, "only the underwriting result moves.", size=10, color="muted", anchor="start")
    bka_stack(s, 384, 10, 236, [
        ("Inputs", "premiums €800m; claims €536m; expenses €224m; float €1.2bn at 3%; a rival forces premiums 5% lower", "grey"),
        ("Formula", "combined ratio = (claims + expenses) / premiums; profit = underwriting result + float × 3%", "blue"),
        ("Result", "(536 + 224) / 760 = **100%**: underwriting €40m → €0, profit €76m → **€36m (−53%)**", "red"),
        ("Meaning", "do not follow the price war across the book: price by risk segment, cut the expense ratio, put the combined ratio "
                    "on the scorecard (10.7.1)", "orange"),
    ], size=10)
    return s.render()


# ---------------- 5 energy
def bka_en_rev():
    s = Svg(640, 330, "One barrel through the oil chain at an 80-dollar oil price, illustrative. Upstream sells at 80: lifting 25, investment "
                      "recovered 25, profit 30. Midstream earns a 5-dollar tariff. Downstream sells products worth 105: crude delivered 85, other "
                      "costs 15, margin 5. Of the 105 a customer pays, upstream keeps 30 of profit and the refiner 5.")
    heads = [("Upstream: sells crude at $80", ORANGE), ("Midstream: tariff $5", BLUE), ("Downstream: products $105", GREEN)]
    xs, k, base = [20, 225, 430], 1.35, 196
    bars = [[(25, "#c06a2b", "lifting cost $25"), (25, PURPLE, "investment recovered $25"), (30, GREEN, "profit $30")],
            [(5, BLUE, "tariff $5 a barrel moved")],
            [(85, ORANGE, "crude delivered $85"), (15, MUTED, "energy, opex, retail $15"), (5, GREEN, "margin $5")]]
    forms = ["$80 − $50 full-cycle cost = **$30** a barrel", "**$5** × barrels moved, at any oil price",
             "$105 − $85 − $15 = **$5** a barrel"]
    for i, x in enumerate(xs):
        t, c = heads[i]
        s.rect(x, 8, 190, 24, fill=c, stroke=c, rx=5)
        s.text(x + 95, 20, t, size=10.5, color="white", bold=True, valign="middle")
        y = base
        for v, cc, lab in bars[i]:
            h = v * k
            s.rect(x + 6, y - h, 40, h, fill=cc, stroke="white", rx=0, sw=1, opacity=0.9)
            ly = y - h / 2 if h >= 12 else y - h - 9    # a thin bar gets its label just above it
            s.text(x + 52 if h >= 12 else x + 6, ly, lab, size=10, anchor="start", valign="middle", bold=cc == GREEN)
            y -= h
        s.line(x, base, x + 190, base, color="muted")
        s.box(x, 206, 190, 40, forms[i], tone="white", size=10.5)
    s.text(20, 272, "Who keeps each dollar of the $105 a customer pays for one barrel's products", size=10.5, bold=True, anchor="start")
    hseg(s, 20, 280, 600, 26, [("upstream costs $50", 50, "#c06a2b", "white"), ("upstream profit $30", 30, GREEN, "white"),
                               ("$5", 5, BLUE, "white"), ("refining $15", 15, MUTED, "white"), ("$5", 5, "#5fa77f", "white")],
         size=10.5, total=105)
    s.text(20, 322, "midstream tariff $5; refiner's margin $5. At $80 upstream earns six times the refiner per barrel.", size=10,
           color="muted", anchor="start")
    return s.render()


def bka_en_cost():
    s = Svg(640, 262, "Cost structure per barrel in each segment, illustrative. Upstream at 80 dollars: investment recovered 25 (sunk), "
                      "lifting 25, profit 30. Midstream tariff 5: fixed 3, variable 0.5, margin 1.5. Downstream at 105: variable 91 "
                      "(crude and energy), fixed 9, margin 5.")
    s.legend(20, 16, [("purple", "investment (sunk)"), ("blue", "fixed cost"), ("orange", "variable or cash cost"), ("green", "profit")])
    rows = [("Upstream, $80", [("investment $25", 25, PURPLE, "white"), ("lifting $25", 25, ORANGE, "white"),
                               ("profit $30", 30, GREEN, "white")], 80, "fixed once the field is built: profit swings with the price"),
            ("Midstream, $5", [("fixed $3", 3, BLUE, "white"), ("", 0.5, ORANGE, "white"), ("$1.5", 1.5, GREEN, "white")], 5,
             "fixed costs and a fixed tariff: stable, like a utility"),
            ("Downstream, $105", [("crude, energy $91", 91, ORANGE, "white"), ("$9", 9, BLUE, "white"), ("$5", 5, GREEN, "white")], 105,
             "costs move with crude: profit = spread × throughput")]
    for j, (lab, parts, tot, note) in enumerate(rows):
        y = 40 + j * 52
        s.text(20, y + 13, lab, size=10.5, bold=True, anchor="start", valign="middle")
        hseg(s, 130, y, 300, 26, parts, size=10.5, total=tot)
        s.text(130, y + 40, note, size=10, color="muted", anchor="start")
    s.text(440, 53, "31% sunk, 31% cash, 38% profit", size=10, anchor="start")
    s.text(440, 105, "60% fixed, 10% variable, 30% margin", size=10, anchor="start")
    s.text(440, 157, "87% variable, 9% fixed, 5% margin", size=10, anchor="start")
    s.box(20, 200, 600, 50, "Sensitivity: a $10 move in the oil price moves upstream profit by a third ($30 → $40 or $20); a $1 move in the "
                            "refining spread moves the refiner's $5 margin by **20%**.", tone="orange", size=10.5)
    return s.render()


def bka_en_be():
    s = Svg(640, 306, "Profit per barrel of an illustrative oil field against the oil price: cash margin is price minus a 25-dollar lifting cost, "
                      "full-cycle profit is price minus 50. Break-evens at 25 and 50 dollars; at 80 dollars it earns 55 cash and 30 full-cycle.")
    x0, x1, y0, y1 = 54, 350, 30, 236

    def X(p):
        return x0 + (p - 20) / 80.0 * (x1 - x0)

    def Y(v):
        return y1 - (v + 30) / 110.0 * (y1 - y0)
    s.rect(X(20), y0, X(25) - X(20), y1 - y0, fill="red_s", stroke="red_s", rx=0)
    s.rect(X(25), y0, X(50) - X(25), y1 - y0, fill="orange_s", stroke="orange_s", rx=0)
    s.rect(X(50), y0, X(100) - X(50), y1 - y0, fill="green_s", stroke="green_s", rx=0)
    s.line(x0, Y(0), x1, Y(0), color="fg", sw=1.2)
    s.line(x0, y0, x0, y1, color="muted")
    for v in (-25, 0, 25, 50, 75):
        s.line(x0 - 4, Y(v), x0, Y(v), color="muted")
        s.text(x0 - 6, Y(v) + 3.5, ("$%d" % v).replace("$-", "−$"), size=9.5, color="muted", anchor="end")
    for p in (20, 40, 60, 80, 100):
        s.text(X(p), y1 + 14, "$%d" % p, size=9.5, color="muted")
    s.text((x0 + x1) / 2, y1 + 30, "oil price, $ a barrel", size=10.5, bold=True)
    s.text(x0 + 4, y0 - 8, "profit per barrel", size=10, color="muted", anchor="start")
    s.path("M%.1f,%.1f L%.1f,%.1f" % (X(20), Y(-5), X(100), Y(75)), color=GREEN, sw=2.2)
    s.path("M%.1f,%.1f L%.1f,%.1f" % (X(20), Y(-30), X(100), Y(50)), color=BLUE, sw=2.2)
    s.text(X(51) + 2, Y(70), "cash margin = price − $25", size=10, bold=True, color="green", anchor="start")
    s.text(X(99), Y(6), "full-cycle = price − $50", size=10, bold=True, color="blue", anchor="end")
    s.circle(X(25), Y(0), 4, tone="solid_dark")
    s.circle(X(50), Y(0), 4, tone="solid_dark")
    s.circle(X(80), Y(55), 4, tone="solid_green")
    s.circle(X(80), Y(30), 4, tone="solid_blue")
    s.text(X(80) + 7, Y(55) + 4, "+$55", size=10, bold=True, color="green", anchor="start")
    s.text(X(80) + 7, Y(30) + 4, "+$30", size=10, bold=True, color="blue", anchor="start")
    s.text(X(50) + 6, Y(0) + 14, "BE $50", size=10, bold=True, anchor="start")
    s.text(X(25) + 6, Y(0) + 14, "BE $25", size=10, bold=True, anchor="start")
    s.text((X(25) + X(50)) / 2, y1 - 22, "pump, but\nno new fields", size=9.5, color="orange", bold=True)
    s.text((X(50) + X(100)) / 2, y1 - 10, "invest in new fields", size=9.5, color="green", bold=True)
    s.text(X(20) + 2, y1 + 44, "below $25: shut in", size=9.5, color="red", bold=True, anchor="start")
    bka_stack(s, 384, 10, 236, [
        ("Inputs", "lifting cost $25 a barrel; full-cycle cost $50 (lifting + investment recovered); 50,000 barrels a day (illustrative)",
         "grey"),
        ("Formula", "cash break-even = lifting cost; full-cycle break-even = lifting + investment per barrel", "blue"),
        ("Result", "at $80: $30 × 18.25m barrels = **$548m a year**; at $40: +$15 cash but **−$10** full-cycle a barrel", "green"),
        ("Meaning", "between $25 and $50 keep pumping but approve no new field; judge new fields with NPV at several prices (5.4.1)",
         "orange"),
    ], size=10)
    return s.render()


BACKUP_A = {
    "u11-airlines": dict(
        ft="Airline economics: yield, CASK and break-even load factor",
        side=["Read it as a ratio: revenue per passenger-km (yield) over cost per seat-km (CASK) gives the share of seats that must be sold.",
              "The same logic as break-even (5.2.1): fixed costs over unit margin, counted here in seats instead of units.",
              "70% fixed costs means high operating leverage (5.3.1): 4 points of load factor separate profit from loss."],
        figs=[
            dict(t="How a flight makes money: €80 a passenger, €13,760 a flight", fig=bka_air_rev(),
                 cap="Revenue of one illustrative 1,000 km flight: the €80 a passenger pays, split into fare, extras and cargo, times 172 "
                     "passengers. RASK ties it back to the main figure.",
                 side=["The revenue formula of the profit tree (5.1.1): seats × load factor × yield × distance.",
                       "Ancillaries are a way to raise yield without raising the fare people compare: cost leaders (6.1.1) live on them.",
                       "The split is illustrative; the yield of 8.0 c and the 86% load factor are the chapter's."]),
            dict(t="Cost structure: the flight's €13,200, 70% fixed", fig=bka_air_cost(),
                 cap="The same flight's cost split into fixed and variable, and its profit for five passenger counts: once the flight is "
                     "scheduled, every passenger adds €80 of profit.",
                 side=["Bars read from the zero line: red is a loss, green a profit; 165 passengers (82.5%) is break-even.",
                       "Operating leverage (5.3.1): profit moves €80 per passenger, so 1% fewer passengers cuts profit by about 25%.",
                       "Fuel is the biggest variable line: 25% of CASK, the input of the shock on the next slide."]),
            dict(t="The calculation: break-even load factor after a fuel shock", fig=bka_air_be(),
                 cap="Worked example 1 step by step: the break-even load factor moves above the actual 86% when fuel rises 20%, and a 5% rise "
                     "in yield brings it back.",
                 side=["Each bar is the load-factor scale: red left of the break-even line, green right of it; the dashed line is the actual 86%.",
                       "A PESTEL shock (3.2.1) read through the cost structure: one cost line, +5% CASK, the whole margin gone.",
                       "In the answer give the number and the lever: fares, fuel hedging or load factor."]),
        ],
    ),
    "u11-logistics": dict(
        ft="A parcel's journey: where the delivery cost sits",
        side=["Bar heights are each stage's share of the cost of one delivered parcel; they add to 100%. The last mile (45%) is the leg to attack.",
              "A value-chain cut (4.2.1): find the activity with the most cost, then the driver behind it (stops per route-hour).",
              "Asset-heavy carriers own the stages, forwarders buy them: a make-or-buy choice (7.2.1)."],
        figs=[
            dict(t="How the two models make money: price per parcel or a spread", fig=bka_log_rev(),
                 cap="Left: an illustrative carrier's revenue by service; it earns price × volume and needs full assets. Right: a forwarder's "
                     "container, where the margin is the spread between the price and the capacity it buys.",
                 side=["The waterfall reads left to right: the shipper's price, minus each piece of capacity bought, leaves the forwarder's €300.",
                       "Two positions in the value system: owning capacity (scale, utilisation) or organising it (know-how, customs, network).",
                       "Insourcing by big shippers is the forwarder's threat of substitutes (five forces, 3.3.1)."]),
            dict(t="Cost structure: one delivery van at 50%, 90% and 100% full", fig=bka_log_cost(),
                 cap="An illustrative van route with 70% fixed costs: the variable €0.60 is the same for every parcel, the fixed part per "
                     "parcel shrinks as the van fills.",
                 side=["Blue is the fixed cost spread over the parcels, orange the variable cost; the label on top is the total per parcel.",
                       "This is the chapter's 1.70 against 1.08 index, in euros: 0.7 / utilisation + 0.3.",
                       "Same mechanism as economies of scale in cost leadership (6.2.1): fill the asset, not just buy a cheaper one."]),
            dict(t="The calculation: van break-even and a 10% price cut", fig=bka_log_be(),
                 cap="Break-even parcels for the van route, and the volume a 10% price cut needs to keep today's profit: more than one van "
                     "can carry.",
                 side=["The dashed lines are capacity: the second bar crosses the first van's limit, so the third needs two vans.",
                       "Break-even (5.2.1) with a step in fixed costs: always check capacity before a volume-for-price trade.",
                       "The same test appears in the profitability template (12.3.1): the volume needed to stand still after a price cut."]),
        ],
    ),
    "u11-banking": dict(
        ft="Bank economics: the spread, €100 of revenue and card fees",
        side=["The waterfall reads left to right: revenue builds to 100, then costs (cost-to-income 50%) and credit losses (15) leave 35.",
              "Payments are a fee business, not a spread: volume × take rate, the same formula as platforms (8.2.1).",
              "Bank mergers are mostly cost synergies: close overlapping branches, merge IT (7.5.1, template 12.2.1)."],
        figs=[
            dict(t="How a bank makes money: NII and the revenue mix", fig=bka_bank_rev(),
                 cap="Worked example 3's net interest income, the retail bank's revenue mix it gives, and the universal bank's mix from the "
                     "author's notes. Neobanks and card networks earn fees, not a spread.",
                 side=["Each bar is 100% of one bank's revenue: the bigger the blue NII block, the more profit depends on interest rates.",
                       "The course places BBVA as omnichannel and PayPal as a modular producer (digital business models, 8.1.1).",
                       "Fintechs unbundle one profitable piece (payments, FX): the new-entrant force in banking (3.3.1)."]),
            dict(t="Cost structure: €1,660m, 53% fixed", fig=bka_bank_cost(),
                 cap="Worked example 3 seen as the author's cost base: deposit interest and credit losses count as variable costs, branches, "
                     "staff and IT as fixed. The illustrative split keeps the €1,000m of operating costs.",
                 side=["Blue segments are fixed, orange and red variable; the brackets give each total, inside the author's 45–60% fixed.",
                       "Cost-to-income and cost of risk are the two numbers to quote; ROE (5.6.1) puts the result against capital.",
                       "High fixed costs explain branch closures and mergers: the cost lever when the spread shrinks."]),
            dict(t="The calculation: a rate cut, NII and profit", fig=bka_bank_rate(),
                 cap="Worked example 3 (b) as a bridge: cheaper loans cost €280m, cheaper deposits save €108m, and profit falls a quarter.",
                 side=["Read the bridge left to right: red takes profit down, blue gives some back; the last bar is the new profit.",
                       "The interest-rate cycle is the E of PESTEL (3.2.1): quantify it with this bridge, not with words.",
                       "Responses map to the templates: fees (growth, 12.4.1), costs (profitability, 12.3.1), a merger (12.2.1)."]),
        ],
    ),
    "u11-insurance": dict(
        ft="Insurance economics: the float and the combined ratio",
        side=["Left: premiums arrive first, claims leave later (short or long tail); the float is invested meanwhile. Right: where €100 goes.",
              "Combined ratio = loss ratio + expense ratio = 67% + 28% = 95%: below 100% the insurer also earns on underwriting.",
              "Insurance is multidomestic (9.2.1): local rules and distribution, as Mapfre's Latin America case shows."],
        figs=[
            dict(t="How an insurer makes money: underwriting plus the float", fig=bka_ins_rev(),
                 cap="Worked example 2 split two ways: almost all revenue is premiums, but almost half the profit is investment income on "
                     "the float.",
                 side=["Compare the two bars: the green investment slice is thin in revenue and wide in profit.",
                       "Two profit engines, like aftersales and finance in automotive (11.6.1): the small revenue line can carry the profit.",
                       "Keep the two apart in the answer: the underwriting result is judged by the combined ratio alone."]),
            dict(t="Cost structure: claims, fixed and variable running costs", fig=bka_ins_cost(),
                 cap="Where €800m of premiums go, and the fixed share at two levels: 64% of running costs, but only 19% of all costs once "
                     "claims are counted.",
                 side=["The top bar is the premium; the two lower bars regroup the same costs into fixed and variable.",
                       "Low fixed share with claims included: operating leverage (5.3.1) sits in running costs and in the price set up front.",
                       "Scale economies (6.2.1): growth spreads the fixed €144m and lowers the expense ratio."]),
            dict(t="The calculation: a 5% price war and the combined ratio", fig=bka_ins_cr(),
                 cap="Worked example 2 (c): the same claims and costs on 5% less premium take the combined ratio to 100% and halve profit.",
                 side=["Each column is the premium; when it shrinks with the same claims and costs, the green margin disappears.",
                       "Rivalry in the five forces (3.3.1), quantified: motor and home renew yearly and compare on price.",
                       "Put the combined ratio on the Balanced Scorecard (10.7.1) as the financial KPI of each country."]),
        ],
    ),
    "u11-energy": dict(
        ft="Oil and gas: three segments, three profit formulas",
        side=["Each column is one business: its formula, how its profit moves through a price cycle, its KPIs. Name the segment first.",
              "Refining is a margin business: crude is 85% of costs, so the gap between product and crude prices decides profit.",
              "Portfolio view (BCG, 4.5.1): refining as a cash cow funding renewable question marks."],
        figs=[
            dict(t="How each segment makes money: one barrel at $80", fig=bka_en_rev(),
                 cap="An illustrative barrel through the chain: what each segment sells it for, its costs and its profit, and who keeps each "
                     "dollar the end customer pays.",
                 side=["Bars share one scale: the midstream sliver is small per barrel, but it is earned on every barrel at any price.",
                       "A profit pool along the value system (4.2.1): at $80 upstream keeps most of it.",
                       "Numbers are illustrative; the $25 lifting and $50 full-cycle costs are the chapter's quick example."]),
            dict(t="Cost structure: fixed upstream, variable downstream", fig=bka_en_cost(),
                 cap="The same barrel's costs regrouped per segment: sunk investment upstream, fixed pipes and tariffs in midstream, crude-driven "
                     "variable costs downstream.",
                 side=["Each bar is 100% of the segment's revenue per barrel; the text on the right gives the shares.",
                       "High fixed or sunk costs mean high operating leverage (5.3.1) on price, not on volume, for a price taker.",
                       "Diversifying into renewables (7.3.1) adds regulated, tariff-like cash flows that look like midstream."]),
            dict(t="The calculation: break-even oil price of a field", fig=bka_en_be(),
                 cap="Profit per barrel of an illustrative field against the oil price: the cash break-even decides whether to pump, the "
                     "full-cycle break-even whether to invest.",
                 side=["Green line: cash margin; blue line: full-cycle profit. Where each crosses zero is a break-even price.",
                       "Sunk costs do not decide whether to keep pumping, only whether to invest again: NPV with price scenarios (5.4.1).",
                       "A PESTEL price shock (3.2.1) helps upstream, barely touches midstream and may squeeze refiners."]),
        ],
    ),
}
# @@BACKUP-A-END


# ------------------------------------------------------------------ backup slides, chapters 6-11
# @@BACKUP-B-START
from svg import wrap as _bkb_wrap


def bkb_stack(s, x, y, w, items, size=10, gap=7, pad=7):
    """Vertical stack of boxes [(title or None, text, tone)], each as tall as its text. Returns the bottom y."""
    for t, b, tone in items:
        nt = len(_bkb_wrap(t, w - 2 * pad, size + 0.5, True)) if t else 0
        nb = len(_bkb_wrap(b, w - 2 * pad, size))
        h = nt * (size + 0.5) * 1.25 + nb * size * 1.25 + (3 if t else 0) + 2 * pad
        s.box(x, y, w, h, b, title=t, tone=tone, size=size, title_size=size + 0.5, align="start", pad=pad)
        y += h + gap
    return y - gap


def bkb_bracket(s, x1, x2, y, text, color="fg", size=10.5):
    """Label over a span with a thin bracket under it."""
    s.text((x1 + x2) / 2, y - 6, text, size=size, bold=True, color=color)
    s.line(x1 + 1, y, x2 - 1, y, color=color, sw=1)
    s.line(x1 + 1, y, x1 + 1, y + 4, color=color, sw=1)
    s.line(x2 - 1, y, x2 - 1, y + 4, color=color, sw=1)


# ---------------- 6 automotive
def bkb_auto_life():
    s = Svg(640, 296, "One car over its life, illustrative: the new car sold for 24,000 euros earns 960; aftersales over ten years bring 4,800 of revenue "
                      "and 720 of profit; finance over four years 3,200 and 480. New cars are 75% of the revenue but 44% of the profit.")

    def X(yr):
        return 160 + yr * 28
    s.text(20, 18, "Revenue stream", size=10.5, bold=True, anchor="start", color="muted")
    s.text(300, 18, "when it is earned (years after the sale)", size=10.5, bold=True, color="muted")
    s.text(525, 18, "revenue", size=10.5, bold=True, color="muted", anchor="end")
    s.text(620, 18, "profit (margin)", size=10.5, bold=True, color="muted", anchor="end")
    s.line(X(0), 42, X(10), 42, color="muted")
    for yr in range(0, 11, 2):
        s.line(X(yr), 39, X(yr), 45, color="muted")
        s.text(X(yr), 35, str(yr), size=9.5, color="muted")
    lanes = [("New car", BLUE, 0, 0.6, "", "€24,000", "€960 (4%)", "blue"),
             ("Aftersales", GREEN, 1, 10, "parts, repairs, service: ≈ €480 a year", "€4,800", "€720 (15%)", "green"),
             ("Finance (own bank)", PURPLE, 0, 4, "loan or lease", "€3,200", "€480 (15%)", "purple")]
    for i, (lab, c, a, b, inside, rv, pf, tc) in enumerate(lanes):
        y = 54 + i * 40
        s.text(20, y + 14, lab, size=10.5, bold=True, anchor="start", valign="middle")
        s.rect(X(a), y, X(b) - X(a), 28, fill=c, stroke=c, rx=3, opacity=0.85)
        if inside:
            s.text((X(a) + X(b)) / 2, y + 14, inside, size=10, color="white", bold=True, valign="middle")
        s.text(525, y + 14, rv, size=11, bold=True, anchor="end", valign="middle")
        s.text(620, y + 14, pf, size=11, bold=True, anchor="end", valign="middle", color=tc)
    s.text(X(0.6) + 6, 68, "sold to the dealer in year 0", size=10, anchor="start", valign="middle")
    s.line(20, 176, 620, 176, color="line")
    s.text(20, 192, "Total over the car's life", size=10.5, bold=True, anchor="start")
    s.text(525, 192, "€32,000", size=11, bold=True, anchor="end")
    s.text(620, 192, "€2,160 (6.75%)", size=11, bold=True, anchor="end", color="green")
    for j, (lab, parts) in enumerate([("Revenue", [("new car 75%", 75, BLUE, "white"), ("15%", 15, GREEN, "white"), ("10%", 10, PURPLE, "white")]),
                                      ("Profit", [("new car 44%", 44.4, BLUE, "white"), ("aftersales 33%", 33.3, GREEN, "white"),
                                                  ("finance 22%", 22.2, PURPLE, "white")])]):
        y = 206 + j * 32
        s.text(122, y + 12, lab, size=10.5, bold=True, anchor="end", valign="middle")
        hseg(s, 130, y, 490, 24, parts, size=10, total=99.9 if j else 100.0)
    s.text(20, 288, "New cars bring 75% of the revenue but 44% of the profit: the cars on the road earn the rest for ten years.",
           size=10.5, anchor="start", color="muted")
    return s.render()


def bkb_auto_costs():
    s = Svg(640, 300, "Costs of an illustrative car plant at 240,000 cars a year: fixed 3,240 million euros (58%) and variable 2,304 million (42%). "
                      "Profit 216 million; with 5% fewer cars it falls to 43 million, minus 80%.")
    s.text(20, 16, "Costs at 240,000 cars a year (80% of a 300,000-car plant), illustrative, €m", size=10.5, bold=True, anchor="start")
    fx = 3240 / 5544 * 600
    s.rect(20, 26, fx, 30, fill=BLUE, stroke="white", rx=0, sw=1)
    s.rect(20 + fx, 26, 600 - fx, 30, fill=ORANGE, stroke="white", rx=0, sw=1)
    s.text(20 + fx / 2, 41, "Fixed €3,240m (58%)", size=11, color="white", bold=True, valign="middle")
    s.text(20 + fx + (600 - fx) / 2, 41, "Variable €2,304m (42%)", size=11, color="white", bold=True, valign="middle")
    for k, t in enumerate(["plants and machinery €1,100m", "R&D and engineering €1,000m", "staff and overheads €700m",
                           "marketing, insurance €440m"]):
        s.text(24, 74 + k * 14, t, size=10, anchor="start", color="blue")
    for k, t in enumerate(["parts and materials €7,400 a car", "direct labour €1,400 a car", "logistics, warranty €800 a car",
                           "= €9,600 a car × 240,000"]):
        s.text(20 + fx + 6, 74 + k * 14, t, size=10, anchor="start", color="orange", bold=k == 3)
    s.box(20, 132, 600, 44, "Revenue 240,000 × €24,000 = €5,760m − variable €2,304m = contribution **€3,456m** − fixed €3,240m = "
                            "profit **€216m (3.75%)**", tone="white", size=10.5)
    s.text(20, 194, "Operating leverage: the same plant with 5% fewer cars", size=10.5, bold=True, anchor="start")
    s.hbars(20, 204, 330, [("240,000 cars", 216, "green"), ("228,000 cars (−5%)", 43.2, "orange")], bar_h=22, gap=10,
            label_w=130, vmax=216, fmt="€{:g}m", size=10.5)
    s.box(372, 200, 248, 64, "DOL = contribution / profit = 3,456 / 216 = **16**: each 1% of volume moves profit 16%, "
                             "so 5% fewer cars cut profit **80%**", tone="orange", size=10.5, align="start")
    s.text(20, 290, "Fixed share of costs = 3,240 / 5,544 = 58%, inside the author's 50–60% range.", size=10.5, anchor="start", color="muted")
    return s.render()


def bkb_auto_be():
    s = Svg(640, 304, "Cost per car against plant utilisation for an illustrative 300,000-car plant: price 24,000 euros, variable cost 9,600, "
                      "fixed costs 3,240 million. Cost per car equals the price at 75%; at 60% each car loses 3,600, at 80% it earns 900.")

    def X(u):
        return 70 + (u - 0.5) / 0.5 * 280

    def Y(v):
        return 250 - (v - 18000) / 14000 * 200
    s.line(70, 250, 354, 250, color="muted")
    s.line(70, 250, 70, 46, color="muted")
    for v in (20000, 24000, 28000, 32000):
        s.line(66, Y(v), 70, Y(v), color="muted")
        s.text(62, Y(v) + 3.5, "€%dk" % (v // 1000), size=9.5, color="muted", anchor="end")
    for u in (0.5, 0.6, 0.7, 0.8, 0.9, 1.0):
        s.line(X(u), 250, X(u), 254, color="muted")
        s.text(X(u), 266, "%d%%" % round(u * 100), size=9.5, color="muted")
    s.text(212, 284, "plant utilisation (300,000 cars = 100%)", size=10.5, bold=True)
    s.text(74, 38, "€ per car", size=10, color="muted", anchor="start")
    s.line(70, Y(24000), 350, Y(24000), color="fg", dash="5 3")
    s.text(350, Y(24000) - 6, "price €24,000", size=10, bold=True, anchor="end")
    pts = ["%.1f,%.1f" % (X(u), Y(9600 + 3240e6 / (u * 300000))) for u in [0.5 + i * 0.025 for i in range(21)]]
    s.path("M" + " L".join(pts), color="blue", sw=2.2)
    s.text(X(0.56), Y(31500), "cost per car = €9,600 + €3,240m / cars", size=10, color="blue", bold=True, anchor="start")
    s.line(X(0.75), Y(24000), X(0.75), 250, color="fg", dash="3 2")
    s.circle(X(0.75), Y(24000), 4, tone="solid_dark")
    s.text(X(0.75) - 4, 242, "break-even 75%", size=10, bold=True, anchor="end")
    s.circle(X(0.6), Y(27600), 4, tone="solid_red")
    s.text(X(0.6) + 8, Y(27600) - 6, "60%: −€3,600 a car", size=10, bold=True, color="red", anchor="start")
    s.circle(X(0.8), Y(23100), 4, tone="solid_green")
    s.line(X(0.8) + 2, Y(23100) + 4, 266, 221, color="green", sw=0.8)
    s.text(262, 232, "80%: +€900 a car", size=10, bold=True, color="green", anchor="start")
    bkb_stack(s, 384, 14, 236, [
        ("Inputs", "capacity 300,000 cars; price €24,000; variable €9,600 a car; fixed €3,240m a year", "grey"),
        ("Formula", "break-even cars = fixed / (price − variable) = 3,240m / 14,400 = **225,000**", "blue"),
        ("Result", "225,000 / 300,000 = **75% utilisation**; at 60% (180,000 cars): 45,000 short × €14,400 = **−€648m**", "red"),
        ("Meaning", "fill the plant (a second model, exports, contract work) or cut a shift; the margin per car on paper hides it", "orange"),
    ], size=10)
    return s.render()


# ---------------- 7 pharma
def bkb_pharma_rev():
    s = Svg(640, 304, "Illustrative big pharma group with 20 billion euros of revenue: patented drugs 16 billion (5 with under 3 years of patent left, "
                      "7 with 3 to 7, 4 with more), off-patent and OTC 2.5, licensing 1.5. When the first patents expire generics take 4 billion, "
                      "a fifth of the group. Below: who pays for each stream.")
    bkb_bracket(s, 20, 500, 22, "Patented prescription drugs €16bn (80%)", color="blue")
    k = 30
    parts = [("€5bn", 5, RED), ("€7bn", 7, ORANGE), ("€4bn", 4, GREEN), ("€2.5bn", 2.5, MUTED), ("1.5", 1.5, PURPLE)]
    hseg(s, 20, 30, 600, 30, [(a, v, c, "white") for a, v, c in parts], size=10.5, total=20)
    for cx, t in [(95, "< 3 years of patent left"), (275, "3–7 years left"), (440, "> 7 years left")]:
        s.text(cx, 76, t, size=10, color="muted")
    s.text(537, 76, "off-patent,", size=9.5, color="muted")
    s.text(537, 88, "OTC", size=9.5, color="muted")
    s.text(620, 76, "licences,", size=9.5, color="muted", anchor="end")
    s.text(620, 88, "royalties", size=9.5, color="muted", anchor="end")
    s.text(20, 114, "Three years later, if nothing new is launched: €16bn (−20%)", size=10.5, bold=True, anchor="start")
    hseg(s, 20, 122, 600, 30, [("1", 1, RED, "white"), ("€7bn", 7, ORANGE, "white"), ("€4bn", 4, GREEN, "white"),
                               ("€2.5bn", 2.5, MUTED, "white"), ("1.5", 1.5, PURPLE, "white")], size=10.5, total=20)
    s.rect(500, 122, 120, 30, fill="white", stroke="red", rx=0, dash="4 3")
    s.text(560, 137, "−€4bn", size=11, color="red", bold=True, valign="middle")
    s.text(20, 170, "Generics take ≈ 80% of the expiring sales: €5bn × 80% = €4bn, a fifth of the group in three years.",
           size=10, color="red", anchor="start")
    s.text(20, 194, "Who pays", size=10.5, bold=True, anchor="start")
    pay = [("Health systems, insurers", "prescription drugs, at negotiated prices", "blue"), ("Patients", "co-payments and OTC medicines", "grey"),
           ("States and NGOs", "vaccines, bought in bulk", "grey"), ("Other companies", "licences, royalties, contract manufacturing", "purple")]
    for i, (t, b, tone) in enumerate(pay):
        s.box(20 + i * 152, 202, 144, 60, b, title=t, tone=tone, size=10, title_size=10.5)
    s.text(20, 288, "To close the gap: launch from the pipeline, license in (7.4.1) or buy a biotech (7.5.1).", size=10.5, bold=True,
           anchor="start", color="green")
    return s.render()


def bkb_pharma_cost():
    s = Svg(640, 272, "Illustrative pharma costs per 100 euros of sales: fixed 57 (R&D 18, sales force 20, plants 11, G&A 8), variable 19 (ingredients 12, "
                      "distribution 5, testing 2), operating profit 24. Contribution margin 81%, operating leverage 3.4: a 20% fall in sales cuts profit to 7.8.")
    bkb_bracket(s, 20, 362, 22, "Fixed 57 (75% of costs)", color="blue")
    bkb_bracket(s, 362, 476, 22, "Variable 19 (25%)", color="orange")
    bkb_bracket(s, 476, 620, 22, "Operating profit 24", color="green")
    hseg(s, 20, 30, 600, 32, [("R&D 18", 18, BLUE, "white"), ("sales 20", 20, BLUE, "white"), ("plants 11", 11, BLUE, "white"),
                              ("G&A 8", 8, BLUE, "white"), ("APIs 12", 12, ORANGE, "white"), ("5", 5, ORANGE, "white"), ("2", 2, ORANGE, "white"),
                              ("profit 24", 24, GREEN, "white")], size=10)
    for k, t in enumerate(["R&D and clinical trials 18 (typical 15–20% of sales)", "sales force, market access, medical 20",
                           "GMP plants and quality control 11", "G&A and regulatory affairs 8"]):
        s.text(20, 82 + k * 14, t, size=10, anchor="start", color="blue")
    for k, t in enumerate(["active ingredients (APIs), excipients 12", "distribution and cold chain 5", "batch testing 2"]):
        s.text(330, 82 + k * 14, t, size=10, anchor="start", color="orange")
    s.text(20, 154, "What the split means (per €100 of sales)", size=10.5, bold=True, anchor="start")
    for i, (t, b, tone) in enumerate([("Contribution margin", "100 − 19 variable = **81**: each extra euro of sales is almost all profit", "grey"),
                                      ("Operating leverage", "DOL = 81 / 24 = **3.4**: profit moves 3.4 times as much as sales (5.3.1)", "blue"),
                                      ("A cliff of −20% of sales", "contribution 81 → 64.8; profit 24 → **7.8 (−67.5%)** with the same fixed costs", "red")]):
        s.box(20 + i * 205, 164, 190, 78, b, title=t, tone=tone, size=10, title_size=10.5, align="start")
    s.text(20, 260, "A launch is almost pure profit and an expiry almost pure loss: pharma is a scale business on fixed costs.",
           size=10.5, anchor="start", color="muted")
    return s.render()


def bkb_pharma_ev():
    s = Svg(640, 300, "Decision tree for a Phase II drug that still needs 300 million euros: 15% chance of approval worth 2,500 million, 85% chance of "
                      "nothing. Expected value plus 75 million; break-even probability 12%; at 10% it is minus 50 million.")
    s.box(20, 103, 120, 74, "needs €300m more (Phase II and III)", title="Phase II drug", tone="blue", size=10, title_size=10.5)
    s.arrow(141, 140, 211, 140, color="fg", sw=1.4, label="invest €300m", lsize=10)
    s.circle(230, 140, 18, tone="white", sw=1.4)
    s.text(230, 140, "odds", size=9.5, color="muted", valign="middle")
    s.box(285, 46, 130, 64, "worth €2,500m (NPV of the sales)", title="Approved: 15%", tone="green", size=10, title_size=10.5)
    s.box(285, 170, 130, 64, "worth €0", title="Fails: 85%", tone="red", size=10, title_size=10.5)
    s.path("M230,122 L230,78 L284,78", color="green", sw=1.4, head="end")
    s.path("M230,158 L230,202 L284,202", color="red", sw=1.4, head="end")
    s.box(20, 246, 400, 46, "EV = 0.15 × 2,500 + 0.85 × 0 − 300 = **+€75m**: worth continuing", tone="solid_green", size=11)
    bkb_stack(s, 436, 12, 184, [
        ("Break-even probability", "300 / 2,500 = **12%**: above it, continue", "blue"),
        ("If the odds were 10%", "0.10 × 2,500 − 300 = **−€50m**: stop, or license it out", "red"),
        ("Share it with a partner", "half the cost, half the value: 0.15 × 1,250 − 150 = **+€37.5m**; worst case −€150m, not −€300m", "orange"),
        ("Meaning", "value a pipeline drug by its odds, never as if it were approved", "grey"),
    ], size=10)
    return s.render()


# ---------------- 8 retail
def bkb_retail_sales():
    s = Svg(640, 284, "One store: 1,000 visitors a day times 20% conversion is 200 buyers, times a 30 euro ticket is 6,000 euros a day, 2.19 million a year. "
                      "Footfall plus 5%, conversion plus one point or ticket plus 5% each add 300 euros a day.")
    row = [(20, 112, "Footfall", "1,000 visitors a day", "blue"), (158, 96, "Conversion", "20% buy", "blue"),
           (280, 90, "Buyers", "200 a day", "grey"), (396, 96, "Ticket", "€30 average", "blue"), (518, 102, "Sales", "€6,000 a day", "solid_blue")]
    for x, w, t, b, tone in row:
        s.box(x, 26, w, 62, b, title=t, tone=tone, size=10.5, title_size=11)
    for x, op in [(145, "×"), (267, "="), (383, "×"), (505, "=")]:
        s.text(x, 57, op, size=15, bold=True, color="blue", valign="middle")
    s.text(620, 106, "× 365 days = €2.19m a year", size=10.5, anchor="end", color="muted")
    s.text(20, 130, "Three ways to add €300 a day (+5%)", size=11, bold=True, anchor="start")
    rows = [("Footfall +5%", "1,050 × 20% × €30 = **€6,300**", "location, brand, opening hours"),
            ("Conversion +1 point", "1,000 × 21% × €30 = **€6,300**", "staff, stock on shelf, queues"),
            ("Ticket +5%", "1,000 × 20% × €31.50 = **€6,300**", "upselling, bundles, menu design")]
    for i, (a, b, c) in enumerate(rows):
        y = 140 + i * 40
        s.box(20, y, 150, 30, a, tone="orange", size=10.5, bold=True)
        s.text(186, y + 15, b, size=10.5, anchor="start", valign="middle")
        s.text(404, y + 15, "lever: " + c, size=10, anchor="start", valign="middle", color="muted")
    s.text(20, 274, "+€300 a day ≈ €110k a year each: one point of conversion is worth 50 more visitors, and is often cheaper to win.",
           size=10.5, anchor="start")
    return s.render()


def bkb_retail_cost():
    s = Svg(640, 282, "Where 10 euros of restaurant sales go, split into variable costs of 4.00 (food 3.00, royalties and delivery apps 0.80, card fees 0.20) "
                      "and fixed costs of 5.00 (staff 3.00, rent 0.90, energy and marketing 0.80, insurance and IT 0.30), margin 1.00. For a 2 million "
                      "euro restaurant the margin is 200 thousand; with sales 10% lower it is 80 thousand.")
    bkb_bracket(s, 20, 260, 22, "Variable €4.00 (40%)", color="orange")
    bkb_bracket(s, 260, 560, 22, "Fixed €5.00 (50%)", color="blue")
    bkb_bracket(s, 560, 620, 22, "Margin", color="green")
    hseg(s, 20, 30, 600, 30, [("food 3.00", 30, ORANGE, "white"), ("0.80", 8, ORANGE, "white"), ("", 2, ORANGE, "white"),
                              ("staff 3.00", 30, BLUE, "white"), ("rent 0.90", 9, BLUE, "white"), ("0.80", 8, BLUE, "white"), ("", 3, BLUE, "white"),
                              ("1.00", 10, GREEN, "white")], size=10)
    for k, t in enumerate(["food and packaging €3.00", "royalties, delivery-app fees €0.80", "card fees €0.20"]):
        s.text(20, 80 + k * 14, t, size=10, anchor="start", color="orange")
    for k, t in enumerate(["staff €3.00", "rent €0.90", "energy, marketing €0.80", "insurance, IT, upkeep €0.30"]):
        s.text(264, 80 + k * 14, t, size=10, anchor="start", color="blue")
    s.text(620, 80, "prime cost = food 30%", size=10, anchor="end", color="red", bold=True)
    s.text(620, 94, "+ staff 30% = 60% of sales:", size=10, anchor="end", color="red", bold=True)
    s.text(620, 108, "keep it under 60–65%", size=10, anchor="end", color="red", bold=True)
    s.text(20, 150, "A restaurant selling €2.0m a year (illustrative), in €k", size=10.5, bold=True, anchor="start")
    for k, (t, b) in enumerate([("sales", "2,000"), ("− variable 40%", "800"), ("= contribution 60%", "1,200"), ("− fixed", "1,000"),
                                ("= margin 10%", "200")]):
        y = 168 + k * 16
        s.text(24, y, t, size=10.5, anchor="start", bold=k in (2, 4), color="green" if k == 4 else "fg")
        s.text(220, y, b, size=10.5, anchor="end", bold=k in (2, 4), color="green" if k == 4 else "fg")
    s.hbars(250, 166, 370, [("sales €2.0m", 200, "green"), ("sales €1.8m (−10%)", 80, "orange")], bar_h=20, gap=10, label_w=130,
            vmax=200, fmt="€{:g}k", size=10.5)
    s.text(250, 238, "DOL = 1,200 / 200 = 6: sales −10% → margin −60% (5.3.1)", size=10.5, anchor="start", bold=True, color="orange")
    s.text(20, 268, "Half the costs are fixed: a quiet month hits the margin six times harder than it hits sales.", size=10.5,
           anchor="start", color="muted")
    return s.render()


def bkb_retail_be():
    s = Svg(640, 300, "Break-even chart of the 2 million euro restaurant: total cost is 1.0 million plus 40% of sales and meets the sales line at 1.67 "
                      "million; at 2.0 million the margin is 200 thousand. If delivery apps take another 6% of sales, break-even rises to 1.85 million.")

    def X(v):
        return 70 + v / 2.4 * 260

    def Y(v):
        return 250 - v / 2.4 * 210
    s.line(70, 250, 336, 250, color="muted")
    s.line(70, 250, 70, 34, color="muted")
    for v in (0.6, 1.2, 1.8, 2.4):
        s.line(66, Y(v), 70, Y(v), color="muted")
        s.text(62, Y(v) + 3.5, "%.1f" % v, size=9.5, color="muted", anchor="end")
        s.line(X(v), 250, X(v), 254, color="muted")
        s.text(X(v), 266, "%.1f" % v, size=9.5, color="muted")
    s.text(200, 284, "sales a year (€m)", size=10.5, bold=True)
    s.text(74, 28, "€m", size=10, color="muted", anchor="start")
    s.line(70, Y(1.0), 330, Y(1.0), color="blue", dash="4 3")
    s.text(76, Y(1.0) + 16, "fixed €1.0m", size=10, color="blue", anchor="start")
    s.line(70, Y(0), 330, Y(2.4), color="green", sw=2)
    s.line(70, Y(1.0), 330, Y(1.96), color="orange", sw=2)
    s.text(334, Y(2.4) + 4, "sales", size=10, color="green", bold=True, anchor="start")
    s.text(334, Y(1.96) + 4, "total cost", size=10, color="orange", bold=True, anchor="start")
    be = 1.0 / 0.6
    s.line(X(be), Y(be), X(be), 250, color="fg", dash="3 2")
    s.circle(X(be), Y(be), 4, tone="solid_dark")
    s.text(X(be) + 8, Y(be) + 30, "break-even €1.67m", size=10, bold=True, anchor="start")
    s.line(X(2.0), Y(2.0) + 1, X(2.0), Y(1.8) - 1, color="green", sw=3)
    s.text(X(2.0) + 6, Y(1.8) + 16, "€2.0m: +€200k", size=10, bold=True, color="green", anchor="start")
    bkb_stack(s, 400, 12, 220, [
        ("Contribution margin", "1 − 40% variable = **60%** of each euro of sales", "grey"),
        ("Break-even sales", "fixed €1.0m / 0.60 = **€1.67m** a year, about 460 tickets a day at €10", "blue"),
        ("Margin of safety", "(2.0 − 1.67) / 2.0 = **17%**: sales can fall 17% before a loss", "green"),
        ("If 20% of sales move to apps at 30%", "variable 46%: break-even 1.0 / 0.54 = **€1.85m**, safety only 7%", "red"),
    ], size=10)
    return s.render()


# ---------------- 9 media
def bkb_media_rev():
    s = Svg(640, 282, "Where revenue comes from in each model. Press, illustrative: advertising 60%, copies and subscriptions 35%, other 5%. Streaming, "
                      "illustrative: subscriptions 90%, advertising tier 7%, licensing 3%. Delivery platform per order: commission 7.50 euros (75%) "
                      "and delivery fee 2.50 (25%).")
    rows = [("Press: advertisers pay most (illustrative mix)", "other 5%",
             [("advertising 60%", 60, BLUE), ("copies and subscriptions 35%", 35, PURPLE), ("", 5, MUTED)],
             "Readers pay less than a copy costs to print and deliver; advertisers pay for the audience."),
            ("Streaming: subscribers pay (illustrative mix)", "licensing 3%",
             [("subscriptions 90%", 90, BLUE), ("ads 7%", 7, ORANGE), ("", 3, MUTED)],
             "Subscribers × ARPU: 20m × €10 a month × 12 = €2.4bn a year; churn is the leak (5.5.1)."),
            ("Delivery platform: both sides pay (per order, as in the main figure)", "",
             [("restaurant's commission €7.50 (75%)", 75, ORANGE), ("customer €2.50 (25%)", 25, GREEN)],
             "30% of the €25 basket plus a €2.50 delivery fee: the €10 the platform keeps on each order.")]
    for i, (t, extra, parts, note) in enumerate(rows):
        y = 8 + i * 92
        s.text(20, y + 12, t, size=11, bold=True, anchor="start")
        if extra:
            s.text(620, y + 12, extra, size=10, color="muted", anchor="end")
        hseg(s, 20, y + 20, 600, 28, [(a, v, c, "white") for a, v, c in parts], size=10.5)
        s.text(20, y + 66, note, size=10.5, anchor="start")
    return s.render()


def bkb_media_cost():
    s = Svg(640, 270, "Fixed against variable costs in the three models. Press: half fixed, half variable. Streaming with 20 million subscribers: 87.5% "
                      "fixed, break-even 15.6 million subscribers. Delivery platform with 30 million orders: 10% fixed, 90% variable.")
    rows = [("Press, % of the cost base", [("fixed 50%", 50, BLUE), ("variable 50%", 50, ORANGE)],
             ["fixed: editorial 35, overheads 15", "variable: paper and printing 30, distribution 20"],
             "Each extra printed copy loses money: its cover price is below its variable cost, so the ads must pay.", "red"),
            ("Streaming, 20m subscribers (illustrative)", [("fixed 87.5%", 87.5, BLUE), ("12.5%", 12.5, ORANGE)],
             ["fixed: content 1.32, marketing 0.24, G&A 0.12 (€bn)", "variable: tech and payments, €1 a subscriber a month"],
             "Break-even = €1.68bn / (€9 × 12) = **15.6m subscribers**; beyond it, scale makes the profit.", "blue"),
            ("Delivery platform, 30m orders a year", [("10%", 10, BLUE), ("variable 90%", 90, ORANGE)],
             ["fixed: tech and head office €30m", "variable: €9 an order × 30m = €270m"],
             "Profit = orders × €1.00 − €30m: break-even at 30m orders; the margin per order decides.", "orange")]
    for i, (t, parts, det, imp, tone) in enumerate(rows):
        y = 8 + i * 88
        s.text(20, y + 12, t, size=10.5, bold=True, anchor="start")
        hseg(s, 20, y + 20, 340, 26, [(a, v, c, "white") for a, v, c in parts], size=10.5)
        for k, d in enumerate(det):
            s.text(20, y + 62 + k * 13, d, size=9.5, color="muted", anchor="start")
        s.box(384, y + 6, 236, 70, imp, tone=tone, size=10, align="start")
    return s.render()


def bkb_media_unit():
    s = Svg(640, 290, "Waterfall of one delivery order: the platform keeps 10 euros, pays 5.50 to the courier, 1.50 in payments and support and 2.00 "
                      "in promotions, leaving 1 euro of contribution. Break-even 30 million orders; a 20% rise in courier cost makes it minus 0.10; "
                      "batching 1.25 orders a trip makes it 1.22.")
    s.text(20, 18, "Per order: 30% × €25 basket + €2.50 fee = €10.00 kept", size=10.5, bold=True, anchor="start")
    base, k = 236, 16
    bars = [("kept", 0, 10, BLUE, "€10.00"), ("courier", 4.5, 10, RED, "−5.50"), ("payments,\nsupport", 3.0, 4.5, RED, "−1.50"),
            ("promotions", 1.0, 3.0, RED, "−2.00"), ("contribution", 0, 1.0, GREEN, "€1.00")]
    lv = [10, 4.5, 3.0, 1.0]
    for i, (lab, lo, hi, c, v) in enumerate(bars):
        x = 34 + i * 66
        s.rect(x, base - hi * k, 46, (hi - lo) * k, fill=c, stroke=c, rx=2, opacity=0.85)
        s.text(x + 23, base - hi * k - 5, v, size=10.5, bold=True, color="green" if i == 4 else "fg")
        s.text(x + 23, base + 14, lab, size=10, color="muted")
        if i < 4:
            s.line(x + 46, base - lv[i] * k, x + 66, base - lv[i] * k, color="line", dash="2 2")
    s.line(24, base, 360, base, color="muted")
    bkb_stack(s, 390, 14, 230, [
        ("Break-even volume", "fixed €30m / €1.00 = **30m orders a year**, about 82,000 a day", "blue"),
        ("Rider law: courier +20%", "€5.50 × 1.2 = €6.60: contribution **−€0.10**, no volume breaks even", "red"),
        ("Batching 1.25 orders a trip", "€6.60 / 1.25 = €5.28: contribution **+€1.22**", "green"),
        ("Meaning", "compare the costs with the €10 kept, never with the €27.50 the customer pays", "grey"),
    ], size=10)
    return s.render()


# ---------------- 10 industrial
def bkb_ind_rev():
    s = Svg(640, 280, "Termoibérica's sales and operating profit by country in 2026: Spain and Portugal 192.0 million euros at 10.1%, Mexico 12.4 at minus 8.5%, "
                      "Chile 6.1 at minus 3.2%, Morocco 2.5 at minus 21%. Total 213.0, of which 21.0 abroad; profit 17.6, 110% of it from Iberia. "
                      "92% of sales go through installers and distributors.")
    s.text(140, 16, "Sales 2026 (€m)", size=10.5, bold=True, anchor="start", color="muted")
    s.text(400, 16, "Operating profit 2026, €m (margin)", size=10.5, bold=True, anchor="start", color="muted")
    rows = [("Spain and Portugal", 192.0, 19.39, "+19.4 (10.1%)"), ("Mexico", 12.4, -1.054, "−1.05 (−8.5%)"),
            ("Chile", 6.1, -0.195, "−0.20 (−3.2%)"), ("Morocco (JV, 50%)", 2.5, -0.525, "−0.53 (−21%)")]
    z = 480
    s.line(z, 24, z, 146, color="fg", sw=1)
    for i, (lab, sv, pv, pl) in enumerate(rows):
        y = 28 + i * 30
        s.text(130, y + 10, lab, size=10.5, anchor="end", valign="middle", bold=i == 0)
        s.rect(140, y, sv * 1.1, 20, fill=BLUE if i == 0 else ORANGE, stroke="none", rx=2, opacity=0.85)
        s.text(140 + sv * 1.1 + 5, y + 10, "%.1f" % sv, size=10.5, anchor="start", valign="middle", bold=True)
        if pv > 0:
            s.rect(z, y, pv * 6, 20, fill=GREEN, stroke="none", rx=2, opacity=0.85)
            s.text(z + pv * 3, y + 10, pl, size=10, color="white", bold=True, valign="middle")
        else:
            s.rect(z + pv * 6, y, -pv * 6, 20, fill=RED, stroke="none", rx=1, opacity=0.85)
            s.text(z + pv * 6 - 5, y + 10, pl, size=10, color="red", bold=True, valign="middle", anchor="end")
    s.line(20, 152, 620, 152, color="line")
    s.text(20, 170, "Total 213.0: abroad 21.0 = 9.9% (target 30% by 2027)", size=10.5, bold=True, anchor="start")
    s.text(400, 170, "17.6 (8.3%): Iberia earns 110% of it", size=10.5, bold=True, anchor="start", color="orange")
    s.text(20, 198, "Sales by channel", size=10.5, bold=True, anchor="start")
    hseg(s, 20, 206, 600, 26, [("installers and professional distributors 92%", 92, ORANGE, "white"), ("8%", 8, MUTED, "white")], size=10.5)
    s.text(20, 252, "The installers choose the brand (B2B2C): they are the customer to analyse in the five forces and the BSC.",
           size=10, anchor="start")
    s.text(20, 270, "After-sales (spare parts, warranty service, installer training) adds revenue and keeps the channel loyal.",
           size=10, anchor="start", color="muted")
    return s.render()


def bkb_ind_cost():
    s = Svg(640, 296, "Heat-pump maker per 100 euros of sales: variable 70 (components 55, labour 10, logistics and warranty 5), fixed 20 (plant 8, "
                      "R&D 4, sales 8), margin 10. On 160 million euros of sales: contribution 48 million, fixed 32, profit 16; break-even 26,667 units, "
                      "margin of safety 33%, operating leverage 3.")
    bkb_bracket(s, 20, 440, 22, "Variable 70", color="orange")
    bkb_bracket(s, 440, 560, 22, "Fixed 20", color="blue")
    bkb_bracket(s, 560, 620, 22, "Margin 10", color="green")
    hseg(s, 20, 30, 600, 30, [("components and materials 55", 55, ORANGE, "white"), ("labour 10", 10, ORANGE, "white"), ("5", 5, ORANGE, "white"),
                              ("plant 8", 8, BLUE, "white"), ("4", 4, BLUE, "white"), ("sales 8", 8, BLUE, "white"), ("10", 10, GREEN, "white")],
         size=10)
    s.text(20, 78, "5 = logistics and warranty; plant = overheads, depreciation; 4 = R&D; sales = sales, marketing, installer programme",
           size=9.5, color="muted", anchor="start")
    s.text(20, 104, "On €160m of sales: 40,000 units × €4,000 (the assumption of worked example 5)", size=10.5, bold=True, anchor="start")
    s.flow([("Sales", "€160m"), ("− variable 70%", "€112m (€2,800 a unit)"), ("= contribution", "€48m (€1,200 a unit)"),
            ("− fixed", "€32m: profit €16m (10%)")], 20, 112, 600, 58, gap=22, tones=["grey", "orange", "blue", "green"], size=10)
    for i, (t, b, tone) in enumerate([("Break-even", "€32m / €1,200 = **26,667 units**, two thirds of today's volume", "blue"),
                                      ("Margin of safety", "(40,000 − 26,667) / 40,000 = **33%**", "green"),
                                      ("Operating leverage", "DOL = 48 / 16 = **3**: volume −10% → profit −30% (5.3.1)", "orange")]):
        s.box(20 + i * 205, 184, 190, 72, b, title=t, tone=tone, size=10, title_size=10.5, align="start")
    s.text(20, 280, "Only 22% of the costs are fixed (an airline: 70%, 11.1.1): price and purchasing, not volume, decide this margin.",
           size=10.5, anchor="start", color="muted")
    return s.render()


def bkb_ind_price():
    s = Svg(640, 300, "Matching a 20% price cut: the price falls from 4,000 to 3,200 euros with the same variable cost of 2,800, so the contribution per "
                      "unit falls from 1,200 to 400. Units needed: 40,000 today, 80,000 to break even at the new price, 120,000 to keep the 48 million "
                      "contribution.")
    base, k = 236, 0.048
    for i, (x, price, lab) in enumerate([(50, 4000, "today €4,000"), (160, 3200, "price −20%")]):
        cm = price - 2800
        s.rect(x, base - 2800 * k, 64, 2800 * k, fill=ORANGE, stroke="white", rx=0, sw=1)
        s.rect(x, base - price * k, 64, cm * k, fill=GREEN, stroke="white", rx=0, sw=1)
        s.text(x + 32, base - 1400 * k, "€2,800", size=10.5, color="white", bold=True, valign="middle")
        s.text(x + 32, base - 2800 * k - cm * k / 2, "€%s" % format(cm, ","), size=10.5, color="white", bold=True, valign="middle")
        s.text(x + 32, base - price * k - 6, "€%s" % format(price, ","), size=10.5, bold=True)
        s.text(x + 32, base + 15, lab, size=10, color="muted")
    s.line(114, base - 2800 * k, 160, base - 2800 * k, color="muted", dash="3 2")
    s.line(40, base, 234, base, color="muted")
    s.text(20, 272, "orange = variable cost (70% of today's price)", size=10, color="orange", anchor="start")
    s.text(20, 286, "green = contribution per unit: −67%", size=10, color="green", anchor="start", bold=True)
    s.text(270, 18, "Units needed a year", size=10.5, bold=True, anchor="start")
    s.hbars(270, 26, 330, [("today", 40, "blue"), ("break-even at €3,200", 80, "orange"), ("same €48m contribution", 120, "red")],
            bar_h=20, gap=8, label_w=150, vmax=120, fmt="{:g},000", size=10.5)
    bkb_stack(s, 270, 114, 350, [
        (None, "**Today**: €1,200 × 40,000 − €32m fixed = **profit €16m**", "grey"),
        (None, "**Same volume at €3,200**: €400 × 40,000 − €32m = **loss €16m**", "red"),
        (None, "**To keep €48m**: 48m / 400 = **120,000 units**, three times today", "orange"),
        (None, "**Meaning**: do not match the price; defend the €1,200 with installers, service and lead time (VRIO 4.3.1)", "green"),
    ], size=10, gap=6)
    return s.render()


# ---------------- 11 construction and public
def bkb_con_rev():
    s = Svg(640, 312, "Who earns what on an illustrative 30 million euro housing project of 100 homes: the developer's price splits into land 9.0, construction "
                      "13.5, soft costs 2.4, finance and sales 1.5 and margin 3.6; the contractor's 13.5 splits into subcontractors 6.75, materials 4.05, "
                      "site 1.49, head office 0.68 and margin 0.54.")
    s.text(30, 16, "Developer: 100 homes × €300,000 = €30m", size=10.5, bold=True, anchor="start", color="blue")
    s.text(290, 16, "General contractor: its €13.5m contract", size=10.5, bold=True, anchor="start", color="orange")
    k1, top = 8.0, 30
    dev = [(9.0, ORANGE, "Land €9.0m (30%)"), (13.5, BLUE, "Construction €13.5m (45%)"), (2.4, PURPLE, "Soft costs €2.4m (8%)"),
           (1.5, MUTED, "Finance, sales €1.5m (5%)"), (3.6, GREEN, "Margin €3.6m (12%)")]
    mids = vseg(s, 30, top, 50, 240, [(v, c) for v, c, _ in dev], total=30.0)
    ly = mids
    for (v, c, t), m, yy in zip(dev, mids, ly):
        s.text(88, yy + 3.5, t, size=10, anchor="start", bold=v in (13.5, 3.6), color="green" if v == 3.6 else "fg")
    y1, y2 = top + 9.0 * k1, top + 22.5 * k1
    s.line(81, y1, 244, y1, color="muted", dash="3 2", sw=1)
    s.line(81, y2, 244, y2, color="muted", dash="3 2", sw=1)
    s.line(244, y1, 289, top, color="muted", dash="3 2", sw=1)
    s.line(244, y2, 289, top + 240, color="muted", dash="3 2", sw=1)
    gc = [(6.75, ORANGE, "Subcontractors €6.75m (50%)"), (4.05, "#c06a2b", "Materials €4.05m (30%)"), (1.485, PURPLE, "Site staff, machinery €1.49m (11%)"),
          (0.675, MUTED, "Head office €0.68m (5%)"), (0.54, GREEN, "Margin €0.54m (4%)")]
    mids2 = vseg(s, 290, top, 50, 240, [(v, c) for v, c, _ in gc], total=13.5)
    ly2 = [mids2[0], mids2[1], 233, 249, 266]
    for (v, c, t), m, yy in zip(gc, mids2, ly2):
        s.text(348, yy + 3.5, t, size=10, anchor="start", bold=v in (0.54,), color="green" if v == 0.54 else "fg")
        if abs(yy - m) > 3:
            s.line(341, m, 345, yy, color="muted", sw=0.8)
    s.text(20, 288, "The developer keeps €3.6m (12% of the price); the contractor €0.54m (4% of its price) and carries the execution risk.",
           size=10, anchor="start", color="muted")
    s.text(20, 302, "Architects' fees (about 5% of construction, €0.68m) sit inside the soft costs.", size=10, anchor="start", color="muted")
    return s.render()


def bkb_con_risk():
    s = Svg(640, 270, "Who carries the cost risk. Developer: costs of 26.4 million are locked before selling; if prices fall 10% the margin drops from 3.6 to "
                      "0.6 million. Contractor: a fixed price of 13.5 million; if materials rise 10% its margin drops from 0.54 to 0.135 million.")
    s.text(20, 16, "Developer: costs locked, price is not", size=11, bold=True, anchor="start", color="blue")
    s.text(340, 16, "Contractor: price locked, costs are not", size=11, bold=True, anchor="start", color="orange")
    s.text(20, 32, "land, works, soft costs: 83% of the price, committed", size=9.5, anchor="start", color="muted")
    s.text(340, 32, "91% of its price is project cost (trades, materials)", size=9.5, anchor="start", color="muted")
    k1, k2 = 260 / 30.0, 280 / 13.5
    for j, (lab, cost, mar, ml) in enumerate([("Plan: sells for €30m", 26.4, 3.6, "€3.6m"), ("Prices −10%: sells for €27m", 26.4, 0.6, "€0.6m")]):
        y = 50 + j * 50
        s.text(20, y + 4, lab, size=10.5, anchor="start")
        s.rect(20, y + 10, cost * k1, 24, fill=BLUE, stroke="white", rx=0, sw=1)
        s.text(20 + cost * k1 / 2, y + 22, "costs €26.4m", size=10.5, color="white", bold=True, valign="middle")
        s.rect(20 + cost * k1, y + 10, mar * k1, 24, fill=GREEN, stroke="white", rx=0, sw=1)
        s.text(20 + (cost + mar) * k1 + 4, y + 22, ml, size=10.5, color="green", bold=True, anchor="start", valign="middle")
    for j, (lab, cost, mar, ml) in enumerate([("Plan: fixed price €13.5m", 12.96, 0.54, "margin €0.54m"),
                                              ("Materials +10%: costs +€0.405m", 13.365, 0.135, "margin €0.135m")]):
        y = 50 + j * 50
        s.text(340, y + 4, lab, size=10.5, anchor="start")
        s.text(620, y + 4, ml, size=10.5, anchor="end", color="green", bold=True)
        s.rect(340, y + 10, cost * k2, 24, fill=ORANGE, stroke="white", rx=0, sw=1)
        s.text(340 + cost * k2 / 2, y + 22, "costs €%sm" % ("%g" % cost), size=10.5, color="white", bold=True, valign="middle")
        s.rect(340 + cost * k2, y + 10, mar * k2, 24, fill=GREEN, stroke="white", rx=0, sw=1)
    s.text(20, 166, "Margin €3.6m → €0.6m (−83%): 12% of the price → 2.2%", size=10.5, bold=True, anchor="start", color="red")
    s.text(340, 166, "Margin €0.54m → €0.135m (−75%): 4% → 1%", size=10.5, bold=True, anchor="start", color="red")
    s.box(20, 184, 600, 50, "Both live on a thin slice of a large value: the developer bets on the sale price, the contractor on its cost estimate. "
                            "Each pushes the risk down the chain, and the subcontractors, paid last, absorb the delays.", tone="grey", size=10.5)
    s.text(20, 258, "Locked costs behave like fixed costs (5.3.1): a small move in price or cost wipes out most of a thin margin.",
           size=10, anchor="start", color="muted")
    return s.render()


def bkb_con_public():
    s = Svg(640, 296, "Clearing 5,000 waiting operations with a 9 million euro budget: 3,000 in the service's own theatres at 1,500 euros (4.5 million), "
                      "then 2,000 in private clinics at 2,000 (4.0 million). Total 8.5 million; the 0.5 million left pays for 250 more.")

    def X(n):
        return 76 + n * 330 / 5250

    def Y(c):
        return 230 - c * 170 / 2500
    s.rect(X(0), Y(1500), X(3000) - X(0), Y(0) - Y(1500), fill="blue_s", stroke="blue", rx=0)
    s.rect(X(3000), Y(2000), X(5000) - X(3000), Y(0) - Y(2000), fill="orange_s", stroke="orange", rx=0)
    s.rect(X(5000), Y(2000), X(5250) - X(5000), Y(0) - Y(2000), fill="white", stroke="green", rx=0, dash="3 2")
    s.text((X(0) + X(3000)) / 2, 168, "Own theatres, afternoon shifts", size=10, bold=True, color="blue")
    s.text((X(0) + X(3000)) / 2, 186, "3,000 × €1,500 = €4.5m", size=10.5, bold=True)
    s.text((X(3000) + X(5000)) / 2, 148, "Private clinics", size=10, bold=True, color="orange")
    s.text((X(3000) + X(5000)) / 2, 166, "2,000 × €2,000", size=10.5, bold=True)
    s.text((X(3000) + X(5000)) / 2, 182, "= €4.0m", size=10.5, bold=True)
    s.text(X(5250), Y(2000) - 9, "€0.5m left = 250 more", size=10, bold=True, color="green", anchor="end")
    s.line(X(0), 230, X(5250) + 4, 230, color="muted")
    s.line(X(0), 230, X(0), 40, color="muted")
    for c in (500, 1000, 1500, 2000, 2500):
        s.line(X(0) - 4, Y(c), X(0), Y(c), color="muted")
        s.text(X(0) - 7, Y(c) + 3.5, "€%s" % format(c, ","), size=9.5, color="muted", anchor="end")
    for n in range(0, 6000, 1000):
        s.line(X(n), 230, X(n), 234, color="muted")
        s.text(X(n), 246, format(n, ","), size=9.5, color="muted")
    s.vtext(16, 135, "cost per operation", size=10, color="muted")
    s.text(X(2625), 264, "operations, cheapest capacity first", size=10.5, bold=True)
    s.text(X(2625), 286, "Total = 4.5 + 4.0 = €8.5m, within the €9m budget", size=10.5, bold=True, color="green")
    bkb_stack(s, 440, 14, 180, [
        ("Objective", "operate the 5,000 patients this year, waiting under 90 days", "blue"),
        ("Funding constraint", "a €9m budget for the year", "orange"),
        ("Delivery", "own theatres first (cheaper), then a tender with outcome-based pay", "grey"),
        ("Outcome per euro", "€8.5m / 5,000 = **€1,700** an operation; €0.5m left", "green"),
    ], size=10)
    return s.render()


BACKUP_B = {
    "u11-automotive": dict(
        ft="The car hourglass and the profit pool per €100 of revenue",
        side=["Read the right chart as areas: width = share of revenue, height = margin. New cars 3.0 + aftersales 2.25 + finance 1.5 = 6.75.",
              "Many suppliers, a few OEMs, many dealers: the waist has power over both sides (five forces, 3.3.1).",
              "The profit pool is the value system's profit by step: same reading as the value chain (4.2.1), one level up."],
        figs=[
            dict(t="How a car makes money over its life", fig=bkb_auto_life(),
                 cap="One car seen from the carmaker, illustrative but on the main figure's 75/15/10 revenue split and 4/15/15% margins: the sale is "
                     "one moment, finance and aftersales earn for years.",
                 side=["The two bars at the bottom are the whole point: 75% of the revenue, 44% of the profit.",
                       "An EV needs less maintenance, which shrinks the green lane: the trap of this chapter.",
                       "Same idea as customer lifetime value in unit economics (5.5.1): earn over the life, not at the sale."]),
            dict(t="Cost structure of a car plant: 58% fixed", fig=bkb_auto_costs(),
                 cap="An illustrative plant at 80% utilisation: what is fixed (plants, R&amp;D, staff) and what moves with each car (parts, labour, "
                     "logistics), and how a 5% fall in volume cuts profit by 80%.",
                 side=["Fixed costs are paid whatever the volume; variable costs come with each car built.",
                       "DOL = contribution / profit = 16: the operating leverage of 5.3.1 at its most extreme.",
                       "Profit tree view (5.1.1): volume × (price − variable) − fixed."]),
            dict(t="The calculation: plant break-even utilisation", fig=bkb_auto_be(),
                 cap="Cost per car falls as the plant fills, because the fixed €3,240m is spread over more cars; it meets the €24,000 price at "
                     "75% utilisation (illustrative numbers, on the chapter's 300,000-car plant).",
                 side=["Read the curve against the price line: left of 75% every car loses money, right of it every car earns.",
                       "Break-even (5.2.1) = fixed / unit contribution = 3,240m / 14,400 = 225,000 cars.",
                       "An under-used plant is a restructuring question (7.6.1): a second model, contract work or a closed shift."]),
        ],
    ),
    "u11-pharma": dict(
        ft="A drug's life: timeline, attrition and annual cash flow",
        side=["Read the bars as one drug's cash: about 13 years of losses, a decade of peak sales, then the cliff when the patent expires.",
              "Each drug has a clear life cycle, which is why the ADL matrix fits a pharma portfolio (4.7.1).",
              "Value the whole curve with NPV (5.4.1), weighted by the odds of passing each phase."],
        figs=[
            dict(t="How a pharma group makes money, and its patent cliff", fig=bkb_pharma_rev(),
                 cap="An illustrative €20bn group: most revenue comes from patented drugs, and a quarter of it has less than three years of "
                     "exclusivity left. Below, who pays for each stream.",
                 side=["Sort the revenue by years of patent left: that is the group's real risk profile.",
                       "A €4bn gap in three years is the classic trigger for buying a biotech (7.5.1) or licensing in (7.4.1).",
                       "In Europe the main payer is a single buyer that sets prices: strong buyers' power (3.3.1)."]),
            dict(t="Cost structure per €100 of sales: 75% fixed", fig=bkb_pharma_cost(),
                 cap="Illustrative costs of a research-based pharma group per €100 of sales, on the author's 75/25 split: R&amp;D, sales force and "
                     "plants are fixed; ingredients, distribution and testing move with volume.",
                 side=["Variable costs are only 19 of 100: once a drug is approved, almost every extra euro of sales is profit.",
                       "DOL = 81 / 24 = 3.4 (5.3.1): the cliff of the previous slide cuts profit by two thirds.",
                       "Same reading as the airline (11.1.1): high fixed costs make volume, here patent years, decide the year."]),
            dict(t="The calculation: risk-adjusted value of a Phase II drug", fig=bkb_pharma_ev(),
                 cap="The chapter's example as a decision tree: pay €300m to finish the trials for a 15% chance of a drug worth €2.5bn. Expected "
                     "value +€75m; the decision flips below 12%.",
                 side=["Multiply the value by the odds of approval, then subtract the money still to spend: that is the expected value.",
                       "The €2,500m is itself an NPV (5.4.1) of the sales under patent; the tree adds the risk.",
                       "Licensing halves both cost and value: a way to share risk through an alliance (7.4.1)."]),
        ],
    ),
    "u11-retail": dict(
        ft="Store sales tree and where €10 of restaurant sales go",
        side=["Read the tree left to right: footfall × conversion × ticket; each branch is a lever, as in the profit tree (5.1.1).",
              "Prime cost (food + staff) takes 60%: the first line to check in any restaurant P&amp;L, then rent.",
              "Own stores, franchise or haute cuisine decide who keeps the €1 margin and who carries the risk (entry modes, 9.3.1)."],
        figs=[
            dict(t="How one store makes its sales: the tree with numbers", fig=bkb_retail_sales(),
                 cap="The chapter's store: 1,000 visitors, 20% conversion and a €30 ticket give €6,000 a day. Each of the three levers, moved 5%, "
                     "adds the same €300.",
                 side=["Every lever moves sales by the same 5%: pick the one that is cheapest to move, not the most visible.",
                       "Footfall is driven by location and brand; conversion and ticket by what happens inside the store (value chain, 4.2.1).",
                       "Same multiplication as market sizing bottom-up (3.6.1): units × rate × price."]),
            dict(t="Restaurant cost structure: 40% variable, 50% fixed", fig=bkb_retail_cost(),
                 cap="The main figure's €10 split into what moves with sales and what does not, then applied to an illustrative restaurant "
                     "selling €2.0m a year.",
                 side=["Variable costs follow each ticket (food, royalties, app fees); fixed costs arrive every month (staff, rent).",
                       "DOL = 6 (5.3.1): a 10% fall in sales cuts the margin by 60%.",
                       "The franchisee pays the royalty as a variable cost; the franchisor books it as revenue (the trap of this chapter)."]),
            dict(t="The calculation: restaurant break-even and margin of safety", fig=bkb_retail_be(),
                 cap="Total cost is €1.0m of fixed costs plus 40% of sales; it meets the sales line at €1.67m. The restaurant sells €2.0m, so it "
                     "has a 17% margin of safety; more delivery-app sales push break-even up.",
                 side=["Break-even (5.2.1) = fixed costs / contribution margin = 1.0 / 0.60 = €1.67m.",
                       "The gap between the two lines at €2.0m is the €200k margin; left of the crossing each euro of sales loses money.",
                       "Delivery apps add volume but raise the variable share: check break-even before signing (platforms, 8.2.1)."]),
        ],
    ),
    "u11-media": dict(
        ft="Who pays in press, streaming and delivery platforms",
        side=["Follow the money arrows: advertisers, subscribers or both sides of the order pay; the bars show what each model must cover.",
              "Streaming and platforms are the subscription and platform models of 8.2.1; Netflix is the course's ecosystem driver (8.1.1).",
              "Platform figures are per order: compare its costs with the €10 it keeps, never with the €27.50 the customer pays."],
        figs=[
            dict(t="How each model makes money: the revenue mix", fig=bkb_media_rev(),
                 cap="Revenue split of the three models: advertising-led press and subscription-led streaming (illustrative mixes) and the "
                     "platform's €10 per order from the main figure.",
                 side=["Press is two-sided: readers are subsidised so that advertisers pay for the audience.",
                       "Streaming revenue = subscribers × ARPU; churn is the leak that unit economics measures (5.5.1).",
                       "A platform charges both sides: three quarters from the restaurant, one quarter from the customer."]),
            dict(t="Cost structure: fixed against variable in each model", fig=bkb_media_cost(),
                 cap="The same three models cut by cost behaviour: streaming is almost all fixed, the delivery platform almost all variable and the "
                     "press half and half. Streaming and platform numbers are illustrative, on the main figure's shares.",
                 side=["High fixed share = a scale game (streaming); high variable share = a margin-per-unit game (platform).",
                       "Streaming break-even (5.2.1) = €1.68bn / €108 a year per subscriber = 15.6m subscribers.",
                       "A declining press business has costs it cannot cut as fast as its readers leave (life cycle, 6.6.1)."]),
            dict(t="The calculation: contribution per order and break-even", fig=bkb_media_unit(),
                 cap="Worked example 4 as a waterfall: the platform keeps €10 per order and is left with €1 after the courier, payments and "
                     "promotions. A 20% rise in courier cost turns it negative; batching restores it.",
                 side=["Read the waterfall from the €10 kept down to the €1 left: each red bar is a variable cost per order.",
                       "Unit economics (5.5.1): if the contribution per order is negative, more volume only loses more money.",
                       "Spain's Rider Law makes this a talent question too (HR cycle, 8.5.1)."]),
        ],
    ),
    "u11-industrial": dict(
        ft="Termoibérica's value system and its cost per €100",
        side=["Follow the arrows: units go down to the installer, money comes back; the dashed loop is warranty and spare parts.",
              "The installer network is the case's VRIO resource (4.3.1): valuable, rare, costly to imitate and organised.",
              "Value system = the firms around the company; inside the plant, use the value chain (4.2.1)."],
        figs=[
            dict(t="How Termoibérica makes money: countries and channel", fig=bkb_ind_rev(),
                 cap="Exhibit 1 of the class case drawn as sales and operating profit by country in 2026, plus the split by channel. Iberia earns more "
                     "than the whole group; the three new countries lose €1.8m.",
                 side=["Profit by country is a profit pool: Iberia makes 110% of the group's profit and pays for the expansion.",
                       "Only 9.9% of sales come from abroad against a 30% target: the gap the case asks you to explain (10.1.1).",
                       "92% through installers and distributors: analyse them as the buyers in the five forces (3.3.1)."]),
            dict(t="Cost structure: 70% variable, 20% fixed, 10% margin", fig=bkb_ind_cost(),
                 cap="The main figure's cost per €100 regrouped by behaviour, then applied to €160m of sales (worked example 5's 40,000 units at "
                     "€4,000): €48m of contribution covers €32m of fixed costs.",
                 side=["Components, labour and logistics move with each unit: 70 of every 100 euros are variable.",
                       "Break-even (5.2.1) = 32m / 1,200 = 26,667 units; DOL = 3 (5.3.1), far below an airline's.",
                       "With most costs variable, purchasing of compressors is the biggest cost lever (value chain support activity, 4.2.1)."]),
            dict(t="The calculation: matching a 20% price cut", fig=bkb_ind_price(),
                 cap="Worked example 5 step by step: a 20% lower price with the same €2,800 variable cost leaves €400 of contribution per unit, so "
                     "the volume must double to break even and triple to earn the same.",
                 side=["The price cut falls entirely on the green slice: −20% of price is −67% of contribution per unit.",
                       "This is why the case answer is differentiation, not cost leadership (generic strategies, 6.1.1).",
                       "Use the same three lines in any price-war question: contribution today, after the cut, units needed."]),
        ],
    ),
    "u11-construction": dict(
        ft="Project contracts, a new home's price and the public frame",
        side=["Arrows show who pays whom: money flows down from the developer, and the subcontractors, paid last, carry the end of the risk.",
              "Developer margin 12% of the price against 3–5% for the contractor: the profit sits with land and funding.",
              "Public cases swap profit for outcome per euro: set SMART objectives (2.2.1) and map the stakeholders (2.3.1)."],
        figs=[
            dict(t="How each player makes money on a housing project", fig=bkb_con_rev(),
                 cap="An illustrative project of 100 homes at €300,000 on the main figure's price split, with the construction slice opened up "
                     "into the general contractor's own cost and margin.",
                 side=["Read left to right: the developer's €13.5m construction cost is the contractor's whole revenue.",
                       "Same €30m project, very different slices: €3.6m for the developer, €0.54m for the contractor.",
                       "Buyers' down payments and a development loan fund the works: check the IRR and loan-to-cost (5.4.1)."]),
            dict(t="Cost structure: who carries the cost risk", fig=bkb_con_risk(),
                 cap="The developer's costs are committed before it sells, so a 10% fall in prices takes most of its margin; the contractor's "
                     "price is fixed, so a 10% rise in materials does the same to it.",
                 side=["Locked costs act like fixed costs: the developer's margin swings with the sale price (5.3.1).",
                       "The contractor's thin 4% cannot absorb a materials spike: price-review clauses and hedging matter.",
                       "Interest rates and material prices are the PESTEL factors to watch (3.2.1)."]),
            dict(t="The calculation: clearing a waiting list on a budget", fig=bkb_con_public(),
                 cap="Worked example 6: buy the cheapest capacity first. Own theatres do 3,000 operations for €4.5m, private clinics the other "
                     "2,000 for €4.0m; the list is cleared for €8.5m within the €9m budget.",
                 side=["Read the area of each block as its cost: width = operations, height = cost per operation.",
                       "The four boxes on the right are the public-case frame: objective, funding constraint, delivery, outcome per euro.",
                       "Control it with waiting days, cost per operation and readmissions, as in a public scorecard (10.7.1)."]),
        ],
    ),
}
# @@BACKUP-B-END


# ------------------------------------------------------------------ chapters
CHAPTERS = [
    dict(
        title="Airlines: filling the last seats",
        toc="Airlines",
        lead="An airline earns its margin on the last few seats of each flight: almost every cost is committed before the first ticket is sold.",
        mini=mini_airlines(),
        gl="70% fixed costs: break-even load factor 82.5%, actual 86%; the profit is the last 3.5 seats in 100.",
        steps=[dict(
            id="u11-airlines",
            title="Load factor, yield and CASK: the airline profit equation",
            kp="An airline sells seat-kilometres that perish at take-off. With about <b>70% fixed costs</b> (fleet, crews, IT, slots) and thin net "
               "margins of <b>3–5%</b>, profit depends on two numbers: the <b>load factor</b> (share of seats sold) and the <b>yield</b> (revenue per "
               "passenger-km), compared with the cost per seat-km (<b>CASK</b>).",
            fig=fig_airlines(),
            cap="Revenue streams (left) and the 70/30 cost split (right) meet in the break-even load factor. Illustrative short-haul airline: of 100 "
                "seats, 82.5 pay the costs, 3.5 are the profit and 14 fly empty.",
            how=[
                "<p><b>How it makes money.</b> Tickets in several fare classes (budget, premium economy, business) bring most of the revenue; "
                "ancillaries (bags, seat choice, food, wifi), belly cargo, loyalty programmes (miles sold to card issuers) and commissions add the rest. "
                "Costs are 70% fixed: aircraft leases or depreciation, crews, insurance, slots, IT and marketing; the variable 30% is fuel, airport "
                "and landing fees, maintenance, catering, CO₂ allowances and sales commissions. The break-even load factor is CASK / yield: with a "
                "CASK of 6.6 cents and a yield of 8.0 cents the plane must be 82.5% full. At 86% the revenue per seat-km is 8.0 × 0.86 = 6.88 cents "
                "and the margin (6.88 − 6.6) / 6.88 ≈ 4%.</p>",
                "<p><b>KPIs and trends.</b> Load factor, yield, RASK and CASK (also CASK without fuel, to separate efficiency from the oil price), "
                "break-even load factor, aircraft utilisation (block hours per day), on-time performance and ancillary revenue per passenger. Trends: "
                "dynamic pricing and unbundled fares; consolidation through mergers and the global alliances (Star Alliance, oneworld, SkyTeam); "
                "late aircraft deliveries that cap capacity; and decarbonisation, with EU emission allowances and the ReFuelEU mandate for sustainable "
                "aviation fuel (SAF) raising the cost per seat.</p>",
                "<p><b>In the exam.</b> Airline cases ask whether the industry is attractive (five forces (5 fuerzas), 3.3.1: rarely, because "
                "suppliers and rivalry take the margin), how a low-cost carrier wins (cost leadership (liderazgo en costes), 6.1.1: one aircraft type, "
                "high utilisation, secondary airports, direct sales; or Bowman's clock, 6.4.1), whether to merge with a rival (synergies (sinergias), "
                "7.5.1: network, slots, fleet purchasing, and the competition authority) or what a fuel shock does to profit. For the last one use "
                "operating leverage (5.3.1): if fuel is 25% of CASK and rises 20%, CASK rises 5% to 6.93 cents and the break-even load factor moves "
                "from 82.5% to 86.6%, above the actual 86%. The airline loses money unless fares rise about 5% (worked example 1).</p>",
            ],
            trap="Do not judge an airline by its revenue growth or its load factor alone: a full plane sold at low yields can lose money. Always "
                 "compare the load factor with the break-even load factor (CASK / yield).",
            more=ff([("Very high", "excess capacity, identical seats, price comparison sites, high exit barriers (fleet, slots, unions)."),
                     ("High", "leisure travellers compare prices and switch at no cost; corporate accounts negotiate."),
                     ("Very high", "two aircraft makers, a few engine makers, airports with scarce slots, fuel at world prices, unionised pilots."),
                     ("Medium", "fleets above €1bn, licences, slots and brand trust; leasing lowers the capital barrier, which is how low-cost carriers entered."),
                     ("High on short haul", "high-speed rail, car and video calls; low on long haul.")], names=FF_ES),
            sm=["Profit per seat-km = RASK − CASK; break-even load factor = CASK / yield (6.6 / 8.0 = 82.5%).",
                "70% fixed costs and 3–5% net margins: a few points of load factor or fuel decide the year.",
                "Five forces: suppliers (aircraft makers, airports, fuel) and rivalry take the margin; low-cost carriers win on cost leadership."],
            rule="In an airline, compare the load factor with the break-even load factor, never on its own.",
        )],
    ),
    dict(
        title="Logistics: utilisation and the last mile",
        toc="Logistics",
        lead="Logistics sells capacity (trucks, planes, hubs, warehouses) that costs almost the same full or half-empty; the winner fills it best.",
        mini=mini_logistics(),
        gl="About 70% fixed costs: profit is utilisation. The last mile takes about half the cost of delivering a parcel.",
        steps=[dict(
            id="u11-logistics",
            title="From first mile to last mile: where the delivery cost sits",
            kp="Logistics is a cost-driven, low-margin industry. Asset-heavy carriers (integrators such as DHL or FedEx, postal operators such as "
               "Correos) own fleets and hubs with <b>about 70% fixed costs</b>, so their profit is <b>utilisation</b>; asset-light forwarders (such as "
               "DSV) buy that capacity and earn a spread for organising the flow.",
            fig=fig_logistics(),
            cap="A parcel's journey with the typical share of the delivery cost at each stage (approximate): the last mile is the most expensive leg. "
                "Below, the two business models and the 70/30 cost split of an asset-heavy carrier.",
            how=[
                "<p><b>How it makes money.</b> Revenue comes from transport (road, rail, air, ocean), warehousing and storage, e-commerce fulfilment, "
                "returns, labels and packaging, brokerage and freight forwarding, customs clearance and integrated contract logistics (3PL). Fixed "
                "costs are about 70%: fleet (depreciation, maintenance, replacement), sorting hubs and warehouses, tracking IT and labour; variable "
                "costs about 30%: fuel, electricity, tolls and airport fees, packaging. With that split a half-full truck costs 1.6 times more per "
                "parcel than a 90%-full one (0.7 / 0.5 + 0.3 = 1.70 against 0.7 / 0.9 + 0.3 = 1.08), which is why the industry lives on route "
                "optimisation, load planning and hub density.</p>",
                "<p><b>KPIs and trends.</b> Utilisation (truck load, hub and warehouse capacity), cost per parcel and per drop, drops per route-hour, "
                "first-attempt delivery rate, on-time in full (OTIF), dwell time in hubs and inventory accuracy. Trends: e-commerce volumes and free "
                "returns; parcel lockers and pick-up points that turn many doors into one stop; electric vans for low-emission zones; warehouse "
                "robotics; nearshoring that shortens routes; and shocks on ocean routes (container rates jumped in 2024 when ships avoided the Red "
                "Sea).</p>",
                "<p><b>In the exam.</b> Logistics appears inside other cases: Inditex's central hubs that supply every store twice a week (value "
                "chain (cadena de valor), 4.2.1), Amazon building its own delivery network in emerging markets (vertical integration (integración "
                "vertical) and transaction costs (costes de transacción), 7.2.1; adapting to cash on delivery and local couriers, 9.2.1) or Glovo's "
                "riders as the last mile (8.5.1). Typical questions: make or buy the logistics (integrate when the activity is specific and critical "
                "to the customer promise, outsource to a 3PL when it is a commodity), where to put a warehouse (operations template, 12.6.1) or "
                "whether a price cut fills enough capacity to pay off (break-even, 5.2.1).</p>",
            ],
            trap="A lower price per parcel is not always a gain: if the extra volume needs a new hub or more vans, fixed costs jump in steps. Check "
                 "utilisation before and after the decision.",
            more=ff([("High", "fragmented road haulage, services seen as commodities, price tenders."),
                     ("High", "large shippers (retailers, marketplaces) tender contracts and can insource."),
                     ("Medium", "fuel and truck makers; driver shortages give labour real power."),
                     ("Mixed", "low barrier for a van or a local courier; very high for an integrated network (hubs, aircraft, IT, customs licences)."),
                     ("Medium", "insourcing by big e-commerce players, click and collect, lockers.")]),
            sm=["Asset-heavy carriers: about 70% fixed costs, so profit = utilisation (half-full truck = 1.6× the cost per parcel).",
                "Last mile ≈ 40–50% of the delivery cost: lockers, density and first-attempt success attack it.",
                "Case questions: make or buy (7.2.1), network design (12.6.1), break-even of a price cut (5.2.1)."],
            rule="In logistics, ask first how full the assets are.",
        )],
    ),
    dict(
        title="Banking and payments: spread, costs and risk",
        toc="Banking and payments",
        lead="A bank borrows cheap from depositors, lends dearer to borrowers and keeps the spread; payment networks take a small fee on huge volumes.",
        mini=mini_banking(),
        gl="Retail bank revenue: NII 70%, fees 20%, insurance 5%, trading 5%; profit = spread − costs − credit losses.",
        steps=[dict(
            id="u11-banking",
            title="Net interest income, cost-to-income and the fee on every card payment",
            kp="A retail bank earns mainly <b>net interest income</b> (NII): the spread between what it charges on loans and pays on deposits, about "
               "70% of revenue in the author's notes, plus fees and commissions (20%), insurance (5%) and trading (5%). Profit is what is left after "
               "operating costs (the <b>cost-to-income</b> ratio) and credit losses (the <b>cost of risk</b>), measured against the capital "
               "regulators require.",
            fig=fig_banking(),
            cap="Top: the spread between deposit and loan rates becomes net interest income. Bottom left: per €100 of revenue in a typical retail "
                "bank. Bottom right: payments, where banks and networks share the fee the merchant pays.",
            how=[
                "<p><b>How it makes money.</b> Models differ (author's notes). <b>Retail and commercial banks</b> (BBVA, Santander) fund themselves "
                "with cheap deposits and lend mortgages, consumer and corporate loans: NII 70%, fees 20% (cards, accounts, ATMs, merchant fees), "
                "insurance 5%, trading 5%; their costs are 45–60% fixed (branches, staff, IT, compliance, security) and the rest variable (deposit "
                "interest, transaction processing, credit losses, customer acquisition, card benefits). <b>Universal banks</b> (JPMorgan, UBS) earn "
                "less from interest (about 30%) and more from wealth management (40%), trading (25–30%) and investment-banking fees (5%). "
                "<b>Neobanks</b> (Revolut) have no branches and live on interchange, FX and subscription fees. <b>Card networks</b> (Visa, "
                "Mastercard) lend nothing: they take a fee on every payment, which the merchant pays (around 2% in the author's notes; in the EU "
                "interchange on consumer cards is capped at 0.2% for debit and 0.3% for credit). Retailers and carmakers (El Corte Inglés, "
                "Carrefour, BMW) also lend, to sell more of their main product.</p>",
                "<p><b>KPIs and trends.</b> Net interest margin (NIM), cost-to-income (50% in the figure; lower is better), cost of risk and "
                "non-performing loans, return on equity against the cost of equity, CET1 capital ratio, loan-to-deposit ratio, digital sales and "
                "customer acquisition cost. Trends: the interest-rate cycle (rates rose fast in 2022–2023 and NII boomed; cuts squeeze it back), "
                "branch closures and mobile-first service, instant payments and Bizum, fintechs and big-tech wallets taking the payment "
                "relationship, AI in credit scoring and service, and domestic consolidation (CaixaBank and Bankia merged in 2021).</p>",
                "<p><b>In the exam.</b> Banking questions ask about a merger (synergies in 7.5.1 and the M&amp;A template in 12.2.1: cost synergies "
                "from closing overlapping branches and merging IT, revenue synergies from cross-selling and scale, balance-sheet synergies from more "
                "deposits and diversification), the digital threat (digital business models (modelos de negocio digitales), 8.1.1: the course places "
                "BBVA as an omnichannel player and PayPal as a modular producer) or entry into a new country (9.3.1). Quantify with the waterfall: "
                "€40bn of loans at 4.5% and €36bn of deposits at 1% give €1,440m of NII; if rates fall and the two become 3.8% and 0.7%, NII drops "
                "€172m, about a quarter of profit (worked example 3).</p>",
            ],
            trap="Deposits are not a cost of goods: they are the bank's raw material and cheapest funding. A bank that grows loans faster than "
                 "deposits must borrow in wholesale markets at higher rates, and the spread shrinks.",
            more=ff([("High", "in mortgages and deposits (price comparison, similar products); lower in wealth management and corporate banking."),
                     ("Medium", "individuals have little power alone, but switching banks in an app is easy; large companies negotiate hard."),
                     ("Medium", "depositors and the central bank set the cost of funds; core-banking and cloud vendors are concentrated."),
                     ("Low for a full bank", "licence, capital and trust; fintechs enter by unbundling one profitable piece (payments, FX, consumer credit)."),
                     ("Rising", "big-tech wallets, buy-now-pay-later, private credit funds.")]),
            sm=["Profit = NII (spread) + fees − operating costs (cost-to-income) − credit losses (cost of risk).",
                "Revenue mix (author): retail bank NII 70 / fees 20 / insurance 5 / trading 5; universal bank NII 30 / wealth 40 / trading 25–30 / IB 5.",
                "Merger cases: cost, revenue and balance-sheet synergies; digital cases: DBM (BBVA omnichannel, PayPal modular)."],
            rule="A bank is a spread, a cost base and a risk book: quantify all three.",
        )],
    ),
    dict(
        title="Insurance: premiums first, claims later",
        toc="Insurance",
        lead="An insurer is paid before it delivers: it prices risk on averages, invests the float and pays claims months or decades later.",
        mini=mini_insurance(),
        gl="Combined ratio = (claims + expenses) / premiums: below 100% the insurer earns on underwriting and on the float.",
        steps=[dict(
            id="u11-insurance",
            title="Combined ratio and float: how an insurer earns twice",
            kp="Insurance pools many individual risks so that the group's losses become predictable. Customers pay <b>premiums up front</b>; the "
               "insurer invests that money (the <b>float</b>) until it pays the claims. It earns twice: on underwriting, when the <b>combined "
               "ratio</b> (claims plus expenses over premiums) stays below 100%, and on investment income.",
            fig=fig_insurance(),
            cap="Left: the inverted production cycle: premiums come in first, claims go out over time (short tail within a year or two, long tail over "
                "decades) and the float is invested meanwhile. Right: where €100 of premium goes in a typical non-life insurer: combined ratio 95%.",
            how=[
                "<p><b>How it makes money.</b> Premiums are priced with risk tables and expected loss ratios; investment income comes from bonds, "
                "real estate and mortgage-backed securities; fee income from policy fees, co-payments and reinsurance commissions. In the figure, of "
                "€100 of premium 67 go to claims (loss ratio 67%), 18 to fixed running costs (staff, claims adjusters, IT, call centres) and 10 to "
                "variable ones (broker commissions, underwriting, reinsurance): combined ratio 95%, underwriting profit €5, plus about €4 of "
                "investment income. Leaving claims aside, the running cost base is 18 / 28 = 64% fixed and 36% variable, inside the author's ranges "
                "(55–70% fixed, 30–45% variable). By law insurers must hold minimum capital to cover future claims (Solvency II in the EU).</p>",
                "<p><b>KPIs and trends.</b> Combined ratio, loss ratio and expense ratio, retention (or lapse) rate, new-business margin in life, "
                "solvency ratio, investment yield, customer acquisition cost. Segments behave differently: life, property and casualty, health, "
                "bancassurance (sold through bank branches), insurtech and reinsurance. Trends: higher interest rates lifted investment income after "
                "2022; climate change raises catastrophe claims and reinsurance prices; repair-cost inflation pushes motor loss ratios up; telematics "
                "and usage-based pricing; embedded insurance sold with another product; new accounting rules (IFRS 17).</p>",
                "<p><b>In the exam.</b> The course case is Mapfre adapting its strategy to Latin America. Insurance is a textbook "
                "<b>multidomestic</b> (multidoméstica) business in the internationalisation matrix (matriz de internacionalización, 9.2.1): "
                "regulation, capital rules, distribution (agents, brokers, banks) and products are local, so the pressure for local responsiveness is "
                "high. Typical questions: entry mode (modo de entrada): buy a local insurer or form a joint venture with a bank for bancassurance "
                "(9.3.1); how to implement the strategy across countries (7S in 10.2.1, structure in 10.3.1); and which indicators to control (the "
                "combined ratio as the financial KPI of a Balanced Scorecard (cuadro de mando integral), 10.7.1). With numbers: a price war that cuts "
                "premiums 5% with the same claims and costs takes the combined ratio from 95% to 100% (worked example 2).</p>",
            ],
            trap="A combined ratio above 100% does not always mean a loss: long-tail insurers can live on investment income. But in the exam treat a "
                 "rising combined ratio as the first warning sign, and do not count investment income inside the underwriting result.",
            more=ff([("High", "in motor and home (comparison sites, yearly renewal); lower in complex commercial risks."),
                     ("Medium", "individuals switch on price at renewal; large companies use brokers and can self-insure."),
                     ("Medium-high", "reinsurers provide capital; whoever controls distribution (agents, brokers, banks) holds the customer; repair "
                      "shops and hospitals set claim costs."),
                     ("Medium-low", "capital rules, licences, data and brand trust; insurtechs enter niches, often backed by an established carrier."),
                     ("Low-medium", "self-insurance, state schemes, warranties embedded in products.")]),
            sm=["Combined ratio = loss ratio + expense ratio; below 100% the insurer earns on underwriting (67 + 28 = 95%).",
                "Premiums arrive first: the float earns investment income until claims are paid (short tail or long tail).",
                "Mapfre: insurance is multidomestic (local regulation and distribution): adapt, and control with the combined ratio."],
            rule="Read an insurer through its combined ratio first, then its investment income.",
        )],
    ),
    dict(
        title="Energy: from the well to the socket",
        toc="Energy",
        lead="Oil and gas has three businesses with three different profit formulas; power adds regulated grids, and the transition reshapes all of them.",
        mini=mini_energy(),
        gl="Upstream bets on the oil price, midstream earns a tariff, downstream lives on the refining margin; crude ≈ 85% of a refiner's costs.",
        steps=[dict(
            id="u11-energy",
            title="Upstream, midstream, downstream: three profit formulas",
            kp="Oil and gas splits into <b>upstream</b> (exploration and extraction: high risk, capital-intensive, exposed to the oil price), "
               "<b>midstream</b> (pipelines and storage: infrastructure paid by tariffs, stable cash flows) and <b>downstream</b> (refining and "
               "marketing: a margin business driven by demand). Each earns differently, so the same oil-price shock helps one and hurts another.",
            fig=fig_energy(),
            cap="The three segments of oil and gas with their profit formula, how profit behaves through a price cycle and their KPIs; below, the "
                "typical cost structure of a refinery and the power chain from generation to retail.",
            how=[
                "<p><b>How it makes money.</b> Upstream sells crude, natural gas and gas liquids; its costs are seismic surveys, geology, dry wells, "
                "drilling and completion, platforms and subsea infrastructure, lifting costs and, at the end, plugging wells and removing platforms. "
                "Its profit is roughly (oil price − lifting cost) × barrels, minus the depreciation of huge investments, so it swings with the price. "
                "Midstream charges transport, storage and processing tariffs, often under long take-or-pay contracts: it earns on volume, not on "
                "price. Downstream buys crude and sells gasoline, diesel, kerosene, biofuels, sustainable aviation fuel and petrochemical feedstocks, "
                "plus fuel at its own or franchised stations; crude is about 85% of a refiner's costs (typical), so profit is the spread between "
                "product and crude prices times throughput. Power has its own chain: generation sold at market prices, transmission and "
                "distribution grids with a regulated return, and retail supply with thin margins.</p>",
                "<p><b>KPIs and trends.</b> Upstream: production (barrels of oil equivalent per day), lifting cost per barrel, break-even oil price, "
                "reserve replacement ratio. Midstream: throughput, utilisation, share of capacity under contract. Downstream: refining margin per "
                "barrel, utilisation, retail volumes. Utilities: regulated asset base and allowed return, capacity factor of the plants, customer "
                "churn. Trends: the energy transition (cheap solar and wind; electrification of heating with heat pumps and of transport with EVs; "
                "hydrogen; biofuels and SAF in refineries), carbon prices in the EU emissions trading system, price volatility since the 2022 gas "
                "crisis and the growth of LNG.</p>",
                "<p><b>In the exam.</b> Energy cases ask about diversification (diversificación): should an oil company go into renewables? (Ansoff, "
                "7.1.1; related diversification, 7.3.1); about the portfolio (BCG matrix (matriz BCG), 4.5.1: refining as a cash cow that funds "
                "renewable question marks, as Spanish groups such as Repsol have tried); about regulation and carbon prices (PESTEL, 3.2.1); about ESG "
                "and decarbonisation (8.3.1, 8.4.1); and about investments (NPV with price scenarios, 5.4.1). A quick number: a field with a lifting "
                "cost of $25 and full-cycle costs of $50 per barrel earns $30 a barrel at an $80 oil price; between $25 and $50 it covers its cash "
                "costs but not its investment. A pipeline with the same throughput earns the same tariff in both cases.</p>",
            ],
            trap="Do not treat energy as one industry: an oil-price rise helps upstream, can hurt refiners whose crude cost rises faster than product "
                 "prices, and leaves pipelines almost untouched. Name the segment before the force or the trend.",
            more=ff([("Medium", "commodity products sold at world prices: firms are price takers, so they compete on cost, not price."),
                     ("Low-medium", "millions of drivers with no power alone, but they switch stations for cents; airlines and industry negotiate."),
                     ("High", "host governments and national oil companies own the resource; rigs and oilfield services are concentrated."),
                     ("Low", "billions of capital, licences, technology and decades-long paybacks."),
                     ("Rising", "EVs, heat pumps, renewables and efficiency: the long-term threat to oil demand.")], title="Five forces snapshot (oil and gas)"),
            sm=["Upstream = (price − lifting cost) × barrels; midstream = tariff × volume; downstream = refining margin × throughput.",
                "Crude ≈ 85% of a refiner's costs; grids earn a regulated return on their assets.",
                "Case questions: diversify into renewables (Ansoff, 7.3.1), portfolio (BCG), PESTEL and ESG, NPV with price scenarios."],
            rule="In energy, name the segment first: price, tariff or margin.",
        )],
    ),
    dict(
        title="Automotive: scale, suppliers and the aftersales pool",
        toc="Automotive",
        lead="Carmakers need billions of investment per model and global volume to pay it back, but much of the profit sits after the sale.",
        mini=mini_automotive(),
        gl="Fixed 50–60% of costs; new cars bring most of the revenue but under half of the profit: aftersales and finance earn more per euro.",
        steps=[dict(
            id="u11-automotive",
            title="From Tier 2 to the driver: volume pays the plant, aftersales pays the bills",
            kp="Carmakers (OEMs) design, assemble and brand vehicles built from systems bought from <b>Tier 1</b> suppliers (brakes, seats, "
               "electronics), which buy components and materials from <b>Tier 2</b>. Plants, R&amp;D and models are huge fixed investments (50–60% "
               "of costs in the author's notes), so volume and plant utilisation drive profit, while spare parts, repairs and financing earn far "
               "higher margins than the car itself.",
            fig=fig_automotive(),
            cap="Left: the hourglass of the industry: many suppliers, a few OEMs, many dealers and millions of drivers, with aftersales and finance "
                "flowing back to the OEM. Right: an illustrative profit pool: new vehicles are 75% of revenue but less than half of profit. Bottom: "
                "the author's fixed/variable split.",
            how=[
                "<p><b>How it makes money.</b> Vehicle sales (base model plus options, across segments: city cars, SUVs, sedans, sports, "
                "commercial), aftersales (spare parts, repairs, maintenance) and financial services (loans and leasing through the carmaker's own "
                "bank). Dealers are franchised or owned by the OEM; traditionally they buy cars at wholesale and carry the stock risk, and several "
                "European brands are moving to an agency model where the OEM sells and the dealer earns a commission. Fixed costs (plants and "
                "machinery, often dedicated to one model, R&amp;D, staff, insurance, marketing) are 50–60%; variable costs (raw materials, Tier 1 and "
                "Tier 2 parts, direct labour, logistics, sales commissions, warranty claims and recalls) 40–50%. In the illustrative profit pool new "
                "cars earn 75 × 4% = 3.0, aftersales 15 × 15% = 2.25 and finance 10 × 15% = 1.5 per €100 of revenue: 44% of the profit from 75% of "
                "the sales.</p>",
                "<p><b>KPIs and trends.</b> Units sold and market share, plant utilisation (a plant typically needs to run at around 75–80% of "
                "capacity to break even), operating margin and profit per vehicle, R&amp;D as a share of sales, warranty cost, dealer stock days, and "
                "fleet CO₂ emissions against the EU limit. Trends: electrification (batteries are a large share of an EV's cost, so carmakers "
                "integrate backwards into cells through joint ventures); Chinese EV makers entering Europe with lower costs, and EU countervailing "
                "duties on Chinese EVs since 2024; software-defined cars; the agency model; and Spain's role as one of Europe's largest car producers, "
                "with plants and supplier parks that form a cluster.</p>",
                "<p><b>In the exam.</b> Car cases ask whether to make or buy batteries and software (vertical integration and transaction costs, "
                "7.2.1; alliances (alianzas) and joint ventures, 7.4.1), how a premium brand defends itself against cheaper Chinese entrants (generic "
                "strategies, 6.1.1, and the five forces), why a region competes in cars (Porter's Diamond (diamante de Porter), 3.4.1: suppliers, "
                "skilled labour, demanding buyers, rivalry) and what to do with an under-used plant (break-even and operating leverage, 5.2.1 and "
                "5.3.1; restructuring (reestructuración), 7.6.1). A plant built for 300,000 cars a year that breaks even at 75% needs 225,000; at 60% "
                "(180,000 cars) it is 45,000 cars short of break-even, whatever the margin per car looks like on paper.</p>",
            ],
            trap="Do not judge a carmaker by its margin on new cars alone: the cars already on the road feed parts, service and finance for ten years "
                 "or more. And an EV needs less maintenance, which shrinks that pool.",
            more=ff([("High", "excess capacity, high exit barriers (plants, unions, governments), price promotions."),
                     ("Medium", "individuals compare and negotiate at the dealer; fleets and rental companies buy in bulk."),
                     ("Medium-high", "mega Tier 1 suppliers, chips (the 2021–2022 shortage stopped plants) and battery cells."),
                     ("Low, but falling", "capital, dealer and service networks, crash and emission approvals, brand; EVs need fewer parts, which let "
                      "Tesla and Chinese brands in."),
                     ("Medium", "public transport, car sharing, ride-hailing, bikes and remote work in cities.")]),
            sm=["Hourglass: many Tier 1 and Tier 2 suppliers → few OEMs → dealers → drivers; fixed 50–60% of costs (plants, R&amp;D).",
                "Profit pool: new cars ≈ 75% of revenue but under half of profit; aftersales and finance earn about 15% margins.",
                "Case questions: make or buy batteries (7.2.1), JVs (7.4.1), Diamond (3.4.1), plant utilisation and break-even."],
            rule="In cars, follow the plant's utilisation and the profit after the sale.",
        )],
    ),
    dict(
        title="Pharma: twelve years to launch, ten to earn",
        toc="Pharma",
        lead="A drug takes over a decade and many failures to reach the market, then earns for the patent years left before generics arrive.",
        mini=mini_pharma(),
        gl="About 10,000 molecules for 1 approved drug; fixed costs 70–80%; the patent cliff takes most of the sales within a year.",
        steps=[dict(
            id="u11-pharma",
            title="From molecule to patent cliff: the life of a drug",
            kp="Pharma is a long, risky bet funded by a few winners. Discovery (3–6 years), preclinical work (1–2) and three phases of clinical trials "
               "(6–8) come before approval by the regulators (EMA, FDA); only then does the drug earn, under <b>patent</b>, until <b>generics</b> "
               "enter. Costs are <b>70–80% fixed</b> (R&amp;D, trials, compliance, sales force), so each approved drug must pay for the many that failed.",
            fig=fig_pharma(),
            cap="Top: the development timeline with the typical attrition (about 10,000 molecules screened for one approved drug). Middle: annual cash "
                "flow of one drug, illustrative: years of losses, a peak under patent and the cliff when it expires. Bottom: the author's cost split.",
            how=[
                "<p><b>How it makes money.</b> Prescription drugs paid by insurers, patients' co-payments or the State; over-the-counter (OTC) "
                "medicines with lower margins and higher volumes; licensing and royalties; co-development deals that share costs and profits; "
                "vaccines bought by states and NGOs; and contract manufacturing for other companies (as the Spanish company ROVI does). Fixed costs "
                "(R&amp;D and clinical trials, regulatory compliance, the sales force with market-access and medical-liaison teams, GMP-certified "
                "plants, G&amp;A) are 70–80%; variable costs (active ingredients and excipients, distribution fees, cold-chain transport, batch "
                "testing) only 20–30%, so gross margins are very high once a drug is approved. Big pharma (patented, branded drugs) and generic "
                "makers (copies sold on price after expiry) are two different strategic groups (grupos estratégicos).</p>",
                "<p><b>KPIs and trends.</b> R&amp;D as a share of sales (typically 15–20% in big pharma), the pipeline by phase and its risk-adjusted "
                "value, probability of success per phase, time to market, peak sales, years of exclusivity left and gross margin. Trends: obesity and "
                "diabetes drugs (GLP-1) as the new blockbusters; biologics and their copies (biosimilars); a wave of patent expiries in the late 2020s "
                "that pushes companies to buy biotech pipelines; AI in drug discovery; price controls by payers (European health systems negotiate as "
                "single buyers, and the US now negotiates prices for some drugs); and reshoring of active-ingredient production to depend less on "
                "Asia.</p>",
                "<p><b>In the exam.</b> Pharma cases ask whether to keep developing a drug, license it or sell it (NPV with probabilities, 5.4.1; "
                "alliances and licensing, 7.4.1), how to fill an empty pipeline before a patent cliff (buying a biotech, 7.5.1), how to manage a "
                "portfolio of drugs at different stages (BCG and ADL, 4.5.1 and 4.7.1: the ADL matrix fits because each drug has a clear life cycle) "
                "and how to handle stakeholders (grupos de interés: patients, payers, regulators, 2.3.1). With numbers: a drug in Phase II has about a "
                "15% chance of reaching the market (typical); if it still needs €300m and would be worth €2.5bn once approved, its expected value is "
                "0.15 × 2,500 − 300 = €75m. Keep going, or share the risk with a partner.</p>",
            ],
            trap="Do not value a pipeline drug as if it were already approved: multiply by the probability of success of its phase. And a patent runs "
                 "about 20 years from filing, which happens early in development, so only about ten years of protected sales are left at launch.",
            more=ff([("Low-medium", "under patent firms compete on innovation, not price; fierce after expiry, when generics compete on price."),
                     ("High in Europe", "national health systems are single buyers that set prices and reimbursement; in the US, insurers and benefit managers."),
                     ("Medium", "active ingredients concentrated in China and India; contract research and manufacturing organisations."),
                     ("Low", "R&amp;D scale, approvals and sales forces; biotech start-ups enter through science and then partner or sell."),
                     ("Medium", "other therapies for the same disease, generics and biosimilars after expiry, prevention.")]),
            sm=["Timeline: discovery 3–6 y, preclinical 1–2, trials 6–8 (Phase I safety, II efficacy, III scale), approval, then ≈ 10 years of patent.",
                "Fixed costs 70–80%; one approved drug per ≈ 10,000 molecules pays for the failures; the patent cliff takes ≈ 80% of sales.",
                "Case questions: risk-adjusted NPV (5.4.1), licensing or M&amp;A for the pipeline (7.4.1, 7.5.1), ADL by drug life cycle."],
            rule="Value a drug by its probability of success and the patent years it has left.",
        )],
    ),
    dict(
        title="Retail, fashion and restaurants: footfall, ticket and the store P&L",
        toc="Retail, fashion and restaurants",
        lead="Stores and restaurants multiply visitors by conversion by ticket and keep what is left after product, staff and rent: Inditex, "
             "McDonald's, Starbucks, Ikea, Amazon and El Bulli all live here.",
        mini=mini_retail(),
        gl="Sales = footfall × conversion × ticket; in a restaurant food and staff take ≈ 60% of sales, rent ≈ 9%, the store keeps ≈ 10%.",
        steps=[dict(
            id="u11-retail",
            title="Sales per store and where each euro goes",
            kp="Retailers and restaurants sell through physical or digital outlets. Revenue per outlet is <b>footfall × conversion × average "
               "ticket</b>; the cost structure is dominated by product (food or merchandise), staff and rent. The business model (own stores, "
               "franchise, marketplace) decides who keeps the margin and who carries the risk.",
            fig=fig_retail(),
            cap="Left: the sales tree of a store. Right: where €10 of restaurant sales typically go (store level, before head office). Bottom: three "
                "ways the course cases organise the business.",
            how=[
                "<p><b>How it makes money.</b> Restaurants earn from dine-in, take-out (own app, counter or third-party apps), franchise income (a "
                "royalty as a percentage of sales, fixed fees and rent on the premises) and in-store retail. Fixed costs are salaries, rent, "
                "marketing, insurance, utilities, IT and interest; variable costs are ingredients, packaging, gas, royalties, delivery-app commissions "
                "and card fees. In the figure food and staff (the prime cost) take 60% of sales, rent 9% and other costs 21%, leaving a 10% store "
                "margin. Fashion and furniture retailers add design, sourcing and logistics: Inditex protects its margin by producing a large part "
                "close to its home markets in small batches and selling more at full price; Ikea cuts cost with flat-pack design and customers who "
                "carry and assemble the furniture; Amazon combines its own retail with a marketplace that charges other sellers fees and logistics "
                "services.</p>",
                "<p><b>KPIs and trends.</b> Like-for-like (same-store) sales, sales per m², footfall and conversion, average ticket, gross margin and "
                "markdowns (rebajas), inventory turnover, rent-to-sales; in restaurants also the prime cost (keep it under 60–65% of sales), sales per "
                "seat, table turnover and delivery share. Trends: omnichannel (click and collect, ship from store, RFID to know where every item is); "
                "delivery apps that bring volume but charge high commissions; self-order kiosks; ultra-cheap online fashion from Asia (Shein, Temu) "
                "pressing on price; second-hand and repair (Ikea's buy-back, EU rules on textile collection); loyalty apps that turn customers into "
                "data.</p>",
                "<p><b>In the exam.</b> These are the most frequent course cases. McDonald's tests the environment (PESTEL and five forces, 3.2.1 "
                "and 3.3.1: health trends, delivery apps, rivalry); Inditex the value chain and VRIO (4.2.1 and 4.3.1: speed and proximity as "
                "resources hard to imitate); Starbucks the generic strategies (6.1.1: differentiation (diferenciación) through the experience of a "
                "'third place'); El Bulli purpose and innovation (2.1.1, 2.5.1); Ikea the circular economy (economía circular, 8.4.1); Amazon "
                "international entry (9.2.1); and the franchise (franquicia) appears as an entry mode (9.3.1). A typical number: a store with 1,000 "
                "visitors a day that converts 20% at a €30 ticket sells €6,000 a day; one more point of conversion is worth €300 a day, as much as 50 "
                "more visitors.</p>",
            ],
            trap="Do not mix the franchisor's revenue with system sales: the franchisor books only royalties, fees and rent, not the restaurants' "
                 "sales. A franchised chain looks smaller in revenue but earns higher margins with less capital.",
            more=ff([("Very high", "fragmented markets, low switching costs, constant promotions."),
                     ("High", "price transparency online and many alternatives on every street."),
                     ("Low-medium", "many textile and food producers; landlords of prime locations and delivery platforms have more power."),
                     ("Mixed", "low barriers for one shop or restaurant; high for a brand, a network and a supply chain at scale."),
                     ("Medium", "cooking at home, meal kits, second-hand and rental clothes, online marketplaces.")]),
            sm=["Sales per store = footfall × conversion × ticket (× stores, + online).",
                "Restaurant: prime cost (food + staff) ≈ 60% of sales, rent ≈ 9%, store margin ≈ 10%; the franchisor earns royalty + rent.",
                "Course cases: McDonald's (environment), Inditex (value chain, VRIO), Starbucks (differentiation), Ikea (circular), Amazon (international)."],
            rule="In retail, split sales into footfall, conversion and ticket before proposing anything.",
        )],
    ),
    dict(
        title="Media, platforms and press: who pays for the content",
        toc="Media, platforms and press",
        lead="Newspapers sell readers to advertisers, streamers spread a fixed content bill over subscribers, and platforms take a cut of every "
             "order: Netflix, Disney and Glovo.",
        mini=mini_media(),
        gl="Press: advertisers pay; streaming: content ≈ 55% of revenue, fixed; platform: commission − courier cost per order.",
        steps=[dict(
            id="u11-media",
            title="Three ways to earn from attention: advertising, subscription and commission",
            kp="Media businesses have high fixed costs (newsrooms, content, technology) and almost no cost per extra reader or viewer, so "
               "<b>scale</b> decides profit. What changes is <b>who pays</b>: advertisers in the press, subscribers in streaming, and both sides of "
               "the market in a platform, which earns a <b>take rate</b> on each transaction.",
            fig=fig_media(),
            cap="Three models side by side: the money arrows, the typical cost structure (approximate; as a share of costs, of revenue or of what the "
                "platform keeps per order) and the main KPIs. The platform figures are per order and illustrative.",
            how=[
                "<p><b>How it makes money.</b> <b>Press</b> (author's notes): circulation drives both the price of advertising space and the dilution "
                "of fixed costs (editorial staff, presses, overheads); the cover price is often kept below the variable cost (paper, ink, printing, "
                "transport, sales commissions) to gain volume, and most revenue comes from advertisers. The product is perishable: overprinting "
                "wastes paper, underprinting loses sales. <b>Streaming</b> (Netflix, Disney+): subscribers × monthly fee (ARPU), with content as a "
                "large fixed cost that falls per subscriber as the base grows; churn is the leak. <b>Platforms</b> (Glovo): in the illustration a €25 "
                "basket pays the platform a 30% commission (€7.50) plus a €2.50 delivery fee; after €5.50 for the courier, €1.50 for payments and "
                "support and €2 of promotions, each order leaves €1 of contribution towards technology and head-office costs.</p>",
                "<p><b>KPIs and trends.</b> Press: circulation, paid digital subscribers, revenue per user, advertising yield (price per thousand "
                "impressions), unsold copies. Streaming: subscribers, ARPU, churn, engagement hours, content spend over revenue. Platforms: orders, "
                "gross merchandise value, take rate, contribution per order, customer acquisition cost against lifetime value, orders per courier "
                "hour. Trends: advertising moved to search and social platforms; paywalls and bundles; ad-supported tiers and the end of password "
                "sharing in streaming; live sport to retain subscribers; AI summaries that bypass news sites; in delivery, Spain's Rider Law (2021) "
                "presumes riders are employees, and Glovo announced in 2024 that it would move its Spanish riders to employment contracts.</p>",
                "<p><b>In the exam.</b> Netflix is the course case for digital business models (8.1.1: an ecosystem driver (impulsor de "
                "ecosistema); 8.2.1: subscription and platforms (plataformas)); Disney for corporate strategy (7.3.1: related diversification in which "
                "the same characters earn money in films, parks, merchandise and streaming; vertical integration and M&amp;A, 7.2.1 and 7.5.1); "
                "Glovo for talent (8.5.1: the rider model). Press cases ask about strategies for a declining industry (life cycle (ciclo de vida), "
                "6.6.1) and the move to digital (Lean Startup, 2.5.1). For platforms always do the unit economics (5.5.1): if a law raises the courier "
                "cost 20%, from €5.50 to €6.60, the contribution per order turns from +€1.00 to −€0.10, and the platform must batch orders, raise "
                "fees or cut promotions (worked example 4).</p>",
            ],
            trap="Do not read a platform's gross merchandise value as its revenue: the platform keeps only its take rate (here €10 of the €27.50 the "
                 "customer pays), and its costs must be compared with that, not with the basket.",
            more="<p><b>Five forces snapshot</b></p>"
                 '<div class="tbl"><table><thead><tr><th>Force</th><th>Press</th><th>Streaming</th><th>Delivery platform</th></tr></thead><tbody>'
                 "<tr><td>Rivalry</td><td>High: free news everywhere</td><td>High: many services fight for the same hours</td><td>High in each city: promotions and subsidies</td></tr>"
                 "<tr><td>Buyers' power</td><td>High: advertisers moved to search and social</td><td>Medium-high: cancel in one click</td><td>High: users keep several apps</td></tr>"
                 "<tr><td>Suppliers' power</td><td>Medium: paper, printing, star journalists</td><td>High: studios and sports leagues with must-have rights</td><td>Medium: big chains, couriers protected by labour law</td></tr>"
                 "<tr><td>New entrants</td><td>Low barriers online</td><td>Low threat: content budgets in billions</td><td>Medium: network effects protect the city leader</td></tr>"
                 "<tr><td>Substitutes</td><td>High: social media, AI summaries</td><td>High: free video platforms, games</td><td>Medium: pick-up, cooking at home, own delivery</td></tr>"
                 "</tbody></table></div>",
            sm=["Press: advertisers pay most of the revenue; circulation sets the ad rate; copies perish overnight.",
                "Streaming: subscribers × ARPU − churn; content ≈ 55% of revenue (typical), a fixed cost that scale dilutes.",
                "Platform: contribution per order = take rate − courier − payments − promotions (€10 − 5.50 − 1.50 − 2 = €1)."],
            rule="In media, ask who pays and how the fixed cost is spread.",
        )],
    ),
    dict(
        title="Industrial B2B manufacturing: the installer is the customer",
        toc="Industrial B2B",
        lead="Termoibérica makes heat pumps in Paterna and sells 92% of them through installers and distributors, who choose the brand for the end customer.",
        mini=mini_industrial(),
        gl="Components ≈ 55% of sales, margin ≈ 10%; the installer network is the moat, lead time and service are the KPIs.",
        steps=[dict(
            id="u11-industrial",
            title="Termoibérica's economics: components, plant, installers and service",
            kp="An industrial manufacturer buys components, assembles them in a plant and sells through professional channels (B2B2C): the end "
               "customer barely knows the brand, and the <b>installer or distributor</b> decides what gets fitted. Purchased components are the "
               "largest cost, so margins depend on purchasing, plant utilisation and price; the lasting advantage comes from the <b>channel</b> and "
               "the <b>service</b>, not from the box.",
            fig=fig_industrial(),
            cap="Termoibérica's value system: suppliers, the Paterna plant, distributors and the 1,400 certified installers who recommend and fit the "
                "units, with subsidies pulling demand and Asian rivals pushing prices down. Bottom: a typical cost structure for a heat-pump maker, "
                "with the margin close to the case's 9.8%.",
            how=[
                "<p><b>How it makes money.</b> Termoibérica sells units to professional distributors and installers (92% of sales), who resell and "
                "install them in homes and small buildings; spare parts, warranty service and training add revenue and loyalty. Typical costs for "
                "the sector: components and materials about 55% of sales (compressors and heat exchangers bought from Asian and European suppliers), "
                "direct labour 10%, plant overheads and depreciation 8%, logistics and warranty 5%, R&amp;D 4%, sales, marketing and the installer "
                "programme 8%, leaving about 10% operating margin (9.8% in 2023 in the case). The installer network, trained, certified and kept "
                "loyal with a points programme, is what rivals 20% cheaper cannot copy quickly.</p>",
                "<p><b>KPIs and trends.</b> Gross and operating margin, plant utilisation and OEE, lead time and on-time delivery, warranty claims per "
                "100 units, certified installers per market, share of revenue from service and spare parts, order backlog. The case exhibits give "
                "them by country: lead time 2 weeks in Iberia against 12 in Chile, 1,400 certified installers against 35, 22 and 0 abroad, warranty "
                "claims 1.1 per 100 units against 4.8 in Mexico. Trends: electrification of heating with EU renovation subsidies; new refrigerant "
                "rules (the EU F-gas regulation) that force redesigns; Asian groups entering with scale; connected units and maintenance contracts "
                "(servitisation); nearshoring of supply chains.</p>",
                "<p><b>In the exam.</b> Industrial cases, like the class case, ask about the five forces of the sector (3.3.1), the source of "
                "advantage (value chain and VRIO, 4.2.1 and 4.3.1: the installer network is valuable, rare, costly to imitate and organised), how to "
                "compete against cheaper Asian rivals (6.1.1: differentiate, do not match the price), the international strategy and entry modes "
                "(9.2.1, 9.3.1), and implementation and control (7S, control systems (sistemas de control) and BSC: 10.2.1, 10.6.1, 10.7.1). Why not "
                "match the price: if a unit sells at €4,000 with 70% variable cost its contribution is €1,200; at a 20% lower price it falls to "
                "€400, so volume would have to triple just to stand still (worked example 5).</p>",
            ],
            trap="Do not analyse the end consumer as the buyer in a B2B2C industry: in the five forces and in the BSC customer perspective, the "
                 "installers and distributors are the customers whose power and satisfaction you measure.",
            more=ff([("Rising", "Japanese, Korean and Chinese groups entering at prices about 20% lower; the Iberian leader already holds 23%."),
                     ("Medium-high", "distributors are concentrated and negotiate; installers are fragmented but decide the brand."),
                     ("High", "compressors come from a few global makers, and components are most of the cost."),
                     ("Medium", "large Asian groups can enter with scale; small entrants lack installer networks, certifications and service."),
                     ("Medium", "gas boilers (declining by regulation), air conditioners, district heating, insulation that lowers the need.")]),
            sm=["B2B2C: the installer chooses the brand; 92% of Termoibérica's sales go through installers and distributors.",
                "Typical costs: components ≈ 55% of sales, margin ≈ 10% (9.8% in the case); matching a 20% price cut needs triple volume.",
                "Case tools: five forces, VRIO of the installer network, differentiation, internationalisation matrix, 7S, BSC."],
            rule="In B2B, analyse the channel as the customer and defend the margin with service, not price.",
        )],
    ),
    dict(
        title="Construction, real estate and the public sector",
        toc="Construction, real estate, public",
        lead="In a building project the developer funds, the contractor carries the execution risk and the town hall grants permits; in the public "
             "sector the budget is the constraint and the outcome is the goal.",
        mini=mini_construction(),
        gl="Land ≈ 30% and construction ≈ 45% of a new home's price; contractors earn thin margins; public cases maximise outcome per euro.",
        steps=[dict(
            id="u11-construction",
            title="Who carries the risk in a project, and how a public case is framed",
            kp="Real estate and construction is a chain of contracts: the <b>developer</b> (promotor) buys land, funds the project and sells or "
               "leases the asset; the <b>general contractor</b> (constructora) builds it for a fixed price and carries the execution risk; "
               "subcontractors, architects, engineers, material suppliers and machinery rental firms serve them; local governments grant the permits. "
               "Public-sector cases are about allocating scarce public money to reach policy outcomes under a budget constraint.",
            fig=fig_construction(),
            cap="Left: the contract web of a project, with money and risk flowing down to the subcontractors, who are paid last. Right: where the sale "
                "price of a new home typically goes (approximate). Bottom: the frame for public-sector cases, from objective to outcome per euro.",
            how=[
                "<p><b>How it makes money.</b> Developers earn on the sale of the asset (which can take years for large office projects), on leases, "
                "on development-management fees and, in housing, on buyers' down payments that fund part of the works; their costs are land, the "
                "contractor, finance, permits, insurance, sales and salaries. General contractors earn a fixed price agreed up front and pay talent, "
                "insurance, materials, machinery leases and subcontractors, specialised trades usually paid at the end (some also run maintenance "
                "contracts). Architecture and engineering studios charge 2–10% of the project cost, depending on size, and are labour-intensive. "
                "Cement and brick makers are capital-intensive and often local monopolies, because heavy materials do not travel far. In the figure "
                "land takes about 30% of a new home's price, construction 45%, soft costs 8%, finance and sales 5%, and the developer keeps about "
                "12%; the contractor's own margin is a thin 3–5% of its price.</p>",
                "<p><b>KPIs and trends.</b> Developer: IRR and margin on cost, pre-sales before starting works, cost per m², time to permit, "
                "loan-to-cost. Contractor: backlog (cartera), margin, cash conversion, claims and cost overruns. Macro conditions drive most of it: "
                "in a boom every player wins; in a recession developers with cash buy land cheaply; an infrastructure cycle brings consolidation and "
                "partnerships for mega-projects; a commodity spike changes the choice between concrete and steel; and large players carry heavy "
                "financial leverage because their working capital is large. Trends: housing shortage and affordability in Spanish cities, "
                "industrialised and modular building, a shortage of skilled labour, energy-efficiency rules for buildings, EU recovery funds and "
                "build-to-rent.</p>",
                "<p><b>In the exam.</b> For a public-sector question use the author's frame: <b>market</b> (target citizens, providers, benchmark "
                "with other regions), <b>capabilities</b> (infrastructure: access, peak capacity, utilisation; and staff), <b>incentives and "
                "actions</b>, and <b>funding</b> (taxes, user fees and co-payments, EU and other grants, public debt, fines, donations), always with "
                "its constraint. Delivery can be direct, through public tenders (licitaciones) with a fixed budget or outcome-based payments, or "
                "through a public-private partnership (colaboración público-privada). Add SMART objectives (objetivos SMART, 2.2.1) and the "
                "stakeholder map (2.3.1). For a private construction case use NPV and IRR (5.4.1), PESTEL for interest rates and housing policy "
                "(3.2.1) and alliances for large projects (7.4.1). Example: a health service with €9m to clear 5,000 waiting operations can do 3,000 "
                "in its own theatres at €1,500 each (€4.5m) and buy the other 2,000 from private clinics at €2,000 (€4.0m): list cleared with €0.5m "
                "to spare (worked example 6).</p>",
            ],
            trap="In a public-sector case do not maximise profit or revenue: the objective is a policy outcome (waiting days, coverage, emissions) per "
                 "euro of a fixed budget, and every proposal must say where the money comes from.",
            more=ff([("High", "public tenders decided mostly on price; a fragmented market for small works."),
                     ("High", "public administrations and large developers set the terms and often pay late."),
                     ("Medium-high", "local cement monopolies, scarce skilled subcontractors, machinery rental."),
                     ("Mixed", "low barriers for small works; high for mega-projects (guarantees, track record, financing capacity)."),
                     ("Medium", "refurbishment instead of new build, industrialised and modular construction.")],
                    title="Five forces snapshot (general contractor)"),
            sm=["Developer funds and sells (land ≈ 30%, construction ≈ 45%, margin ≈ 12% of a new home); the contractor carries execution risk for 3–5%.",
                "The macro cycle drives the sector: interest rates, booms and recessions, commodity spikes; big players run high leverage.",
                "Public case: objective → funding constraint → delivery (direct, tender, PPP) → outcome per euro."],
            rule="In construction, follow who carries the risk; in the public sector, follow the budget constraint.",
        )],
    ),
]

EXS = [
    ("A short-haul airline has a CASK of 6.6 cents, a yield of 8.0 cents per passenger-km and a load factor of 86%. Fuel is 25% of CASK. "
     "(a) What are the break-even load factor and the margin? (b) What happens if fuel rises 20%? (c) How much must the yield rise to keep the margin?",
     "<p>(a) Break-even load factor = 6.6 / 8.0 = <b>82.5%</b>. RASK = 8.0 × 0.86 = 6.88 c; margin = (6.88 − 6.6) / 6.88 = <b>4.1%</b>.</p>"
     "<p>(b) Fuel = 6.6 × 25% = 1.65 c; +20% = +0.33 c, so CASK = <b>6.93 c</b> (+5%). Break-even load factor = 6.93 / 8.0 = <b>86.6%</b>, above "
     "the actual 86%: margin = (6.88 − 6.93) / 6.88 = <b>−0.7%</b>.</p>"
     "<p>(c) To earn 4.1% again RASK must be 6.93 / (1 − 0.041) = 7.22 c, so yield = 7.22 / 0.86 = <b>8.40 c</b>, +5%. Levers: fares and "
     "ancillaries, fuel hedging or a higher load factor. A 20% rise in one cost line wipes out the whole profit: that is operating leverage (5.3.1).</p>"),
    ("An insurer collects €800m of premiums. Claims are €536m, broker commissions and reinsurance €80m, and staff, IT and administration €144m. "
     "It earns 3% on a float of €1.2bn. (a) Loss, expense and combined ratios? (b) Profit before tax? (c) A rival forces a 5% cut in premiums "
     "with the same claims and costs: what happens?",
     "<p>(a) Loss ratio = 536 / 800 = <b>67%</b>; expense ratio = (80 + 144) / 800 = <b>28%</b>; combined ratio = <b>95%</b>. Running costs are "
     "144 / 224 = 64% fixed.</p><p>(b) Underwriting result = 800 − 536 − 224 = €40m; investment income = 1,200 × 3% = €36m; profit = <b>€76m</b> "
     "(9.5% of premiums).</p><p>(c) Premiums 760: combined ratio = (536 + 224) / 760 = <b>100%</b>. Underwriting earns nothing and profit falls to "
     "the €36m of investment income (−53%). Do not follow the price war across the whole book: price by risk segment, cut the expense ratio "
     "(digital distribution) and make the combined ratio the key financial indicator.</p>"),
    ("A retail bank has €40bn of loans at 4.5% and €36bn of deposits at 1.0%. Fees bring €400m, insurance €80m and trading €80m. Operating costs "
     "are €1,000m and credit losses 0.75% of loans. (a) NII, revenue mix, cost-to-income and pre-tax profit? (b) After rate cuts, loans yield 3.8% "
     "and deposits cost 0.7%: what is the new profit?",
     "<p>(a) NII = 40,000 × 4.5% − 36,000 × 1.0% = 1,800 − 360 = <b>€1,440m</b>. Revenue = 1,440 + 400 + 80 + 80 = €2,000m: NII 72%, fees 20%, "
     "insurance 4%, trading 4%, close to the author's 70/20/5/5. Cost-to-income = 1,000 / 2,000 = <b>50%</b>. Credit losses = 40,000 × 0.75% = €300m. "
     "Profit = 2,000 − 1,000 − 300 = <b>€700m</b>.</p>"
     "<p>(b) NII = 40,000 × 3.8% − 36,000 × 0.7% = 1,520 − 252 = €1,268m (−€172m). Profit = 700 − 172 = <b>€528m</b> (−25%); cost-to-income rises "
     "to 1,000 / 1,828 = 54.7%. Responses: grow fees (asset management, insurance), cut costs (branches, IT) or merge for cost synergies (7.5.1).</p>"),
    ("A delivery platform's average order: basket €25, commission 30%, delivery fee €2.50. Per order it pays €5.50 to the courier, €1.50 in "
     "payments and support and €2.00 in promotions. Its fixed costs in the country are €30m a year. (a) Contribution per order and break-even "
     "orders? (b) A labour law raises the courier cost 20%. (c) What if the platform batches 1.25 orders per trip?",
     "<p>(a) Revenue per order = 25 × 30% + 2.50 = €10.00. Contribution = 10 − 5.50 − 1.50 − 2.00 = <b>€1.00</b>. Break-even = 30m / 1 = "
     "<b>30m orders a year</b> (about 82,000 a day).</p><p>(b) Courier = 5.50 × 1.2 = €6.60; contribution = 10 − 6.60 − 1.50 − 2.00 = "
     "<b>−€0.10</b>: every order loses money, and no volume reaches break-even.</p><p>(c) Courier cost per order = 6.60 / 1.25 = €5.28; "
     "contribution = 10 − 5.28 − 1.50 − 2.00 = <b>€1.22</b>. Batching, plus fewer promotions, restores the model: the talent question (8.5.1) is "
     "also a unit-economics question (5.5.1).</p>"),
    ("Assume a Termoibérica heat pump sells to installers at €4,000, variable cost is 70% of that price and the company sells 40,000 units a "
     "year. Asian rivals are 20% cheaper. (a) What is the contribution today? (b) If it matches the rivals' price, how many units must it sell "
     "to earn the same contribution? (c) What should it do instead?",
     "<p>(a) Contribution per unit = 4,000 × 30% = €1,200; total = 40,000 × 1,200 = <b>€48m</b>.</p>"
     "<p>(b) New price 3,200 with the same variable cost of 2,800: contribution €400 per unit. Units needed = 48m / 400 = <b>120,000</b>, three "
     "times today's volume in a market where it already holds 23%. Not credible.</p>"
     "<p>(c) Do not compete on price. Differentiate with what rivals cannot copy (the installer network, efficiency for the local climate, service "
     "and lead time: VRIO, 4.3.1), protect the installers' margin through the points programme, and attack cost where possible: purchasing of "
     "compressors, and a simpler range only where the market asks for it.</p>"),
    ("A regional health service has 5,000 patients waiting for hip and knee operations and a budget of €9m for the year. Its own theatres can "
     "do 3,000 extra operations in afternoon shifts at a marginal cost of €1,500 each; private clinics charge €2,000 per operation under an "
     "outcome-based contract. How should it clear the list, and with which indicators?",
     "<p>Use its own capacity first, because it is cheaper per operation: 3,000 × 1,500 = <b>€4.5m</b>. The other 2,000 go to private clinics: "
     "2,000 × 2,000 = <b>€4.0m</b>. Total €8.5m, within €9m: the list is cleared with <b>€0.5m</b> to spare (250 more operations at €2,000, or "
     "follow-up care).</p><p>Indicators: waiting days (target, for example, under 90), cost per operation, theatre utilisation in the afternoon "
     "shift, and complications and readmissions (the outcome-based contract protects quality). The frame: objective → funding constraint → "
     "delivery (own capacity plus a tender) → outcome per euro.</p>"),
]

for _ch in CHAPTERS:
    for _st in _ch["steps"]:
        _st.update(BACKUP_A.get(_st["id"], {}))
        _st.update(BACKUP_B.get(_st["id"], {}))
